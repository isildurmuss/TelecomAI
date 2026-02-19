"""
Health Check Endpoint
"""
from fastapi import APIRouter
from app.config import settings
from app.models.schemas import HealthResponse
from app.data.hdf5_manager import hdf5_manager

router = APIRouter(tags=["health"])


@router.get("/api/health", response_model=HealthResponse)
async def health_check():
    """Servis sağlık kontrolü"""
    return HealthResponse(
        status="ok",
        version=settings.APP_VERSION,
        services={
            "hdf5_data": hdf5_manager.is_data_loaded(),
            "groq_configured": bool(settings.GROQ_API_KEY),
            "deepseek_configured": bool(settings.DEEPSEEK_API_KEY),
        }
    )
