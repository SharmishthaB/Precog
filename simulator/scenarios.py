# simulator/scenarios.py
from simulator.metrics import generate_baseline

SCENARIOS = {
    "db_connection_pool_exhaustion": {
        "service": "db", "metric_name": "connection_pool_usage",
        "threshold": 100.0, "climb_rate_per_sec": 0.033,  # ~100 over 50 min
    },
    "memory_leak_oom": {
        "service": "web", "metric_name": "memory_pct",
        "threshold": 95.0, "climb_rate_per_sec": 0.02,
    },
}

def apply_scenario(scenario_name: str, service: str, metric_name: str,
                    t: float, scenario_start: float, seed: int) -> float:
    baseline = generate_baseline(service, metric_name, t, seed)
    cfg = SCENARIOS[scenario_name]
    if service != cfg["service"] or metric_name != cfg["metric_name"] or t < scenario_start:
        return baseline
    elapsed = t - scenario_start
    drift = elapsed * cfg["climb_rate_per_sec"]
    return min(baseline + drift, cfg["threshold"] * 1.1)
