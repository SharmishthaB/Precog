# prediction/tests/test_service.py
from datetime import datetime, timedelta, timezone
from prediction.service import build_explanation
from prediction.trend import TrendResult

def test_build_explanation_mentions_metric_and_projection():
    result = TrendResult(current_value=78.0,
                          projected_breach_time=datetime(2026, 1, 1, 6, 0, tzinfo=timezone.utc),
                          confidence=0.92, sufficient_data=True)
    text = build_explanation("db", "connection_pool_usage", result, threshold=100.0)
    assert "connection_pool_usage" in text
    assert "78" in text
    assert "100" in text

def test_build_explanation_insufficient_data():
    result = TrendResult(current_value=40.0, projected_breach_time=None, confidence=0.0, sufficient_data=False)
    text = build_explanation("db", "connection_pool_usage", result, threshold=100.0)
    assert "insufficient data" in text.lower()
