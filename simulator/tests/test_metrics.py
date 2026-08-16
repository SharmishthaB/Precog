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


def test_different_metrics_with_same_base_are_not_identical():
    # db.connection_pool_usage and web.memory_pct share the same baseline
    # value (40.0) in BASELINES -- regression test for a bug where the noise
    # generator ignored (service, metric_name) and produced identical
    # "random" values for any two metrics with the same base at the same t.
    v1 = generate_baseline("db", "connection_pool_usage", t=100.0, seed=42)
    v2 = generate_baseline("web", "memory_pct", t=100.0, seed=42)
    assert v1 != v2
