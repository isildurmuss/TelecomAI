"""
TelekomAI Backend Konfigürasyonu
"""
import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Uygulama ayarları - .env dosyasından okunur"""

    APP_NAME: str = "TelekomAI"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    # LLM API Anahtarları
    GROQ_API_KEY: str = ""
    DEEPSEEK_API_KEY: str = ""

    # Groq birincil, DeepSeek yedek
    PRIMARY_LLM: str = "groq"

    # Geocoding
    NOMINATIM_USER_AGENT: str = "telekom-ai-thesis/1.0"

    # Veri Yolları
    DATA_DIR: str = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
    HDF5_FILE: str = "telecom_data.h5"

    # CORS
    ALLOWED_ORIGINS: list[str] = ["*"]

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
