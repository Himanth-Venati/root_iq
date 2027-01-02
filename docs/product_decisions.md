# RootIQ — confirmed product decisions

**Decision owner:** Product owner  
**Recorded:** 2026-12-31; local-first architecture clarified 2027-01-02  
**Status:** Confirmed product direction; technical feasibility and unit economics remain to be validated.

## Confirmed decisions

| Dimension | Decision |
|---|---|
| Target markets | Both consumer/home and commercial growers |
| Starter-kit capacity | 3 plants out of the box |
| Expansion capacity | Modular expansion up to 20 plants |
| Target retail price | ₹3,000 for the starter kit |
| Automation ambition | Full plant monitoring and autonomous care over time |
| Data ownership and storage | Plant data stays on the RootIQ product/local system; no mandatory external cloud storage |
| Connectivity | Internet-enabled, but local-first and fully usable offline for core functions |
| User interfaces | Mobile application and web dashboard, connecting locally by default |
| Primary power preference | Solar |
| Launch ambition | Global |

## Product interpretation

RootIQ should be designed as a modular platform. The initial starter kit supports 3 plants and can be expanded incrementally to a total of 20 plants. The first physical validation should still begin with a single independently monitored pot, then validate the 3-plant starter configuration before scaling to 5 and 20 plants. Expansion should not require replacing the core controller.

“Full automation” is the long-term product ambition, not permission to skip validation. Capabilities are staged:
1. Monitor and explain plant conditions.
2. Recommend care based on plant profile, substrate, growth stage and sensor calibration.
3. Enable supervised, bounded irrigation.
4. Enable automatic irrigation only after reliability and safety gates pass.
5. Add nutrient recommendations, then consider automatic dosing only after agronomic review, metering validation and a separate safety case.

A model must never directly drive a pump or nutrient dispenser. Local deterministic interlocks, physical stop controls, bounded runtime/volume, sensor fault handling and manual override remain mandatory.

## Local-first data and connectivity architecture

**Core product requirement:** plant data must not leave the RootIQ product/local installation. RootIQ must not require a cloud account, cloud database or paid cloud subscription for core monitoring, history, recommendations or local automation.

- Sensor readings, plant profiles, calibration records, settings, event history and automation state are stored locally on the RootIQ system.
- The local controller continues sensing and enforcing safety rules when the internet is unavailable.
- The mobile app and web dashboard connect to RootIQ over the local home/greenhouse network by default.
- Internet connectivity is permitted for secure remote access, optional notifications and software/firmware updates, but must not silently upload plant data.
- Any future feature that transmits data outside the product must be opt-in, clearly explained, minimised and disableable. The default is no plant-data upload.
- Prefer direct local access and customer-controlled VPN remote access (for example, WireGuard) over a mandatory proprietary cloud relay.
- Do not expose the local API or administration interface directly to the public internet.
- Optional third-party services must be isolated from the core plant-care loop. Failure or unavailability must not stop local monitoring or safety functions.
- Updates should be verifiable and safely installable; the product should retain a usable local mode if update services are unavailable.

### Proposed deployment shape

The product should have one integrated RootIQ local system: an ESP32-class controller for sensor acquisition and time-critical deterministic safety, plus local storage/application capability. A separate Raspberry Pi or customer-owned server must not be mandatory for the consumer starter kit. If the ESP32 alone cannot provide adequate durable storage or serve the app reliably, evaluate an integrated low-cost gateway inside the RootIQ product enclosure or an optional accessory. This is a design choice to validate, not a frozen hardware decision.

The internet is a connection path, not the system of record. Remote access should use a secure customer-controlled VPN where practical. Do not introduce cloud infrastructure simply to make the app and dashboard work.

## Commercial model direction

RootIQ should initially aim for an affordable one-time hardware purchase with useful core functionality included. The ₹3,000 three-plant starter-kit price remains an ambition to validate, not a committed market price or proof of viable margins.

Potential revenue streams to investigate:
- Starter-kit hardware sales.
- Optional expansion sensors, plant modules and accessories.
- Optional irrigation add-ons after safety validation.
- Higher-capacity or commercial installations, including setup and support.
- Optional premium software capabilities such as advanced analytics or multi-site management, provided the basic product remains useful without a subscription.

Do not make cloud storage, basic monitoring, local history or local app access dependent on a recurring subscription. Do not assume customers will pay for optional services until demand is validated. Avoid a loss-leading hardware strategy that depends on mandatory cloud subscriptions to recover costs.

## Important feasibility questions

### ₹3,000 starter-kit target
₹3,000 is the target retail price for the 3-plant starter kit, not the complete 20-plant system. This is a target to test, not a validated selling price. We must cost the bill of materials, including controller, sensors, local storage/gateway if needed, enclosure, power components, assembly, packaging, warranty, distribution and taxes. Expansion modules should have transparent incremental pricing. Avoid mandatory cloud costs and recurring cloud subscriptions.

### Unit economics
Build a cost model before setting a final selling price. Separate component/BOM cost, assembly and test cost, packaging, freight, duties/taxes, channel margin, warranty/returns, support and payment/distribution fees. Calculate gross margin using realistic selling-channel assumptions. Compare prototype cost with repeat-production cost; do not treat a one-off retail component basket as a production BOM. Hardware discounts or low introductory margins should only be considered if the business has a credible, validated source of later revenue and sufficient cash to support it.

### Solar power
Solar is the preferred power direction. Design work must account for panel size, battery capacity, charge controller, pump startup current, night operation, cloudy periods, seasonal sunlight, indoor/balcony shading and safe low-battery behavior. Solar-only operation cannot be assumed reliable in every global installation. The system should measure available energy and degrade safely; irrigation must not leave a pump running or promise water delivery when energy is insufficient. A solar-plus-battery design and optional USB/DC fallback should be evaluated.

### Global market
Plant-care knowledge must be climate- and context-aware rather than assuming one global schedule. Product design must plan for localisation, units, regional power/solar conditions, radio approvals, electrical/product safety, privacy and consumer requirements. Commercial deployments need separate validation for site scale and reliability.

## Validation gates before freezing the design
- [ ] Interview home users and nursery/greenhouse operators in more than one region.
- [ ] Produce a costed BOM for the 3-plant starter kit and 5-/20-plant configurations, including local storage and solar/battery options.
- [ ] Measure energy use for sensors, controller, local storage, connectivity and future pump cycles.
- [ ] Test solar charging and battery autonomy under shaded and low-sun conditions.
- [ ] Compare per-pot sensing against zone-based sensing for accuracy and cost.
- [ ] Validate irrigation volume repeatability and fault interlocks.
- [ ] Validate whether the 3-plant starter kit can meet the ₹3,000 target.
- [ ] Define expansion modules, supported plant counts and prices up to 20 plants.
- [ ] Verify local-only operation, offline behavior, local app/web access and secure remote access.
- [ ] Verify that no plant data is transmitted externally by default.
- [ ] Interview potential buyers to test willingness to pay for starter kits and expansion modules.
- [ ] Build prototype and repeat-production unit economics, including warranty and support assumptions.
- [ ] Create a global regulatory and localisation research checklist.

## Open decisions
- Whether solar hardware is included in the ₹3,000 starter kit or offered as an optional power module.
- Whether the local storage/application capability can be integrated economically into the controller or needs an internal gateway module.
- Which initial plant families and climate regions are supported at launch.
- Which optional remote-access/notification services, if any, can be offered without mandatory cloud data storage.
- Which commercial features belong in a separate product tier.
- Which optional paid features customers would actually value and pay for.
