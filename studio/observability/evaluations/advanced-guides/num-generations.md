# Reduce variance with multiple generations

Source: /studio/observability/evaluations/advanced-guides/num-generations

> Run a non-deterministic task several times per record with num_generations to reduce variance.

When your task is non-deterministic (for example, `temperature > 0`), a single generation per input may not give you a reliable picture. Set `num_generations=N` to run the task N times per record. The SDK aggregates per-record mean and standard deviation automatically.

### Usage

```python
import asyncio
import os

from mistralai.evaluations import (
    Evaluation, Evaluator, Goal, Mistral, ScorerContext, System, TaskContext,
)

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

dataset = [
    {"prompt": "What is the capital of France?", "expected": "Paris"},
    {"prompt": "What is 2+2?", "expected": "4"},
]

async def task(ctx: TaskContext) -> str:
    response = await client.chat.complete_async(
        model=str(ctx.system.params["model"]),
        temperature=float(ctx.system.params["temperature"]),
        messages=[{"role": "user", "content": ctx.input_record["prompt"]}],
    )
    return str(response.choices[0].message.content)

def scorer(ctx: ScorerContext) -> int:
    return 1 if ctx.input_record["expected"].lower() in str(ctx.output).lower() else 0

async def main():
    run = await client.evaluation.run(
        evaluation=Evaluation(name="Variance check"),
        dataset=dataset,
        task=task,
        system=System(
            name="small-t09",
            params={"model": "mistral-small-latest", "temperature": 0.9},
        ),
        evaluators=[
            Evaluator(
                name="accuracy",
                description="1 if expected answer is in the output.",
                scorer=scorer,
                goal=Goal.gte(0.5),
            )
        ],
        num_generations=3,
    )
    run.show(level="generations")

asyncio.run(main())
```

### How it works

With `num_generations=3`, the SDK:

1. Runs the task 3 times per input record.
2. Scores each generation independently.
3. Computes per-record statistics (mean, std) across the 3 generations.
4. Computes overall run statistics across all records.

Use `run.show(level="generations")` to see the per-generation breakdown.

#### Order and concurrency

Requires SDK **0.11.5+**.

From SDK **0.11.10**, the generations of one record run in parallel, like different records. `max_concurrency` (default 10) counts generations in progress across the whole run, each one a task call and its scoring.

With `max_concurrency=3`, the 3 generations of a single record run at once. With `max_concurrency=10` and `num_generations=3` on 100 records, at most 10 task calls run at once, not 30. This keeps the load on the model (and its rate limits) the same whatever `num_generations` is.

Before 0.11.10, the generations of one record ran one after the other, and `max_concurrency` counted records.

Generations can finish in any order, but `run.output_records[i].generations` stays in generation order. A record is complete (its record metadata computed, `on_record` called) after the run scores all its generations. Some tasks must not run twice at once for the same record, such as a task that writes to a file per record. Such a task can read `ctx.generation_index` to keep its attempts apart, or set `max_concurrency=1` to run every generation one after the other.

#### Know which generation runs

Requires SDK **0.11.5+**.

`ctx.generation_index` tells the task which attempt it produces, from 0 to `num_generations - 1`, and the scorer receives the same index with that generation's output. Use it to vary something on purpose per attempt, such as a seed, or to log which attempt a trace belongs to, instead of counting calls yourself:

```python
async def creative_task(ctx: TaskContext) -> str:
    response = await client.chat.complete_async(
        model=str(ctx.system.params["model"]),
        temperature=float(ctx.system.params["temperature"]),
        random_seed=ctx.generation_index,  # 0, 1, 2: a different, reproducible sample per attempt
        messages=[{"role": "user", "content": ctx.input_record["prompt"]}],
    )
    return str(response.choices[0].message.content)

def scorer(ctx: ScorerContext) -> float:
    print(f"scoring generation {ctx.generation_index}")
    return 1.0 if ctx.input_record["expected"] in str(ctx.output) else 0.0
```

### pass@k and pass^k

Requires SDK **0.11.4+**.

The plain mean over all generations hides how often the task succeeds *at all*. Declare
[pass statistics](/studio/observability/evaluations/statistics#pass-k-pass-k) to measure that success rate: `Statistic.pass_at(threshold=...)`
is pass@k, the estimated probability that at least one of the k generations of a record passes, and
`Statistic.pass_k(threshold=...)` is pass^k, that all k pass. `k` defaults to `num_generations`:

```python
run = await client.evaluation.run(
    evaluation=Evaluation(name="Variance check"),
    dataset=dataset,
    task=creative_task,
    system=system,
    evaluators=[
        Evaluator(
            name="accuracy",
            scorer=scorer,  # 1.0 when the expected answer is in the output, else 0.0
            statistics=[
                Statistic.pass_at(threshold=1.0, goal=Goal.gte(0.8)),  # pass@3 on this run
                Statistic.pass_k(threshold=1.0),                        # pass^3: all 3 generations correct
                Statistic.avg(),                                        # mean over all generations
            ],
        )
    ],
    num_generations=3,
)
```

A record whose generation errored has fewer than `num_generations` generations with a successful score and is excluded
from the pass statistics (when `k = num_generations`), so one failed generation does not count as a
failure of the whole record. The statistics are recomputed when you filter records in Studio, and
they take goals like any other statistic.

### When to use it

- **Comparing temperatures**: run the same prompt at different temperatures to measure stability.
- **Noisy tasks**: tasks that produce meaningfully different outputs on each call.
- **Confidence intervals**: get a sense of how reliable your scores are before drawing conclusions.

### Example: comparing temperatures

```python
import asyncio
import os

from mistralai.evaluations import Evaluation, Evaluator, Goal, Mistral, System, ScorerContext, TaskContext

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

dataset = [
    {"prompt": "What is the capital of France?", "expected": "Paris"},
    {"prompt": "Which planet is known as the Red Planet?", "expected": "Mars"},
]

async def task(ctx: TaskContext) -> str:
    response = await client.chat.complete_async(
        model=str(ctx.system.params["model"]),
        temperature=float(ctx.system.params["temperature"]),
        messages=[{"role": "user", "content": ctx.input_record["prompt"]}],
    )
    return str(response.choices[0].message.content)

def scorer(ctx: ScorerContext) -> int:
    return 1 if ctx.input_record["expected"].lower() in str(ctx.output).lower() else 0

async def main():
    for temp in [0.0, 0.3, 0.7, 1.0]:
        run = await client.evaluation.run(
            evaluation=Evaluation(name="Temperature Impact"),
            dataset=dataset,
            task=task,
            system=System(
                name=f"small-t{temp}",
                params={"model": "mistral-small-latest", "temperature": temp},
            ),
            evaluators=[Evaluator(name="accuracy", description="1 if expected answer is in the output.", scorer=scorer, goal=Goal.gte(0.5))],
            num_generations=5,
            tags=[f"temperature:{temp}"],
        )

asyncio.run(main())
```

In Studio, each run has its `System` recorded. You can compare score distributions across temperatures at a glance. See [System params](/studio/observability/evaluations/system-params) for details.
