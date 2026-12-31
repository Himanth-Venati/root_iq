# RootIQ — confirmed product decisions

**Decision owner:** Product owner  
**Recorded:** 2026-12-31  
**Status:** Confirmed direction; technical feasibility and unit economics remain to be validated.

## Confirmed decisions

| Dimension | Decision |
|---|---|
| Target markets | Both consumer/home and commercial growers |
| Starter-kit capacity | 3 plants out of the box |
| Expansion capacity | Modular expansion up to 20 plants |
| Target retail price | ₹3,000 for the starter kit |
| Automation ambition | Full plant monitoring and autonomous care over time |
| Connectivity | Hybrid: cloud-connected when available, local/offline fallback |
| Primary power preference | Solar |
| User interfaces | Mobile application and web dashboard |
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

## Important feasibility questions

### ₹3,000 starter-kit target
₹3,000 is the target retail price for the 3-plant starter kit, not the complete 20-plant system. This is a target to test, not a validated selling price. We must cost the bill of materials, including controller, sensors, enclosure, power components, assembly, packaging, warranty, distribution and taxes. Expansion modules should have transparent incremental pricing. Cloud operation and app maintenance also have ongoing costs.

### Solar power
Solar is the preferred power direction. Design work must account for panel size, battery capacity, charge controller, pump startup current, night operation, cloudy periods, seasonal sunlight, indoor/balcony shading and safe low-battery behavior. Solar-only operation cannot be assumed reliable in every global installation. The system should measure available energy and degrade safely; irrigation must not leave a pump running or promise water delivery when energy is insufficient. A solar-plus-battery design and optional USB/DC fallback should be evaluated.

### Hybrid connectivity
The product should continue core sensing and safety functions locally when internet/cloud connectivity is unavailable. Cloud features may provide remote monitoring, backups, updates and multi-site management. Local control and emergency stop must not depend on internet availability.

### Global market
Plant-care knowledge must be climate- and context-aware rather than assuming one global schedule. Product design must plan for localisation, units, regional power/solar conditions, radio approvals, electrical/product safety, privacy and consumer requirements. Commercial deployments need separate validation for site scale and reliability.

## Validation gates before freezing the design
- [ ] Interview home users and nursery/greenhouse operators in more than one region.
- [ ] Produce a costed BOM for the 3-plant starter kit and 5-/20-plant configurations, including solar and battery.
- [ ] Measure energy use for sensors, controller, connectivity and pump cycles.
- [ ] Test solar charging and battery autonomy under shaded and low-sun conditions.
- [ ] Compare per-pot sensing against zone-based sensing for accuracy and cost.
- [ ] Validate irrigation volume repeatability and fault interlocks.
- [ ] Validate whether the 3-plant starter kit can meet the ₹3,000 target.
- [ ] Define expansion modules, supported plant counts and prices up to 20 plants.
- [ ] Define local-first behavior and cloud feature boundaries.
- [ ] Create a global regulatory and localisation research checklist.

## Open decisions
- Whether solar hardware is included in the ₹3,000 starter kit or offered as an optional power module.
- Which initial plant families and climate regions are supported at launch.
- Subscription/cloud pricing and offline feature set.
- Which commercial features belong in a separate product tier.
