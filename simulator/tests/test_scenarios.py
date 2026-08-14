# simulator/tests/test_scenarios.py
from simulator.scenarios import apply_scenario, SCENARIOS

def test_db_connection_pool_exhaustion_climbs_toward_limit():
    start = 0.0
    v_early = apply_scenario("db_connection_pool_exhaustion", "db", "connection_pool_usage",
                              t=60, scenario_start=start, seed=1)
    v_late = apply_scenario("db_connection_pool_exhaustion", "db", "connection_pool_usage",
                             t=1800, scenario_start=start, seed=1)
    assert v_late > v_early

def test_scenario_before_start_looks_like_baseline():
    from simulator.metrics import generate_baseline
    t = 100.0
    baseline = generate_baseline("db", "connection_pool_usage", t, seed=1)
    during = apply_scenario("db_connection_pool_exhaustion", "db", "connection_pool_usage",
                             t=t, scenario_start=500.0, seed=1)
    assert abs(during - baseline) < 1e-6

def test_scenario_registry_has_threshold():
    assert SCENARIOS["db_connection_pool_exhaustion"]["threshold"] == 100.0
    assert SCENARIOS["db_connection_pool_exhaustion"]["metric_name"] == "connection_pool_usage"
