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
