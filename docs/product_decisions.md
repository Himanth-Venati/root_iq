# RootIQ — confirmed product decisions

**Decision owner:** Product owner  
**Recorded:** 2026-12-31  
**Status:** Confirmed direction; technical feasibility and unit economics remain to be validated.

## Confirmed decisions

| Dimension | Decision |
|---|---|
| Target markets | Both consumer/home and commercial growers |
| First capacity target | Up to 20 plants |
| Target retail price | ₹3,000 |
| Automation ambition | Full plant monitoring and autonomous care over time |
| Connectivity | Hybrid: cloud-connected when available, local/offline fallback |
| Primary power preference | Solar |
| User interfaces | Mobile application and web dashboard |
| Launch ambition | Global |

## Product interpretation

RootIQ should be designed as a modular platform with a consumer/balcony experience and a path to nursery/greenhouse deployments. The first physical validation should still begin with a single independently monitored pot, then expand to 5 and 20 plants. The 20-plant target is a product capacity goal, not a requirement to build a 20-pot prototype before validating the core system.

“Full automation” is the long-term product ambition, not permission to skip validation. Capabilities are staged:
1. Monitor and explain plant conditions.
2. Recommend care based on plant profile, substrate, growth stage and sensor calibration.
3. Enable supervised, bounded irrigation.
4. Enable automatic irrigation only after reliability and safety gates pass.
5. Add nutrient recommendations, then consider automatic dosing only after agronomic review, metering validation and a separate safety case.

A model must never directly drive a pump or nutrient dispenser. Local deterministic interlocks, physical stop controls, bounded runtime/volume, sensor fault handling and manual override remain mandatory.

## Important feasibility questions

### ₹3,000 target price
Treat this as a target to test, not a validated selling price. A 20-plant system with per-pot sensing, pump/valve hardware, solar charging, battery, enclosure, connectivity, two interfaces, warranty and support may not fit this target. We must cost the bill of materials and define what is included in a base kit versus optional expansion modules. Cloud operation and app maintenance also have ongoing costs.

### Solar power
Solar is the preferred power direction. Design work must account for panel size, battery capacity, charge controller, pump startup current, night operation, cloudy periods, seasonal sunlight, indoor/balcony shading and safe low-battery behavior. Solar-only operation cannot be assumed reliable in every global installation. The system should measure available energy and degrade safely; irrigation must not leave a pump running or promise water delivery when energy is insufficient. A solar-plus-battery design and optional USB/DC fallback should be evaluated.

### Hybrid connectivity
The product should continue core sensing and safety functions locally when internet/cloud connectivity is unavailable. Cloud features may provide remote monitoring, backups, updates and multi-site management. Local control and emergency stop must not depend on internet availability.

### Global market
Plant-care knowledge must be climate- and context-aware rather than assuming one global schedule. Product design must plan for localisation, units, regional power/solar conditions, radio approvals, electrical/product safety, privacy and consumer requirements. Commercial deployments need separate validation for site scale and reliability.

## Validation gates before freezing the design
- [ ] Interview home users and nursery/greenhouse operators in more than one region.
- [ ] Produce a costed BOM for 1, 5 and 20 plants, including solar and battery.
- [ ] Measure energy use for sensors, controller, connectivity and pump cycles.
- [ ] Test solar charging and battery autonomy under shaded and low-sun conditions.
- [ ] Compare per-pot sensing against zone-based sensing for accuracy and cost.
- [ ] Validate irrigation volume repeatability and fault interlocks.
- [ ] Define base kit and expansion modules against the ₹3,000 target.
- [ ] Define local-first behavior and cloud feature boundaries.
- [ ] Create a global regulatory and localisation research checklist.

## Open decisions
- Confirmed: ₹3,000 is the target price for a starter kit, designed to expand toward 20 plants. The starter-kit plant count and expansion-module pricing still need to be defined.
- Starter-kit architecture: begin with a lower-cost starter kit expandable to 20 plants; exact included plant count and expansion pricing remain open.
- Whether solar is included in every kit or offered as an optional power module.
- Which initial plant families and climate regions are supported at launch.
- Subscription/cloud pricing and offline feature set.
- Which commercial features belong in a separate product tier.
