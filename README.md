# RootIQ

**Intelligent plant monitoring and autonomous care.**

RootIQ is a modular AI + IoT platform designed to help people and growers understand plant needs, monitor growing conditions, and provide safe, evidence-based care. The project begins with a small home/balcony prototype and is designed to scale toward nurseries and greenhouses.

> Product principle: observe first, explain decisions, automate cautiously, and always allow a human to override.

## Product direction

RootIQ aims to combine:
- Plant profiles and species-aware care guidance.
- Per-pot or per-zone environmental monitoring.
- Safe, configurable automatic irrigation.
- Plant image capture and health observations.
- Growth history, alerts, recommendations, and manual controls.
- A path toward validated nutrient automation and commercial greenhouse integrations.

Plant identification and diagnosis are assistive capabilities, not guarantees. Users should be able to correct identifications and review recommendations.

## MVP: prove reliable care before adding complexity

The starter kit targets **3 plants**, with modular expansion toward **20 plants**.

1. Register a plant and its pot/zone, with a confidence-aware plant identity.
2. Store care requirements with sources, uncertainty, and environmental context.
3. Collect sensor readings (initially soil moisture, air temperature, relative humidity, and light; water-reservoir state where relevant).
4. Display current readings and historical trends.
5. Apply conservative irrigation rules with per-plant calibration, maximum run time, cooldown, dry-run protection, and manual stop.
6. Record every recommendation, actuation, override, and fault.

**Not in MVP:** automatic fertilizer dosing, unvalidated disease diagnosis, or unsupervised cloud-dependent watering. Nutrient dosing remains advisory until metering accuracy, crop safety, and fail-safe behavior have been validated.

## Initial system view

```text
Sensors / pumps / valves
        │
 ESP32 edge controller
        │ MQTT (authenticated, TLS where supported)
        ▼
 FastAPI service ───── PostgreSQL
        │                   │
 Plant knowledge       Telemetry & history
        │
 Decision / safety layer
        │
 Vue + Quasar dashboard
```

The edge controller must retain safe local behavior if connectivity or the backend is unavailable. The backend must not be the only safety mechanism.

## Technology direction

| Area | Initial choice | Notes |
|---|---|---|
| Edge controller | ESP32, C++ / ESP-IDF | Sensor acquisition and bounded actuator control |
| Messaging | MQTT | Authenticated broker; topic and device identity design required |
| Backend | Python, FastAPI, Pydantic | API, orchestration, validation |
| Persistence | PostgreSQL, SQLAlchemy, migrations | Plants, devices, telemetry, decisions, events |
| Frontend | Vue + Quasar | Responsive dashboard |
| Computer vision | OpenCV, PyTorch | Introduce after a labelled, consented dataset exists |
| Operations | Docker, GitHub Actions | Reproducible development and CI |

Choices are provisional and will be validated through prototypes and decision records.

## Repository map

- `docs/`: product definition, requirements, architecture, safety, security, roadmap.
- `research/`: market, plant-care evidence, sensors, competitors.
- `backend/`: initial FastAPI plant and telemetry API, tests, and sensor simulator.
- `firmware/`: planned ESP32 firmware.
- `frontend/`: planned web dashboard.
- `ai/`: datasets, evaluation, and model experiments.
- `hardware/`: wiring, BOM, enclosures, prototypes.
- `planning/`: milestones, decisions, experiments.
- `.github/`: workflows, issue and PR templates.

See [the documentation index](docs/README.md) and [software development plan](docs/software-development-plan.md) to get started.

## Development status

<badge not available in GitHub markdown; see Actions for CI status>

The initial backend API and simulated telemetry path are under development on the `feature/software-foundation` branch. Hardware has not been purchased; no production-ready hardware, model, or deployed service is claimed.

## Engineering principles

- Safety and reliability before autonomy.
- Per-plant context; no universal moisture threshold.
- Explainable decisions and auditable actuation history.
- Local safe fallback when internet or cloud services fail.
- Data minimisation, secure device identity, and privacy by design.
- Measured claims: publish model evaluation and sensor calibration results.
- Modular components and documented architecture decisions.

## Contributing

Start with [CONTRIBUTING.md](CONTRIBUTING.md), review open issues, and propose substantial changes through pull requests. See [SECURITY.md](SECURITY.md) for vulnerability reporting.

## Releases

Releases use semantic versioning (`vMAJOR.MINOR.PATCH`). A version tag beginning with `v` triggers the release workflow, which validates the tag and publishes GitHub release notes. The workflow does not deploy hardware or production infrastructure.

## License

No open-source license has been selected yet. Until a license is added, all rights are reserved by default. Do not assume the code is licensed for reuse.
