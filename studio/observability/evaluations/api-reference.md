# API reference

Source: /studio/observability/evaluations/api-reference

> Reference for the Evaluation SDK's core types and the evaluation.run() entry point.

Reference for the Evaluation SDK's core types and the main `evaluation.run()` entry point. For the method-level reference of the advanced operations, see [Retry failed records](/studio/observability/evaluations/advanced-guides/retry-failed-records), [Rescore persisted runs](/studio/observability/evaluations/advanced-guides/rescoring), and [Optimize prompts and parameters](/studio/observability/evaluations/optimization). For size limits and API errors, see [Limits](/studio/observability/evaluations/limits).

### evaluation.run()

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
| `evaluators` | `list[Evaluator \| EvaluatorGroup]` | **required** | Per-record evaluators, and [groups](#evaluatorgroup) of evaluators scored by one scorer call. |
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
| `redaction` | `Redaction \| None` | `None` | Fields kept on your machine: `Redaction(input=[...], output=[...], rationales=False)` (0.11.7+). Refer to [Keep some fields local](/studio/observability/evaluations/advanced-guides/local-mode#keep-some-fields-local). |
| `callbacks` | `EvaluationCallback \| list[EvaluationCallback] \| None` | `None` | Your code, called at each moment of the run (0.11.7+). Refer to [Callbacks](/studio/observability/evaluations/advanced-guides/callbacks). |
| `system` | `System` | `None` | System config passed to the task and scorers via context objects. |
| `upload_batch_size` | `int` | `10` | Number of records to buffer before each streaming upload (at least 1). A single upload request never carries more than 500 records: the SDK splits larger buffers. From SDK **0.11.10**, a finished record waits at most 30 s for its batch to fill, then the SDK uploads it anyway. |
| `max_concurrency` | `int` | `10` | Maximum concurrent generations (task call and scoring), across records. Counted records before SDK **0.11.10**. |
| `git` | `"off" \| "commit" \| "diff"` | `None` | What the run records about its code (0.11.3+), see [Code version](#code-version). `None` is `"commit"`, or `"off"` when `MISTRAL_EVALUATIONS_CAPTURE=off`. |
| `host_info` | `bool` | `None` | Record the hostname, OS user and command line (0.11.3+), see [Code version](#code-version). `None` is `True`, or `False` when `MISTRAL_EVALUATIONS_CAPTURE=off`. |

#### Code version

A run records the code it ran, so Studio can show which commit scored what, and warn when a run had uncommitted changes. Everything is read locally from the current directory (`git` subprocesses with a 3 s timeout, no network), stored in the run's `run_info`, and never fails a run: no git, no repository or a timeout leaves it out.

| `git=` | `run_info["git"]` |
|---|---|
| `"commit"` (default) | `commit`, `branch`, `tag`, `dirty`, `changed_files` (tracked files with changes), `remote_url` (credentials removed), `commit_message` (first line), `commit_time`, `author_name`, `author_email`, `source` (`"repository"`) |
| `"diff"` | The same, plus the uncommitted changes of tracked files (`git diff HEAD`) when the tree is dirty, in `diff`. Untracked files are never read, and files named like secrets (`.env*`, `*.pem`, `*.key`, `id_rsa*`, `*secret*`, `*credential*`, ...) are left out. Over 256,000 bytes, whole files are kept until the cap, with a warning, `diff_truncated` and `diff_omitted_files`. |
| `"off"` | Nothing. |

Without a repository, `git` falls back to the commit CI says it built (`GITHUB_SHA`, `CI_COMMIT_SHA`, `BUILDKITE_COMMIT`, `GIT_COMMIT`), with `source: "ci"`. A detached HEAD takes its branch from the CI variables too.

`host_info=True` (the default) records `run_info["host_info"]`: `hostname`, `user` (the OS user) and `command` (the command line, with the values of options named like a key, token, secret, password or credential, and the user info of URLs such as `postgres://user:pass@host`, replaced by `***`).

Turn both off for every run of a process with one environment variable:

```bash
export MISTRAL_EVALUATIONS_CAPTURE=off
```

An argument wins over the environment variable: `git="commit"` still records the commit. Local runs (`local=True`) record nothing.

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
| `passed` | `bool \| None` | Studio's verdict on the run's goals (0.11.3+): `True` when every goal passes, `False` when one fails, `None` without goals or for a local run. |
| `goal_results` | `dict[str, GoalResult]` | Per evaluator goal results behind `passed`, as `get_run()` returns them (0.11.3+). Empty for a local run. |

`run()` marks the run `"running"` while it executes, then `"completed"`. If the run raises, it's marked `"failed"`; if it's interrupted, `"cancelled"`. While the run executes, the SDK sends a heartbeat to Studio, so a run whose process dies is marked `"cancelled"` instead of staying in progress.

| Method | Description |
|--------|-------------|
| `run.show(mode, level)` | Print results (returns nothing). `mode`: `"text"` (default), `"json"`. `level`: `"run"` (default), `"records"`, `"generations"`, `"scores"`. |

Each evaluator, declared or read back with `get_run()`, formats its values as Studio shows them (0.11.3+): `format_score(value)`, `format_statistic(statistic, value)`, `format_metric(metric, value)` and `direction_of(metric=None)`. See [Display format](/studio/observability/evaluations/advanced-guides/display-format#reading-values-back).

### Project

A project groups related evaluations together. Think of it as a folder — for example, "Chatbot QA" or "RAG Pipeline".

```python
Project(name="My Project")       # create or get by name
Project(slug="my-project")       # get by slug
```

At least one of `name` or `slug` must be provided. A project selected by name is created if it doesn't exist; a project selected by slug must already exist.

### Dataset

Selects a Studio dataset by slug or UUID. The SDK fetches its records before the run starts. See [Use a Studio dataset](/studio/observability/evaluations/datasets#use-a-studio-dataset).

```python
from mistralai.evaluations import Dataset

Dataset(slug="customer-support-golden-set")
Dataset(id="018f879d-20cd-7e9f-a1bc-2f4f08b6f170")
```

Exactly one of `id` and `slug` must be provided, and `id` must be a valid UUID. The dataset must already exist: selecting it by slug never creates it.

#### Run on part of a dataset

Pick the records with `records` (0.11.3+): a count (the first N), a `RecordRange(offset=, limit=)`, or a list of record IDs. The run stays linked to the dataset and records what it evaluated (`dataset_query` on the run), so Studio shows it as a partial run, such as "Records 101-150 of 1,200".

```python
from mistralai.evaluations import Dataset, RecordRange

Dataset(slug="customer-support-golden-set", records=5)                                  # the first 5 records
Dataset(slug="customer-support-golden-set", records=RecordRange(offset=100, limit=50))  # records 101 to 150
Dataset(slug="customer-support-golden-set", records=["8c1e...", "41f2..."])             # records by ID
```

- A count or a range follows the order Studio lists the records in, newest first. Records added in one batch share a creation time and are ordered by ID among themselves.
- A count is at least 1. In a `RecordRange`, `offset` defaults to 0 and `limit` to the end of the dataset. A range that runs past the end stops at the last record; an `offset` past the end is an error.
- Record IDs are evaluated in the order given, without duplicates. An ID that is not a record of the dataset is an error, raised before the run starts.
- `records=None` (the default) is the whole dataset.
- A run reads at most 10,000 records. The limit applies to the part you pick, so a larger dataset can be evaluated in slices: `RecordRange(offset=0, limit=10_000)`, then `RecordRange(offset=10_000, limit=10_000)`.
- [`retry_failed_records()`](/studio/observability/evaluations/advanced-guides/retry-failed-records) takes the same `Dataset(...)` as the run it retries.

#### Run on a split

Requires SDK **0.11.4+**.

Label each record with a split (`dev` to iterate and optimize, `test` for the final number) in its properties, then
run on one split. The run records the split, and Studio shows it on the run ("Split: test · 80 of 400 records") and
in the runs list.

```python
from mistralai.evaluations import Dataset, DatasetSplit

Dataset(slug="invoices", split="test")           # records whose properties.split is "test"
Dataset(slug="invoices", split="test", records=5)  # the first 5 records of the split
Dataset(slug="hf-import", split=DatasetSplit(key="test", path="payload.meta.split"))  # label stored elsewhere
```

- `split="test"` is short for `DatasetSplit(key="test", path="properties.split")`. Keep labels in `properties`: the `payload` is sent to the task
  and can end up in its prompt. When the label is elsewhere, `DatasetSplit(key=..., path=...)` says where: `payload` or
  `properties`, then the nested keys, separated by dots.
- Labels are compared as text: `split="1"` matches a numeric `1`.
- A count or a `RecordRange` in `records` counts within the split. `split` cannot be combined with a list of record IDs.
- A split with no record is an error, raised before the run starts. The 10,000-record limit applies to the split.
- Against an API server that does not support splits yet (an older self-hosted deployment), the run fails before it
  starts instead of evaluating the whole dataset.
- Label records in Studio (the record's Properties tab), in an imported file
  (`{"payload": ..., "properties": {"split": "test"}}`), or with `add_dataset_records()` (see below).
- To keep the final number honest, optimize on `dev`, then run the winner on `test`:

```python
result = await client.evaluation.optimize(dataset=Dataset(slug="invoices", split="dev"), ...)
final = await client.evaluation.run(dataset=Dataset(slug="invoices", split="test"), ...)
```

#### evaluation.add_dataset_records()

Adds records to an existing Studio dataset. Each record is the record's payload: the JSON object a run reads as its input record. See [Add records to a Studio dataset](/studio/observability/evaluations/datasets#add-records-to-a-studio-dataset).

```python
ids = await client.evaluation.add_dataset_records(
    dataset=Dataset(slug="customer-support-golden-set"),
    records=[
        {"input": "How do I reset my password?", "expected": "Settings > Security"},
        {"input": "Can I get a refund after 30 days?", "expected": "No"},
    ],
)
```

| Parameter | Type | Description |
|-----------|------|-------------|
| `dataset` | `Dataset` | The dataset to add to, by `id` or `slug`. |
| `records` | `Sequence[Mapping[str, Any]]` | The payloads of the new records. |

It returns the IDs of the new records, in order. Requires SDK **0.11.0+**.

To set a record's properties (0.11.3+), pass a `CreateDatasetRecordRequest` instead of its payload. A run does not read properties:

```python
from mistralai.client.models import CreateDatasetRecordRequest

ids = await client.evaluation.add_dataset_records(
    dataset=Dataset(slug="customer-support-golden-set"),
    records=[
        CreateDatasetRecordRequest(
            payload={"input": "How do I reset my password?"}, properties={"category": "account", "case_id": "c-12"}
        ),
    ],
)
```

To copy records from another dataset, pass the records you read from it, a page at a time:

```python
response = await client.beta.observability.datasets.list_records_async(dataset_id="source-dataset", page_size=100)
ids = await client.evaluation.add_dataset_records(
    dataset=Dataset(slug="customer-support-golden-set"),
    records=response.records.results,
)
```

Each copy keeps the payload and properties, and gets a new ID; its source becomes a direct input. A plain mapping is always the payload, even with `payload` and `properties` keys.

### Evaluation

An evaluation is a named test you run repeatedly over time — for example, "Accuracy on French prompts". Each call to `evaluation.run()` creates a new **run** under it, so you can track how scores evolve across runs.

```python
Evaluation(name="My Eval")       # create or get by name
Evaluation(slug="my-eval")       # get by slug
```

At least one of `name` or `slug` must be provided. An evaluation selected by name is created under the given project if it doesn't exist; an evaluation selected by slug must already exist.

### Evaluator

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
| `scorer` | `ScoreFunction` | **required** outside a group | `(ctx: ScorerContext) -> value` or `Score`. Leave it out for an evaluator of an [`EvaluatorGroup`](#evaluatorgroup). |
| `description` | `str` | `None` | Description shown in Studio on hover. |
| `tags` | `list[str]` | `[]` | Tags. |
| `num_scores` | `int` | `1` | Number of scoring passes per generation (results averaged — useful for noisy LLM judges). |
| `goal` | `GoalSpec` | `None` | Per-generation pass/fail goal (for example, `Goal.gte(0.8)`). |
| `direction` | `"maximize"` \| `"minimize"` | `None` | Which way is better. Inferred from the goal when unset. |
| `min_value` / `max_value` | `float` | `None` | Min-max normalization window (set both or neither). |
| `weight` | `float` | `1.0` | Optimization pressure; `0` makes the metric a pure constraint. |
| `statistics` | `list[StatisticSpec]` | `None` | Which run-level statistics to expose. See [Configure statistics](/studio/observability/evaluations/statistics). |
| `display` | `Display` | `None` | How Studio renders the evaluator's values (0.11.0+). See [Display](#display). |
| `aggregate_goal` | `GoalSpec` | `None` | Deprecated — prefer a statistic-level goal. Run-level goal evaluated against the average score. |

A scorer can return:

- `int` or `float` — numeric score (statistics: avg, min, max, std, count).
- `str` or `bool` — categorical score (statistics: frequencies and mode, when `statistics` is omitted).
- `Score(value=..., rationale=..., metadata=...)` — rich score with an explanation and extra data.

### EvaluatorGroup

Several evaluators scored by one scorer call, for example an LLM judge grading several criteria at once. Pass it in `evaluators` next to plain evaluators (`run`, `rescore`, `retry_failed_records`, `optimize`). Each evaluator of the group is a regular evaluator in Studio: only the scoring call is shared. Requires SDK **0.11.0+**. See [Several criteria in one judge call](/studio/observability/evaluations/evaluators#several-criteria-in-one-judge-call).

```python
from mistralai.evaluations import Evaluator, EvaluatorGroup, Goal

EvaluatorGroup(
    name="quality_judge",
    scorer=quality_judge,  # (ctx: ScorerContext) -> {"correctness": Score(...), "completeness": 3}
    evaluators=[
        Evaluator(name="correctness", goal=Goal.gte(4), min_value=0, max_value=5),
        Evaluator(name="completeness", min_value=0, max_value=5),
    ],
    num_scores=1,
)
```

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `name` | `str` | **required** | Names the group in logs and errors (not shown in Studio). Unique per run. |
| `scorer` | `GroupScoreFunction` | **required** | `(ctx: ScorerContext) -> dict[str, value or Score]`, keyed by evaluator name. |
| `evaluators` | `list[Evaluator]` | **required** | At least one. Evaluators without a scorer and with the default `num_scores`. Every other parameter works as usual. |
| `description` | `str` | `None` | Description of the group. |
| `num_scores` | `int` | `1` | Scorer calls per generation. Each call scores every evaluator of the group. |

The scorer's result: a missing key gives that evaluator an error score. A key that matches no evaluator is ignored, with a warning. An exception, or a result that isn't a dict, gives every evaluator of the group an error score.

### RunEvaluator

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
| `goal` | `GoalSpec \| list[GoalSpec]` | `None` | Pass/fail goals for the run-level score (for example, `Goal.gte(0.85)`). With a list, all must pass. `metric=` targets one of the score's [metrics](/studio/observability/evaluations/advanced-guides/run-evaluators#several-metrics-in-one-run-evaluator). |
| `direction` | `"maximize" \| "minimize" \| Direction \| list` | `None` | Which way is better for the value. Inferred from the goal when unset. A list with [`Direction`](#direction) entries sets a direction per metric. |
| `display` | `Display \| list[Display]` | `None` | How Studio renders the value and the metrics (0.11.0+). See [Display](#display). |
| `min_value` / `max_value` | `float` | `None` | Display and normalization window. Set both or neither. |

The scorer receives a `RunEvaluatorContext` with access to all records, their scores, aggregate statistics, and system config. See the [run evaluators guide](/studio/observability/evaluations/advanced-guides/run-evaluators) for examples.

### Score

The rich return type of a scorer.

```python
from mistralai.evaluations import Score

Score(value=0.8, rationale="Covers 4 of the 5 expected facts.", metadata={"facts": 5})
Score(value=0.63, metrics={"lower": 0.47, "upper": 0.82})  # run evaluator only
```

| Field | Type | Description |
|-------|------|-------------|
| `value` | `JsonValue \| None` | The main result. |
| `rationale` | `str \| None` | Optional explanation, shown in Studio. |
| `metadata` | `dict[str, JsonValue]` | Context about the result (sample size, method), shown on hover. |
| `metrics` | `dict[str, float]` | `RunEvaluator` scores only (0.11.0+): named numbers shown next to `value` in the order returned, which a goal, a `Display`, and a `Direction` can target. Finite numbers (not booleans), at most 100, with names of 1 to 100 characters other than `"value"`. A per-record `Evaluator` score with metrics is recorded as an error. |

### Goal

Factory for creating goal specifications. See [Set goals](/studio/observability/evaluations/goals) for the full guide.

```python
from mistralai.evaluations import Goal

Goal.gte(0.8)             # gate: score >= 0.8
Goal.lte(0.1)             # gate: score <= 0.1
Goal.between(0.2, 0.8)    # gate: 0.2 <= score <= 0.8
```

A `Goal` is only a gate. To declare which way is better, set `direction="maximize"` / `"minimize"` on the evaluator (it is also inferred from a `gte`/`lte` goal).

Each method takes an optional `metric`. On an `Evaluator`, it's the statistic to target (`"avg"`, `"min"`, `"max"`, or `"std"`). On a `RunEvaluator`, it's the name of a score metric, and `None` targets the score's `value`.

### Display

Sets how Studio renders an evaluator's numeric values. Pass it as `Evaluator.display` or `RunEvaluator.display`. Requires SDK **0.11.0+**. See [Display format](/studio/observability/evaluations/advanced-guides/display-format).

```python
from mistralai.evaluations import Display

Display(format="percent")                       # 0.6341 reads 63.4%
Display(format="integer", unit="chars")         # 41.6 reads 42 chars
Display(format="number", unit="s", decimals=2)  # 1.721 reads 1.72 s
```

| Field | Type | Description |
|-------|------|-------------|
| `format` | `"number" \| "percent" \| "integer" \| None` | How the value reads. `None` keeps the default rendering. |
| `unit` | `str \| None` | Suffix after the value (1 to 20 characters). Not allowed with `"percent"`. |
| `decimals` | `int \| None` | Decimals for `number` and `percent` (0 to 10, percent defaults to 1). No effect without `format`. |
| `metric` | `str \| None` | `RunEvaluator` only: the score metric this format applies to. Without it, the format applies to the value and is the default of every metric. |

`RunEvaluator.display` takes one `Display` or a list, with at most one `Display` without `metric` and one per metric name. Display only: stored values, statistics, and goals are unchanged.

### Direction

Says which way a number of a `RunEvaluator` improves, so Studio colors the change between runs. Pass it in `RunEvaluator.direction`, alone or in a list next to `"maximize"` or `"minimize"` (the value's direction). Requires SDK **0.11.0+**.

```python
from mistralai.evaluations import Direction, RunEvaluator

RunEvaluator(
    name="action_coverage",
    scorer=action_coverage,
    direction=[Direction.maximize(), Direction.minimize(metric="missing_tool")],
)
```

| Field | Type | Description |
|-------|------|-------------|
| `direction` | `"maximize" \| "minimize"` | Which way is better. |
| `metric` | `str \| None` | The score metric it applies to. `None` for the value. |

At most one direction per target. A metric's direction is never inferred from its goals: without one, its change reads without color.

### System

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

### Manage projects, evaluations, and runs

Fetch, list, and update projects, and delete runs, evaluations, and projects, from the SDK. Requires SDK **0.11.0+**; listing requires **0.11.6+**.

```python
# Fetch a project by slug
project = await client.project.beta.get(project_slug="my-project")

# List projects, one page at a time (q filters on name or slug). Requires SDK 0.11.6+.
projects = await client.project.beta.list(q="extraction", page=1, page_size=50)

# List the evaluations of a project, one page at a time. Requires SDK 0.11.6+.
evaluations = await client.evaluation.beta.list(project_slug="my-project", page=1, page_size=50)

# Update a project. Only the fields you pass change: description=None clears it.
await client.project.beta.update(project_slug="my-project", description="Document extraction evals")

# Delete a run, an evaluation, or a project
await client.evaluation.beta.delete_run(run_id=run.run_id)
await client.evaluation.beta.delete(evaluation_slug="my-eval")
await client.project.beta.delete(project_slug="my-project")
```

> **Warning:**
>
> Deletes are permanent and cascade: a project takes its evaluations with it, an evaluation its runs, and a run its records, scores, and statistics. Studio datasets are never deleted with them.

To read runs back, search them across evaluations, or compare them, see [Read your results from code](/studio/observability/evaluations/advanced-guides/read-results) and [Compare runs against a baseline](/studio/observability/evaluations/advanced-guides/comparing-runs).

Manage Studio datasets with the `mistralai` client:

```python
await client.beta.observability.datasets.update_async(dataset_id=dataset_id, name="Invoices v2")
await client.beta.observability.datasets.delete_async(dataset_id=dataset_id)
```
