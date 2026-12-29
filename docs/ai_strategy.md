# AI, data and evaluation strategy

## Sequence
1. Establish trustworthy sensing, plant profiles, and a deterministic care baseline.
2. Gather consented and labelled observations during supervised trials.
3. Build a plant identification baseline with a clear unknown/abstain option.
4. Evaluate health/stress models separately by species, cultivar, growth stage, lighting and device.
5. Add predictive models only where they outperform a simple, interpretable baseline.
6. Keep high-impact actions behind validated rules and local safety interlocks.

## Data principles
- Record source, licence, consent, capture device, timestamp, labeler, label confidence and applicable conditions.
- Separate training, validation and test sets by plant/individual and capture session to reduce leakage.
- Preserve an untouched test set.
- Avoid scraping images without checking licence and terms.
- Avoid collecting faces, household interiors, location metadata or other unnecessary information in plant images; strip EXIF where appropriate.
- Define retention and deletion before collecting user data.
- Never treat synthetic data as a substitute for field validation.

## Model evaluation
Plant identification: top-1/top-k accuracy, per-class precision/recall/F1, confusion matrix, calibration, unknown detection, and performance under realistic lighting/backgrounds.

Health/stress: per-condition precision/recall/F1, class imbalance analysis, false-alarm rate, calibration, expert agreement and performance across devices/species. Report confidence intervals and subgroup performance where data supports it.

Operational models: compare against simple baselines; evaluate error, calibration, robustness, drift, and failure cost.

## Safety boundary
A vision model may produce observations or recommendations; it must not directly drive a pump or chemical dispenser. Any actuation goes through deterministic policy, user-configured bounds and edge interlocks. Fertilizer dosing remains disabled until its own validated safety case is approved.

## Dataset governance
Keep dataset cards, data dictionaries, label guidelines, model cards, evaluation reports and model lineage under version control where licensing/privacy permits. Do not commit private user images, credentials, or large raw datasets.
