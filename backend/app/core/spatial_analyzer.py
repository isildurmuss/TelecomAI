"""
Mekansal Analiz Motoru - Shapely ile mesafe ve kapsama analizi
"""
import logging
import numpy as np
from shapely.geometry import Point, LineString
from shapely.ops import nearest_points
from pyproj import Transformer

logger = logging.getLogger(__name__)

# WGS84 (derece) -> UTM Zone 36N (metre) - Türkiye için uygun projeksiyon
transformer_to_utm = Transformer.from_crs("EPSG:4326", "EPSG:32636", always_xy=True)
transformer_to_wgs = Transformer.from_crs("EPSG:32636", "EPSG:4326", always_xy=True)


class SpatialAnalyzer:
    """Mekansal analiz: mesafe hesaplama, en yakın altyapı bulma"""

    def __init__(self):
        self.fiber_lines: list[dict] = []
        self.base_stations: list[dict] = []

    def load_infrastructure(self, fiber_lines: list[dict], base_stations: list[dict]):
        """Altyapı verilerini yükle"""
        self.fiber_lines = fiber_lines
        self.base_stations = base_stations
        logger.info(
            f"Altyapi yuklendi: {len(fiber_lines)} fiber hat, "
            f"{len(base_stations)} baz istasyonu"
        )

    def _to_utm(self, lon: float, lat: float) -> tuple[float, float]:
        """WGS84 koordinatlarını UTM'e dönüştürür (metre cinsinden hesaplama için)"""
        return transformer_to_utm.transform(lon, lat)

    def _to_wgs(self, x: float, y: float) -> tuple[float, float]:
        """UTM koordinatlarını WGS84'e dönüştürür"""
        return transformer_to_wgs.transform(x, y)

    def find_nearest_fiber(self, lat: float, lon: float) -> dict:
        """
        Verilen konuma en yakın fiber hattını bulur.
        Sonuç: mesafe (metre), hat adı, hat koordinatları
        """
        if not self.fiber_lines:
            return {
                "distance_m": -1,
                "name": "Veri yok",
                "line_coords": [],
                "available": False
            }

        customer_utm = Point(self._to_utm(lon, lat))
        min_distance = float("inf")
        nearest_fiber = None

        for fiber in self.fiber_lines:
            coords = fiber["coordinates"]
            # Koordinatları UTM'e çevir
            utm_coords = [self._to_utm(c[0], c[1]) for c in coords]
            line = LineString(utm_coords)

            distance = customer_utm.distance(line)
            if distance < min_distance:
                min_distance = distance
                nearest_fiber = fiber

        # Fiber bağlantı uygunluk eşiği: 500 metre
        fiber_available = min_distance <= 500

        return {
            "distance_m": round(min_distance, 1),
            "name": nearest_fiber.get("name", "Fiber Hat") if nearest_fiber else "",
            "line_coords": nearest_fiber.get("coordinates", []) if nearest_fiber else [],
            "available": fiber_available
        }

    def find_nearest_base_station(self, lat: float, lon: float) -> dict:
        """
        Verilen konuma en yakın baz istasyonunu bulur.
        Sonuç: mesafe (metre), istasyon adı, sinyal gücü tahmini
        """
        if not self.base_stations:
            return {
                "distance_m": -1,
                "name": "Veri yok",
                "signal_strength": "Bilinmiyor",
                "station_lat": 0,
                "station_lon": 0
            }

        customer_utm = Point(self._to_utm(lon, lat))
        min_distance = float("inf")
        nearest_station = None

        for station in self.base_stations:
            station_utm = Point(self._to_utm(station["longitude"], station["latitude"]))
            distance = customer_utm.distance(station_utm)

            if distance < min_distance:
                min_distance = distance
                nearest_station = station

        # Sinyal gücü tahmini (mesafeye göre)
        signal = self._estimate_signal_strength(min_distance)

        return {
            "distance_m": round(min_distance, 1),
            "name": nearest_station.get("name", "Baz Istasyonu") if nearest_station else "",
            "signal_strength": signal,
            "station_lat": nearest_station["latitude"] if nearest_station else 0,
            "station_lon": nearest_station["longitude"] if nearest_station else 0
        }

    def _estimate_signal_strength(self, distance_m: float) -> str:
        """Mesafeye göre tahmini sinyal gücü"""
        if distance_m < 300:
            return "Cok Iyi"
        elif distance_m < 800:
            return "Iyi"
        elif distance_m < 1500:
            return "Orta"
        elif distance_m < 3000:
            return "Zayif"
        else:
            return "Cok Zayif"

    def estimate_cost(self, fiber_distance_m: float) -> dict:
        """Fiber bağlantı maliyet tahmini"""
        # Metre başına ortalama fiber döşeme maliyeti (TL)
        cost_per_meter = 150
        base_installation = 2000  # Sabit kurulum ücreti
        monthly_sub = 400  # Aylık ortalama abone ücreti

        if fiber_distance_m <= 0:
            installation_cost = base_installation
        else:
            installation_cost = base_installation + (fiber_distance_m * cost_per_meter)

        return {
            "fiber_installation_cost_tl": round(installation_cost, 2),
            "monthly_subscription_tl": monthly_sub
        }

    def full_analysis(self, lat: float, lon: float) -> dict:
        """Tam mekansal analiz: fiber + baz istasyonu + maliyet"""
        fiber_result = self.find_nearest_fiber(lat, lon)
        station_result = self.find_nearest_base_station(lat, lon)
        cost_result = self.estimate_cost(fiber_result["distance_m"])

        return {
            "fiber": fiber_result,
            "base_station": station_result,
            "cost": cost_result
        }


# Singleton instance
spatial_analyzer = SpatialAnalyzer()
