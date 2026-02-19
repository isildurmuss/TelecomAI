"""
TelekomAI Backend - FastAPI Ana Uygulama
AI destekli telekomünikasyon altyapı analiz sistemi
"""
import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.api.routes import analysis, health
from app.data.hdf5_manager import hdf5_manager
from app.data.sample_data import generate_sample_fiber_lines, generate_sample_base_stations
from app.core.spatial_analyzer import spatial_analyzer

# Logging ayarları
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Uygulama başlatılırken ve kapatılırken çalışır"""
    logger.info("TelekomAI Backend baslatiliyor...")

    # HDF5 verilerini kontrol et, yoksa demo veri oluştur
    if not hdf5_manager.is_data_loaded():
        logger.info("Veri bulunamadi, demo veriler olusturuluyor...")
        fiber_lines = generate_sample_fiber_lines()
        base_stations = generate_sample_base_stations()
        hdf5_manager.save_fiber_lines(fiber_lines)
        hdf5_manager.save_base_stations(base_stations)
    else:
        logger.info("Mevcut HDF5 verileri yukleniyor...")

    # Verileri mekansal analiz motoruna yükle
    fiber_lines = hdf5_manager.load_fiber_lines()
    base_stations = hdf5_manager.load_base_stations()
    spatial_analyzer.load_infrastructure(fiber_lines, base_stations)

    logger.info("TelekomAI Backend hazir!")
    yield
    logger.info("TelekomAI Backend kapatiliyor...")


# FastAPI uygulaması
app = FastAPI(
    title=settings.APP_NAME,
    description="AI destekli telekomünikasyon altyapı erişilebilirlik analiz sistemi",
    version=settings.APP_VERSION,
    lifespan=lifespan
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Router'ları kaydet
app.include_router(health.router)
app.include_router(analysis.router)


@app.get("/")
async def root():
    """Ana sayfa"""
    return {
        "message": "TelekomAI Backend API",
        "version": settings.APP_VERSION,
        "docs": "/docs"
    }
