# Security and privacy

## Security baseline
Unique per-device credentials; MQTT authentication and per-device topic ACLs; TLS where supported; no unauthenticated public actuator endpoint; secrets in secret stores, never Git; least-privilege CI permissions; bounded device payloads/commands; command IDs, expiry and anti-replay/deduplication; evaluate signed firmware, secure boot and flash encryption for production; vulnerability disclosure channel; security logs without credentials/private image contents.

## Privacy baseline
Collect only information needed for plant care. Explain image/telemetry collection and purpose. Obtain consent before using user-provided images for model training. Provide deletion/export process before public launch. Strip image metadata unless needed. Define retention and access controls. Avoid transmitting images off-device unless needed and disclosed.

## Operational checklist
Threat-model device provisioning, MQTT, APIs, actuator commands, dashboard, update channel and physical access. Rotate credentials and revoke lost devices. Test backup/restore and deletion. Review applicable product, radio, electrical, consumer, privacy and AI-related requirements for each target market with qualified advisers before sale.
