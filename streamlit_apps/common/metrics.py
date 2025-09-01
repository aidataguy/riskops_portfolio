from typing import Tuple
import numpy as np
from sklearn.metrics import average_precision_score, precision_recall_curve

def pr_auc(y_true, y_score) -> float:
    return float(average_precision_score(y_true, y_score))

def precision_recall_at_alert_rate(y_true, y_score, alert_rate: float) -> Tuple[float, float, float]:
    """
    Returns (threshold, precision@alert_rate, recall@alert_rate)
    alert_rate is fraction of top scores you allow as alerts (e.g., 0.01 for 1%).
    """
    y_true = np.asarray(y_true)
    y_score = np.asarray(y_score)
    n = len(y_score)
    k = max(1, int(n * alert_rate))
    idx = np.argsort(-y_score)[:k]
    tp = y_true[idx].sum()
    precision = tp / k
    recall = tp / y_true.sum() if y_true.sum() > 0 else 0.0
    thr = np.partition(y_score, -k)[-k]  # score threshold for top-k
    return float(thr), float(precision), float(recall)