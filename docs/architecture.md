# System architecture

## Trust boundaries
RootIQ spans user application, backend/data services, home/local network, and physical plant equipment. Actuators must remain safe even if application or network is compromised or unavailable.

## Components
1. Plant registry — plant, pot, substrate, cultivar (if known), growth stage, location and user notes.
2. Care knowledge — sourced recommendations with conditions, ranges, provenance, review status and uncertainty.
3. Device registry — identity, firmware version, capabilities, sensor assignment and last-seen.
4. Telemetry — timestamped measurements with units, calibration version and quality flags.
5. Decision service — produces recommendations, not unrestricted actuator commands.
6. Safety controller — enforces local limits, cooldown, maximum runtime/volume, reservoir and fault interlocks.
7. Actuation ledger — requested, accepted, executed, measured and stopped events.
8. Application API/UI — setup, trends, recommendations, events, alerts and override.

## Data flow

```text
Sensors -> ESP32 edge -> MQTT -> ingestion API -> PostgreSQL
               ^                    |
               |                    v
          local safety        decision service
               |                    |
          pump / valve <--- bounded command
                                    |
                              Vue dashboard
```

The edge controller needs safe local behavior if connectivity/backend fails. Do not expose actuators directly to the public internet.

## Initial technology direction
ESP32/ESP-IDF C++; MQTT with authenticated device identities and topic ACLs; Python/FastAPI/Pydantic; PostgreSQL with SQLAlchemy and migrations; Vue/Quasar; OpenCV/PyTorch after data strategy and baseline evaluation; Docker Compose and GitHub Actions. These are provisional choices to validate with prototypes.

## Core entities
User, Plant, PlantProfile, Pot, SubstrateProfile, Device, Sensor, SensorAssignment, Calibration, TelemetryReading, PlantObservation, ImageAsset, CareRule, Recommendation, ActuationCommand, ActuationEvent, Alert, AuditEvent and FirmwareRelease.

Each measurement records device/sensor IDs, type, value, unit, device and received timestamps, calibration/version and quality status. Each recommendation records input references, rule/model version, explanation, uncertainty, creation time and expiry. Each actuation has bounded command ID and correlated completion/fault record.

## Constraints
Use UTC internally; render local time in UI. Store units explicitly. Deduplicate telemetry and commands with stable IDs. Enforce idempotency for retries. Treat device timestamps as untrusted until clock quality is assessed. Use migrations for schema changes. Keep safety interlocks in firmware/hardware, not only backend.
