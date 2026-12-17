# Todo App - Package, Deploy and Observe

Final assignment for **Software Deployment & Maintenance (ESOF401)**.

**Author:** mohamed mahgoub mohamed - 20212022234

A small Flask to-do API that is packaged with **Docker**, built and tested automatically with **GitHub Actions**, and monitored with **Prometheus + Grafana**.

## Tools used

| Phase | Tool |
|-------|------|
| Packaging | Docker (Dockerfile + Docker Compose) |
| Deployment (CI/CD) | GitHub Actions |
| Monitoring | Prometheus + Grafana |

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Returns `{"status": "ok"}` |
| GET | `/tasks` | Lists all tasks |
| POST | `/tasks` | Adds a task. JSON body: `{"title": "..."}` |
| GET | `/fail` | Simulates an error (logs an ERROR, returns 500) |
| GET | `/metrics` | Prometheus metrics |

Logs are written in JSON format (info, warning and error) and include the student name.

## Project structure

```
.
├── app.py                      # Flask application
├── test_app.py                 # Automated test (pytest)
├── requirements.txt            # Python dependencies
├── Dockerfile                  # Container image of the app
├── docker-compose.yml          # App + Prometheus + Grafana
├── prometheus.yml              # Prometheus scrape configuration
└── .github/workflows/ci.yml    # CI pipeline (build, test, package)
```

## Run everything with Docker

Requirements: Docker Desktop.

```bash
docker compose up --build
```

| Service | URL |
|---------|-----|
| App | http://localhost:5000/health |
| Prometheus | http://localhost:9090/targets |
| Grafana | http://localhost:3000 |

Stop everything with `Ctrl+C`, then `docker compose down`.

## Run the tests locally

```bash
pip install -r requirements.txt
python -m pytest
```

## Generate traffic

Open these URLs several times in the browser:

- http://localhost:5000/health
- http://localhost:5000/tasks
- http://localhost:5000/fail  (creates an ERROR log)

View the error logs:

```bash
docker compose logs todo-app
```

## Prometheus

`prometheus.yml` scrapes `todo-app:5000/metrics` every 5 seconds. Open http://localhost:9090/targets and check that the target is **UP**.

## Grafana

1. Open http://localhost:3000 (default login `admin` / `admin`, local use only).
2. Add a data source: **Connections > Data sources > Prometheus**, URL `http://prometheus:9090`, then **Save & test**.
3. Create a dashboard with two panels:
   - **Total Requests**: `sum(app_requests_total)`
   - **Response Time (seconds)**: `rate(app_request_seconds_sum[1m]) / rate(app_request_seconds_count[1m])`
4. Put the author name and student ID in the dashboard title.

## CI pipeline (GitHub Actions)

`.github/workflows/ci.yml` runs on every push and pull request to `main`:

1. **Build**: install the dependencies.
2. **Test**: run `pytest`.
3. **Package**: build the Docker image.

## Security note

No passwords, tokens or keys are stored in this repository.
