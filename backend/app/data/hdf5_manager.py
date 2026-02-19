"""
HDF5 Veri Yöneticisi - Telekomünikasyon altyapı verilerini HDF5 formatında okuma/yazma
"""
import os
import logging
import h5py
import numpy as np
from app.config import settings

logger = logging.getLogger(__name__)


class HDF5Manager:
    """HDF5 ile fiber hat ve baz istasyonu verilerini yönetir"""

    def __init__(self):
        self.data_dir = settings.DATA_DIR
        self.filepath = os.path.join(self.data_dir, settings.HDF5_FILE)
        os.makedirs(self.data_dir, exist_ok=True)

    def save_fiber_lines(self, fiber_lines: list[dict]):
        """Fiber hat verilerini HDF5'e kaydeder"""
        with h5py.File(self.filepath, "a") as f:
            if "fiber_lines" in f:
                del f["fiber_lines"]

            grp = f.create_group("fiber_lines")
            grp.attrs["count"] = len(fiber_lines)

            for i, fiber in enumerate(fiber_lines):
                line_grp = grp.create_group(f"line_{i}")
                coords = np.array(fiber["coordinates"], dtype=np.float64)
                line_grp.create_dataset("coordinates", data=coords)
                line_grp.attrs["name"] = fiber.get("name", f"Fiber Hat {i+1}")

        logger.info(f"{len(fiber_lines)} fiber hat HDF5'e kaydedildi")

    def save_base_stations(self, stations: list[dict]):
        """Baz istasyonu verilerini HDF5'e kaydeder"""
        with h5py.File(self.filepath, "a") as f:
            if "base_stations" in f:
                del f["base_stations"]

            grp = f.create_group("base_stations")
            grp.attrs["count"] = len(stations)

            lats = np.array([s["latitude"] for s in stations], dtype=np.float64)
            lons = np.array([s["longitude"] for s in stations], dtype=np.float64)
            names = [s.get("name", f"Baz Istasyonu {i+1}") for i, s in enumerate(stations)]

            grp.create_dataset("latitudes", data=lats)
            grp.create_dataset("longitudes", data=lons)
            grp.attrs["names"] = names

        logger.info(f"{len(stations)} baz istasyonu HDF5'e kaydedildi")

    def load_fiber_lines(self) -> list[dict]:
        """HDF5'ten fiber hat verilerini okur"""
        if not os.path.exists(self.filepath):
            logger.warning("HDF5 dosyasi bulunamadi, bos liste donduruldu")
            return []

        fiber_lines = []
        with h5py.File(self.filepath, "r") as f:
            if "fiber_lines" not in f:
                return []

            grp = f["fiber_lines"]
            count = grp.attrs.get("count", 0)

            for i in range(count):
                key = f"line_{i}"
                if key in grp:
                    line_grp = grp[key]
                    coords = line_grp["coordinates"][:].tolist()
                    name = line_grp.attrs.get("name", f"Fiber Hat {i+1}")
                    fiber_lines.append({
                        "name": name,
                        "coordinates": coords
                    })

        logger.info(f"{len(fiber_lines)} fiber hat HDF5'ten yuklendi")
        return fiber_lines

    def load_base_stations(self) -> list[dict]:
        """HDF5'ten baz istasyonu verilerini okur"""
        if not os.path.exists(self.filepath):
            logger.warning("HDF5 dosyasi bulunamadi, bos liste donduruldu")
            return []

        stations = []
        with h5py.File(self.filepath, "r") as f:
            if "base_stations" not in f:
                return []

            grp = f["base_stations"]
            lats = grp["latitudes"][:].tolist()
            lons = grp["longitudes"][:].tolist()
            names = list(grp.attrs.get("names", []))

            for i in range(len(lats)):
                name = names[i] if i < len(names) else f"Baz Istasyonu {i+1}"
                stations.append({
                    "latitude": lats[i],
                    "longitude": lons[i],
                    "name": name
                })

        logger.info(f"{len(stations)} baz istasyonu HDF5'ten yuklendi")
        return stations

    def is_data_loaded(self) -> bool:
        """Veritabanında veri olup olmadığını kontrol eder"""
        if not os.path.exists(self.filepath):
            return False

        with h5py.File(self.filepath, "r") as f:
            return "fiber_lines" in f and "base_stations" in f


# Singleton instance
hdf5_manager = HDF5Manager()
