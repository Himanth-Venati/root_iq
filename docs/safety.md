# Product safety and hazard controls

This is an initial engineering checklist, not a formal safety certification.

## Hazards
Overwatering/underwatering; root damage; pump stuck ON; valve stuck open; siphoning, leakage or overflow; dry-run pump damage; sensor drift/disconnection/corrosion; wrong identification or care profile; network outage, clock error, replayed/duplicate command; firmware fault/update; electrical shock, short circuit, fire or water ingress.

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
- **Supervised:** user confirms each bounded watering.
- **Automatic:** enabled only after validation; local constraints always enforced.

A plant with uncertain identity, missing telemetry, sensor fault, stale data, or unresolved equipment fault must not receive automatic watering solely from model output.

Changes to actuator firmware, bounds, rules or pump hardware require regression tests and an updated hazard review. Do not weaken interlocks to make a demo work.
