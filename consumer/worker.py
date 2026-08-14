# consumer/worker.py
from datetime import datetime, timezone
import redis, psycopg

def process_entry(cursor, entry: dict) -> None:
    ts = datetime.fromtimestamp(float(entry["timestamp"]), tz=timezone.utc)
    cursor.execute(
        """
        INSERT INTO metrics (time, service, metric_name, value, request_id)
        VALUES (%s, %s, %s, %s, %s)
        ON CONFLICT (service, metric_name, request_id, time) DO NOTHING
        """,
        (ts, entry["service"], entry["metric_name"], float(entry["value"]), entry["request_id"]),
    )

def consume_forever(redis_client, pg_conn, group="consumer_group", consumer_name="worker-1"):
    try:
        redis_client.xgroup_create("metrics_stream", group, id="0", mkstream=True)
    except redis.ResponseError:
        pass  # group already exists
    while True:
        resp = redis_client.xreadgroup(group, consumer_name, {"metrics_stream": ">"}, count=100, block=5000)
        for _stream, entries in resp or []:
            with pg_conn.cursor() as cur:
                for entry_id, fields in entries:
                    process_entry(cur, fields)
                    redis_client.xack("metrics_stream", group, entry_id)
            pg_conn.commit()

if __name__ == "__main__":
    r = redis.Redis(host="localhost", port=6379, decode_responses=True)
    conn = psycopg.connect("dbname=monitoring user=monitoring password=monitoring host=localhost")
    consume_forever(r, conn)
