# simulator/tests/test_metrics.py
from simulator.metrics import generate_baseline

def test_same_seed_same_output():
    v1 = generate_baseline("db", "connection_pool_usage", t=10.0, seed=42)
    v2 = generate_baseline("db", "connection_pool_usage", t=10.0, seed=42)
    assert v1 == v2

def test_different_seed_different_output():
    v1 = generate_baseline("db", "connection_pool_usage", t=10.0, seed=42)
    v2 = generate_baseline("db", "connection_pool_usage", t=10.0, seed=43)
    assert v1 != v2

def test_value_within_expected_range():
    v = generate_baseline("db", "connection_pool_usage", t=10.0, seed=42)
    assert 0 <= v <= 100
