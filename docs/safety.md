# Product safety and hazard controls

This document is an initial engineering checklist, not a formal safety certification.

## Main hazards
- Overwatering, underwatering, root damage or plant loss.
- Pump stuck ON, valve stuck open, siphoning, leakage or reservoir overflow.
- Dry-run pump damage and overheating.
- Sensor drift, disconnection, corrosion or implausible readings.
- Wrong plant identification or inappropriate care profile.
- Network outage, clock error, replayed/stale command or duplicate execution.
- Firmware bug or unsafe update.
- Electrical shock, short circuit, fire or water ingress.

## Mandatory controls before automatic irrigation
- Local fail-safe OFF behavior.
- Manual physical shutoff and app stop.
- Per-run and per-day limits.
- Cooldown and command expiry.
- Reservoir and leak interlocks.
- Sensor plausibility checks and fault state.
- Calibrated delivery measurement.
- Safe state after reboot and firmware update.
- Event log and visible fault alert.
- Supervised soak testing before unattended use.

## Operating modes
- **Observe:** sensors only; no actuation.
- **Recommend:** generate explanation; user waters manually.
- **Supervised:** user confirms each watering; bounded run.
- **Automatic:** enabled only after validation; local constraints always enforced.

A plant with uncertain identity, missing telemetry, sensor fault, stale data, or unresolved equipment fault must not receive automatic watering based solely on a model output.

## Change control
Changes to actuator firmware, bounds, rules or pump hardware require regression tests and an updated hazard review. Do not weaken interlocks to make a demo work.
