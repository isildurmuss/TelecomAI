"""
Akademik Metrikler - Cohen's Kappa, F1 Score, RMSE, MAE
"""
import math


def calculate_cohens_kappa(predictions: list[bool], ground_truth: list[bool]) -> float:
    """
    Cohen's Kappa katsayısını hesaplar.
    İki değerlendirici (AI vs Manuel) arasındaki uyum ölçüsü.
    Değer aralığı: -1 (tam uyumsuzluk) ile 1 (tam uyum)
    """
    n = len(predictions)
    if n == 0:
        return 0.0

    # Karışıklık matrisi değerleri
    tp = sum(1 for p, g in zip(predictions, ground_truth) if p and g)
    tn = sum(1 for p, g in zip(predictions, ground_truth) if not p and not g)
    fp = sum(1 for p, g in zip(predictions, ground_truth) if p and not g)
    fn = sum(1 for p, g in zip(predictions, ground_truth) if not p and g)

    # Gözlenen uyum
    po = (tp + tn) / n

    # Beklenen uyum (rastgele)
    p_yes = ((tp + fp) / n) * ((tp + fn) / n)
    p_no = ((tn + fn) / n) * ((tn + fp) / n)
    pe = p_yes + p_no

    if pe == 1.0:
        return 1.0

    kappa = (po - pe) / (1 - pe)
    return round(kappa, 4)


def calculate_f1_score(predictions: list[bool], ground_truth: list[bool]) -> float:
    """
    F1 Score hesaplar.
    Precision ve Recall'ın harmonik ortalaması.
    """
    tp = sum(1 for p, g in zip(predictions, ground_truth) if p and g)
    fp = sum(1 for p, g in zip(predictions, ground_truth) if p and not g)
    fn = sum(1 for p, g in zip(predictions, ground_truth) if not p and g)

    precision = tp / (tp + fp) if (tp + fp) > 0 else 0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0

    if precision + recall == 0:
        return 0.0

    f1 = 2 * (precision * recall) / (precision + recall)
    return round(f1, 4)


def calculate_rmse(predicted: list[float], actual: list[float]) -> float:
    """Root Mean Square Error hesaplar"""
    n = len(predicted)
    if n == 0:
        return 0.0

    mse = sum((p - a) ** 2 for p, a in zip(predicted, actual)) / n
    return round(math.sqrt(mse), 4)


def calculate_mae(predicted: list[float], actual: list[float]) -> float:
    """Mean Absolute Error hesaplar"""
    n = len(predicted)
    if n == 0:
        return 0.0

    mae = sum(abs(p - a) for p, a in zip(predicted, actual)) / n
    return round(mae, 4)
