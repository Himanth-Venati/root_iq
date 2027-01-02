# RootIQ — business model and unit economics

**Status:** Initial business-model hypotheses; not validated market research or a pricing commitment  
**Date:** 2027-01-02

## 1. Business objective

Build an affordable, useful plant-monitoring product that customers can buy once and continue using locally without a mandatory cloud subscription. Keep the starter experience simple, then allow customers to expand their system as their needs grow.

The initial commercial ambition is a ₹3,000 retail price for a three-plant starter kit. This is a hypothesis to test against the actual bill of materials, production costs, distribution and customer willingness to pay. It is not yet a confirmed feasible price.

## 2. Proposed revenue streams

| Revenue stream | Example | Status |
|---|---|---|
| Starter hardware | Three-plant RootIQ kit | Primary initial hypothesis |
| Expansion hardware | Additional sensor channels, cables or plant modules | Hypothesis; validate demand and cost |
| Irrigation add-on | Pump/valve module and compatible accessories | Later; only after safety validation |
| Higher-capacity systems | 5-, 10- and 20-plant configurations | Later; validate segment needs |
| Commercial deployments | Greenhouse/nursery multi-zone systems | Later market opportunity to investigate |
| Services | Installation, commissioning, maintenance and support | Optional, depending on customer segment |
| Premium software | Advanced analytics, multi-site management and reports | Optional hypothesis; never required for core local functionality |

Do not build the business around mandatory cloud storage or a subscription required to see basic plant readings. Basic monitoring, local history, local dashboard access and core offline operation should be included with the hardware.

## 3. Hardware pricing strategy

- Aim for an accessible starter price, but do not sell below sustainable cost simply to claim a low price.
- Price expansion modules transparently so customers can add capacity without replacing the base controller.
- Consider a separate higher-capacity/commercial tier rather than overloading the consumer starter kit.
- Treat Raspberry Pi or another advanced gateway as an optional or later product only if MVP measurements show that the integrated ESP32-based design cannot meet requirements.
- Do not include expensive hardware in every kit until its value is demonstrated by customer needs and unit economics.
- Avoid final price claims until supplier quotes, production design and channel assumptions are available.

## 4. Unit economics checklist

Calculate at least two cases: prototype/low-volume and repeat-production volume.

### Cost inputs
1. Electronics BOM: controller, sensors, PCB, connectors, wiring and protection.
2. Enclosure and mechanical parts.
3. Power components and battery/solar, if included.
4. Assembly, calibration, firmware flashing and end-of-line testing.
5. Packaging, manuals and accessories.
6. Freight, duties, taxes and warehousing.
7. Payment fees and sales-channel/retailer margin.
8. Warranty reserve, returns, replacements and customer support.
9. Software maintenance and update distribution costs.
10. Any optional gateway or remote-access service costs.

### Core calculations

- **Landed product cost** = manufacturing cost + freight + duties/taxes + other per-unit landed costs.
- **Net selling revenue** = customer price excluding applicable taxes and channel/payment deductions.
- **Gross profit per unit** = net selling revenue − cost of goods sold.
- **Gross margin** = gross profit per unit ÷ net selling revenue × 100%.
- **Contribution margin** should additionally account for variable selling, fulfilment, warranty and support costs.

Do not confuse retail price with revenue retained by RootIQ. Model direct-to-consumer and retailer/distributor channels separately.

## 5. Low-price strategies used in hardware markets — options, not assumptions

Companies may use different strategies:
- Earn a sustainable margin on the initial hardware.
- Accept a lower initial margin to encourage adoption, then sell optional accessories or expansion modules.
- Offer premium services to customers who genuinely need them.
- Sell higher-value commercial systems and services.
- Reduce cost through design simplification, component sourcing, manufacturing scale and efficient distribution.

RootIQ should not assume that hardware must be sold at a loss. A subsidised device strategy is risky without proven recurring revenue, customer retention and sufficient working capital. Our privacy-first, no-mandatory-cloud position also means the business must not rely on cloud subscriptions to recover a hardware subsidy.

## 6. Market validation questions

Interview home growers, plant enthusiasts, nurseries and greenhouse operators. Test:
- Which plant-care problem is painful enough to pay to solve?
- Is monitoring alone valuable, or is safe irrigation essential?
- Is three-plant capacity appropriate for the first purchase?
- Would buyers prefer an affordable base kit and separately priced expansion?
- Which measurements and alerts do customers understand and trust?
- Is local-only data storage a meaningful purchase reason?
- Would customers pay for installation, commercial reporting or advanced analytics?
- What price feels acceptable, and what would make the product feel unreliable or too cheap?

Do not treat stated interest as proof of purchase intent. Where possible, validate with deposits, pilot purchases or other real buying signals.

## 7. MVP commercial scope

For the first MVP:
- Build and validate monitoring for one pot, then three independently monitored pots.
- Keep the hardware architecture modular, but do not build all expansion modules yet.
- Do not include Raspberry Pi by default.
- Do not include automatic irrigation or nutrient dosing in the monitoring-first prototype.
- Keep core data and dashboard functionality local.
- Track actual prototype BOM and assembly effort.
- Defer subscriptions, commercial dashboards and premium analytics until customer discovery supports them.

## 8. Decision gates

- [ ] Obtain current supplier quotations for all critical BOM items.
- [ ] Build prototype BOM and repeat-production BOM separately.
- [ ] Calculate landed cost and contribution margin for direct and reseller channels.
- [ ] Validate the ₹3,000 target against real costs without compromising safety or reliability.
- [ ] Interview prospective consumer and commercial customers.
- [ ] Validate demand and willingness to pay for expansion modules.
- [ ] Validate any optional paid software/service proposition before implementation.
- [ ] Decide whether solar is included, optional or deferred based on energy tests and cost.
- [ ] Revisit the gateway decision only after measuring the ESP32 MVP's storage, processing and dashboard limitations.

## 9. Related decisions

See [confirmed product decisions](product_decisions.md) and [decision log](../planning/decisions.md).
