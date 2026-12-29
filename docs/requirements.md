# Product and engineering requirements

Priority: **M** must for MVP; **S** should; **L** later.

| ID | Priority | Requirement | Acceptance evidence |
|---|---|---|---|
| FR-001 | M | Register, edit and archive plants/pots | API and UI tests |
| FR-002 | M | Store identity source/confidence and permit correction | Audit trail |
| FR-003 | M | Associate devices/sensors with pots or zones | Mapping tests |
| FR-004 | M | Ingest timestamped readings with unit and quality metadata | Schema/integration tests |
| FR-005 | M | Show values, trends, last-seen and sensor health | Missing-data UI test |
| FR-006 | M | Store care profiles with source and applicability notes | Reviewed examples |
| FR-007 | M | Generate explainable watering recommendations | Deterministic tests |
| FR-008 | M | Enforce irrigation bounds and interlocks | Fault-injection tests |
| FR-009 | M | Support manual stop/override | Hardware-in-loop test |
| FR-010 | M | Log recommendations, commands, actuations, overrides and faults | Event trace |
| FR-011 | M | Remain safe through backend/network loss | Edge fault test |
| FR-012 | S | Alert for low reservoir, leak and sensor faults | End-to-end tests |
| FR-013 | S | Capture plant images and annotate observations | Consent/retention policy |
| FR-014 | L | Plant/cultivar image classification | Independent held-out evaluation |
| FR-015 | L | Health/stress classification | Expert-labelled data and calibrated metrics |
| FR-016 | L | Multiple irrigation schedules/zones | Flow validation |
| FR-017 | L | Nutrient recommendations | Agronomic review |
| FR-018 | L | Automatic nutrient dosing | Separate safety case and dosing validation |

## Quality attributes
- Safety: fail closed on uncertain control state; bounded actuation; physical isolation.
- Reliability: edge controller can stop actuation without cloud connectivity.
- Security: unique device identity, authenticated messaging, least privilege, secret rotation.
- Privacy: collect only necessary data; consent for image/data sharing.
- Observability: correlated logs, metrics, device heartbeat and event history.
- Maintainability: typed interfaces, migrations, tests and decision records.
- Accessibility: readable status, clear units and keyboard-accessible dashboard.
- Portability: reproducible local development with documented environment variables.

## Open requirements
Sensor selection/calibration; pump/valve/flow topology; offline behavior; device provisioning; enclosure/IP rating; costed BOM; support model; target-market electrical, radio, consumer and privacy requirements.
