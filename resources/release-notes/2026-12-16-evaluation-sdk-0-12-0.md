# Evaluation SDK updates (0.11.3 to 0.12.0)

Source: /resources/release-notes/2026-12-16-evaluation-sdk-0-12-0

> 2026-12-16 · Improvement · Studio

*Public Preview · Python (mistralai-evaluations)*

Recent releases of the Evaluation SDK (0.11.3 through 0.12.0) add run comparison for CI gates, pass-rate statistics, live callbacks, parallel record generations, and automatic retries for failed cases during optimization.

## Key capabilities

- **Compare runs against a baseline (0.11.6+):** call `client.evaluation.compare()` for per-metric verdicts on shared records and a CI pass/fail gate (plus `large_change_not_tested` warnings in 0.12.0+ when sample size is too small to confirm a large drop).
- **Run callbacks (0.11.7+):** subclass `EvaluationCallback` to save local outputs, track progress, or log optimization candidates live.
- **Parallel generations and failed-case retries (0.11.10+ / 0.12.0+):** multiple generations of a single record now execute in parallel under `max_concurrency`, and failed cases in optimization candidates retry once automatically while preserving successful generations.
- **pass@k, pass^k, and evaluator formatting (0.11.3–0.11.4):** declare `Statistic.pass_at()` and `Statistic.pass_k()` across generations, and read evaluator `display` formats and `direction` back from `get_run()`.

## Get started

Read the guides for [Comparing runs](/studio/observability/evaluations/advanced-guides/comparing-runs), [Callbacks](/studio/observability/evaluations/advanced-guides/callbacks), and [Offline evaluations](/studio/observability/evaluations).
