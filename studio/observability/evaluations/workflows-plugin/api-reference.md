# Workflow evaluation plugin API reference

Source: /studio/observability/evaluations/workflows-plugin/api-reference

> Reference for evaluation.run(), its result, and the imports of the workflows evaluation plugin.

Reference for `evaluation.run()`, its result, and the plugin's imports. The plugin reuses the SDK types: see the [SDK API reference](/studio/observability/evaluations/api-reference) for `Project`, `Evaluation`, `Evaluator`, `RunEvaluator`, `Goal`, and `System`. For the other methods, see [Decorators](/studio/observability/evaluations/workflows-plugin/decorators), [Optimization](/studio/observability/evaluations/workflows-plugin/optimization), [Rescoring](/studio/observability/evaluations/workflows-plugin/rescoring), [Comparing runs](/studio/observability/evaluations/workflows-plugin/comparing-runs), and [Building blocks](/studio/observability/evaluations/workflows-plugin/building-blocks).

### evaluation.run()

Runs an evaluation from a workflow. Call it from a `@workflow.entrypoint`.

```python
from mistralai.workflows.plugins.evaluations import evaluation

result = await evaluation.run(
    dataset=...,
    task=...,
    evaluators=...,
    # optional parameters below
)
```

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `dataset` | `Sequence[Mapping[str, Any]] \| Dataset` | **required** | Inline input records, or a Studio dataset selected with `Dataset(id=...)` or `Dataset(slug=...)` (0.6.3+). Up to 10,000 records for a Studio dataset; inline lists are bounded by payload size. See [Datasets and limits](/studio/observability/evaluations/workflows-plugin#datasets-and-limits). |
| `task` | function, class, or `str` | **required** | `@evaluation.task` function, `@workflow.define` class, or workflow name. See [Task modes](/studio/observability/evaluations/workflows-plugin/task-modes). |
| `evaluators` | `list[Evaluator \| EvaluatorGroup]` | **required** | Per-record evaluators, and groups of evaluators scored by one scorer call (0.9.0+). Their scorers must be decorated with `@evaluation.scorer`. Pass `[]` for a task-only run. |
| `run_evaluators` | `list[RunEvaluator] \| None` | `None` | Run-level evaluators. Their scorers must be decorated with `@evaluation.run_scorer`. |
| `project` | `Project \| None` | `None` | Project to save to (created if it doesn't exist). |
| `evaluation` | `Evaluation \| None` | `None` | Evaluation to save to (created if it doesn't exist). |
| `name` | `str \| None` | `None` | Run name. |
| `description` | `str \| None` | `None` | Run description. |
| `tags` | `list[str] \| None` | `None` | Tags for filtering in Studio. |
| `metadata` | `dict \| None` | `None` | Static run metadata, or an `@evaluation.run_metadata` callback. |
| `record_metadata` | function \| `None` | `None` | `@evaluation.record_metadata` callback, run once per record. |
| `system` | `System \| None` | `None` | System config passed to the task and scorers via context objects. |
| `num_generations` | `int` | `1` | Task executions per record, from 1 to 100. |
| `local` | `bool` | `False` | If `True`, skip every call to Studio. |
| `callbacks` | `EvaluationCallback \| list[EvaluationCallback] \| None` | `None` | Your code at each moment of the run. Callbacks run in the workflow (0.9.7+). A saved run's records carry their scores, not the task outputs nor the rationales. Refer to [Callbacks](/studio/observability/evaluations/workflows-plugin#callbacks). |

Concurrency, timeouts, and retries are set on the [decorators](/studio/observability/evaluations/workflows-plugin/decorators), not on `run()`.

It returns an `EvalResult`:

| Field | Type | Description |
|-------|------|-------------|
| `run_id` | `str` | Run ID, or `"local"` in local mode. |
| `run_url` | `str \| None` | Link to the run in Studio. `None` in local mode. |
| `statistics` | `dict[str, EvaluatorStatistics]` | Per-evaluator aggregate statistics, without failed generations and scores. |
| `run_scores` | `dict[str, Score]` | Run-level evaluator scores, by evaluator name. Each value is a score object with `value`, `rationale`, `metadata`, `status`, and `error`. |
| `failed_record_count` | `int` | Records whose task or a score failed (0.7.0+). What failed is not in `statistics`. |
| `passed` | `bool \| None` | Studio's goal verdict (0.9.5+): `True` when every goal passes, `False` when one fails, `None` without goals, in local mode, or when the run could not be finalized. |
| `goal_results` | `dict[str, GoalResult]` | Per evaluator goal results behind `passed` (0.9.5+): actual value, target, `coverage` / `min_coverage`. Empty in local mode. |
| `potentially_stale_run_evaluators` | `list[str]` | Set by `rescore()` only. See [Rescoring](/studio/observability/evaluations/workflows-plugin/rescoring#add-and-replace). |

`EvalResult` is a Pydantic model: return `result.model_dump()` from your workflow to expose it as the workflow output.

#### Execution flow

1. **Setup**: creates the project, evaluation, and run in Studio, and marks the run as running.
2. **Fan-out**: starts one child workflow per record, in batches.
3. **Per record**: fetches the record from the Studio dataset (if any), uploads the input record, runs the task and its scorers for each generation, runs the `record_metadata` callback, and uploads the output record.
4. **Statistics**: aggregates scores per evaluator.
5. **Run evaluators**: runs the run-level evaluators and uploads their scores.
6. **Run metadata**: runs the `run_metadata` callback and updates the run.
7. **Completion**: marks the run as completed, or failed.

While the run is in progress, the workflow sends a heartbeat to Studio. If the worker dies, or the workflow is cancelled or terminated, Studio marks the run as cancelled instead of leaving it in progress.

A failed task or scorer is recorded as an error on its record; the other records continue.

### evaluation.compare()

Requires plugin **0.9.5+**.

Compares candidate runs to a baseline run of the same evaluation, as the SDK's `client.evaluation.compare()`. It reads only: no run is launched.

```python
report = await evaluation.compare(baseline="<baseline run id>", candidates=[result])
report.decision  # "pass", "fail" or "inconclusive"
report.to_markdown()
```

| Parameter | Type | Description |
|---|---|---|
| `baseline` | `str \| EvalResult` | The run to compare against: its id, or the result of `evaluation.run()`. Its evaluation is the comparison's. |
| `candidates` | `Sequence[str \| EvalResult]` | 1 to 10 runs of the same evaluation, none twice, not the baseline. |

It returns the SDK's `ComparisonReport`. `report.decision` is the worst decision among the candidates (`fail`, else `inconclusive`, else `pass`): act on it and the workflow completes. To fail the workflow on a regression instead, `report.raise_for_gate()` fails it without retry (`ComparisonGateFailedError`, `ComparisonGateInconclusiveError`). One `eval: compare runs` activity reads the comparison. See [Comparing runs](/studio/observability/evaluations/workflows-plugin/comparing-runs).

### evaluation.add_dataset_records()

Adds records to an existing Studio dataset from a workflow, for example the cases a workflow collected before it evaluates them. Each record is the record's payload: the JSON object a run reads as its input record. Requires plugin **0.9.0+**.

```python
from mistralai.workflows.plugins.evaluations import evaluation
from mistralai.workflows.plugins.evaluations.types import Dataset

ids = await evaluation.add_dataset_records(
    dataset=Dataset(slug="customer-support-golden-set"),
    records=[{"input": "How do I reset my password?", "expected": "Settings > Security"}],
)
```

It returns the IDs of the new records, in order. The records go through the workflow history: one `eval: add dataset records` activity adds each batch of up to 100 records and about 1 MB, whole or not at all. The workflow generates the record IDs, so a retried activity or a replayed workflow doesn't add a record twice.

A record over 1 MB, or more records than the workflow history can hold (about 40 MB with what it already holds), fail the call before any record is added. Add those with the SDK's [`client.evaluation.add_dataset_records()`](/studio/observability/evaluations/datasets#add-records-to-a-studio-dataset) from an activity.

A run reads at most 10,000 records, so a dataset larger than that can't be evaluated in one run.

To set a record's properties, pass a `CreateDatasetRecordRequest` instead of its payload:

```python
from mistralai.client.models import CreateDatasetRecordRequest

ids = await evaluation.add_dataset_records(
    dataset=Dataset(slug="customer-support-golden-set"),
    records=[CreateDatasetRecordRequest(payload={"input": "How do I reset my password?"}, properties={"category": "account"})],
)
```

### Imports

Import types from `mistralai.workflows.plugins.evaluations.types`. This module only re-exports SDK types, so it's safe to import from workflow code running in the Temporal sandbox:

```python
from mistralai.workflows.plugins.evaluations.types import (
    ComparisonGateError,    # Base class of both gate errors (0.9.5+)
    ComparisonGateFailedError,  # Raised by report.raise_for_gate() on a fail (0.9.5+)
    ComparisonGateInconclusiveError,  # ... and on an inconclusive (0.9.5+)
    ComparisonReport,       # What evaluation.compare() returns (0.9.5+)
    Dataset,                # Studio dataset selector (id or slug)
    Evaluation,             # Evaluation identifier (name or slug)
    Evaluator,              # Per-record evaluator
    EvaluatorGroup,         # Several evaluators scored by one scorer call (0.9.0+)
    Goal,                   # Pass/fail gate: gte, lte, between
    Project,                # Project identifier (name or slug)
    RecordMetadataContext,  # Context for @evaluation.record_metadata
    RunEvaluator,           # Run-level evaluator
    RunEvaluatorContext,    # Context for @evaluation.run_scorer
    RunMetadataContext,     # Context for @evaluation.run_metadata
    Score,                  # Scorer return type
    ScorerContext,          # Context for @evaluation.scorer
    Statistic,              # Run-level statistic factories
    System,                 # System config (name + params)
    TaskContext,            # Context for @evaluation.task
    Tunable,                # Optimizable parameter slot
    TunableSystem,          # Search space for optimization
)
```

The `evaluation` namespace and the optimization types come from the package root:

```python
from mistralai.workflows.plugins.evaluations import (
    evaluation,         # run, rescore, optimize, building blocks, and decorators
    EvalResult,         # Result of run() and rescore()
    GEPA,               # Pareto-based reflective optimizer
    SimpleOptimizer,    # Greedy hill-climb optimizer
    OptimizeResult,     # Result of optimize()
    OptimizeCandidate,  # One candidate in the trajectory
    OptimizeVariant,    # Baseline, winner, or best attempt
    MutatorRequest,     # Input of a custom mutator
    MutatorProposal,    # Output of a custom mutator
)
```

### evaluation.optimize()

Same parameters as the SDK's `client.evaluation.optimize()`, except the ones that don't apply in a workflow. See [Optimize prompts and parameters](/studio/observability/evaluations/optimization) for the shared parameters and algorithms, and [Optimization](/studio/observability/evaluations/workflows-plugin/optimization) for the workflow specifics.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `system` | `TunableSystem` | **required** | The search space. Must contain at least one `Tunable` slot. |
| `dataset` | `list[dict[str, Any]] \| Dataset` | **required** | Input records, or a Studio dataset selected with `Dataset(id=...)` or `Dataset(slug=...)` (0.9.0+). See [Datasets](/studio/observability/evaluations/workflows-plugin/optimization#datasets). |
| `task` | function, class, or `str` | **required** | Same as in `run()`. |
| `evaluators` | `list[Evaluator \| EvaluatorGroup]` | **required** | Per-record evaluators. They define the objective and the gates. |
| `algo` | `SimpleOptimizer \| GEPA` | **required** | The search strategy. |
| `run_evaluators` | `list[RunEvaluator] \| None` | `None` | Recorded on each candidate's run. They don't drive selection. |
| `project` | `Project \| None` | `None` | Project to save to. |
| `evaluation` | `Evaluation \| None` | `None` | Evaluation to save to. |
| `steer` | `str \| None` | `None` | Plain-language goal for the mutator, up to 4,000 characters. |
| `name` | `str \| None` | `None` | Optimization name. Generated from `steer` when omitted. |
| `description` | `str \| None` | `None` | Optimization description. Generated from `steer` when omitted. |
| `tags` | `list[str] \| None` | `None` | Tags for filtering in Studio. |
| `metadata` | `dict[str, Any] \| None` | `None` | Metadata attached to each candidate's run. |
| `local` | `bool` | `False` | Save nothing in Studio. Per-case scores come from memory (0.9.7+, raised `ValueError` before). Refer to [Local mode](/studio/observability/evaluations/workflows-plugin/optimization#local-mode). |
| `callbacks` | `EvaluationCallback \| list[EvaluationCallback] \| None` | `None` | Code told each moment of the search. Each candidate's run fires the run moments with its `trial` (0.9.7+). |
