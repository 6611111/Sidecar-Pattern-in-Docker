# Sidecar Pattern with Centralized Logging and Metrics Monitoring

This project implements centralized logging and metrics collection using the Sidecar pattern in Docker.

Each application container writes logs to a shared volume. A Fluent Bit sidecar container collects and processes these logs. Prometheus scrapes metrics exposed by the application.

## System Architecture

```
Client Request
      │
      ▼
Application Service (API)
      │
      │ writes logs
      ▼
Shared Volume (/logs)
      │
      ▼
Fluent Bit Sidecar
      │
      ▼
Central Logging Output (stdout)
```

## System Components

| Component | Technology | Purpose |
| --- | --- | --- |
| Service | FastAPI (Python) | API generating logs and metrics |
| Sidecar | Fluent Bit | Log collector and forwarder |
| Prometheus | Prometheus | Metrics scraping and monitoring |

## Run Instructions

1. Clone the repository:
   ```bash
   git clone <repo-url>
   cd sidecar-logging-system
   ```

2. Start the system:
   ```bash
   docker-compose up --build
   ```

## Functional Verification

- **Test API**: Access `http://localhost:8000`. You should receive `{"message":"Service running"}`.
- **Check Metrics**: Access `http://localhost:8000/metrics`. You should see Prometheus-formatted metrics.
- **Check Logs**: Run `docker logs log_sidecar`. You should see the logs forwarded by Fluent Bit.
- **Check Prometheus**: Access `http://localhost:9090` and query for `http_requests_total`.


