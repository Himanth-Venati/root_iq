# RootIQ software development plan

**Status:** Initial implementation plan  
**Product baseline:** Three-plant starter kit, expandable to 20 plants  
**Hardware status:** Not purchased; use simulated telemetry until physical devices are available.

## Development principle

Build a hardware-independent software platform. Device data enters through a stable telemetry contract, so a simulator can be replaced by ESP32 firmware without changing plant management, storage, dashboard or recommendation code.

## Architecture

```text
Sensor simulator (now) / ESP32 (later)
              |
        MQTT or HTTPS
              |
       FastAPI ingestion API
              |
       Domain and safety services
              |
          PostgreSQL
              |
       REST API / WebSocket
              |
        Vue + Quasar UI
```

The initial implementation uses REST and SQLite by default for a low-friction local development experience. PostgreSQL is the target shared development/production database. MQTT, device authentication, migrations and deployment hardening are later increments.

## Technology baseline

- Python 3.11+, FastAPI, Pydantic v2.
- SQLAlchemy 2.0 for persistence.
- PostgreSQL as the target database; SQLite for first local tests.
- pytest and Ruff for quality.
- Vue 3 + Quasar for the web dashboard.
- Docker Compose for repeatable local services.
- MQTT with per-device credentials for hardware telemetry in a later increment.

## Milestones

### S0 — API and simulated telemetry (current)
- [x] FastAPI application factory.
- [x] Plant create/list/get endpoints.
- [x] Telemetry ingestion and per-plant history endpoints.
- [x] SQLAlchemy persistence with SQLite local default.
- [x] API tests for health, plants, telemetry and unknown plant.
- [x] Three-plant simulated sensor sender.
- [ ] Run tests in CI and confirm a green workflow.

### S1 — Data model and persistence hardening
- [ ] Add device and sensor registry, stable external IDs and plant assignments.
- [ ] Add idempotency/event identifiers and duplicate handling.
- [ ] Add database migrations and PostgreSQL integration tests.
- [ ] Define retention, indexing and pagination policies.
- [ ] Add schema/version strategy for device payloads.

### S2 — Device ingestion
- [ ] Define versioned telemetry payload contract.
- [ ] Add MQTT broker and authenticated device topics.
- [ ] Add device heartbeat, last-seen and sensor-quality states.
- [ ] Keep local edge safety independent from cloud/API availability.

### S3 — Plant-care domain
- [ ] Plant profiles and substrate profiles.
- [ ] Calibration records for each sensor and pot.
- [ ] Source-backed care rules and applicability context.
- [ ] Explainable recommendations with uncertainty and expiry.
- [ ] No automatic watering based solely on model output.

### S4 — Frontend
- [ ] Vue + Quasar application scaffold.
- [ ] Plant list and plant detail views.
- [ ] Three-pot overview with latest readings and freshness.
- [ ] Telemetry charts and sensor fault indicators.
- [ ] Device and calibration management.

### S5 — AI and automation
- [ ] Build a labelled, consented image/data strategy.
- [ ] Establish simple baselines before training models.
- [ ] Add supervised irrigation only after hardware and safety validation.
- [ ] Keep deterministic local interlocks and physical stop controls.

## Initial telemetry contract

Each reading includes:
- `plant_id`: internal plant reference.
- `sensor_id`: stable sensor identity.
- `measurement_type`: e.g. `soil_moisture_raw`.
- `value` and `unit`: never infer units.
- `quality`: valid, simulated, stale, disconnected or invalid.
- `observed_at`: device measurement time.
- `received_at`: server ingestion time.

Raw moisture ADC values are not universal moisture percentages. Calibrated moisture values must include sensor, substrate and calibration-version context.

## Security and safety boundaries

The initial API is a local development baseline. It does not yet implement user authentication, device credentials, MQTT ACLs, rate limits, audit retention or production deployment. Do not expose it to the public internet.

No actuator command endpoint exists in S0. Pumps, valves, fertilizer dosing and autonomous watering remain out of scope until separate hardware safety design and validation are complete.

## Definition of done for S0

- API starts locally.
- Three simulated plant records can be created.
- Simulator posts independent raw readings for each plant.
- Readings are persisted and retrievable through API.
- Tests pass.
- API contract is documented.
