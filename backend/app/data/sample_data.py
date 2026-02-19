"""
Demo Veri Üretici - Aydın ili için sentetik fiber hat ve baz istasyonu verileri
"""
import logging

logger = logging.getLogger(__name__)


def generate_sample_fiber_lines() -> list[dict]:
    """
    Aydın ili merkez ve çevresinde sentetik fiber hat verileri üretir.
    Gerçek cadde güzergahlarını taklit eder.
    """
    fiber_lines = [
        {
            "name": "Aydin Merkez Ana Fiber",
            "coordinates": [
                [27.8350, 37.8480],
                [27.8400, 37.8490],
                [27.8450, 37.8500],
                [27.8500, 37.8510],
                [27.8550, 37.8505],
                [27.8600, 37.8490]
            ]
        },
        {
            "name": "Efeler Ilce Fiber Hatti",
            "coordinates": [
                [27.8420, 37.8550],
                [27.8450, 37.8530],
                [27.8480, 37.8510],
                [27.8510, 37.8500],
                [27.8540, 37.8490]
            ]
        },
        {
            "name": "Nazilli Fiber Hatti",
            "coordinates": [
                [28.3150, 37.9130],
                [28.3200, 37.9140],
                [28.3250, 37.9150],
                [28.3300, 37.9155],
                [28.3350, 37.9160],
                [28.3400, 37.9150]
            ]
        },
        {
            "name": "Kusadasi Fiber Hatti",
            "coordinates": [
                [27.2550, 37.8580],
                [27.2600, 37.8590],
                [27.2650, 37.8600],
                [27.2700, 37.8595],
                [27.2750, 37.8585]
            ]
        },
        {
            "name": "Soke Fiber Hatti",
            "coordinates": [
                [27.4080, 37.7490],
                [27.4130, 37.7500],
                [27.4180, 37.7510],
                [27.4230, 37.7505],
                [27.4280, 37.7495]
            ]
        },
        {
            "name": "Didim Fiber Hatti",
            "coordinates": [
                [27.2650, 37.3750],
                [27.2700, 37.3760],
                [27.2750, 37.3770],
                [27.2800, 37.3765]
            ]
        },
        {
            "name": "Aydin-Denizli Baglanti Fiber",
            "coordinates": [
                [27.8600, 37.8490],
                [27.9000, 37.8600],
                [27.9500, 37.8700],
                [28.0000, 37.8800],
                [28.0500, 37.8850],
                [28.1000, 37.8900]
            ]
        },
        {
            "name": "Germencik Fiber Hatti",
            "coordinates": [
                [27.6000, 37.8700],
                [27.6050, 37.8710],
                [27.6100, 37.8720],
                [27.6150, 37.8715]
            ]
        }
    ]

    logger.info(f"{len(fiber_lines)} sentetik fiber hat verisi uretildi (Aydin ili)")
    return fiber_lines


def generate_sample_base_stations() -> list[dict]:
    """
    Aydın ili çevresinde sentetik baz istasyonu konumları üretir.
    """
    base_stations = [
        {"name": "Aydin Merkez BTS-1", "latitude": 37.8485, "longitude": 27.8395},
        {"name": "Aydin Merkez BTS-2", "latitude": 37.8520, "longitude": 27.8480},
        {"name": "Efeler BTS-1", "latitude": 37.8560, "longitude": 27.8450},
        {"name": "Efeler BTS-2", "latitude": 37.8430, "longitude": 27.8550},
        {"name": "Nazilli BTS-1", "latitude": 37.9150, "longitude": 28.3220},
        {"name": "Nazilli BTS-2", "latitude": 37.9100, "longitude": 28.3300},
        {"name": "Kusadasi BTS-1", "latitude": 37.8600, "longitude": 27.2620},
        {"name": "Kusadasi BTS-2", "latitude": 37.8550, "longitude": 27.2700},
        {"name": "Soke BTS-1", "latitude": 37.7500, "longitude": 27.4150},
        {"name": "Didim BTS-1", "latitude": 37.3760, "longitude": 27.2680},
        {"name": "Germencik BTS-1", "latitude": 37.8710, "longitude": 27.6080},
        {"name": "Incirliova BTS-1", "latitude": 37.8550, "longitude": 27.7230},
        {"name": "Kocarli BTS-1", "latitude": 37.7650, "longitude": 27.7100},
        {"name": "Buharkent BTS-1", "latitude": 37.9650, "longitude": 28.7450},
        {"name": "Sultanhisar BTS-1", "latitude": 37.8870, "longitude": 28.1550},
    ]

    logger.info(f"{len(base_stations)} sentetik baz istasyonu verisi uretildi (Aydin ili)")
    return base_stations
