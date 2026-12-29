# Hardware and edge architecture

## Prototype scope
Start with one independently controlled pot and expand to 5–20 only after measurement and actuation are repeatable. A shared reservoir may be practical, but each pot needs a validated delivery method and either an independent sensor/control channel or an explicitly justified zone.

## Candidate components (not a final BOM)
- ESP32 development board.
- Capacitive soil-moisture sensor(s), selected for substrate compatibility and tested against gravimetric measurements.
- Air temperature/relative humidity sensor.
- Ambient light sensor.
- Reservoir level sensor.
- Peristaltic pump or suitable low-voltage pump, tubing, check valve and distribution manifold.
- Flow measurement or calibrated delivery test.
- MOSFET/driver with appropriate protection; separate power design for pump and logic.
- Physical master power switch and manual shutoff.
- Leak tray/sensor where applicable.

Do not choose components on price alone. Verify operating range, repeatability, corrosion behavior, safe voltage/current, availability, enclosure and calibration drift.

## Safety design
- Default actuator state is OFF on boot, reset, watchdog event, brownout, invalid configuration, sensor fault, or loss of control heartbeat.
- Hard maximum continuous run time and maximum daily volume are enforced locally.
- Cooldown and minimum interval between watering events.
- Reservoir-low and leak conditions inhibit pumping.
- Manual stop must override all software requests.
- No pump operation during firmware update or self-test.
- Commands carry unique IDs, expiry, allowed actuator, and bounded duration/volume.
- Record requested and measured delivery; treat mismatch as a fault.
- Separate and protect pump power; use suitable fusing and enclosure.
- Review electrical safety before leaving any prototype unattended.

## Sensor validation
For each sensor model and substrate:
1. Record raw readings across dry-to-wet conditions.
2. Compare against a repeatable reference method.
3. Repeat across multiple pots, packing densities and temperatures.
4. Estimate calibration curve, repeatability, hysteresis and drift.
5. Define invalid/out-of-range states.
6. Store calibration metadata and version.

A raw soil sensor percentage is not a universal soil-water percentage. Use calibrated, context-specific thresholds or a more appropriate substrate model.

## Expansion
Prefer per-pot control at low counts. For commercial installations, evaluate zone flow, pressure, pipe lengths, fault isolation, serviceability, ingress protection and maintenance. Obtain qualified review for mains-powered installations.
