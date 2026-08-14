# prediction/tests/test_trend.py
from datetime import datetime, timedelta, timezone
from prediction.trend import estimate_time_to_threshold

def _series(start_val, rate_per_min, n=20):
    base = datetime(2026, 1, 1, tzinfo=timezone.utc)
    ts = [base + timedelta(minutes=i) for i in range(n)]
    vals = [start_val + rate_per_min * i for i in range(n)]
    return ts, vals

def test_climbing_series_projects_future_breach():
    ts, vals = _series(start_val=40, rate_per_min=2.0)  # 40 -> 78 over 19 min
    result = estimate_time_to_threshold(ts, vals, threshold=100.0)
    assert result.sufficient_data is True
    assert result.projected_breach_time is not None
    assert result.projected_breach_time > ts[-1]

def test_flat_series_has_no_projected_breach():
    ts, vals = _series(start_val=40, rate_per_min=0.0)
    result = estimate_time_to_threshold(ts, vals, threshold=100.0)
    assert result.projected_breach_time is None

def test_too_few_points_is_insufficient_data():
    ts, vals = _series(start_val=40, rate_per_min=2.0, n=2)
    result = estimate_time_to_threshold(ts, vals, threshold=100.0)
    assert result.sufficient_data is False
    assert result.projected_breach_time is None

def test_already_above_threshold_projects_past_or_now():
    ts, vals = _series(start_val=95, rate_per_min=1.0)
    result = estimate_time_to_threshold(ts, vals, threshold=100.0)
    assert result.projected_breach_time is not None
    assert result.projected_breach_time <= ts[-1] + __import__("datetime").timedelta(minutes=10)
