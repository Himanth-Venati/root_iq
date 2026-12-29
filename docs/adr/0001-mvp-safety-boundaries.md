# ADR 0001: MVP safety boundaries

- Status: Accepted
- Date: 2026-12-29

## Context
RootIQ may eventually control pumps and nutrient delivery. A recommendation/model output can be wrong, stale or based on faulty sensors.

## Decision
Begin with observation and recommendations. Irrigation automation, when introduced, is bounded by deterministic local interlocks, physical stop controls, expiry, run/volume limits and fault handling. Fertilizer dosing is out of MVP and requires a separate validated safety case.

## Consequences
- The product roadmap is slower than a demo directly connecting a model to a pump.
- Safety behavior can be tested independently of cloud/model services.
- Every actuation becomes auditable.
