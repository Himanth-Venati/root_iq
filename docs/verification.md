# Verification and validation plan

## Test layers
- Unit: validation, rules, bounds, calibration transforms and state transitions.
- Integration: API/database, MQTT payload processing and idempotency.
- Hardware-in-loop: boot, reset, brownout, sensor disconnect, pump driver failure, stuck relay and network loss.
- Environmental: temperature, humidity, sensor drift and water ingress as applicable.
- Field trials: controlled comparison with documented manual care.
- Security: authentication, topic ACLs, replay, expired commands, secret exposure and dependency scanning.

## Minimum irrigation test matrix

| Scenario | Expected behavior |
|---|---|
| Boot/reboot | Actuator remains OFF |
| Sensor missing/implausible | Inhibit automatic watering |
| Reservoir low | Pump inhibited and alert created |
| Leak detected | Pump stops and fault is latched |
| Command expired/replayed | Reject command |
| Maximum runtime reached | Stop locally |
| Daily volume limit reached | Reject further watering |
| Backend/MQTT unavailable | No unsafe actuation; local stop works |
| Manual stop pressed | Immediate stop; automation remains inhibited until deliberate reset |
| Firmware update | Actuator disabled throughout |

## Release gates
Tests pass on supported Python versions; static checks/dependency audit pass; firmware artifacts are versioned/reproducible before firmware releases are enabled; no secrets/private images in artifacts; notes identify changes, known issues and hardware compatibility.
