# consumer/tests/test_worker.py
import psycopg, pytest
from consumer.worker import process_entry

@pytest.fixture
def conn():
    c = psycopg.connect("dbname=monitoring user=monitoring password=monitoring host=localhost")
    c.execute("DELETE FROM metrics WHERE request_id LIKE 'test-%'")
    c.commit()
    yield c
    c.execute("DELETE FROM metrics WHERE request_id LIKE 'test-%'")
    c.commit()
    c.close()

def test_process_entry_writes_row(conn):
    entry = {"service": "db", "metric_name": "connection_pool_usage",
              "value": "42.0", "request_id": "test-1", "timestamp": "1700000000.0"}
    with conn.cursor() as cur:
        process_entry(cur, entry)
    conn.commit()
    with conn.cursor() as cur:
        cur.execute("SELECT value FROM metrics WHERE request_id = 'test-1'")
        assert cur.fetchone()[0] == 42.0

def test_process_entry_is_idempotent(conn):
    entry = {"service": "db", "metric_name": "connection_pool_usage",
              "value": "42.0", "request_id": "test-2", "timestamp": "1700000000.0"}
    with conn.cursor() as cur:
        process_entry(cur, entry)
        process_entry(cur, entry)  # duplicate delivery
    conn.commit()
    with conn.cursor() as cur:
        cur.execute("SELECT count(*) FROM metrics WHERE request_id = 'test-2'")
        assert cur.fetchone()[0] == 1
