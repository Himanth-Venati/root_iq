# Product and engineering requirements

Priorities: **M** = must for MVP; **S** = should; **L** = later.

## Functional requirements

| ID | Priority | Requirement | Acceptance evidence |
|---|---|---|---|
| FR-001 | M | Register, edit, archive plants and pots | API and UI tests |
| FR-002 | M | Store identity source and confidence; allow user correction | Persisted audit trail |
| FR-003 | M | Associate devices/sensors with pots or zones | Validated mapping |
| FR-004 | M | Ingest timestamped readings with unit and quality metadata | Schema and integration tests |
| FR-005 | M | Show current values, trends, last-seen and sensor health | UI test with missing data |
| FR-006 | M | Maintain care profiles with source and applicability notes | Reviewed example profiles |
| FR-007 | M | Generate explainable watering recommendations | Deterministic test cases |
| FR-008 | M | Require safe bounds and interlocks for irrigation | Fault-injection tests |
| FR-009 | M | Support manual stop/override | Hardware-in-loop test |
| FR-010 | M | Log recommendations, commands, actuations, overrides and faults | Complete event trace |
| FR-011 | M | Work safely through backend/network loss | Edge fault test |
| FR-012 | S | Alerts for low reservoir, leak indication, sensor faults | End-to-end tests |
| FR-013 | S | Capture plant images and annotate observations | Consent and retention policy |
| FR-014 | L | Species/variety image classification | Independent held-out evaluation |
| FR-015 | L | Health/stress classification | Expert-labelled dataset and calibrated metrics |
| FR-016 | L | Multiple irrigation schedules/zones | Flow measurement validation |
| FR-017 | L | Nutrient recommendations | Agronomic review |
| FR-018 | L | Automatic nutrient dosing | Separate safety case and dosing validation |

## Quality attributes
- Safety: fail closed on uncertain control state; bounded actuation; physical isolation.
- Reliability: edge controller can stop actuation without cloud connectivity.
- Security: unique device identity, authenticated messaging, least privilege, secret rotation.
- Privacy: collect only necessary data; explicit consent for images and telemetry sharing.
- Observability: correlated logs, metrics, device heartbeat, and event history.
- Maintainability: typed interfaces, migrations, tests, architecture decision records.
- Accessibility: readable status, clear units, keyboard-accessible dashboard.
- Portability: reproducible local development with documented environment variables.

## Open requirements
- Sensor selection and calibration protocol.
- Water source, pump type, flow sensor, valve topology and leak detection.
- Offline behavior and local configuration storage.
- User account/device provisioning model.
- Target operating temperature, humidity, ingress protection and enclosure.
- Costed BOM and support model.
- Market-specific electrical, radio, product-safety and consumer requirements.
