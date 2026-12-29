# Decision log

Use one entry per material decision. For significant architecture choices, create an ADR under `docs/adr/`.

## 2026-12-29 — Product name and initial direction
- Decision: use **RootIQ** as the working product/project name.
- Context: AI + IoT monitoring and safe plant care for home/balcony first, with nursery/greenhouse as a later market.
- Status: accepted as working name; trademark, domain and market clearance not implied.

## 2026-12-29 — MVP sequence
- Decision: sensing and explainable recommendations precede autonomous irrigation; fertilizer dosing is excluded from MVP.
- Rationale: actuator failures and plant-care uncertainty can cause physical damage; establish reliable measurements and safeguards first.
- Status: accepted.

## 2026-12-29 — Initial technology direction
- Decision: ESP32, MQTT, FastAPI, PostgreSQL, Vue/Quasar, Docker and GitHub Actions are candidate technologies.
- Status: provisional; validate through prototypes and ADRs.
