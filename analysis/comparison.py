"""
Karşılaştırma Analizi - AI vs Manuel GIS performans karşılaştırması
"""
import time
import logging
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


@dataclass
class AnalysisRecord:
    """Tek bir analiz kaydı"""
    location_id: str
    latitude: float
    longitude: float
    # AI sonuçları
    ai_fiber_distance: float = 0
    ai_fiber_available: bool = False
    ai_station_distance: float = 0
    ai_analysis_time_ms: float = 0
    # Manuel GIS sonuçları (ground truth)
    manual_fiber_distance: float = 0
    manual_fiber_available: bool = False
    manual_station_distance: float = 0
    manual_analysis_time_ms: float = 0


@dataclass
class ComparisonReport:
    """Karşılaştırma raporu"""
    total_samples: int = 0
    # Doğruluk
    fiber_availability_accuracy: float = 0
    fiber_distance_mae: float = 0
    station_distance_mae: float = 0
    # Hız
    avg_ai_time_ms: float = 0
    avg_manual_time_ms: float = 0
    speed_improvement_ratio: float = 0
    # Metrikler
    cohens_kappa: float = 0
    f1_score: float = 0


class ComparisonAnalyzer:
    """AI ve Manuel GIS sonuçlarını karşılaştırır"""

    def __init__(self):
        self.records: list[AnalysisRecord] = []

    def add_record(self, record: AnalysisRecord):
        """Yeni bir karşılaştırma kaydı ekle"""
        self.records.append(record)

    def generate_report(self) -> ComparisonReport:
        """Karşılaştırma raporu oluştur"""
        if not self.records:
            return ComparisonReport()

        from analysis.metrics import calculate_cohens_kappa, calculate_f1_score

        n = len(self.records)
        report = ComparisonReport(total_samples=n)

        # Fiber erişilebilirlik doğruluğu
        correct = sum(
            1 for r in self.records
            if r.ai_fiber_available == r.manual_fiber_available
        )
        report.fiber_availability_accuracy = correct / n

        # Mesafe MAE (Mean Absolute Error)
        report.fiber_distance_mae = sum(
            abs(r.ai_fiber_distance - r.manual_fiber_distance)
            for r in self.records
        ) / n

        report.station_distance_mae = sum(
            abs(r.ai_station_distance - r.manual_station_distance)
            for r in self.records
        ) / n

        # Ortalama analiz süreleri
        report.avg_ai_time_ms = sum(r.ai_analysis_time_ms for r in self.records) / n
        report.avg_manual_time_ms = sum(r.manual_analysis_time_ms for r in self.records) / n

        if report.avg_ai_time_ms > 0:
            report.speed_improvement_ratio = report.avg_manual_time_ms / report.avg_ai_time_ms

        # Cohen's Kappa ve F1 Score
        ai_labels = [r.ai_fiber_available for r in self.records]
        manual_labels = [r.manual_fiber_available for r in self.records]

        report.cohens_kappa = calculate_cohens_kappa(ai_labels, manual_labels)
        report.f1_score = calculate_f1_score(ai_labels, manual_labels)

        return report


# Singleton instance
comparison_analyzer = ComparisonAnalyzer()
