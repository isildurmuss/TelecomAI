"""
Demo Veri Üretici - İstanbul ili için sentetik fiber hat ve baz istasyonu verileri
"""
import logging

logger = logging.getLogger(__name__)


def generate_sample_fiber_lines() -> list[dict]:
    """
    İstanbul ili genelinde sentetik fiber hat verileri üretir.
    Gerçek cadde güzergahlarını taklit eder (E-5, TEM, Sahil Yolu).
    """
    fiber_lines = [
        {
            "name": "E-5 Ana Fiber Hatti (Avrupa - Anadolu)",
            "coordinates": [
                [28.7000, 40.9900], # Avcılar
                [28.8000, 41.0000], # Bahçelievler
                [28.9000, 41.0100], # Topkapı
                [29.0000, 41.0200], # Haliç
                [29.0500, 41.0500], # Beşiktaş
                [29.1000, 41.0000], # Kadıköy
                [29.2000, 40.9000]  # Kartal
            ]
        },
        {
            "name": "TEM Otoyolu Fiber Hatti",
            "coordinates": [
                [28.6000, 41.1000], # Beylikdüzü/Esenyurt
                [28.8000, 41.1200], # Başakşehir
                [29.0000, 41.1000], # Maslak
                [29.1500, 41.0800], # Ümranİye
                [29.3000, 41.0000]  # Kurtköy
            ]
        },
        {
            "name": "Besiktas - Sariyer Sahil Fiber",
            "coordinates": [
                [29.0050, 41.0420], # Beşiktaş
                [29.0400, 41.0700], # Ortaköy
                [29.0500, 41.1000], # Bebek
                [29.0600, 41.1500]  # Sarıyer
            ]
        },
        {
            "name": "Kadikoy - Maltepe Sahil Fiber",
            "coordinates": [
                [29.0300, 40.9900], # Kadıköy
                [29.0700, 40.9600], # Göztepe
                [29.1000, 40.9400], # Bostancı
                [29.1500, 40.9200]  # Maltepe
            ]
        },
        {
            "name": "Bagdat Caddesi Fiber Hatti",
            "coordinates": [
                [29.0400, 40.9800],
                [29.0600, 40.9700],
                [29.0800, 40.9600],
                [29.1000, 40.9500]
            ]
        },
        {
            "name": "Istiklal Caddesi & Beyoglu Fiber",
            "coordinates": [
                [28.9750, 41.0280], # Tünel
                [28.9800, 41.0330], # İstiklal
                [28.9850, 41.0370]  # Taksim
            ]
        }
    ]

    logger.info(f"{len(fiber_lines)} sentetik fiber hat verisi uretildi (Istanbul ili)")
    return fiber_lines


def generate_sample_base_stations() -> list[dict]:
    """
    İstanbul genelinde sentetik baz istasyonu konumları üretir.
    """
    base_stations = [
        {"name": "Taksim Meydan BTS", "latitude": 41.0370, "longitude": 28.9850},
        {"name": "Besiktas Carsi BTS", "latitude": 41.0420, "longitude": 29.0050},
        {"name": "Kadikoy Rihtim BTS", "latitude": 40.9910, "longitude": 29.0250},
        {"name": "Maslak Plazalar BTS", "latitude": 41.1100, "longitude": 29.0200},
        {"name": "Levent Metro BTS", "latitude": 41.0750, "longitude": 29.0150},
        {"name": "Mecidiyekoy BTS", "latitude": 41.0650, "longitude": 28.9950},
        {"name": "Uskudar Sahil BTS", "latitude": 41.0250, "longitude": 29.0150},
        {"name": "Bakirkoy Meydan BTS", "latitude": 40.9780, "longitude": 28.8750},
        {"name": "Atasehir Finans Merkezi BTS", "latitude": 40.9950, "longitude": 29.1150},
        {"name": "Bagdat Caddesi BTS-1", "latitude": 40.9700, "longitude": 29.0650},
        {"name": "Florya BTS-1", "latitude": 40.9650, "longitude": 28.7900},
        {"name": "Beyoglu BTS-1", "latitude": 41.0320, "longitude": 28.9780},
        {"name": "Fatih Sultan Mehmet BTS", "latitude": 41.0900, "longitude": 29.0500},
        {"name": "Bogazici Koprusu BTS", "latitude": 41.0450, "longitude": 29.0350},
        {"name": "Kartal Sahil BTS", "latitude": 40.8850, "longitude": 29.1850},
    ]

    logger.info(f"{len(base_stations)} sentetik baz istasyonu verisi uretildi (Istanbul ili)")
    return base_stations
