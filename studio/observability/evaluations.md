# Offline evaluations

The Evaluation SDK (`mistralai-evaluations`) lets you run offline evaluations on your LLM pipelines in a few lines of Python. Define a dataset, a task, and scorers to get results in your terminal and in Studio. To run one in a few minutes, follow [Quickstart: run your first evaluation](/studio/observability/evaluations/quickstart).

:::info
Offline evaluations are in **Public Preview** and are available to **Enterprise organizations** only, like the rest of [Observability](/studio/observability). If your organization isn't an Enterprise organization, [contact sales](https://mistral.ai/contact). In the meantime, you can [run evaluations locally](/studio/observability/evaluations/advanced-guides/local-mode) with `local=True`: nothing is sent to Studio.
:::

The SDK follows a simple mental model:

```
Dataset  →  Task  →  Evaluators  →  Results
```

- **Dataset**: a list of input records (dicts) with your test cases, or a Studio dataset.
- **Task**: an async or sync function that receives a `TaskContext` and produces an output.
- **Evaluators**: functions that receive a `ScorerContext` and score each output.
- **Results**: statistics and per-record scores, displayed in the terminal and uploaded to Studio.

## Installation

**Prerequisites:** Python 3.12+ and a Mistral API key.

Install the package from PyPI:

<Tabs>
  <TabItem value="pip" label="pip">

```bash
pip install mistralai-evaluations
```

  </TabItem>
  <TabItem value="uv" label="uv">

```bash
uv add mistralai-evaluations
```

  </TabItem>
</Tabs>

The SDK works with `mistralai` 2.7.1 or later, on the 2.x and 3.x lines (`mistralai>=2.7.1,<4`). Installing the SDK pulls in a compatible `mistralai` if you don't have one, and there is nothing to change to move from 2.x to 3.x.

Set your API key:

```bash
export MISTRAL_API_KEY=<your-api-key>
```

To evaluate an agent built with the Agents SDK, also install `mistralai-agents` 1.1.0 or later (`pip install -U mistralai-agents`). See [Evaluate Agents SDK agents](/studio/observability/evaluations/agents).

### Credentials without an API key

A client normally authenticates with an API key (`Mistral(api_key=...)` or `MISTRAL_API_KEY`). Some environments have no key. A [managed deployment](/studio/deployments/managed/workflows/how-it-works), for example, gives its worker a rotating service-account token as its only credential.

`Mistral` accepts a client without an API key when its HTTP client sets the `Authorization` header on every request. The client returned by `get_mistral_client()` from `mistralai.workflows.client` does: pass a client built that way and the calls to Studio carry the worker's token, with nothing else to configure. When there is neither a key nor such an HTTP client, creating the client raises `No API key found`.

To run evaluations inside a workflow, use the [Workflow evaluation plugin](/studio/observability/evaluations/workflows-plugin), which sets this up for you.

## Quickstart

Create an `eval.py` file:

```python
import asyncio
import os

from mistralai.evaluations import (
    Evaluation, Evaluator, Goal, Mistral, Project, ScorerContext, System, TaskContext,
)

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

dataset = [
    {"sentence": "Hello, how are you?", "groundtruth": "English"},
    {"sentence": "Bonjour, comment ça va?", "groundtruth": "French"},
    {"sentence": "Hola, ¿cómo estás?", "groundtruth": "Spanish"},
]

async def task(ctx: TaskContext) -> str:
    response = await client.chat.complete_async(
        model=str(ctx.system.params["model"]),
        messages=[
            {"role": "system", "content": str(ctx.system.params["system_prompt"])},
            {"role": "user", "content": ctx.input_record["sentence"]},
        ],
    )
    return str(response.choices[0].message.content)

def scorer(ctx: ScorerContext) -> int:
    return 1 if ctx.input_record["groundtruth"].lower() == str(ctx.output).lower() else 0

async def main():
    run = await client.evaluation.run(
        project=Project(name="Language Detection"),
        evaluation=Evaluation(name="Accuracy Eval"),
        system=System(name="mistral-small", params={
            "model": "mistral-small-latest",
            "system_prompt": "What language is this sentence in? Reply with ONLY the language name.",
        }),
        dataset=dataset,
        task=task,
        evaluators=[
            Evaluator(
                name="accuracy",
                description="1 if the detected language matches the groundtruth, 0 otherwise.",
                scorer=scorer,
                goal=Goal.gte(0.8),
            ),
        ],
    )
    run.show(level="records")

asyncio.run(main())
```

Run it:

```bash
uv run eval.py
```

Results are printed in your terminal and uploaded to Studio under **Evaluate > Evaluations > Offline**.

## Core concepts

<ExplorerTabs id="concepts">
  <ExplorerTab value="task" label="Task">

A task is an async (or sync) function that receives a `TaskContext` and returns an output. This is the code you want to evaluate:

```python
from mistralai.evaluations import TaskContext

async def task(ctx: TaskContext) -> str:
    response = await client.chat.complete_async(
        model=str(ctx.system.params["model"]),
        messages=[
            {"role": "system", "content": str(ctx.system.params["system_prompt"])},
            {"role": "user", "content": ctx.input_record["prompt"]},
        ],
    )
    return str(response.choices[0].message.content)
```

The task can return any type: strings, Pydantic models, or dicts. The SDK serializes the output for upload.

:::warning
**Prefer async tasks for long-running work.** A sync task runs on the event loop, which also sends the run's heartbeat to Studio. A sync call that blocks for several minutes starves the heartbeat, and Studio can then mark a live run as cancelled. Use an async task, or offload blocking work with `await asyncio.to_thread(...)`.
:::

`TaskContext` gives you typed access to `ctx.input_record` (the current dataset record), `ctx.system` (the `System` config from `evaluation.run()`), and `ctx.metadata` (run metadata). Annotate the parameter as `TaskContext`: the SDK passes a context object only when the function's single parameter has this annotation. A function without it receives the raw record instead.

  </ExplorerTab>
  <ExplorerTab value="evaluators" label="Evaluators">

An evaluator has a name, an optional description, and a scorer function. The scorer receives a `ScorerContext` and returns a score:

```python
from mistralai.evaluations import Evaluator, Goal, ScorerContext

def accuracy_scorer(ctx: ScorerContext) -> int:
    return 1 if ctx.input_record["expected"].lower() in str(ctx.output).lower() else 0

evaluator = Evaluator(
    name="accuracy",
    description="1 if expected answer appears in the output.",
    scorer=accuracy_scorer,
    goal=Goal.gte(0.8),
)
```

`ScorerContext` gives you `ctx.input_record` (the current dataset record), `ctx.output` (the task output for this generation), `ctx.system` (the `System` config), and `ctx.metadata` (run metadata). Annotate the parameter as `ScorerContext` so the SDK passes the context object.

You can stack as many evaluators as you need in a single run. The SDK computes statistics (avg, min, max, std, count) per evaluator automatically.

  </ExplorerTab>
  <ExplorerTab value="system" label="System">

`System` externalizes your task configuration so each run records which settings produced its results:

```python
from mistralai.evaluations import System

system = System(name="mistral-small-t0", params={
    "model": "mistral-small-latest",
    "temperature": 0,
    "system_prompt": "Answer concisely in one sentence.",
})
```

`params` is a flat dict whose values are strings, numbers, or booleans: include model, temperature, system prompt, max tokens, or any other scalar setting that drives your task. To record structured settings such as tool definitions, serialize them to a JSON string (`json.dumps(...)`).

In Studio, each run shows its `System` config, so you can compare runs side by side. If you evaluate an agent built with the Agents SDK, pass an `AgentSystem` instead: see [Evaluate Agents SDK agents](/studio/observability/evaluations/agents).

:::tip
**Compare configurations.** Run the same evaluation with different `System` objects to compare model versions or prompt variants without changing your task code.
:::

  </ExplorerTab>
  <ExplorerTab value="goals" label="Goals">

Goals let you define pass/fail criteria on evaluator scores. When a goal is set, the SDK displays `PASS` or `FAIL` verdicts in the terminal output:

```python
from mistralai.evaluations import Evaluator, Goal, Statistic

Evaluator(
    name="accuracy",
    scorer=accuracy_scorer,
    goal=Goal.gte(0.8),                              # each generation must score >= 0.8
    statistics=[Statistic.avg(goal=Goal.gte(0.9))],  # overall average must be >= 0.9
)
```

| Goal | Meaning |
|------|---------|
| `Goal.gte(0.8)` | Score must be `>= 0.8` |
| `Goal.lte(0.1)` | Score must be `<= 0.1` |
| `Goal.between(0.2, 0.8)` | Score must be in [0.2, 0.8] |

A goal is a pass/fail gate. Which direction is *better* (and how scores are normalized) is metric semantics you set on the `Evaluator` via `direction`, `min_value`, and `max_value`. See [Set goals](/studio/observability/evaluations/goals) for details.

  </ExplorerTab>
</ExplorerTabs>

## Organizing runs in Studio

Use **Projects** and **Evaluations** to organize runs:

- **Project**: groups related evaluations for a system (for example, `"Language Detection"`).
- **Evaluation**: a specific evaluation within a project (for example, `"Accuracy Eval"`).
- **Run**: each call to `evaluation.run()` with an `evaluation` creates a new run under it. Without `evaluation`, the run stays local and isn't saved.

```python
run = await client.evaluation.run(
    project=Project(name="My Project"),       # created if it doesn't exist
    evaluation=Evaluation(name="My Eval"),    # created if it doesn't exist
    dataset=dataset,
    task=task,
    evaluators=[...],
)
```

You can also reference existing entities by slug:

```python
project=Project(slug="my-project")
evaluation=Evaluation(slug="my-eval")
```

Tags and metadata help you filter and compare runs in Studio:

```python
run = await client.evaluation.run(
    ...
    tags=["model:mistral-small", "prompt:v2"],
    metadata={"commit": "abc123"},
)
```

## Local mode

Use `local=True` to run evaluations without uploading results to Studio. This is useful for fast iteration during development:

```python
run = await client.evaluation.run(
    dataset=dataset,
    task=task,
    evaluators=[Evaluator(name="accuracy", scorer=scorer)],
    local=True,  # no upload, no project/evaluation required
)
run.show(level="records")
```

Omitting `evaluation` also keeps the run local, even without `local=True`.

A typical development workflow:

1. **Iterate locally**: set `local=True` and adjust your task and scorers until results look right.
2. **Push to Studio**: remove `local=True` and add `project` and `evaluation` to track results over time.

## Displaying results

The `run.show()` method prints results at different levels of detail:

```python
run.show(level="run")          # Summary statistics only
run.show(level="records")      # Per-record results
run.show(level="generations")  # Per-generation details
run.show(level="scores")       # Full score breakdown
```

To print the results as JSON instead, pass `mode="json"`:

```python
run.show(mode="json", level="records")
```

`show()` prints and returns nothing. To process the results in code, read the fields of the returned run directly (for example `run.statistics` and `run.output_records`), or redirect standard output to capture the JSON.

## Results in Studio

Once a run completes, results are available at **Evaluate > Evaluations > Offline** in Studio. Each run uploads its scores, statistics, and metadata automatically.

The Studio UI gives you four ways to explore results:

- **Trend charts**: for evaluators with categorical scores, a stacked area chart shows how the share of each label changes from run to run, so you can spot regressions. Numeric evaluators show their statistics (for example the average) for each run in the run table instead of a trend chart.
- **Distribution charts**: a pie chart of label frequencies for categorical evaluators.
- **Composable filters**: filter runs by run ID, tag, system, metadata, goal status, or score threshold to isolate specific subsets.
- **Run detail view**: open any run to inspect per-record inputs, outputs, and scores — with expandable generation details when `num_generations > 1`.

Cell values render automatically based on type: text, numbers, booleans, JSON objects, and LLM conversation arrays each get their own display format.

## Explore the docs

Work through the building blocks in the order you use them to build an evaluation:

- [Datasets](/studio/observability/evaluations/datasets): structure your test cases as typed Python records, or use a Studio dataset.
- [Configure system params](/studio/observability/evaluations/system-params): externalize task configuration for side-by-side comparison in Studio.
- [Evaluators](/studio/observability/evaluations/evaluators): define scorers for each metric — rule-based functions or LLM-as-judge.
- [Set goals](/studio/observability/evaluations/goals): define pass/fail thresholds and set direction and normalization on evaluators.
- [Configure statistics](/studio/observability/evaluations/statistics): choose which run-level values (averages, totals, percentiles) an evaluator exposes.
- [Evaluate Agents SDK agents](/studio/observability/evaluations/agents): evaluate, compare, and optimize an agent built with the Agents SDK.
- [Optimize prompts and parameters](/studio/observability/evaluations/optimization): automatically search for better prompts and system params.

**Advanced guides:**

- [Use context objects](/studio/observability/evaluations/advanced-guides/context-objects): `TaskContext`, `ScorerContext`, and the metadata contexts reference.
- [Multiple evaluators](/studio/observability/evaluations/advanced-guides/multiple-evaluators): run many scorers in one run, including a mix of rule-based and LLM judges.
- [Use run-level evaluators](/studio/observability/evaluations/advanced-guides/run-evaluators): aggregate metrics (F1, custom gates) computed after all records are scored.
- [Iterate locally](/studio/observability/evaluations/advanced-guides/local-mode): iterate without uploading results to Studio.
- [Reduce variance with multiple generations](/studio/observability/evaluations/advanced-guides/num-generations): reduce variance by running each record N times.
- [Retry failed records](/studio/observability/evaluations/advanced-guides/retry-failed-records): rerun only the records that errored, patch results in place.
- [Rescore persisted runs](/studio/observability/evaluations/advanced-guides/rescoring): iterate on scorers without re-running the task.

**Run in Mistral Workflows:**

- [Workflow evaluation plugin](/studio/observability/evaluations/workflows-plugin): run the same evaluations inside a workflow, with parallel Temporal activities and automatic retries.

**Reference:**

- [API reference](/studio/observability/evaluations/api-reference): `evaluation.run()` and the core types.
- [Limits](/studio/observability/evaluations/limits): payload, fan-out, and batch limits, and how to read API errors.
- [Release history on PyPI](https://pypi.org/project/mistralai-evaluations/#history): changes per version.

## FAQ

<Faq>
  <FaqItem question="What Python version is required?">
  Python 3.12 or later is required.
  </FaqItem>
  <FaqItem question="Which mistralai versions are supported?">
  `mistralai` 2.7.1 or later, on 2.x and 3.x (`mistralai>=2.7.1,<4`). No code change is needed to upgrade from 2.x to 3.x.
  </FaqItem>
  <FaqItem question="Can I run without an API key?">
  Yes, when the `Mistral` client's HTTP client sets the `Authorization` header on every request, as the Workflows client does on a managed deployment. See [Credentials without an API key](#credentials-without-an-api-key).
  </FaqItem>
  <FaqItem question="Can I use synchronous functions for tasks and scorers?">
  Yes. Both async and sync functions work for tasks and scorers. The SDK detects which style you're using automatically. For long-running tasks, prefer async: a sync task that blocks for several minutes can get a live run marked as cancelled.
  </FaqItem>
  <FaqItem question="How do I use an LLM as a judge?">
  An evaluator is a function: call the Mistral API inside your scorer and return a numeric score. See [Evaluators → LLM-as-judge](/studio/observability/evaluations/evaluators#llm-as-judge) for detailed examples including structured output and variance reduction.
  </FaqItem>
  <FaqItem question="Can I run multiple evaluators in a single run?">
  Yes. Pass a list to `evaluators`. The SDK runs all of them and computes statistics independently per evaluator. See [Multiple evaluators](/studio/observability/evaluations/advanced-guides/multiple-evaluators) for details.
  </FaqItem>
  <FaqItem question="How do I compare two model versions?">
  Run the same evaluation twice, each time with a different `System` object. Studio displays the runs side by side with their system configs. See [Configure system params](/studio/observability/evaluations/system-params) for details.
  </FaqItem>
</Faq>
