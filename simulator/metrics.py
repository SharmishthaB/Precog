# simulator/metrics.py
import zlib
import numpy as np

BASELINES = {
    ("web", "cpu_pct"): 35.0, ("web", "error_rate"): 0.5,
    ("web", "p95_latency_ms"): 120.0, ("web", "request_rate"): 200.0,
    ("web", "memory_pct"): 40.0,
    ("db", "connection_pool_usage"): 40.0, ("db", "cpu_pct"): 30.0,
    ("cache", "cpu_pct"): 20.0, ("cache", "queue_depth"): 5.0,
}

def generate_baseline(service: str, metric_name: str, t: float, seed: int) -> float:
    base = BASELINES.get((service, metric_name), 50.0)
    # Mix in a stable hash of (service, metric_name) so two metrics with the
    # same base value don't produce identical "random" noise at the same t.
    metric_salt = zlib.crc32(f"{service}:{metric_name}".encode()) % 100_000
    rng = np.random.default_rng(seed + int(t) + metric_salt)
    noise = rng.normal(0, base * 0.05)
    diurnal = base * 0.1 * np.sin(t / 3600 * 2 * np.pi)
    value = base + diurnal + noise
    return float(np.clip(value, 0, 100 if "pct" in metric_name or "usage" in metric_name else value))
