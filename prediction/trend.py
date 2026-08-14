# prediction/trend.py
from dataclasses import dataclass
from datetime import datetime, timedelta
import numpy as np

MIN_POINTS = 5

@dataclass
class TrendResult:
    current_value: float
    projected_breach_time: datetime | None
    confidence: float
    sufficient_data: bool

def estimate_time_to_threshold(timestamps: list[datetime], values: list[float], threshold: float) -> TrendResult:
    if len(timestamps) < MIN_POINTS:
        return TrendResult(current_value=values[-1] if values else 0.0,
                            projected_breach_time=None, confidence=0.0, sufficient_data=False)

    t0 = timestamps[0]
    x = np.array([(t - t0).total_seconds() for t in timestamps])
    y = np.array(values)
    slope, intercept = np.polyfit(x, y, 1)

    residuals = y - (slope * x + intercept)
    ss_res = float(np.sum(residuals ** 2))
    ss_tot = float(np.sum((y - y.mean()) ** 2)) or 1e-9
    r_squared = max(0.0, 1 - ss_res / ss_tot)

    current_value = float(values[-1])
    projected_breach_time = None
    if slope > 1e-9:
        seconds_to_threshold = (threshold - intercept) / slope
        seconds_from_last = seconds_to_threshold - x[-1]
        projected_breach_time = timestamps[-1] + timedelta(seconds=max(seconds_from_last, 0))

    return TrendResult(current_value=current_value, projected_breach_time=projected_breach_time,
                        confidence=round(r_squared, 3), sufficient_data=True)
