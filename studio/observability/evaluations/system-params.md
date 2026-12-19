# Configure system params

Source: /studio/observability/evaluations/system-params

> Externalize model, prompt, and other task settings with System so each run records which parameters produced its results.

When you run an LLM pipeline, many parameters influence the output: the model, temperature, system prompt, tool definitions, retrieval settings, and more. By default, these live as hardcoded values inside your task function, invisible to Studio and hard to compare across runs.

`System` solves this: it externalizes your task configuration so each run records which settings produced its results.

### How it works

Pass a `System` to `evaluation.run()`. It becomes available via `ctx.system` in both tasks and scorers:

```python
import asyncio
import os

from mistralai.evaluations import Evaluation, Evaluator, Goal, Mistral, ScorerContext, System, TaskContext

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

dataset = [
    {"prompt": "What is the capital of France?", "expected": "Paris"},
    {"prompt": "Which planet is known as the Red Planet?", "expected": "Mars"},
]

async def task(ctx: TaskContext) -> str:
    response = await client.chat.complete_async(
        model=str(ctx.system.params["model"]),
        temperature=float(ctx.system.params["temperature"]),
        messages=[
            {"role": "system", "content": str(ctx.system.params["system_prompt"])},
            {"role": "user", "content": ctx.input_record["prompt"]},
        ],
    )
    return str(response.choices[0].message.content)

def scorer(ctx: ScorerContext) -> int:
    return 1 if ctx.input_record["expected"].lower() in str(ctx.output).lower() else 0

async def main():
    run = await client.evaluation.run(
        evaluation=Evaluation(name="My Eval"),
        dataset=dataset,
        task=task,
        system=System(name="small-t0", params={
            "model": "mistral-small-latest",
            "temperature": 0,
            "system_prompt": "Answer concisely in one sentence.",
        }),
        evaluators=[Evaluator(name="accuracy", description="1 if the expected answer is in the output.", scorer=scorer, goal=Goal.gte(0.5))],
    )
    run.show(level="run")

asyncio.run(main())
```

`params` is a flat dict. Values must be strings, numbers, or booleans: put anything scalar that drives your task there, such as model, temperature, system prompt, max tokens, or a retrieval `top_k`. Lists and dicts are rejected with a validation error. To record structured config such as tool definitions or enabled skills, serialize it to a JSON string with `json.dumps(...)` and parse it back in the task.

> **Tip:**
>
> `System` describes the pipeline you are evaluating, not the scorers or judges. For configurable LLM judges, hardcode the judge model in the scorer or use a scorer factory.

### Why use it

**Without System**: you change the temperature in your code, rerun, and have to remember which run used which value. Studio shows two runs with no visible difference in configuration.

**With System**: each run stores its params. In Studio you can see at a glance that run A used `temperature: 0` and run B used `temperature: 0.9`, and compare their scores side by side.

### Comparing configurations

Run the same evaluation with different systems to compare:

```python
import asyncio
import os

from mistralai.evaluations import Evaluation, Evaluator, Goal, Mistral, System, TaskContext, ScorerContext

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

dataset = [
    {"prompt": "What is the capital of France?", "expected": "Paris"},
    {"prompt": "Which planet is known as the Red Planet?", "expected": "Mars"},
]

async def task(ctx: TaskContext) -> str:
    response = await client.chat.complete_async(
        model=str(ctx.system.params["model"]),
        messages=[{"role": "user", "content": ctx.input_record["prompt"]}],
    )
    return str(response.choices[0].message.content)

def scorer(ctx: ScorerContext) -> int:
    return 1 if ctx.input_record["expected"].lower() in str(ctx.output).lower() else 0

async def main():
    for model in ["mistral-small-latest", "mistral-large-latest"]:
        run = await client.evaluation.run(
            evaluation=Evaluation(name="Model Comparison"),
            dataset=dataset,
            task=task,
            system=System(name=model, params={
                "model": model,
                "temperature": 0,
                "system_prompt": "Answer concisely.",
            }),
            evaluators=[Evaluator(name="accuracy", description="1 if the expected answer is in the output.", scorer=scorer, goal=Goal.gte(0.5))],
        )
        run.show(level="run")

asyncio.run(main())
```

In Studio, each run shows its `System`, so you can spot which model performed better.

> **Tip:**
>
> If the pipeline you evaluate is an agent built with the Agents SDK, pass an `AgentSystem` instead of a `System`: the run then records the agent itself, and you can test variants with overrides. See [Evaluate Agents SDK agents](/studio/observability/evaluations/agents).
