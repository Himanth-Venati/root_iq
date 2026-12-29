# System architecture

## Context

RootIQ contains four trust boundaries: user application, backend/data services, home/local network, and physical plant equipment. Actuators must remain safe even when the application or network is compromised or unavailable.

## Logical components

1. **Plant registry** — plant, pot, substrate, cultivar (if known), growth stage, location, user-provided notes.
2. **Care knowledge** — sourced recommendations with conditions, ranges, provenance, review status and uncertainty.
3. **Device registry** — device identity, firmware version, capabilities, sensor assignment, last-seen.
4. **Telemetry** — immutable timestamped measurements with units, calibration version and quality flags.
5. **Decision service** — evaluates rules and contextual inputs; produces a recommendation, not an unrestricted actuator command.
6. **Safety controller** — enforces local hard limits, cooldown, maximum runtime/volume, reservoir and fault interlocks.
7. **Actuation ledger** — requested, accepted, executed, measured and stopped events.
8. **Application API/UI** — plant setup, trends, recommendations, events, alerts, override.

## Data flow

```text
Sensors ──> ESP32 edge ──MQTT──> ingestion API ──> PostgreSQL
                 ▲                   │                 │
                 │                   ▼                 ▼
             local safety       decision service   history/API
                 │                   │                 │
          pump / valve <──bounded command──────────────┘
                                     │
                                Vue dashboard
```

The exact network topology is a design decision to validate. Do not expose actuators directly to the public internet.

## Initial technology direction
- Firmware: ESP32 with ESP-IDF/C++.
- Device messaging: MQTT over TLS where hardware permits, per-device credentials, topic ACLs.
- Backend: Python, FastAPI, Pydantic.
- Data: PostgreSQL; SQLAlchemy and a migration tool.
- Frontend: Vue and Quasar.
- ML: Python, OpenCV, PyTorch after data strategy and baseline evaluation.
- Development: Docker Compose; GitHub Actions.

## Core data entities (initial)
- User, Plant, PlantProfile, Pot, SubstrateProfile
- Device, Sensor, SensorAssignment, Calibration
- TelemetryReading, PlantObservation, ImageAsset
- CareRule, Recommendation, ActuationCommand, ActuationEvent
- Alert, AuditEvent, FirmwareRelease

Every measurement must include: device and sensor identifiers, measurement type, value, unit, device timestamp, server-received timestamp, calibration/version, and quality status.

Every recommendation must include input references, rule/model version, explanation, confidence/uncertainty, created time and expiry. Every actuation must have a bounded command ID and correlated completion/fault record.

## Architectural constraints
- Use UTC internally; render local time in the UI.
- Store units explicitly; do not infer units from sensor model names.
- Deduplicate telemetry and commands using stable IDs.
- Enforce idempotency for retries.
- Treat device timestamps as untrusted until clock quality is assessed.
- Use database migrations for schema changes.
- Keep the safety interlocks in firmware/hardware, not only in the backend.
