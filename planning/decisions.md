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
- Power: solar preferred; panel/battery sizing and low-sun behavior require testing.
- Interfaces: mobile and web.
- Detailed record: [product decisions](../docs/product_decisions.md).

## 2027-01-02 — Local-first, cloud-independent architecture
- Decision: plant data remains on the RootIQ product/local installation. No mandatory cloud database, cloud account, hosted broker or cloud subscription for core operation.
- Decision: local sensing, data storage, history, dashboard access and deterministic safety behavior must continue without internet.
- Decision: internet may be used for optional secure remote access, notifications and software/firmware updates, but plant data is not uploaded by default.
- Decision: mobile and web clients connect locally by default. Remote access should prefer a customer-controlled VPN; do not expose the local API directly to the public internet.
- Decision: aim for an integrated RootIQ product so a separate Raspberry Pi or customer-owned server is not mandatory. Evaluate an internal low-cost gateway only if ESP32 storage/application limitations require it.
- Rationale: protect user data, avoid recurring cloud costs and keep plant care reliable during internet outages.
- Status: confirmed product requirement; implementation and hardware feasibility to be validated.
- Detailed records: [product decisions](../docs/product_decisions.md), [software development plan](../docs/software-development-plan.md).

## 2027-01-02 — Affordable hardware and optional expansion business model
- Direction: target an affordable one-time purchase for the three-plant starter kit, with useful core monitoring and local app/web access included.
- The ₹3,000 target remains an unvalidated ambition. Do not freeze price, claim profitability or compromise reliability before a complete BOM and unit-economics model are available.
- Potential revenue streams to validate: expansion sensors/modules, optional irrigation add-ons after safety validation, higher-capacity commercial installations, setup/support and optional advanced analytics.
- No mandatory cloud subscription or paid cloud storage for core product functionality.
- Do not assume a loss-leading hardware model or customer willingness to pay for premium services without market validation.
- Status: product/business-model hypothesis to validate through customer interviews, competitor research and cost modelling.
- Detailed record: [product decisions](../docs/product_decisions.md).
