# Contributing to RootIQ

## Workflow
1. Open or select an issue and clarify scope/acceptance criteria.
2. Create a focused branch: `feat/<short-name>`, `fix/<short-name>`, `docs/<short-name>`.
3. Keep changes small and typed; add tests for behavior.
4. Update docs and architecture decision records when design changes.
5. Open a pull request using the template.
6. Wait for required CI checks; resolve review feedback before merge.

## Engineering expectations
- Python: type hints, clear boundaries, formatting/linting, unit tests.
- Firmware: fail-safe defaults, bounded commands, watchdog and fault tests.
- Frontend: accessible labels, explicit units and clear error states.
- AI: record dataset provenance, split methodology, metrics, limitations and model version.
- Hardware: include wiring/BOM, power budget, calibration and test procedure.
- Never commit secrets, credentials, personal images, raw private datasets or generated build output.

## Commit style
Use conventional prefixes where practical: `feat:`, `fix:`, `docs:`, `test:`, `build:`, `ci:`, `chore:`.

## Local checks
The repository's CI currently validates Python projects when backend Python files are present. Follow the workflow and project-specific README once components are implemented.
