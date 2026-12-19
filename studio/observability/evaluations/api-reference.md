# API reference

Reference for the Evaluation SDK's core types and the main `evaluation.run()` entry point. For the method-level reference of the advanced operations, see [Retry failed records](/studio/observability/evaluations/advanced-guides/retry-failed-records), [Rescore persisted runs](/studio/observability/evaluations/advanced-guides/rescoring), and [Optimize prompts and parameters](/studio/observability/evaluations/optimization). For size limits and API errors, see [Limits](/studio/observability/evaluations/limits).

## evaluation.run()

The main entry point for running evaluations.

```python
run = await client.evaluation.run(
    dataset=...,
    task=...,
    evaluators=...,
    # optional parameters below
)
```

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `dataset` | `Sequence[Mapping[str, Any]] \| Dataset` | **required** | Inline input records, or a [Studio dataset](#dataset) (max 10,000 records per run). |
| `task` | `TaskFunction` | **required** | Async or sync function `(ctx: TaskContext) -> output`. |
| `evaluators` | `list[Evaluator]` | **required** | Per-record evaluators. |
| `run_evaluators` | `list[RunEvaluator]` | `[]` | Run-level evaluators (executed after all records). |
| `project` | `Project` | `None` | Project to save to (created if it doesn't exist and is selected by name). A run with an `evaluation` but no `project` is saved under a project named "Default project". |
| `evaluation` | `Evaluation` | `None` | Evaluation to save to (created if it doesn't exist and is selected by name). Without it, the run stays local and isn't saved. |
| `name` | `str` | `None` | Run name. |
| `description` | `str` | `None` | Run description. |
| `metadata` | `dict \| RunMetadataFunction` | `None` | Static key-value metadata, or a callback that receives a [`RunMetadataContext`](/studio/observability/evaluations/advanced-guides/context-objects#runmetadatacontext) after the run and returns a dict to merge. |
| `record_metadata` | `RecordMetadataFunction` | `None` | Callback run once per record, after its task and scorers. It receives a [`RecordMetadataContext`](/studio/observability/evaluations/advanced-guides/context-objects#recordmetadatacontext), and its returned dict is stored on the record's metadata. |
| `tags` | `list[str]` | `[]` | Tags for filtering in Studio. |
| `num_generations` | `int` | `1` | Number of task executions per input record. |
| `local` | `bool` | `False` | If `True`, skip upload to Studio. |
| `system` | `System` | `None` | System config passed to the task and scorers via context objects. |
| `upload_batch_size` | `int` | `10` | Number of records to buffer before each streaming upload (at least 1). A single upload request never carries more than 500 records: the SDK splits larger buffers. |
| `max_concurrency` | `int` | `10` | Maximum concurrent record processing. |

It returns an `EvaluationRun`:

| Field | Type | Description |
|-------|------|-------------|
| `output_records` | `list[EvaluationRunRecord]` | All processed records, with their generations and scores. |
| `failed_record_count` | `int` | Records whose task or a score failed, out of `len(output_records)` (0.10.0+). What failed is not in `statistics`; [`retry_failed_records()`](/studio/observability/evaluations/advanced-guides/retry-failed-records) runs these records again. |
| `statistics` | `dict[str, EvaluatorStatistics]` | Per-evaluator aggregate statistics, without failed generations and scores. |
| `run_scores` | `dict[str, Score]` | Run-level evaluator results, keyed by run evaluator name. Each entry is a `Score` (`value`, `rationale`, `metadata`) with two more fields: `status` (`"success"` or `"error"`) and `error`. |
| `run_id` | `str \| None` | ID of the run in Studio. `None` for a local run. |
| `run_url` | `str \| None` | Link to the run in Studio. `None` for a local run. |
| `status` | `str \| None` | Run lifecycle status: `"pending"`, `"running"`, `"completed"`, `"failed"`, or `"cancelled"`. |

`run()` marks the run `"running"` while it executes, then `"completed"`. If the run raises, it's marked `"failed"`; if it's interrupted, `"cancelled"`. While the run executes, the SDK sends a heartbeat to Studio, so a run whose process dies is marked `"cancelled"` instead of staying in progress.

| Method | Description |
|--------|-------------|
| `run.show(mode, level)` | Print results (returns nothing). `mode`: `"text"` (default), `"json"`. `level`: `"run"` (default), `"records"`, `"generations"`, `"scores"`. |

## Project

A project groups related evaluations together. Think of it as a folder — for example, "Chatbot QA" or "RAG Pipeline".

```python
Project(name="My Project")       # create or get by name
Project(slug="my-project")       # get by slug
```

At least one of `name` or `slug` must be provided. A project selected by name is created if it doesn't exist; a project selected by slug must already exist.

## Dataset

Selects a Studio dataset by slug or UUID. The SDK fetches its records before the run starts. See [Use a Studio dataset](/studio/observability/evaluations/datasets#studio-datasets).

```python
from mistralai.evaluations import Dataset

Dataset(slug="customer-support-golden-set")
Dataset(id="018f879d-20cd-7e9f-a1bc-2f4f08b6f170")
```

Exactly one of `id` and `slug` must be provided, and `id` must be a valid UUID. The dataset must already exist: selecting it by slug never creates it.

## Evaluation

An evaluation is a named test you run repeatedly over time — for example, "Accuracy on French prompts". Each call to `evaluation.run()` creates a new **run** under it, so you can track how scores evolve across runs.

```python
Evaluation(name="My Eval")       # create or get by name
Evaluation(slug="my-eval")       # get by slug
```

At least one of `name` or `slug` must be provided. An evaluation selected by name is created under the given project if it doesn't exist; an evaluation selected by slug must already exist.

## Evaluator

An evaluator defines how to score each individual record. It pairs a name with a scorer function that receives a `ScorerContext` and returns a score.

```python
Evaluator(
    name="accuracy",
    scorer=my_scorer,
    description="Optional description",
    tags=["tag1"],
    num_scores=1,
    goal=Goal.gte(0.8),
)
```

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `name` | `str` | **required** | Unique evaluator name. |
| `scorer` | `ScoreFunction` | **required** | `(ctx: ScorerContext) -> value` or `Score`. |
| `description` | `str` | `None` | Description shown in Studio on hover. |
| `tags` | `list[str]` | `[]` | Tags. |
| `num_scores` | `int` | `1` | Number of scoring passes per generation (results averaged — useful for noisy LLM judges). |
| `goal` | `GoalSpec` | `None` | Per-generation pass/fail goal (for example, `Goal.gte(0.8)`). |
| `direction` | `"maximize"` \| `"minimize"` | `None` | Which way is better. Inferred from the goal when unset. |
| `min_value` / `max_value` | `float` | `None` | Min-max normalization window (set both or neither). |
| `weight` | `float` | `1.0` | Optimization pressure; `0` makes the metric a pure constraint. |
| `statistics` | `list[StatisticSpec]` | `None` | Which run-level statistics to expose. See [Configure statistics](/studio/observability/evaluations/statistics). |
| `aggregate_goal` | `GoalSpec` | `None` | Deprecated — prefer a statistic-level goal. Run-level goal evaluated against the average score. |

A scorer can return:

- `int` or `float` — numeric score (statistics: avg, min, max, std, count).
- `str` or `bool` — categorical score (statistics: frequencies and mode, when `statistics` is omitted).
- `Score(value=..., rationale=..., metadata=...)` — rich score with an explanation and extra data.

## RunEvaluator

A run evaluator operates on the **full set of results** after all records have been processed. Use it for aggregate metrics that can't be expressed per-record — like F1 score, global pass/fail gates, or cross-record analysis.

```python
RunEvaluator(
    name="accuracy_gate",
    scorer=my_run_scorer,
)
```

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `name` | `str` | **required** | Unique name. |
| `scorer` | `RunEvaluatorFunction` | **required** | `(ctx: RunEvaluatorContext) -> value` or `Score`. |
| `description` | `str` | `None` | Description. |
| `tags` | `list[str]` | `[]` | Tags. |
| `goal` | `GoalSpec` | `None` | Pass/fail goal for the run-level score (for example, `Goal.gte(0.85)`). |
| `direction` | `"maximize" \| "minimize"` | `None` | Which way is better. Inferred from the goal when unset. |
| `min_value` / `max_value` | `float` | `None` | Display and normalization window. Set both or neither. |

The scorer receives a `RunEvaluatorContext` with access to all records, their scores, aggregate statistics, and system config. See the [run evaluators guide](/studio/observability/evaluations/advanced-guides/run-evaluators) for examples.

## Goal

Factory for creating goal specifications. See [Set goals](/studio/observability/evaluations/goals) for the full guide.

```python
from mistralai.evaluations import Goal

Goal.gte(0.8)             # gate: score >= 0.8
Goal.lte(0.1)             # gate: score <= 0.1
Goal.between(0.2, 0.8)    # gate: 0.2 <= score <= 0.8
```

A `Goal` is only a gate. To declare which way is better, set `direction="maximize"` / `"minimize"` on the evaluator (it is also inferred from a `gte`/`lte` goal).

## System

A system captures the configuration that drives your task — model name, temperature, system prompt, and so on. Storing these as params (instead of hardcoding them) makes them visible in Studio so you can compare runs across different configs. See [Configure system params](/studio/observability/evaluations/system-params) for details.

```python
from mistralai.evaluations import System

system = System(name="small-t0", params={"model": "mistral-small-latest", "temperature": 0})
```

When `system` is provided, it is available via `ctx.system` in tasks and scorers:

```python
async def task(ctx: TaskContext) -> str:
    response = await client.chat.complete_async(
        model=str(ctx.system.params["model"]),
        temperature=float(ctx.system.params["temperature"]),
        messages=[{"role": "user", "content": ctx.input_record["prompt"]}],
    )
    return str(response.choices[0].message.content)
```

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `name` | `str` | **required** | System name (shown in Studio). |
| `params` | `dict[str, str \| int \| float \| bool]` | **required** | Flat key-value config passed to the task. Lists and dicts are rejected: serialize structured config, such as tool definitions, to a JSON string. |

See [Use context objects](/studio/observability/evaluations/advanced-guides/context-objects) for the full context reference.
