CREATE EXTENSION IF NOT EXISTS timescaledb;

CREATE TABLE metrics (
    time TIMESTAMPTZ NOT NULL,
    service TEXT NOT NULL,
    metric_name TEXT NOT NULL,
    value DOUBLE PRECISION NOT NULL,
    request_id TEXT NOT NULL
);
SELECT create_hypertable('metrics', 'time');
CREATE UNIQUE INDEX metrics_dedupe_idx ON metrics (service, metric_name, request_id, time);

CREATE TABLE logs (
    time TIMESTAMPTZ NOT NULL,
    service TEXT NOT NULL,
    level TEXT NOT NULL,
    message TEXT NOT NULL,
    request_id TEXT NOT NULL
);
SELECT create_hypertable('logs', 'time');
CREATE UNIQUE INDEX logs_dedupe_idx ON logs (service, request_id, time);

CREATE TABLE predictions (
    time TIMESTAMPTZ NOT NULL,
    service TEXT NOT NULL,
    metric_name TEXT NOT NULL,
    current_value DOUBLE PRECISION NOT NULL,
    threshold DOUBLE PRECISION NOT NULL,
    projected_breach_time TIMESTAMPTZ,
    confidence DOUBLE PRECISION,
    explanation TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'active'
);
SELECT create_hypertable('predictions', 'time');
