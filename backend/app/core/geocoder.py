"""
Geocoding Servisi - Nominatim (OpenStreetMap) ile adres <-> koordinat dönüşümü
"""
import logging
from geopy.geocoders import Nominatim
from geopy.exc import GeocoderTimedOut, GeocoderUnavailable
from app.config import settings

logger = logging.getLogger(__name__)


class GeocoderService:
    """Nominatim tabanlı geocoding servisi"""

    def __init__(self):
        self.geolocator = Nominatim(
            user_agent=settings.NOMINATIM_USER_AGENT,
            timeout=10
        )

    def address_to_coords(self, address: str) -> dict | None:
        """
        Adres metnini koordinata çevirir.
        Türkiye öncelikli arama yapar.
        """
        try:
            # Türkiye bağlamında ara
            search_query = f"{address}, Türkiye"
            location = self.geolocator.geocode(search_query, language="tr")

            if location:
                logger.info(f"Geocoding basarili: '{address}' -> ({location.latitude}, {location.longitude})")
                return {
                    "latitude": location.latitude,
                    "longitude": location.longitude,
                    "display_name": location.address,
                    "raw": location.raw
                }

            logger.warning(f"Adres bulunamadi: '{address}'")
            return None

        except GeocoderTimedOut:
            logger.error(f"Geocoding zaman asimi: '{address}'")
            return None
        except GeocoderUnavailable:
            logger.error("Nominatim servisi kullanilamaz durumda")
            return None
        except Exception as e:
            logger.error(f"Geocoding hatasi: {e}")
            return None

    def coords_to_address(self, lat: float, lon: float) -> dict | None:
        """Koordinatlardan adres bilgisi döndürür (ters geocoding)"""
        try:
            location = self.geolocator.reverse(f"{lat}, {lon}", language="tr")

            if location:
                return {
                    "display_name": location.address,
                    "raw": location.raw
                }

            return None

        except Exception as e:
            logger.error(f"Ters geocoding hatasi: {e}")
            return None


# Singleton instance
geocoder_service = GeocoderService()
