"""
API Routes - Analiz endpoint'leri
"""
import time
import logging
from fastapi import APIRouter, HTTPException
from app.models.schemas import (
    AnalysisRequest, AddressAnalysisRequest, ChatRequest,
    AnalysisResponse, ChatResponse, FiberResult, BaseStationResult, CostEstimate
)
from app.core.geocoder import geocoder_service
from app.core.spatial_analyzer import spatial_analyzer
from app.core.llm_service import llm_service

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api", tags=["analysis"])


@router.post("/analyze/coordinates", response_model=AnalysisResponse)
async def analyze_by_coordinates(request: AnalysisRequest):
    """Koordinat bazlı altyapı analizi"""
    start_time = time.time()

    try:
        # Mekansal analiz
        results = spatial_analyzer.full_analysis(request.latitude, request.longitude)

        # Ters geocoding ile adres bul
        addr_info = geocoder_service.coords_to_address(request.latitude, request.longitude)
        address = addr_info["display_name"] if addr_info else f"{request.latitude}, {request.longitude}"

        # AI özet oluştur
        ai_summary = await llm_service.summarize_results(results)

        elapsed_ms = (time.time() - start_time) * 1000

        return AnalysisResponse(
            success=True,
            address=address,
            latitude=request.latitude,
            longitude=request.longitude,
            fiber=FiberResult(
                nearest_fiber_distance_m=results["fiber"]["distance_m"],
                fiber_line_name=results["fiber"]["name"],
                fiber_available=results["fiber"]["available"],
                fiber_line_coords=results["fiber"]["line_coords"]
            ),
            base_station=BaseStationResult(
                nearest_station_distance_m=results["base_station"]["distance_m"],
                station_name=results["base_station"]["name"],
                signal_strength=results["base_station"]["signal_strength"],
                station_lat=results["base_station"]["station_lat"],
                station_lon=results["base_station"]["station_lon"]
            ),
            cost_estimate=CostEstimate(**results["cost"]),
            ai_summary=ai_summary,
            analysis_time_ms=round(elapsed_ms, 2)
        )

    except Exception as e:
        logger.error(f"Analiz hatasi: {e}")
        raise HTTPException(status_code=500, detail=f"Analiz sirasinda hata olustu: {str(e)}")


@router.post("/analyze/address", response_model=AnalysisResponse)
async def analyze_by_address(request: AddressAnalysisRequest):
    """Adres bazlı altyapı analizi"""
    # Adresi koordinata çevir
    geo_result = geocoder_service.address_to_coords(request.address)

    if not geo_result:
        raise HTTPException(
            status_code=404,
            detail=f"'{request.address}' adresi bulunamadi. Lutfen daha detayli bir adres girin."
        )

    # Koordinat bazlı analizi çağır
    coord_request = AnalysisRequest(
        latitude=geo_result["latitude"],
        longitude=geo_result["longitude"]
    )
    return await analyze_by_coordinates(coord_request)


@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """Chatbot - doğal dil ile sorgulama"""
    try:
        # LLM ile mesajı işle
        llm_response = await llm_service.chat(request.message)

        # LLM yanıtından adres çıkarmayı dene
        extracted = llm_service.extract_address_from_response(llm_response)

        if extracted and "address" in extracted:
            # Adres bulundu, analiz yap
            try:
                addr_request = AddressAnalysisRequest(address=extracted["address"])
                analysis = await analyze_by_address(addr_request)
                return ChatResponse(
                    reply=analysis.ai_summary,
                    analysis=analysis,
                    has_analysis=True
                )
            except HTTPException:
                return ChatResponse(
                    reply=f"'{extracted['address']}' adresini bulamadim. "
                          f"Lutfen daha detayli bir adres belirtin.",
                    has_analysis=False
                )

        # Adres bulunamadı, genel sohbet yanıtı
        return ChatResponse(
            reply=llm_response,
            has_analysis=False
        )

    except Exception as e:
        logger.error(f"Chat hatasi: {e}")
        return ChatResponse(
            reply="Uzgunum, bir hata olustu. Lutfen tekrar deneyin.",
            has_analysis=False
        )
