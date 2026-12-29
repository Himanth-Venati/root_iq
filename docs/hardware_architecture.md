# Hardware and edge architecture

## Prototype
Start with one independently controlled pot. Expand to 5–20 only after measurement and actuation are repeatable. Each pot needs independent sensing/control or an explicitly justified irrigation zone.

## Candidate components (not a final BOM)
ESP32 board; capacitive soil-moisture sensor validated for substrate; air temperature/relative humidity sensor; light sensor; reservoir-level sensor; low-voltage pump and tubing; check valve/manifold; flow measurement or calibrated delivery test; protected MOSFET/driver; separate pump/logic power; physical master switch and manual shutoff; leak sensor/tray where useful.

Verify repeatability, corrosion, safe voltage/current, availability, enclosure and calibration drift. Do not select on price alone.

## Safety design
- Default actuator OFF on boot, reset, watchdog, brownout, invalid config, sensor fault or loss of control heartbeat.
- Enforce local maximum continuous runtime, daily volume, and cooldown.
- Low reservoir and leak conditions inhibit/stop pumping.
- Manual stop overrides software requests.
- Commands carry unique IDs, expiry, allowed actuator and bounded duration/volume.
- Pump disabled during firmware update/self-test.
- Record requested and measured delivery; mismatch becomes a fault.
- Protect/fuse pump power and use suitable enclosure.
- Review electrical safety before leaving any prototype unattended.

## Sensor validation
For each sensor model/substrate, record raw readings across dry-to-wet conditions, compare with repeatable reference, repeat across pots/packing density/temperature, estimate calibration curve/repeatability/hysteresis/drift, define invalid states, and version calibration metadata.

A raw soil sensor percentage is not universal soil-water percentage. Use context-specific calibration.

## Expansion
For commercial installation evaluate zone flow/pressure, pipe length, fault isolation, serviceability, ingress protection and maintenance. Obtain qualified review for mains-powered installations.
