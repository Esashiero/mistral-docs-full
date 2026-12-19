# Optimize prompts and parameters in a workflow

Source: /studio/observability/evaluations/workflows-plugin/optimization

> Run evaluation.optimize() inside a workflow to search over tunable slots and return the best configuration.

`evaluation.optimize()` runs the [optimizer](/studio/observability/evaluations/optimization) inside a workflow. It searches over the `Tunable` slots of a `TunableSystem`, runs each candidate as a tracked evaluation run, and returns the best configuration with the full trajectory.

The API mirrors the SDK's `client.evaluation.optimize()`: same `TunableSystem`, same `SimpleOptimizer` and `GEPA` algorithms, same result shape. Read the [SDK guide](/studio/observability/evaluations/optimization) first for the mental model, the algorithms, and how directions, weights, and goals drive the objective. This page covers what changes in a workflow: your task and scorers run as activities, and so do the mutation and per-candidate scoring.

### A full optimization workflow

Call `evaluation.optimize()` from a `@workflow.entrypoint`. The task and scorers are regular `@evaluation.task` and `@evaluation.scorer` functions that read every slot from `ctx.system.params`:

```python
from mistralai.workflows import workflow
from mistralai.workflows.client import get_mistral_client
from mistralai.workflows.plugins.evaluations import GEPA, Tunable, TunableSystem, evaluation
from mistralai.workflows.plugins.evaluations.types import (
    Evaluation, Evaluator, Goal, Project, Score, ScorerContext, TaskContext,
)

dataset = [
    {
        "text": "The Eiffel Tower was designed by Gustave Eiffel and completed in 1889 in Paris. "
                "Standing 330 metres tall, it was the world's tallest structure for 41 years.",
        "facts": ["Gustave Eiffel", "1889", "330", "Paris"],
    },
    # ... more records
]

@evaluation.task
async def summarize(ctx: TaskContext) -> str:
    client = get_mistral_client()
    response = await client.chat.complete_async(
        model=str(ctx.system.params["model"]),
        temperature=0,
        messages=[
            {"role": "system", "content": str(ctx.system.params["instruction"])},
            {"role": "user", "content": str(ctx.input_record["text"])},
        ],
    )
    return str(response.choices[0].message.content or "")

@evaluation.scorer
async def coverage(ctx: ScorerContext) -> Score:
    facts = ctx.input_record["facts"]
    hits = [f for f in facts if f.lower() in str(ctx.output).lower()]
    return Score(value=len(hits) / len(facts), rationale=f"{len(hits)}/{len(facts)} facts kept")

@evaluation.scorer
async def conciseness(ctx: ScorerContext) -> Score:
    ratio = len(str(ctx.output).split()) / len(str(ctx.input_record["text"]).split())
    return Score(value=max(0.0, min(1.0, (0.75 - ratio) / 0.45)))

@workflow.define(name="optimize-summary-prompt")
class OptimizeSummaryPrompt:
    @workflow.entrypoint
    async def run(self) -> dict:
        result = await evaluation.optimize(
            project=Project(name="Summarization"),
            evaluation=Evaluation(name="Summary prompt optimization"),
            steer="preserve every key fact from the source while compressing to the target length",
            system=TunableSystem(
                name="candidate",
                params={
                    "instruction": Tunable("Summarize the text."),  # optimized
                    "model": "mistral-small-latest",                # fixed
                },
            ),
            dataset=dataset,
            task=summarize,
            evaluators=[
                Evaluator(name="coverage", scorer=coverage, goal=Goal.gte(0.6)),
                Evaluator(name="conciseness", scorer=conciseness, goal=Goal.gte(0.4)),
            ],
            algo=GEPA(max_metric_calls=200, holdout=0.2, random_seed=42),
            tags=["optimization"],
        )
        return result.model_dump()
```

Swap `GEPA(...)` for `SimpleOptimizer(iterations=4, patience=2)` to use the greedy baseline. The rest of the call is identical.

### Launch the workflow and read the result

An optimization can run longer than the synchronous wait window, so start the execution without waiting and poll for completion. The workflow returns the `OptimizeResult` as a dict: validate it back to use its fields and `show()`:

```python
import os

from mistralai.client import Mistral
from mistralai.workflows.plugins.evaluations import OptimizeResult

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

started = await client.workflows.execute_workflow_async(
    workflow_identifier="optimize-summary-prompt",
    input={},
    wait_for_result=False,
)
response = await client.workflows.wait_for_workflow_completion_async(
    started.execution_id,
    polling_interval=5,
    max_attempts=240,
)

payload = response.result or {}
result = OptimizeResult.model_validate(payload.get("result", payload))

result.show()
if result.winner is not None:
    print("Best instruction:", result.winner.system["instruction"])
```

The result has the same fields and verdicts (`success`, `best_attempt`, `no_change`) as in the SDK. See [Reading the result](/studio/observability/evaluations/optimization#reading-the-result).

### The optimization in Studio

The plugin records the search in Studio as an optimization:

- A `running` optimization is created before the search starts, tagged with the workflow execution for cross-linking.
- Every candidate run is linked to the optimization when it's created.
- When the search ends, the optimization gets its final status and outcome: verdict, summary, and baseline and best scores.

The optimization URL is logged when the optimization is created and when it finishes, and returned as `result.optimization_url`.

`name` and `description` are optional. When you omit them, they're generated from `steer`. When the search finds a winner or a best attempt, Studio also shows a short summary of what changed between the baseline and the winning parameters, and why.

### Local mode

From plugin **0.9.7**, `optimize(local=True)` saves nothing in Studio: neither the optimization nor its candidate runs. The per-case scores the optimizer reads come from the workflow's memory, and `optimization_url` is `None`. To keep each candidate's predictions, pass a callback:

```python
from mistralai.workflows.plugins.evaluations.types import EvaluationCallback, RunEnd

class SaveTestRuns(EvaluationCallback):
    async def on_run_end(self, run: RunEnd) -> None:
        if run.trial is not None and run.trial.observation_type == "test":
            rows = [{"input": r.input_record, "output": r.generations[0].output} for r in run.records]
            await save_predictions(rows)  # an @activity: callbacks run in the workflow

result = await evaluation.optimize(..., local=True, callbacks=SaveTestRuns())
```

Refer to [Callbacks](/studio/observability/evaluations/workflows-plugin#callbacks) for what callbacks receive in a workflow.

### Failed records

Before scoring a candidate, `optimize()` runs its failed records once more, like the SDK's `optimize()`, so a transient error no longer drags the candidate's score down. What still fails is shown to the mutator next to the candidate's scores. The gates are unchanged. A retry that would not fit in the workflow history is skipped, with a warning. This needs plugin **0.7.0+**.

### Limits

- **Local mode needs plugin 0.9.7+.** Before plugin 0.9.7, `local=True` raised a `ValueError`. Refer to [Local mode](#local-mode).
- **Run evaluators don't drive selection.** `run_evaluators` are recorded on each candidate's run, but only the per-record `evaluators` define the objective and the gates.
- **Invalid calls fail at once.** From plugin 0.9.0, an invalid call fails the workflow at once, with the error's message: too few records for `GEPA`, no `Tunable` slot, and so on. Before plugin 0.9.0, the execution stayed running until its caller timed out.

#### Datasets

`dataset` takes a list of records or, from plugin **0.9.0**, a Studio dataset selected with `Dataset(id=...)` or `Dataset(slug=...)`, as in `evaluation.run()`. Unlike `run()`, `optimize()` loads the dataset's records into the workflow, since the optimizer splits and samples them, so the dataset must stay under 1.5 MB. A larger dataset fails the workflow at once with a clear error.

```python
from mistralai.workflows.plugins.evaluations.types import Dataset

result = await evaluation.optimize(
    system=system,
    dataset=Dataset(slug="summaries-golden-set"),
    task=summarize,
    evaluators=evaluators,
    algo=GEPA(),
)
```

Before plugin 0.9.0, `optimize()` took a list of records only.

### Custom mutators

By default, the optimizer proposes candidates with a reflective LLM mutator that runs as an activity. To replace it, pass your own mutator to the algorithm's `mutator` argument, as an `@evaluation.mutator` activity:

```python
from mistralai.workflows.plugins.evaluations import GEPA, MutatorProposal, MutatorRequest, evaluation

@evaluation.mutator
async def rewrite_instruction(request: MutatorRequest) -> MutatorProposal:
    new_instruction = await propose_rewrite(request.current["instruction"], request.failures, request.steer)
    return MutatorProposal(
        changed={"instruction": new_instruction},
        hypothesis="Name each fact type explicitly to stop the model from dropping dates.",
    )

algo = GEPA(iterations=8, mutator=rewrite_instruction)
```

A mutator can also be a workflow: pass the `@workflow.define` class or its name to `mutator`. Its entrypoint receives the `MutatorRequest` and returns a `MutatorProposal`.

`MutatorRequest` carries:

| Field | Description |
|-------|-------------|
| `current` | The parent candidate's tunable values |
| `tunables` | The spec of each tunable slot (seed and bounds) |
| `objectives` | Each evaluator's name, description, direction, and target |
| `failures` | The worst records, with their input, output, score, and rationales |
| `history` | The candidates already tried, with their scores |
| `steer` | The `steer` passed to `optimize()`, if any |

`MutatorProposal` carries `changed` (new values for some or all tunable slots) and an optional `hypothesis`. `steer` is recorded on the optimization whether or not your mutator uses it.
