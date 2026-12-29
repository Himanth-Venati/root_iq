# Contributing to RootIQ

1. Open/select an issue and clarify scope and acceptance criteria.
2. Create a focused branch: `feat/<short-name>`, `fix/<short-name>`, or `docs/<short-name>`.
3. Keep changes small and typed; add tests.
4. Update docs/ADRs when design changes.
5. Open a pull request using the template.
6. Wait for required CI checks; resolve review feedback.

Python: type hints, clear boundaries, formatting/linting and tests. Firmware: fail-safe defaults, bounded commands, watchdog and fault tests. Frontend: accessible labels, explicit units and clear error states. AI: dataset provenance, split methodology, metrics, limitations and model version. Hardware: wiring/BOM, power budget, calibration and test procedure.

Never commit secrets, credentials, personal images, private datasets or generated build output. Use conventional commit prefixes: `feat:`, `fix:`, `docs:`, `test:`, `build:`, `ci:`, `chore:`.
