# SRE Monitoring Demo

A small FastAPI service monitored with Prometheus and Grafana, with alerting and a chaos test.

## Architecture
app (FastAPI, /metrics) -> Prometheus (scrape + alert rules) -> Grafana (dashboard)

## Run it
```
docker compose up -d --build
```
- App: http://localhost:8000
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000

## Endpoints
- /health: always OK
- /slow: random 0.5-2s delay (latency)
- /flaky: fails about 30% of the time (errors)

## Golden signals dashboard
Traffic, Errors, Latency p95, Saturation (memory).

![dashboard](docs/dashboard.png)

## Alerts
- HighErrorRate: more than 5% 5xx for 1 minute
- AppDown: target unreachable for 30 seconds

![alerts](docs/alert-firing.png)

## Chaos test and incident
I stopped the app container to test AppDown. See incident-1.md.

## What I learned
- HighErrorRate goes quiet when there is no traffic, so availability needs its own alert.
- Histogram buckets are coarse, so p95 snaps to bucket edges.

## Next steps
Alertmanager to Slack/email, SLOs with burn-rate alerts, CI/CD pipeline.