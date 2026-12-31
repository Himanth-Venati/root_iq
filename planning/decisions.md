# Decision log

## 2026-12-29 — Product name and direction
- Decision: use **RootIQ** as the working product/project name.
- Context: AI + IoT monitoring and safe plant care for home/balcony first, nursery/greenhouse later.
- Status: working name; trademark, domain and market clearance are not implied.

## 2026-12-29 — MVP safety boundaries
- Decision: sensing and explainable recommendations precede autonomous irrigation; fertilizer dosing excluded from MVP.
- Rationale: actuator failures and plant-care uncertainty can cause damage; validate measurements and safeguards first.
- Status: accepted.

## 2026-12-29 — Technology direction
- Candidate stack: ESP32, MQTT, FastAPI, PostgreSQL, Vue/Quasar, Docker and GitHub Actions.
- Status: provisional; validate through prototypes and ADRs.

## 2026-12-31 — Confirmed product direction
- Markets: consumer/home and commercial growers; global launch ambition.
- Capacity: 3-plant starter kit, modularly expandable to 20 plants; prototype validation begins with one pot.
- Target price: ₹3,000 for the 3-plant starter kit, subject to BOM and unit-economics validation.
- Automation: full monitoring and autonomous care as a staged long-term ambition; safety gates remain mandatory.
- Connectivity: hybrid, with local/offline safe operation.
- Power: solar preferred; panel/battery sizing and low-sun behavior require testing.
- Interfaces: mobile and web.
- Open points: solar inclusion in starter kit, supported plant/climate scope, cloud/subscription model and expansion-module pricing.
- Detailed record: [product decisions](../docs/product_decisions.md).

## 2026-12-31 — Starter-kit configuration
- Decision: the RootIQ starter kit supports 3 plants out of the box.
- Decision: the system should expand modularly to a maximum target capacity of 20 plants.
- Price target: ₹3,000 for the 3-plant starter kit; this remains subject to BOM and unit-economics validation.
- Design implication: expansion should preserve the core controller and add capacity through modular hardware.
- Still open: exact expansion-module design and pricing, and whether solar hardware is included in the starter kit.
- Rationale: offer an accessible initial kit while allowing users to scale without replacing the core system.
