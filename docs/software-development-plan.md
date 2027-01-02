# RootIQ software development plan

**Status:** Initial implementation plan  
**Product baseline:** Three-plant starter kit, expandable to 20 plants  
**Hardware status:** Not purchased; use simulated telemetry until physical devices are available.

## Development principle

Build RootIQ as a **local-first, cloud-independent product**. Plant data stays on the RootIQ device/local installation. The internet is optional connectivity for remote access, notifications and updates; it is not the database, control plane or runtime dependency for core plant care.

Build a hardware-independent software platform. Device data enters through a stable telemetry contract, so a simulator can be replaced by ESP32 firmware without changing plant management, storage, dashboard or recommendation code.

## Architecture

```text
       Soil / climate sensors (1–20 plants)
                       |
             ESP32 sensor controller
       sampling, timestamps, local safety rules
                       |
            Local device communication
              (MQTT or serial / bus)
                       |
        RootIQ local application / gateway
       FastAPI + domain and safety services
                       |
          Local persistent database
       plant profiles, telemetry, settings,
          calibration and event history
                       |
              Local REST / WebSocket
                       |
             Vue + Quasar app / PWA
              phone and web browser

     Optional internet connection (not required)
       | secure remote access via customer VPN
       | optional notifications and updates
       | no default plant-data upload
```

The product must not require a separate Raspberry Pi, customer server or cloud account for the consumer starter kit. The preferred product shape is an integrated RootIQ unit. The ESP32 handles sensor acquisition and time-critical deterministic safety. If local database and web-serving requirements exceed the ESP32's practical capabilities, use a low-cost local gateway integrated into the RootIQ product enclosure; do not make a separate customer-supplied gateway mandatory without a cost/UX review.

## Data boundary and privacy requirements

- Store plant profiles, raw and calibrated readings, calibration data, settings, device state and event history locally.
- Local database is the system of record. Do not send plant data to a cloud database.
- Core sensing, local dashboard, history and safety behavior must work without internet.
- Mobile and web clients connect to the local RootIQ endpoint when on the same network.
- Remote access should preferably use a customer-controlled VPN (such as WireGuard). Do not expose the local API directly to the public internet.
- No telemetry, plant profiles, images or usage history may be uploaded by default.
- Optional external services must be separately configured, opt-in and data-minimised. Explain exactly what leaves the product before enabling them.
- Software/firmware updates may be downloaded from the internet, verified and installed locally. Updates must not require uploading plant data.
- No mandatory cloud subscription or continuously running hosted service is part of the core product.
- Logs must avoid secrets and unnecessary personal data. Local backup/export should be customer-controlled.

## Technology baseline

- Python 3.11+, FastAPI, Pydantic v2 for the local application/API.
- SQLAlchemy 2.0 for persistence.
- SQLite as the initial local database; PostgreSQL only if measured scale/concurrency needs justify its additional operational cost.
- pytest and Ruff for quality.
- Vue 3 + Quasar for the web dashboard and installable PWA.
- Docker Compose for repeatable development and optional gateway packaging, not as a requirement for end users.
- MQTT on the local network for hardware telemetry when the device architecture needs it; avoid requiring a hosted broker.
- ESP32 firmware for sampling and local deterministic safety behavior.
- WireGuard or equivalent customer-controlled VPN for optional remote access.

## Milestones

### S0 — API and simulated telemetry (current)
- [x] FastAPI application factory.
- [x] Plant create/list/get endpoints.
- [x] Telemetry ingestion and per-plant history endpoints.
- [x] SQLAlchemy persistence with SQLite local default.
- [x] API tests for health, plants, telemetry and unknown plant.
- [x] Three-plant simulated sensor sender.
- [ ] Run tests in CI and confirm a green workflow.
- [ ] Document that the current S0 API is a local development baseline, not a finished privacy-hardened product.

### S1 — Local data model and persistence hardening
- [ ] Add device and sensor registry, stable external IDs and plant assignments.
- [ ] Add idempotency/event identifiers and duplicate handling.
- [ ] Add database migrations and PostgreSQL evaluation/integration tests only if justified.
- [ ] Define retention, indexing, pagination and local backup/export policies.
- [ ] Define schema/version strategy for device payloads.
- [ ] Add data-flow tests proving local storage is the default and no external upload occurs.

### S2 — Local device ingestion
- [ ] Define versioned telemetry payload contract.
- [ ] Add local MQTT broker or another suitable local transport and authenticated device topics.
- [ ] Add device heartbeat, last-seen and sensor-quality states.
- [ ] Ensure local edge safety is independent from internet, app and API availability.
- [ ] Test network loss, gateway restart, clock drift and buffered-reading recovery.

### S3 — Plant-care domain
- [ ] Plant profiles and substrate profiles.
- [ ] Calibration records for each sensor and pot.
- [ ] Source-backed care rules and applicability context.
- [ ] Explainable recommendations with uncertainty and expiry.
- [ ] No automatic watering based solely on model output.
- [ ] Keep recommendations and rule evaluation local where feasible; external AI services are not a core dependency.

### S4 — Local frontend
- [ ] Vue + Quasar application scaffold.
- [ ] Plant list and plant detail views.
- [ ] Three-pot overview with latest readings and freshness.
- [ ] Telemetry charts and sensor fault indicators.
- [ ] Device and calibration management.
- [ ] Local-network discovery / setup and clear offline status.
- [ ] Responsive mobile and desktop web interface; evaluate PWA before maintaining separate native apps.

### S5 — AI and automation
- [ ] Build a labelled, consented image/data strategy with local processing as the default.
- [ ] Establish simple baselines before training models.
- [ ] Add supervised irrigation only after hardware and safety validation.
- [ ] Keep deterministic local interlocks and physical stop controls.
- [ ] Verify that AI cannot directly actuate pumps or nutrient dispensers.

### S6 — Optional remote connectivity
- [ ] Define secure VPN-based remote access setup and recovery.
- [ ] Define optional notification delivery with explicit user consent and minimal payloads.
- [ ] Define signed update distribution and rollback/recovery.
- [ ] Document exactly what network traffic is generated.
- [ ] Confirm local product behavior remains complete when all internet access is blocked.

## Initial telemetry contract

Each reading includes:
- `plant_id`: internal plant reference.
- `sensor_id`: stable sensor identity.
- `measurement_type`: e.g. `soil_moisture_raw`.
- `value` and `unit`: never infer units.
- `quality`: valid, simulated, stale, disconnected or invalid.
- `observed_at`: device measurement time.
- `received_at`: local application ingestion time.

Raw moisture ADC values are not universal moisture percentages. Calibrated moisture values must include sensor, substrate and calibration-version context.

## Security and safety boundaries

The initial API is a local development baseline. It does not yet implement user authentication, device credentials, MQTT ACLs, rate limits, audit retention, encrypted backups or production deployment. Do not expose it to the public internet.

No actuator command endpoint exists in S0. Pumps, valves, fertilizer dosing and autonomous watering remain out of scope until separate hardware safety design and validation are complete.

## Definition of done for the local-first foundation

- API and database run locally.
- Three simulated plant records can be created.
- Simulator posts independent raw readings for each plant.
- Readings are persisted and retrievable through the local API.
- Tests pass.
- API contract is documented.
- Blocking internet access does not prevent local API operation or local data access.
- No external plant-data transmission is implemented.
