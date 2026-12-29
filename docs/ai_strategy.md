# AI, data and evaluation strategy

## Sequence
1. Establish trustworthy sensing, plant profiles and deterministic care baseline.
2. Gather consented and labelled observations during supervised trials.
3. Build plant-identification baseline with unknown/abstain option.
4. Evaluate health/stress models separately across species, growth stage, lighting and devices.
5. Add predictive models only when they outperform simple interpretable baselines.
6. Keep high-impact actions behind validated rules and local safety interlocks.

## Data principles
Record source, licence, consent, capture device, timestamp, labeler, confidence and conditions. Split train/validation/test by plant and capture session to reduce leakage; preserve an untouched test set. Check image licences/terms. Avoid unnecessary faces/interior/location metadata; strip EXIF where appropriate. Define retention/deletion before collection. Synthetic data is not a substitute for field validation.

## Evaluation
Plant identification: top-1/top-k accuracy, per-class precision/recall/F1, confusion matrix, calibration, unknown detection and realistic lighting/background performance.

Health/stress: per-condition precision/recall/F1, imbalance, false-alarm rate, calibration, expert agreement and subgroup performance. Report confidence intervals where data supports it.

Operational models: compare with simple baselines; evaluate error, calibration, robustness, drift and failure cost.

## Safety boundary
Vision models produce observations/recommendations only; they do not directly drive pumps or chemical dispensers. Actuation goes through deterministic policy, user bounds and edge interlocks. Fertilizer dosing remains disabled until its own validated safety case is approved.

## Dataset governance
Maintain dataset cards, data dictionaries, label guidance, model cards, evaluation reports and lineage where licensing/privacy permits. Do not commit private images, credentials or large raw datasets.
