# prediction/service.py
import time
from datetime import datetime, timedelta, timezone
import psycopg
from prediction.trend import estimate_time_to_threshold, TrendResult
from simulator.scenarios import SCENARIOS

THRESHOLDS = {(v["service"], v["metric_name"]): v["threshold"] for v in SCENARIOS.values()}

def build_explanation(service: str, metric_name: str, result: TrendResult, threshold: float) -> str:
    if not result.sufficient_data:
        return f"Insufficient data to project {service}.{metric_name} against threshold {threshold}."
    if result.projected_breach_time is None:
        return f"{service}.{metric_name} is currently {result.current_value:.1f}, trending flat/down; no breach of {threshold} projected."
    when = result.projected_breach_time.strftime("%H:%M UTC")
    return (f"{service}.{metric_name} is currently {result.current_value:.1f}, "
            f"projected to hit threshold {threshold} by {when} "
            f"(confidence {result.confidence:.0%}).")

def run_once(pg_conn, thresholds: dict = THRESHOLDS, window_minutes: int = 20) -> list[dict]:
    written = []
    since = datetime.now(timezone.utc) - timedelta(minutes=window_minutes)
    with pg_conn.cursor() as cur:
        for (service, metric_name), threshold in thresholds.items():
            cur.execute(
                "SELECT time, value FROM metrics WHERE service=%s AND metric_name=%s AND time >= %s ORDER BY time",
                (service, metric_name, since),
            )
            rows = cur.fetchall()
            if not rows:
                continue
            timestamps, values = zip(*rows)
            result = estimate_time_to_threshold(list(timestamps), list(values), threshold)
            explanation = build_explanation(service, metric_name, result, threshold)
            cur.execute(
                """INSERT INTO predictions
                   (time, service, metric_name, current_value, threshold,
                    projected_breach_time, confidence, explanation, status)
                   VALUES (now(), %s, %s, %s, %s, %s, %s, %s, %s)""",
                (service, metric_name, result.current_value, threshold,
                 result.projected_breach_time, result.confidence, explanation,
                 "active" if result.sufficient_data else "insufficient_data"),
            )
            written.append({"service": service, "metric_name": metric_name, "explanation": explanation})
    pg_conn.commit()
    return written

if __name__ == "__main__":
    conn = psycopg.connect("dbname=monitoring user=monitoring password=monitoring host=localhost")
    while True:
        run_once(conn)
        time.sleep(60)
