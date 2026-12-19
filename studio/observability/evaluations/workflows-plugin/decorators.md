# Decorators

Source: /studio/observability/evaluations/workflows-plugin/decorators

> Mark tasks, scorers, and callbacks as Temporal activities and set their timeout, retries, and concurrency.

Every function you pass to the plugin runs as a Temporal activity. A decorator marks the function for the plugin and sets how its activity runs: timeout, retries, and concurrency. `evaluation.run()` rejects any undecorated task, scorer, run evaluator, or metadata callback.

Use a decorator bare, or call it to override the defaults:

```python
from datetime import timedelta

from mistralai.workflows.plugins.evaluations import evaluation
from mistralai.workflows.plugins.evaluations.types import Score, ScorerContext, TaskContext

@evaluation.task(execution_timeout=timedelta(minutes=30), max_concurrency=10)
async def slow_task(ctx: TaskContext) -> str: ...

@evaluation.scorer
async def accuracy(ctx: ScorerContext) -> Score: ...
```

### @evaluation.task

Marks the function that produces an output for each record. It receives a [`TaskContext`](/studio/observability/evaluations/advanced-guides/context-objects#taskcontext).

| Parameter | Default | Description |
|-----------|---------|-------------|
| `execution_timeout` | 2 minutes | Maximum time for one execution |
| `retry_policy_max_attempts` | `2` | Maximum attempts on failure |
| `max_concurrency` | `5` | Maximum task executions running at once |

With [multiple generations](/studio/observability/evaluations/advanced-guides/num-generations), `max_concurrency` is a total budget across records and generations: more generations per record means fewer records in flight, not more calls at once.

### @evaluation.scorer

Marks a scorer passed to an `Evaluator`. It receives a [`ScorerContext`](/studio/observability/evaluations/advanced-guides/context-objects#scorercontext) and returns a `Score` or a number.

| Parameter | Default | Description |
|-----------|---------|-------------|
| `execution_timeout` | 1 minute | Maximum time for one execution |
| `retry_policy_max_attempts` | `2` | Maximum attempts on failure |
| `max_concurrency` | `5` | Maximum scorers running at once for each record |

When a run has several evaluators, the lowest `max_concurrency` among their scorers applies. A scorer that still fails after its retries records an error score for that record; the run continues.

#### Several evaluators from one scorer

An LLM judge often grades several criteria in one answer. Declare them in an `EvaluatorGroup`: its scorer runs as **one activity per generation** and returns a score per evaluator, keyed by name. Each criterion is still a regular evaluator in Studio, with its own column, statistics, and goal. Requires plugin **0.9.0+**.

```python
from mistralai.workflows.plugins.evaluations import evaluation
from mistralai.workflows.plugins.evaluations.types import Evaluator, EvaluatorGroup, Goal, Score, ScorerContext

@evaluation.scorer
async def quality_judge(ctx: ScorerContext) -> dict[str, Score]:
    judgment = await grade(ctx.input_record, ctx.output)  # your LLM judge call
    return {
        "correctness": Score(value=judgment.correctness, rationale=judgment.comment),
        "completeness": Score(value=judgment.completeness, rationale=judgment.comment),
    }

evaluators = [
    EvaluatorGroup(
        name="quality_judge",
        scorer=quality_judge,
        evaluators=[
            Evaluator(name="correctness", goal=Goal.gte(4), min_value=0, max_value=5),
            Evaluator(name="completeness", min_value=0, max_value=5),
        ],
    ),
]
```

The evaluators of a group have no scorer of their own, and `num_scores` is set on the group. If the scorer fails or doesn't return a dict, every evaluator of the group gets an error score. A missing key gives that evaluator an error score. A key that matches no evaluator is ignored, with a warning. `run()`, `rescore()`, `score()`, and `optimize()` accept groups in `evaluators`. See [Several criteria in one judge call](/studio/observability/evaluations/evaluators#several-criteria-in-one-judge-call) for the SDK guide.

### @evaluation.run_scorer

Marks a scorer passed to a `RunEvaluator`. It runs once, after all records complete, and receives a [`RunEvaluatorContext`](/studio/observability/evaluations/advanced-guides/context-objects#runevaluatorcontext).

| Parameter | Default | Description |
|-----------|---------|-------------|
| `execution_timeout` | 1 minute | Maximum time for one execution |
| `retry_policy_max_attempts` | `2` | Maximum attempts on failure |

When results are uploaded to Studio, reading the records back adds up to 10 minutes to this timeout. See [Run evaluators](/studio/observability/evaluations/workflows-plugin#run-evaluators).

### Metadata callbacks

Metadata callbacks store information derived from task outputs or scores on the records and the run in Studio.

`@evaluation.record_metadata` runs once per record, after its task and scorers. It receives a [`RecordMetadataContext`](/studio/observability/evaluations/advanced-guides/context-objects#recordmetadatacontext), and the returned dict is stored on the record's metadata. Pass it to `record_metadata`:

```python
from mistralai.workflows.plugins.evaluations.types import RecordMetadataContext

@evaluation.record_metadata
async def output_length(ctx: RecordMetadataContext) -> dict:
    return {"output_len": len(str(ctx.record.generations[0].output))}

result = await evaluation.run(..., record_metadata=output_length)
```

`@evaluation.run_metadata` runs once, after the whole run. It receives a [`RunMetadataContext`](/studio/observability/evaluations/advanced-guides/context-objects#runmetadatacontext), and the returned dict is added to the run's metadata. Pass it to `metadata` instead of a static dict:

```python
from mistralai.workflows.plugins.evaluations.types import RunMetadataContext

@evaluation.run_metadata
async def record_count(ctx: RunMetadataContext) -> dict:
    return {"num_records": len(ctx.records)}

result = await evaluation.run(..., metadata=record_count)
```

Both callbacks accept `execution_timeout` (default 1 minute) and `retry_policy_max_attempts` (default `2`). `@evaluation.record_metadata` also accepts `max_concurrency` (default `5`).

### @evaluation.mutator

Marks a custom mutator that replaces the optimizer's default reflective mutator. See [Custom mutators](/studio/observability/evaluations/workflows-plugin/optimization#custom-mutators).

| Parameter | Default | Description |
|-----------|---------|-------------|
| `execution_timeout` | 2 minutes | Maximum time for one mutation |
| `retry_policy_max_attempts` | `2` | Maximum attempts on failure |
