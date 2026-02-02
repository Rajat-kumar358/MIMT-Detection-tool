import datetime


def now_str():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def severity_score_to_label(score: float):
    """
    score: 0.0 to 1.0
    """
    if score >= 0.85:
        return "CRITICAL"
    if score >= 0.65:
        return "HIGH"
    if score >= 0.45:
        return "MEDIUM"
    return "LOW"
