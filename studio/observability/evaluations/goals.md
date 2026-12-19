# Set goals

Source: /studio/observability/evaluations/goals

> Set pass/fail goals on evaluator scores and see PASS or FAIL verdicts in the terminal and in Studio.

Goals let you define pass/fail criteria on evaluator scores. When a goal is set, the SDK displays `PASS` or `FAIL` verdicts in the terminal output alongside each score.

A goal is a pure pass/fail **gate**. Which way is *better* (and how scores are normalized) is metric semantics you set on the `Evaluator` itself — see [Direction and normalization](#direction-and-normalization) below.

### Goal types

| Method | Meaning |
|--------|---------|
| `Goal.gte(0.8)` | Score must be `>= 0.8` |
| `Goal.lte(0.1)` | Score must be `<= 0.1` |
| `Goal.between(0.2, 0.8)` | Score must be in `[0.2, 0.8]` |

All goal methods accept an optional `metric` parameter, which names the number the goal checks:

- On an `Evaluator`, it's a statistic (`"avg"`, `"min"`, `"max"`, or `"std"`) instead of the default average. Another value fails when the `Evaluator` is built.
- On a `RunEvaluator`, it's the name of one of the [metrics](/studio/observability/evaluations/advanced-guides/run-evaluators#several-metrics-in-one-run-evaluator) its score returns, instead of its value.

### Basic usage

```python
from mistralai.evaluations import Evaluator, Goal

Evaluator(
    name="accuracy",
    description="1 if the expected answer appears in the output.",
    scorer=accuracy_scorer,
    goal=Goal.gte(0.8),
)
```

### Minimum coverage

Requires SDK **0.11.4+**.

A statistic only sees the scores that succeeded. When the task fails on a record (a timeout, a 504) or the
scorer raises (an expired judge key), that record has no score, and the statistic is computed without it:
4 records, 2 task errors and 2 perfect scores give `avg = 1.0`. `min_coverage` makes the goal fail when too
few of the expected scores succeeded:

```python
Evaluator(
    name="exact",
    scorer=exact_match,
    statistics=[Statistic.avg(goal=Goal.gte(0.8, min_coverage=0.95))],
)
```

Coverage is successful scores / expected scores, where expected is records × `num_generations` × the
evaluator's `num_scores`. Below `min_coverage` (between 0 and 1) the goal fails even when its value meets the
target, and `run.show()` says why:

```
exact: expect avg >= 0.8 → avg=1 → FAIL (coverage 50% < 95%)
```

The goal result carries both numbers (`coverage`, `min_coverage`), so a CI script can tell a coverage failure
from a value failure. `retry_failed_records()` runs the failed records again and raises the coverage. Without
`min_coverage` (the default) nothing changes. It works on every per-record goal (`goal`, `aggregate_goal`, a
statistic-level goal); a `RunEvaluator` goal rejects it. See
[Coverage counters](/studio/observability/evaluations/statistics#coverage-counters) for why scores are missing.

### Per-generation and aggregate goals

Evaluators support two goal levels:

- `goal`: evaluated against each individual generation score.
- A goal on a [statistic](/studio/observability/evaluations/statistics#statistic-level-goals): evaluated against that run-level statistic, such as the average across all generations and records.

```python
from mistralai.evaluations import Evaluator, Goal, Statistic

Evaluator(
    name="accuracy",
    description="1 if the expected answer appears in the output.",
    scorer=accuracy_scorer,
    goal=Goal.gte(0.7),                              # each generation must score >= 0.7
    statistics=[Statistic.avg(goal=Goal.gte(0.9))],  # overall average must be >= 0.9
)
```

> **Info:**
>
> The `aggregate_goal` parameter is deprecated. Attach the goal to a declared `Statistic` instead, as above. Declaring `statistics` makes the list authoritative: the evaluator exposes only the statistics you list.

When you call `run.show()`:
- **Run level**: shows whether each statistic-level goal passes. When you don't declare `statistics`, it falls back to `goal` on the average.
- **Record level** (with `num_generations > 1`): shows how many generations passed the `goal` (for example, "2/3 generations passed"), with the statistic-level verdict when applicable.
- **Generation level**: shows `PASS`/`FAIL` for each individual score against `goal`.

### Goals on run evaluators

[Run evaluators](/studio/observability/evaluations/advanced-guides/run-evaluators) also support goals:

```python
from mistralai.evaluations import RunEvaluator, Goal

RunEvaluator(
    name="f1",
    description="Harmonic mean of precision and recall across all records.",
    scorer=f1_scorer,
    goal=Goal.gte(0.85),
)
```

A run evaluator takes one goal or a list, all of which must pass. `metric=` targets one of the metrics its score returns, and a goal on a metric the score doesn't return fails:

```python
RunEvaluator(
    name="f1",
    scorer=f1_scorer,  # Score(value=f1, metrics={"precision": p, "recall": r})
    goal=[Goal.gte(0.80), Goal.gte(0.75, metric="recall")],
)
```

See [Several metrics in one run evaluator](/studio/observability/evaluations/advanced-guides/run-evaluators#several-metrics-in-one-run-evaluator).

> **Warning:**
>
> From SDK **0.11.0**, a run evaluator goal's `metric` names a score metric. A run evaluator has no statistics, so `Goal.gte(0.8, metric="avg")` on it used to be ignored and checked the score's value. It now checks a metric named `avg`, and fails when the scorer doesn't return one. The SDK warns when a run evaluator goal uses `"avg"`, `"min"`, `"max"`, or `"std"`. Drop `metric=`:
>
> ```python
> # Before
> RunEvaluator(name="f1", scorer=f1_scorer, goal=Goal.gte(0.8, metric="avg"))
>
> # After
> RunEvaluator(name="f1", scorer=f1_scorer, goal=Goal.gte(0.8))
> ```

### Direction and normalization

A goal only gates pass/fail. To express which way is better and the scale a metric lives on, set these fields on the `Evaluator`:

| Field | Type | Description |
|-------|------|-------------|
| `direction` | `"maximize"` \| `"minimize"` | Which way is better. Inferred from the goal when unset (`gte` → `maximize`, `lte` → `minimize`). With neither, the metric has no direction: Studio shows its changes between runs without coloring them better or worse, and the optimizer maximizes it (SDK **0.11.3+**; before, it defaulted to `maximize`). |
| `min_value` / `max_value` | `float` | Min-max normalization window. Set both or neither; `min_value` must be `< max_value`. |
| `weight` | `float` | Optimization pressure (default `1.0`). Set `weight=0` to make the metric a pure constraint: its goal still gates, but it is excluded from the [optimization](/studio/observability/evaluations/optimization) objective. |

```python
Evaluator(
    name="latency_ms",
    description="End-to-end response time in milliseconds.",
    scorer=latency_scorer,
    goal=Goal.lte(1000),     # gate + infers direction="minimize"
    min_value=200,
    max_value=2000,          # 850 ms normalizes to ~0.64 (lower is better)
)

Evaluator(
    name="accuracy",
    description="1 if the expected answer appears in the output.",
    scorer=accuracy_scorer,
    direction="maximize",    # no goal to infer it from; window defaults to [0, 1]
)
```

### Full example

```python
import asyncio
import os

from mistralai.evaluations import (
    Evaluation, Evaluator, Goal, Mistral, Project,
    RunEvaluator, RunEvaluatorContext, ScorerContext, Statistic, System, TaskContext,
)

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

dataset = [
    {"prompt": "What is 2+2?", "expected": "4"},
    {"prompt": "Capital of France?", "expected": "Paris"},
    {"prompt": "Largest planet?", "expected": "Jupiter"},
]

async def task(ctx: TaskContext) -> str:
    r = await client.chat.complete_async(
        model=str(ctx.system.params["model"]),
        messages=[{"role": "user", "content": ctx.input_record["prompt"]}],
    )
    return str(r.choices[0].message.content)

def accuracy_scorer(ctx: ScorerContext) -> int:
    return 1 if ctx.input_record["expected"].lower() in str(ctx.output).lower() else 0

def accuracy_gate(ctx: RunEvaluatorContext):
    return ctx.statistics["accuracy"].avg

async def main():
    run = await client.evaluation.run(
        project=Project(name="QA Pipeline"),
        evaluation=Evaluation(name="Accuracy with Goals"),
        system=System(name="mistral-small", params={"model": "mistral-small-latest"}),
        dataset=dataset,
        task=task,
        evaluators=[
            Evaluator(
                name="accuracy",
                description="1 if the expected answer appears in the output.",
                scorer=accuracy_scorer,
                goal=Goal.gte(0.8),
                statistics=[Statistic.avg(goal=Goal.gte(0.9))],
            ),
        ],
        run_evaluators=[
            RunEvaluator(
                name="accuracy_avg",
                description="Average accuracy across all records.",
                scorer=accuracy_gate,
                goal=Goal.gte(0.85),
            ),
        ],
        num_generations=3,
    )
    run.show(level="generations")

asyncio.run(main())
```
