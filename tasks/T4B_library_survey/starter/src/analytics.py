"""Analytics calculations."""

from collections import Counter
from statistics import mean, median


def summarize(events):
    """Summarize a list of events."""
    if not events:
        return {}
    counts = Counter(e["type"] for e in events)
    amounts = [e["amount"] for e in events if "amount" in e]
    result = {
        "total": len(events),
        "by_type": dict(counts),
    }
    if amounts:
        result["mean_amount"] = mean(amounts)
        result["median_amount"] = median(amounts)
    return result


def filter_outliers(values, threshold=3.0):
    """Drop values more than `threshold` stdev from the mean."""
    if not values or len(values) < 2:
        return values
    m = mean(values)
    diffs = [(v - m) ** 2 for v in values]
    var = mean(diffs)
    std = var ** 0.5
    if std == 0:
        return values
    return [v for v in values if abs(v - m) <= threshold * std]
