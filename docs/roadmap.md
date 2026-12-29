# Roadmap

Dates are intentionally not committed until prototype resources and component lead times are known.

## Stage 0 — Discovery
- User interviews across home, balcony and nursery segments.
- Competitor and substitute research in India.
- Plant-care evidence review for a small initial plant set.
- Initial bill of materials and unit economics.
- Define success criteria and safety review process.

**Exit:** problem and target segment validated; prototype scope and cost assumptions documented.

## Stage 1 — Single-pot sensing
- Build sensor bench and calibration protocol.
- Stream readings from one ESP32.
- Record telemetry with timestamps, units and quality flags.
- Validate sensor faults and offline behavior.

**Exit:** repeatable sensor data and documented calibration.

## Stage 2 — Backend and dashboard
- Plant/pot/device registry.
- Telemetry API and persistence.
- Current status, history and device health.
- Recommendation explanation and event ledger.

**Exit:** end-to-end observability for one pot.

## Stage 3 — Safe irrigation
- Bench-test pump and delivery measurement.
- Implement local interlocks and physical shutoff.
- Add supervised control and manual override.
- Fault injection, soak test and measured volume repeatability.

**Exit:** safety test report with no unintended actuation in defined tests.

## Stage 4 — 5–20 plant pilot
- Multiple sensor assignments and zones.
- Installation, maintenance and user testing.
- Plant outcomes against a manual-care baseline.
- Costed BOM and packaging study.

**Exit:** reliable pilot, support process and revised economics.

## Stage 5 — AI capabilities
- Plant ID baseline with abstention and user correction.
- Consented image dataset and label process.
- Plant observation and health model experiments.
- Published model cards and field evaluation.

**Exit:** measured benefit beyond baseline; no unsafe direct actuator coupling.

## Stage 6 — Commercial exploration
- Nursery/greenhouse interviews and site pilot.
- Multi-zone hydraulics, reliability, service and fleet management.
- Applicable product and regulatory assessment.
- Commercial BOM, pricing and support plan.

## Stage 7 — Nutrient automation (separate gated project)
- Agronomic consultation and dosing requirements.
- Metering accuracy and contamination prevention.
- Crop-specific validation and independent safety review.
- Keep disabled until all acceptance gates pass.
