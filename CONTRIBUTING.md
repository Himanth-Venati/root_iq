# Contributing to RootIQ

## Workflow
1. Open/select an issue and clarify scope and acceptance criteria.
2. Create a focused branch: `feat/<short-name>`, `fix/<short-name>`, or `docs/<short-name>`.
3. Keep changes small and typed; add tests.
4. Update docs/architecture decision records when design changes.
5. Open a pull request using the template.
6. Wait for required CI checks; resolve review feedback before merge.

## Expectations
- Python: type hints, clear boundaries, formatting/linting and unit tests.
- Firmware: fail-safe defaults, bounded commands, watchdog and fault tests.
- Frontend: accessible labels, explicit units and clear error states.
- AI: record dataset provenance, split methodology, metrics, limitations and model version.
- Hardware: include wiring/BOM, power budget, calibration and test procedure.
- Never commit secrets, credentials, personal images, private datasets or generated build output.

## Commit style
Use conventional prefixes where practical: `feat:`, `fix:`, `docs:`, `test:`, `build:`, `ci:`, `chore:`.

## Local checks
CI validates repository structure and workflow syntax now. Python quality jobs become active once backend Python files or a dependency manifest are added.
