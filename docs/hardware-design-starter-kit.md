# RootIQ 3-Plant Starter Kit — Hardware Design Proposal

**Status:** Proposed engineering baseline — not a frozen BOM  
**Date:** 2026-12-31  
**Product target:** ₹3,000 retail target for a 3-plant starter kit  
**Expansion target:** Up to 20 independently monitored plants

## 1. Design goals

1. Monitor three pots independently from one central controller.
2. Keep the starter design modular so capacity can grow to 20 pots.
3. Prioritise measurement quality, safe electrical design and serviceability over the lowest component price.
4. Keep essential monitoring operational without cloud connectivity.
5. Make the first prototype safe for attended bench testing; do not imply it is ready for unattended watering.
6. Treat ₹3,000 as a target to validate with supplier quotes and a complete landed-cost model.

## 2. Recommended first prototype

The first prototype should be **monitoring-first**. It should not include an automatically controlled pump in the first hardware revision.

### Core controller
- ESP32 development board as the prototype controller.
- Wi-Fi for optional local-network/cloud communication.
- USB 5 V input for the first bench prototype.
- Watchdog and brownout handling enabled.
- Local buffering of readings when network access is unavailable.
- Firmware exposes a stable sensor-channel abstraction rather than hard-coding three pots.

### Per-pot sensing
- Three capacitive soil-moisture probes, one per pot.
- Probe outputs must be sampled and calibrated individually.
- Record raw readings as well as calibrated values and quality status.
- Treat moisture values as sensor-specific calibrated indices, not universal percentages of water content.
- Design connectors so a probe can be replaced without replacing the controller.

### Shared environment sensing
- One ambient temperature/relative-humidity sensor in a representative location.
- One ambient light sensor.
- These readings describe the shared environment and must not be presented as three independent per-pot measurements.
- Optional reservoir sensing is deferred until an irrigation add-on is designed.

## 3. Logical hardware topology

```text
             RootIQ controller (ESP32)
              |       |       |
          Pot 1     Pot 2    Pot 3
          moisture  moisture moisture
              |
      Shared environment sensors
       temperature / humidity / light
              |
       Local data + Wi-Fi (optional)
              |
       Mobile / web services

     Future expansion: modular sensor nodes
          3 pots -> 5 -> 10 -> 20
```

This is a logical topology. The final electrical bus, ADC, connectors and cable limits must be validated on the bench.

## 4. Expansion strategy

### Starter configuration
- Three independently assigned moisture channels.
- One shared environment sensor set.
- One controller and a common low-voltage power input.

### Expansion configuration
Use a modular sensor-node approach rather than running 20 long analogue sensor wires into the controller. A candidate design is a four-channel expansion node with local analogue measurement and a robust digital communication link to the controller.

A possible capacity plan is:
- Starter: 3 channels on the base unit.
- Expansion: add channel modules in small increments.
- Maximum target: 20 independently identified channels.

Before selecting RS-485, I²C, CAN or another bus, test cable length, noise immunity, connector cost, node addressing, hot-plug behavior and failure isolation. Do not promise hot-plug support until validated.

## 5. Power strategy

### Prototype
Use a regulated USB 5 V supply for repeatable bench testing. Measure actual current draw in idle, sampling, Wi-Fi transmission and any future actuator states.

### Product direction
Solar remains the preferred product direction, but solar should be an evaluated power subsystem rather than an unverified claim. It requires:
- A correctly matched solar panel and charge controller.
- Protected rechargeable battery with appropriate cell chemistry and certified protection.
- Low-voltage and low-battery monitoring.
- Safe charging, thermal and short-circuit protections.
- A defined autonomy target based on measured load and local sunlight conditions.
- Safe behavior when the battery is depleted or charging is unavailable.

Do not connect a solar panel or bare lithium cell directly to the ESP32 board. Use a purpose-designed, protected power-management path. Evaluate USB/DC fallback, especially for indoor or shaded locations.

## 6. Irrigation is a later add-on

Do not add pumps to the first sensor-validation prototype. A later irrigation module should be separately designed and tested with:
- A pump/valve driver suitable for the selected load, with electrical protection.
- Reservoir-low and leak interlocks.
- Measured delivery volume or a validated calibrated delivery method.
- Per-run and per-day limits, cooldown and command expiry.
- Physical master switch/manual shutoff.
- Fail-safe OFF on reset, brownout, firmware update, sensor fault or controller fault.
- Local control that does not depend on cloud connectivity.

The AI or cloud service must never directly drive a pump. It may propose a recommendation; a local deterministic safety controller must validate any permitted actuation.

## 7. Candidate component categories

| Subsystem | Prototype candidate | Selection criteria |
|---|---|---|
| Controller | ESP32 development board | Stable supply, ADC/interface options, Wi-Fi support, availability |
| Moisture | Capacitive probes ×3 | Repeatability, corrosion resistance, substrate calibration, replaceable cable |
| Ambient climate | Temperature/RH sensor | Accuracy, operating range, long-term stability |
| Light | Digital ambient light sensor | Useful dynamic range, indoor/outdoor behavior |
| Analogue measurement | External ADC or local node ADC | Resolution, noise, calibration, interface robustness |
| Power | Regulated USB 5 V | Protection, stable current, safe enclosure |
| Solar (later) | Panel + protected battery + charger | Energy budget, autonomy, thermal/electrical safety |
| Enclosure | Ventilated electronics enclosure | Moisture separation, strain relief, service access |

No exact part number is frozen here. Shortlist actual parts only after checking datasheets, supplier availability, independent test evidence and cost.

## 8. Sensor calibration and validation

For each moisture probe model and target substrate:
1. Record raw readings in air and in controlled dry-to-wet substrate states.
2. Use a repeatable reference such as gravimetric measurements to characterise moisture changes.
3. Repeat with multiple pots, packing densities and temperatures.
4. Estimate calibration curve, repeatability, hysteresis and drift.
5. Detect open-circuit, short-circuit and implausible readings.
6. Store sensor model, pot/substrate association, calibration version and date.
7. Re-test after extended immersion/splash exposure and ageing where applicable.

Do not use one universal threshold for all plants or substrates. Plant-care recommendations require context and credible sources.

## 9. Prototype acceptance criteria

The first prototype is ready for the next stage only when:
- [ ] Three probes can be read independently and consistently.
- [ ] Disconnecting one probe does not corrupt the other channels.
- [ ] Raw readings, units/scale, timestamps and quality flags are recorded.
- [ ] Calibration can be stored per sensor/pot.
- [ ] Shared temperature, humidity and light readings are distinguishable from per-pot data.
- [ ] Device continues local sampling during Wi-Fi loss.
- [ ] Reboot and brownout do not cause unsafe output activation.
- [ ] Power consumption is measured in defined operating states.
- [ ] Electronics and connectors are protected from foreseeable water exposure.
- [ ] No automatic watering is enabled in this prototype.

## 10. Cost model — do not invent prices

The ₹3,000 target is a retail target, not a component budget. Build a supplier-quoted cost model with:
- Controller and sensor components.
- ADC/interface and connectors.
- PCB, wiring and assembly.
- Enclosure and strain relief.
- Power supply and protection.
- Packaging, testing and yield allowance.
- Freight, duties, taxes and channel margin.
- Warranty, returns, support and cloud/app operating costs.

Compare at least three supplier options for critical components where practical. Show both prototype cost and estimated repeat-production cost. Do not declare the target feasible until the full model has been reviewed.

## 11. Decisions still required

- Final controller board and production MCU/module.
- Exact moisture, temperature/RH and light sensor models.
- Whether the starter kit includes a USB power adapter.
- Whether solar is included or sold as an optional add-on.
- Expansion-node electrical bus and channel count.
- Enclosure/IP target and cable/connector standard.
- Whether irrigation is a separately sold add-on and its water-delivery architecture.

## 12. Immediate engineering tasks

1. Shortlist and compare moisture sensor candidates using datasheets and repeatability tests.
2. Select the ESP32 development board for bench prototyping.
3. Build a three-channel sensor breadboard/prototype.
4. Write a calibration and logging script.
5. Measure power draw before sizing solar and battery components.
6. Obtain supplier quotes and prepare the first BOM spreadsheet.

## 13. First component shortlist — prototype candidates

This is a procurement shortlist for bench evaluation, not an approved production BOM. Marketplace listings and prices are indicative and must be rechecked before purchase.

| Function | Candidate | Initial quantity | Decision |
|---|---|---:|---|
| Main controller | ESP32 DevKitC / ESP32-WROOM development board | 1 | Candidate for first bench prototype |
| Pot moisture | Capacitive analogue probe, preferably a documented/reputable model | 3 | Buy samples from at least two suppliers and compare |
| Ambient temperature/RH | SHT31 breakout | 1 | Preferred shared ambient sensor candidate |
| Ambient light | BH1750 breakout | 1 | Candidate for shared lux measurement |
| External ADC | ADS1115 4-channel module | 0 initially | Optional test instrument/alternative if ESP32 ADC performance is inadequate |

### Why this combination

- ESP32 provides Wi-Fi and sufficient digital interfaces for the initial prototype.
- The three moisture probes are analogue, so the prototype needs three independent analogue input channels.
- SHT31 and BH1750 use I²C and can share the same I²C bus if their addresses and breakout-board voltage levels are compatible.
- Do not add an ADS1115 automatically. First test the ESP32 ADC using ADC1 channels. Add an external ADC only if measured accuracy, noise or repeatability requires it.
- On the classic ESP32, ADC2 is shared with Wi-Fi and can be unavailable while Wi-Fi is active. Prefer ADC1 for analogue moisture readings. Confirm the exact pin mapping against the selected board revision and current Espressif documentation.

### Prototype pin plan (classic ESP32 DevKitC only)

| Signal | Proposed GPIO | Notes |
|---|---:|---|
| Moisture channel 1 | GPIO32 / ADC1 | Analogue input |
| Moisture channel 2 | GPIO33 / ADC1 | Analogue input |
| Moisture channel 3 | GPIO34 / ADC1 | Input-only pin; suitable for analogue input |
| I²C SDA | GPIO21 | Shared SHT31 + BH1750 bus |
| I²C SCL | GPIO22 | Shared SHT31 + BH1750 bus |
| Future status LED | GPIO25 | Reserve; check board-specific conflicts |

This is a proposed pin map, not a wiring instruction for every ESP32 variant. Verify the selected board schematic, input voltage limits and ADC attenuation. Never apply a 5 V sensor output directly to an ESP32 GPIO. Keep analogue sensor outputs within the MCU's permitted input range.

### First purchasing approach

1. Buy one ESP32 board, one SHT31, one BH1750 and three moisture probes for a bench prototype.
2. If budget permits, buy two additional moisture probe models for comparison rather than ordering many units of an unvalidated probe.
3. Use a regulated USB supply for the bench prototype; do not buy solar/battery hardware until load measurements exist.
4. Use jumper wires/breadboard for initial bring-up, then move to screw terminals or locking connectors for repeatable tests.
5. Keep the pump, relay/MOSFET driver and water hardware out of this first procurement.

## 14. First firmware/software bring-up sequence

1. Confirm board identity, USB serial connection and firmware flashing.
2. Read each moisture probe separately and print raw ADC readings.
3. Confirm readings remain available while Wi-Fi is enabled; use ADC1 channels.
4. Read SHT31 temperature and relative humidity over I²C.
5. Read BH1750 lux over the same I²C bus.
6. Add timestamps, channel identifiers, units and quality flags to a structured serial log.
7. Disconnect each probe in turn and verify fault detection and isolation.
8. Save test runs with substrate, pot, probe model and calibration notes.
9. Only after stable local readings, add MQTT/backend telemetry.

### Engineering references

- Espressif ESP-IDF ADC documentation: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/adc/index.html
- Espressif ESP32 hardware design guidelines: https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32/schematic-checklist.html


## 15. Germany prototype sourcing plan (January 2027)

**Scope:** monitoring-only bench prototype for three pots. Prices below are indicative listing prices observed during research, not quotations or guaranteed stock. Recheck VAT, shipping, connector variants and delivery at checkout.

### Recommended first basket

| Item | Suggested source / candidate | Qty | Observed unit price | Indicative subtotal |
|---|---|---:|---:|---:|
| ESP32 NodeMCU WROOM32 development board | BerryBase, NMCU-ESP32 | 1 | €6.80 | €6.80 |
| Capacitive analogue moisture probe | BerryBase, CAP-SHYG | 3 | €2.60 | €7.80 |
| Shared temperature/RH sensor | seeed Grove SHT31 at BerryBase | 1 | €11.90 | €11.90 |
| Ambient light sensor | BerryBase GY-302 / BH1750 | 1 | €2.40 | €2.40 |
| Jumper wires | Funduino listing | 1 set | €2.22 | €2.22 |
| **Indicative base subtotal** | | | | **€31.12** |

Optional:
- ADS1115 4-channel ADC module: BerryBase listing €5.60. Do not buy initially unless ADC test results justify it.
- Breadboard, USB data cable, headers, small screw terminals and a stable USB supply: check what is already available in the lab/home; obtain separately if needed.

A higher-confidence moisture comparison sample is the DFRobot SEN0308 waterproof capacitive probe listed by Farnell Germany at €15.35 incl. VAT, but the page showed a long lead time and delivery date in the future. Treat it as a comparison candidate, not a required first-basket item. A DFRobot SEN0193 listing at BerryBase showed €5.90 but was marked unavailable when checked. Stock and lead times can change.

### Supplier links
- BerryBase ESP32 NodeMCU board: https://www.berrybase.de/esp32-nodemcu-development-board
- BerryBase sensors and modules (CAP-SHYG, BH1750, ADS1115): https://www.berrybase.de/sensoren-module/
- BerryBase seeed Grove SHT31: https://www.berrybase.de/en/sensors-modules?p=19
- Funduino jumper wire listing: https://www.funduinoshop.com/
- Farnell Germany DFRobot SEN0308: https://de.farnell.com/en-DE/dfrobot/sen0308/analogue-waterproof-soil-moisture/dp/3769915

### Buying rules
1. Order only one ESP32 board, one ambient sensor of each type, and three moisture probes for the first bench build.
2. Prefer a single supplier where practical to reduce shipping charges; BerryBase appears to cover most of the initial basket.
3. Before checkout, confirm the moisture probe is an analogue capacitive type with a documented supply/output range compatible with 3.3 V ADC measurement. Do not assume every generic probe has the same pinout or output voltage.
4. Confirm the SHT31 Grove board includes the connector/cable needed, or add the correct Grove cable.
5. Use USB power for the first tests. Do not purchase solar panels, lithium cells, chargers, pumps or relay boards yet.
6. Keep receipts, part numbers, supplier, purchase date and datasheet URL in the BOM record.

### Budget interpretation
The observed base subtotal is approximately €31.12 before shipping and any missing prototyping accessories. This is a one-off German prototype basket, not the manufacturing cost of RootIQ and not directly comparable to the ₹3,000 Indian retail target. Production BOM, assembly, taxes, distribution, warranty and support need a separate model.

### Pre-checkout checklist
- [ ] Verify current price and stock for each exact listing.
- [ ] Confirm the ESP32 board uses the classic ESP32-WROOM-32 variant if using the GPIO32/33/34 pin proposal in this document.
- [ ] Confirm the moisture probes' output never exceeds the ESP32 ADC input limit; measure with a multimeter before connecting.
- [ ] Confirm the SHT31 and BH1750 operate at 3.3 V logic and have compatible I²C addresses.
- [ ] Confirm required cables, headers and USB data cable are included or available.
- [ ] Compare total basket plus shipping across suppliers.
- [ ] Do not buy actuation or solar hardware in this first order.

