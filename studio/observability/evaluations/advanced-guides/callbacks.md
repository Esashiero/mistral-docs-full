# Run your code during a run or an optimization

Source: /studio/observability/evaluations/advanced-guides/callbacks

> Use callbacks to run your own code as an evaluation or an optimization goes: keep the outputs of a local run, save progress, follow a search.

Callbacks (SDK **0.11.7+**) run your own code at each moment of `evaluation.run()` and `evaluation.optimize()`: when a run
starts, when each case is scored, when the run ends, and when an optimizer tries a new candidate. Use them to keep the
model's outputs of a local run, to save progress during a long run, or to follow a search live.

### Write a callback

Extend `EvaluationCallback`, override the moments you need, and pass an instance (or a list) as
`callbacks=`. The moments you leave out do nothing.

```python
import json

from mistralai.evaluations import EvaluationCallback, RecordResult, RunEnd

class SaveCases(EvaluationCallback):
    """Appends each scored case to a JSONL file as soon as it is done."""

    def __init__(self, path: str) -> None:
        self.path = path

    async def on_record(self, record: RecordResult) -> None:
        with open(self.path, "a") as file:
            line = {
                "index": record.index,
                "input": record.record.input_record,
                "outputs": [generation.output for generation in record.record.generations],
            }
            file.write(json.dumps(line, default=str) + "\n")

    async def on_run_end(self, run: RunEnd) -> None:
        print(f"{len(run.records)} cases saved to {self.path}")

# client, dataset, task and evaluators are set up as in the evaluations quickstart.
run = await client.evaluation.run(
    dataset=dataset,
    task=task,
    evaluators=evaluators,
    local=True,
    callbacks=[SaveCases("cases.jsonl")],
)
```

If the run crashes at case 8,000 of 10,000, the first 8,000 are already in `cases.jsonl`.

### Callback moments

Each moment has one method on `EvaluationCallback`, called with one object:

| Method | When | What it receives |
|---|---|---|
| `on_run_start` | A run starts | `RunStart`: `name`, `record_count`, `num_generations`, `run_id`, `run_url` (`None` for a local run), and `trial` |
| `on_record` | A case is done: its task ran and it is scored | `RecordResult`: `index` (position in the dataset), `record` (an `EvaluationRunRecord`: input, generations with outputs, and scores), `run_id`, `trial` |
| `on_run_end` | A run is complete | `RunEnd`: `records`, `statistics`, `run_scores`, `failed_record_count`, `run_id`, `run_url`, `trial` |
| `on_optimization_start` | `optimize()` starts its search | `OptimizationStart`: `algorithm`, `tunables`, `record_count`, `steer`, `optimization_id`, `optimization_url` |
| `on_trial` | `optimize()` evaluates a new candidate for the first time | `Trial`: `gen`, `parent_id`, `hypothesis`, `overrides` (the tunable values it tries), `diff` |
| `on_optimization_end` | `optimize()` finishes | The `OptimizeResult` it returns |
| `on_error` | The run or the optimization fails or is interrupted (Ctrl-C) | The exception, raised right after |

### Callbacks in `optimize()`

One or more runs score each candidate, and each of them fires the run moments (`on_run_start`, `on_record`,
`on_run_end`), with `trial` saying which candidate it scores: `gen`, `parent_id`, and `observation_type`
(`"all"` by default, or the label the optimizer gives the run, such as `"feedback"`, `"val"`, or `"test"`). In a plain `evaluation.run()`, `trial`
is `None`, so the same callback works in both.

This keeps the outputs of an optimizer's final test run, here to build a confusion matrix after the search
ends:

```python
import pandas as pd

from mistralai.evaluations import EvaluationCallback, RunEnd

class SaveTestRuns(EvaluationCallback):
    async def on_run_end(self, run: RunEnd) -> None:
        if run.trial is None or run.trial.observation_type != "test":
            return
        pd.DataFrame(
            {"expected": record.input_record["label"], "predicted": record.generations[0].output}
            for record in run.records
        ).to_csv(f"test-{run.trial.gen}.csv")

result = await client.evaluation.optimize(..., local=True, callbacks=[SaveTestRuns()])
```

And this follows a search live:

```python
from mistralai.evaluations import EvaluationCallback, Trial
from mistralai.evaluations.optimization import OptimizeResult

class PrintTrials(EvaluationCallback):
    async def on_trial(self, trial: Trial) -> None:
        print(f"{trial.gen} (from {trial.parent_id}): {trial.hypothesis}")

    async def on_optimization_end(self, result: OptimizeResult) -> None:
        print(result.summary)
```

The callbacks are called for every evaluation the optimizer makes, local or saved in Studio, including the
minibatches that [GEPA](/studio/observability/evaluations/optimization#gepa-pareto-based-reflective-search)
(the Pareto-based reflective optimizer) scores only to diagnose a parent: their `trial.gen` reads
`"<parent gen>@<iteration>"`, and they don't fire `on_trial`, because they aren't a new candidate. A
candidate's failed cases run once more before the run scores it, keeping their generations that succeeded (SDK
**0.12.0+**): they fire `on_record` a second time with their new result, and `on_run_end` comes after that retry.

### Callback rules

- **Callbacks observe.** Their return value is ignored. They can't stop or change the run or the search.
- **A callback that raises doesn't stop anything.** The error is logged as a warning, and the run, the
  search, and the other callbacks go on.
- **`on_record` is called when cases finish.** The calls arrive out of order and concurrently, up to
  `max_concurrency` at a time. Keep it fast, because other cases wait for a free slot until it returns, and
  guard shared state.
- **Callbacks are called in the order of the list.**
- **Methods can be `async def` (recommended) or plain `def`.**

### Related pages

- [Local mode](/studio/observability/evaluations/advanced-guides/local-mode): run without recording in Studio, and keep outputs as the run goes.
- [Retry failed records](/studio/observability/evaluations/advanced-guides/retry-failed-records): run the failed cases of a run again.
- [Optimization](/studio/observability/evaluations/optimization): search for a better configuration with `optimize()`.
- [API reference](/studio/observability/evaluations/api-reference): every parameter of `evaluation.run()`.
