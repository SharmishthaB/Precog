import time, uuid, argparse
import redis
from simulator.metrics import generate_baseline, BASELINES
from simulator.scenarios import apply_scenario, SCENARIOS

def run(redis_client, seed: int, scenario: str | None, scenario_delay_sec: int, tick_sec: float):
    start = time.time()
    scenario_start = start + scenario_delay_sec if scenario else None
    while True:
        now = time.time()
        t = now - start
        for (service, metric_name) in BASELINES:
            if scenario and SCENARIOS[scenario]["service"] == service \
               and SCENARIOS[scenario]["metric_name"] == metric_name:
                value = apply_scenario(scenario, service, metric_name, t, t if scenario_start is None else (scenario_start - start), seed)
            else:
                value = generate_baseline(service, metric_name, t, seed)
            redis_client.xadd("metrics_stream", {
                "service": service, "metric_name": metric_name,
                "value": str(value), "request_id": str(uuid.uuid4()),
                "timestamp": str(now),
            })
        time.sleep(tick_sec)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--scenario", default=None, choices=[None, *SCENARIOS.keys()])
    parser.add_argument("--scenario-delay-sec", type=int, default=0)
    parser.add_argument("--tick-sec", type=float, default=5.0)
    args = parser.parse_args()
    client = redis.Redis(host="localhost", port=6379, decode_responses=True)
    run(client, args.seed, args.scenario, args.scenario_delay_sec, args.tick_sec)
