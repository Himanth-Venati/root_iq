# Security and privacy

## Security baseline
- Unique per-device credentials; never ship a shared default password.
- MQTT authentication and per-device topic ACLs.
- TLS for network transport where supported; document any local-link limitations.
- No unauthenticated public actuator endpoint.
- Store secrets in environment/secret stores, never in Git.
- Least privilege for service accounts and GitHub Actions permissions.
- Validate and bound all device payloads and commands.
- Use command IDs, expiry and anti-replay/deduplication checks.
- Signed firmware and secure boot/flash encryption should be evaluated for production devices.
- Maintain dependency updates and a vulnerability disclosure channel.
- Log security-relevant events without logging credentials or private image contents.

## Privacy baseline
- Collect only information needed for plant care.
- Explain what images and telemetry are collected and why.
- Obtain consent before using user-provided images for model training.
- Provide deletion/export process before public launch.
- Strip image metadata unless it is explicitly needed.
- Define retention periods and access controls.
- Avoid transmitting images off-device unless a feature requires it and the user is informed.

## Operational checklist
- Threat model device provisioning, MQTT, APIs, dashboard, update channel and physical access.
- Rotate credentials and revoke lost devices.
- Test backup/restore and data deletion.
- Review applicable product, radio, electrical, consumer, privacy and AI-related legal requirements for each target market with qualified advisers before sale.
