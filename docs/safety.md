# Product safety and hazard controls

Initial engineering checklist only; not a formal safety certification.

## Hazards
Overwatering/underwatering; pump stuck ON; valve stuck open; siphoning, leakage or overflow; dry-run pump damage; sensor drift/disconnection/corrosion; wrong identification/care profile; network outage, clock error, replayed/duplicate command; firmware fault/update; electrical shock, short circuit, fire or water ingress.

## Mandatory controls before automatic irrigation
- Local fail-safe OFF behavior and manual physical shutoff.
- Per-run and per-day limits, cooldown and command expiry.
- Reservoir and leak interlocks.
- Sensor plausibility checks and fault state.
- Calibrated delivery measurement.
- Safe state after reboot and firmware update.
- Event log, visible fault alert and supervised soak testing.

## Operating modes
- **Observe:** sensors only; no actuation.
- **Recommend:** explanation; user waters manually.
- **Supervised:** user confirms each bounded watering.
- **Automatic:** enabled only after validation; local constraints always enforced.

Uncertain identity, missing/stale telemetry, sensor fault, or unresolved equipment fault must inhibit automatic watering based solely on model output. Changes to actuator firmware, bounds, rules or pump hardware require regression tests and updated hazard review.
