# Precog

A monitoring platform that predicts infrastructure failures *before* they happen instead of "something's wrong," it tells you "your DB connection pool will hit its limit in ~6 hours, here's why."

Built to learn distributed systems (streaming pipelines, consumer groups, idempotent processing) and time-series forecasting, end to end.

## What it does

- A simulator generates realistic metrics/logs for a fake multi-service system (web, DB, cache), with scripted failure scenarios you can trigger on demand (e.g. a DB connection pool slowly climbing toward its limit).
- Everything streams through **Redis Streams** into **TimescaleDB**.
- A prediction service runs every minute, fits a trend line to recent data, and — if it's heading toward a known threshold — writes a plain-language prediction with an estimated time and a confidence score.
- A **Next.js** dashboard shows live service health, active predictions, and a history of what was predicted vs. what happened.

## Stack

Python (simulator, consumer, prediction service) · Redis Streams · TimescaleDB · Next.js + TypeScript · Docker Compose

## Architecture

```
Simulator → Redis Streams → Consumer → TimescaleDB ← Prediction Service
                                              ↓
                                     Next.js API routes
                                              ↓
                                        Dashboard
```

Heavy/stateful stuff (Redis, TimescaleDB, simulator, consumer, prediction service) runs in Docker. The dashboard deploys separately to Vercel and talks to the same database. Why Redis Streams and not Kafka? Kafka's ops overhead wasn't worth it for a first pass, Redis Streams still teaches real streaming concepts (consumer groups, acking, backpressure) with a much gentler learning curve. Kafka is a planned v2 migration.

## Running it locally

```bash
docker compose up -d          # starts Redis + TimescaleDB
```

Then, from separate terminals (repo root, with `PYTHONPATH=.`):

```bash
python simulator/publisher.py --scenario db_connection_pool_exhaustion --scenario-delay-sec 60
python consumer/worker.py
python prediction/service.py
```

And the dashboard:

```bash
cd dashboard
npm install
npm run dev
```

Open `http://localhost:3000`.

## Failure scenarios

The simulator can inject a few scripted scenarios so predictions are demoable on demand instead of waiting for something to actually break:

- **DB connection pool exhaustion** — usage climbs steadily toward its limit
- **Memory leak → OOM** — slow upward drift toward a crash

## What's next (v2)

- Migrate the message layer from Redis Streams to Kafka
- Add an LSTM-based anomaly detector alongside the statistical baseline, and compare the two
- Log explorer view, correlated to a selected prediction's time window


