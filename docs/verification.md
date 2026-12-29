# Verification and validation plan

## Test layers
- Unit tests: validation, rules, bounds, calibration transforms, state transitions.
- Integration tests: API/database, MQTT payload processing, idempotency.
- Hardware-in-loop: boot, reset, brownout, sensor disconnect, pump driver failure, stuck relay, network loss.
- Environmental tests: temperature, humidity, sensor drift, splash/water ingress as applicable.
- Field trials: controlled comparison with documented manual care.
- Security tests: authentication, topic ACLs, replay, expired commands, secret exposure, dependency scanning.

## Minimum irrigation test matrix
| Scenario | Expected behavior |
|---|---|
| Boot/reboot | Actuator remains OFF |
| Sensor missing/implausible | Inhibit automatic watering |
| Reservoir low | Pump inhibited and alert created |
| Leak detected | Pump stops and latches fault |
| Command expired/replayed | Reject command |
| Maximum runtime reached | Stop locally |
| Daily volume limit reached | Reject further watering |
| Backend/MQTT unavailable | No unsafe actuation; local stop works |
| Manual stop pressed | Immediate stop; automation remains inhibited until deliberate reset |
| Firmware update | Actuator disabled throughout |

## Release gates
- Tests pass on supported Python versions.
- Static checks and dependency audit pass.
- Firmware artifacts are versioned and reproducible before firmware releases are enabled.
- No secrets or personal plant images in build artifacts.
- Release notes identify changes, known issues and any hardware compatibility changes.
