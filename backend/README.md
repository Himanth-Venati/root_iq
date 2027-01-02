# RootIQ backend

The first software increment is a small FastAPI vertical slice:

- Health endpoint.
- Plant registry (create/list/get).
- Telemetry ingestion and per-plant history.
- SQLAlchemy 2.0 persistence.
- SQLite by default for local development; PostgreSQL through `ROOTIQ_DATABASE_URL` when the optional `postgres` extra is installed.

## Run locally

Requires Python 3.11+.

```bash
cd backend
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate
pip install -e ".[dev]"
# Optional: add the PostgreSQL driver when using PostgreSQL
# pip install -e ".[dev,postgres]"
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs for the interactive API documentation.

## Run tests

```bash
pytest
```

## Initial API

- `GET /health`
- `POST /api/v1/plants`
- `GET /api/v1/plants`
- `GET /api/v1/plants/{plant_id}`
- `POST /api/v1/telemetry`
- `GET /api/v1/plants/{plant_id}/telemetry`

Telemetry values are stored with explicit units and timestamps. For moisture sensors, the first prototype should store raw ADC counts (for example, `soil_moisture_raw` / `adc_count`) until each sensor and substrate has a validated calibration. Do not label raw values as universal moisture percentages.

This is an early development baseline, not a production-ready service. Authentication, device identity, migrations, MQTT, retention policies, rate limits, and hardware safety integration are not implemented yet.
