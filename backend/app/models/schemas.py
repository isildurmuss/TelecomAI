"""
TelekomAI - Pydantic Veri Modelleri
"""
from pydantic import BaseModel, Field
from typing import Optional


class AnalysisRequest(BaseModel):
    """Koordinat bazlı analiz isteği"""
    latitude: float = Field(..., description="Enlem", ge=-90, le=90)
    longitude: float = Field(..., description="Boylam", ge=-180, le=180)


class AddressAnalysisRequest(BaseModel):
    """Adres bazlı analiz isteği"""
    address: str = Field(..., description="Analiz edilecek adres", min_length=3)


class ChatRequest(BaseModel):
    """Chatbot doğal dil sorgusu"""
    message: str = Field(..., description="Kullanıcı mesajı", min_length=1)
    session_id: Optional[str] = Field(None, description="Oturum kimliği")


class NearestInfrastructure(BaseModel):
    """En yakın altyapı bilgisi"""
    type: str = Field(..., description="Altyapı tipi: fiber veya base_station")
    name: str = Field("", description="Altyapı adı")
    distance_m: float = Field(..., description="Mesafe (metre)")
    latitude: float
    longitude: float


class FiberResult(BaseModel):
    """Fiber hat analiz sonucu"""
    nearest_fiber_distance_m: float = Field(..., description="En yakın fiber hattına mesafe (m)")
    fiber_line_name: str = Field("", description="Fiber hat adı")
    fiber_available: bool = Field(..., description="Fiber bağlantı uygun mu?")
    fiber_line_coords: list[list[float]] = Field(default_factory=list, description="Fiber hat koordinatları")


class BaseStationResult(BaseModel):
    """Baz istasyonu analiz sonucu"""
    nearest_station_distance_m: float = Field(..., description="En yakın baz istasyonuna mesafe (m)")
    station_name: str = Field("", description="Baz istasyonu adı")
    signal_strength: str = Field("", description="Tahmini sinyal gücü")
    station_lat: float = 0.0
    station_lon: float = 0.0


class CostEstimate(BaseModel):
    """Maliyet tahmini"""
    fiber_installation_cost_tl: float = Field(0, description="Fiber kurulum tahmini maliyeti (TL)")
    monthly_subscription_tl: float = Field(0, description="Aylık abone ücreti tahmini (TL)")


class AnalysisResponse(BaseModel):
    """Tam analiz yanıtı"""
    success: bool = True
    address: str = ""
    latitude: float
    longitude: float
    fiber: FiberResult
    base_station: BaseStationResult
    cost_estimate: CostEstimate
    ai_summary: str = Field("", description="AI tarafından oluşturulan Türkçe özet")
    analysis_time_ms: float = Field(0, description="Analiz süresi (milisaniye)")


class ChatResponse(BaseModel):
    """Chatbot yanıtı"""
    reply: str = Field(..., description="AI yanıtı")
    analysis: Optional[AnalysisResponse] = None
    has_analysis: bool = False


class HealthResponse(BaseModel):
    """Sağlık kontrolü yanıtı"""
    status: str = "ok"
    version: str = ""
    services: dict = {}
