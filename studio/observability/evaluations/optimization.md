# Optimize prompts and parameters

Source: /studio/observability/evaluations/optimization

> Automatically search for the best prompt or parameters by scoring variations against your existing evaluators.

Optimization turns an evaluation into a search: instead of measuring a single prompt or set of system params, the SDK automatically explores variations of it and returns the best one it finds — scored against the same evaluators you already use.

You keep your `dataset`, `task`, and `evaluators`. You mark which parameters are free to change, pick a search strategy, and call `client.evaluation.optimize()`.

```
Dataset  →  Task  →  Evaluators  →  Optimizer  →  Best parameters
```

> **Info:**
>
> Optimization requires `mistralai-evaluations` **0.6.0+**. Like the rest of offline evaluations, it is available to Enterprise-tier organizations only.

### Mental model

- **Search space** — the parameters you let the optimizer change (a system prompt, a temperature, a threshold), declared with `Tunable` slots inside a `TunableSystem`.
- **Score** — what an evaluator returns for a candidate: one number per record (plus its run-level average), exactly like in `evaluation.run()`.
- **Objective** — the single, higher-is-better number the optimizer maximizes. It is derived from your evaluators' scores: each evaluator's [direction](/studio/observability/evaluations/goals#direction-and-normalization) sets which way is better, and the scores are combined into one objective. A [`Goal`](/studio/observability/evaluations/goals) threshold additionally acts as a **gate** — a candidate that misses it can't win.
- **Candidate** — one concrete set of system params the optimizer tries (the `Tunable` slots filled with specific values). Each candidate is a real evaluation run, visible in Studio.
- **Optimizer** — the search strategy that proposes new candidates from the results of past ones. Two are built in: `SimpleOptimizer` and `GEPA`.

### Declaring a search space

A `TunableSystem` has the same shape as the [`System`](/studio/observability/evaluations/system-params) you pass to `evaluation.run()`, but any parameter can be wrapped in `Tunable(...)` to mark it as optimizable. Plain values stay fixed.

```python
from mistralai.evaluations import Tunable, TunableSystem

system = TunableSystem(
    name="candidate",
    params={
        "instruction": Tunable("Summarize the text."),  # optimized
        "model": "mistral-small-latest",                # fixed
        "temperature": Tunable(0.7, bounds=(0.0, 1.0)), # optimized, clamped to [0, 1]
    },
)
```

- The **seed** value (the argument to `Tunable`) is where the search starts — it becomes the baseline (generation `0`).
- `bounds=(low, high)` constrains numeric slots; proposals are clamped to the range.
- Your task reads every slot from `ctx.system.params`, exactly as with `evaluation.run()`. During the search the SDK materializes each candidate's values before calling your task, so `ctx.system.params["instruction"]` always holds the candidate being evaluated.

At least one `Tunable` slot is required — otherwise there is nothing to search over.

### A first optimization

This example optimizes a summarization instruction against two evaluators that pull in opposite directions — `coverage` (keep the key facts) and `conciseness` (compress hard). The optimizer has to evolve an instruction that balances both.

```python
import asyncio
import os
from typing import TypedDict

from mistralai.evaluations import (
    GEPA,
    Evaluation,
    Evaluator,
    Mistral,
    Project,
    Score,
    ScorerContext,
    TaskContext,
    Tunable,
    TunableSystem,
)

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

class Item(TypedDict):
    text: str
    facts: list[str]  # key facts a faithful summary must preserve

dataset: list[Item] = [
    {"text": "The Eiffel Tower was designed by Gustave Eiffel and completed in 1889 in Paris. "
             "Standing 330 metres tall, it was the world's tallest structure for 41 years.",
     "facts": ["Gustave Eiffel", "1889", "330", "Paris"]},
    # ... more records
]

async def task(ctx: TaskContext) -> str:
    response = await client.chat.complete_async(
        model=str(ctx.system.params["model"]),
        messages=[
            {"role": "system", "content": str(ctx.system.params["instruction"])},
            {"role": "user", "content": ctx.input_record["text"]},
        ],
    )
    return str(response.choices[0].message.content)

def coverage(ctx: ScorerContext) -> Score:
    facts = ctx.input_record["facts"]
    raw = str(ctx.output).lower()
    hits = [f for f in facts if f.lower() in raw]
    value = len(hits) / len(facts) if facts else 1.0
    return Score(value=value, rationale=f"{len(hits)}/{len(facts)} facts kept")

def conciseness(ctx: ScorerContext) -> Score:
    source_words = len(str(ctx.input_record["text"]).split())
    summary_words = len(str(ctx.output).split())
    ratio = summary_words / source_words if source_words else 1.0
    value = max(0.0, min(1.0, (0.6 - ratio) / 0.4))  # full marks at <=20% of source
    return Score(value=value, rationale=f"{summary_words}/{source_words} words")

async def main():
    result = await client.evaluation.optimize(
        project=Project(name="Summarization"),
        evaluation=Evaluation(name="Summary Prompt Optimization"),
        dataset=dataset,
        task=task,
        evaluators=[
            # no goal, no explicit direction → the optimizer maximizes them
            Evaluator(name="coverage", scorer=coverage),
            Evaluator(name="conciseness", scorer=conciseness),
        ],
        system=TunableSystem(
            name="candidate",
            params={
                "instruction": Tunable("Summarize the text."),  # optimized
                "model": "mistral-small-latest",                # fixed
            },
        ),
        algo=GEPA(max_metric_calls=200, holdout=0.2),
        steer="Summaries drop the key numbers from the source — keep them.",
        tags=["optimization"],
    )

    result.show()
    if result.winner is not None:
        print("Best instruction:", result.winner.system["instruction"])

asyncio.run(main())
```

Every candidate is a normal evaluation run: filter them in Studio by the `optimization:*` tag the SDK adds, and use **Compare** to inspect the trajectory.

`dataset` accepts the same values as in `evaluation.run()`: inline records, or a [Studio dataset](/studio/observability/evaluations/datasets#use-a-studio-dataset) selected with `Dataset(id=...)` or `Dataset(slug=...)`. The SDK resolves a Studio dataset once, before the search starts, and every candidate run stays linked to it in Studio. Studio datasets require SDK **0.9.0+**.

### Steering the optimizer

Evaluators tell the optimizer *how* it's scored; `steer` tells it *what problem you're trying to fix* — the reason you launched the run. It's free text, and the default reflective mutator reads it when diagnosing failures, so the rewrites target your intent instead of only whatever the scores happen to surface:

```python
steer="Reduce hallucinations when the retrieved context doesn't contain the answer."
```

`steer` never changes the objective or the gates (those stay derived from your evaluators' [goals](/studio/observability/evaluations/goals)); it only orients the default mutator's diagnosis. It is also recorded on the optimization and shown in Studio. It is capped at **4,000 characters** — it's a goal statement, not a place to paste a whole document.

#### Code version and host

Like `evaluation.run()`, `optimize()` takes `git=` (`"off"`, `"commit"` or `"diff"`) and `host_info=` (SDK **0.11.3+**). They are captured once when the optimization starts and recorded on every candidate run, see [Code version](/studio/observability/evaluations/api-reference#code-version). The uncommitted diff (`git="diff"`) goes on the baseline's runs only: a candidate's own change is its [trial diff](#code-diffs-on-trials).

`optimize()` also takes `callbacks=` (SDK **0.11.7+**): your code at each moment of the search (`on_optimization_start`, `on_trial`, `on_optimization_end`, `on_error`) and of each candidate's runs, with `trial` filled in. For example, keep the outputs of the final test run of a local optimization. Refer to [Run your code during a run or an optimization](/studio/observability/evaluations/advanced-guides/callbacks).

The optimization page also shows the optimizer's settings (budget, patience, models...) in a **Settings** card. A custom optimizer chooses what it shows there: see [Optimizer settings](#optimizer-settings).

### Choosing an optimizer

Both optimizers work the same way from the outside — you pass one as `algo=` and read the same `OptimizeResult` back. They differ in how they search.

#### SimpleOptimizer (greedy hill-climb)

Starts from the seed and, each round, reflects on the current best's lowest-scoring records and proposes a rewrite. It keeps the rewrite only if it beats the current best on the **whole dataset**. The trajectory reads as a plain climb: gen 0, gen 1, gen 2…

```python
from mistralai.evaluations import SimpleOptimizer

algo = SimpleOptimizer(
    iterations=5,   # rewrites to try
    patience=3,     # stop after this many consecutive non-improvements
    reflection_model="mistral-small-latest",
    mutation_model="mistral-large-latest",  # defaults to reflection_model
)
```

Use it when you want a simple, legible baseline and have a small dataset. Because it validates on the same set it optimizes, it is greedier and can overfit or stall in a local optimum.

#### GEPA (Pareto-based reflective search)

A more robust, multi-objective optimizer. It splits your dataset into three roles and keeps a **Pareto frontier** — an archive of candidates that are best on *different* records — instead of a single champion.

```python
from mistralai.evaluations import GEPA

algo = GEPA(
    max_metric_calls=None,  # search budget in scored records; None = max(15 x pareto_size, 100),
                            # or no budget when only `iterations` is set
    pareto_size=None,       # fixed validation set; None = sized from the dataset (at most 50)
    minibatch_size=3,       # feedback examples reflected on each iteration
    holdout=0.2,            # fraction reserved for the final baseline-vs-winner number
    iterations=None,        # optional cap on mutation attempts
    patience=None,          # optional: stop after N attempts in a row without a strictly better best candidate
    random_seed=42,         # reproducible split / sampling / selection (default: 0)
    reflection_model="mistral-small-latest",
    mutation_model="mistral-large-latest",  # default: None, uses reflection_model
)
```

The three splits:

- **D_pareto** — a fixed validation set, the common yardstick every candidate is scored on.
- **D_feedback** — a pool from which a minibatch is drawn each iteration, epoch by epoch so every record is seen before any repeats. The optimizer reflects on failures here to propose the next candidate. A minibatch where the parent is already perfect is skipped, since there is nothing to fix.
- **Holdout** — an optional never-seen set used only at the end, to report an honest, selection-bias-free improvement of the winner over the baseline. Set `holdout=0` to disable (useful on small datasets where there is no room to spare). The final comparison then reuses `D_pareto`, the set the winner was selected on, so the reported improvement is optimistic and GEPA emits a warning.

By default, GEPA partitions the dataset with `pareto_size` and `holdout`. When `pareto_size` is not set, the holdout is carved first, `D_pareto` then takes half of the remaining records, at most 50, and `D_feedback` gets the rest. When you set `pareto_size`, `D_pareto` takes that many records first, the holdout is carved from the rest, and `D_feedback` gets what remains. To choose the partitions yourself, pass `split`:

- **A record key**, for example `GEPA(split="split")`: each record's value under that key is `"feedback"`, `"pareto"`, or `"holdout"`. Records with a missing or unknown label are skipped with a warning.
- **A callback** that returns the partitions. It must be deterministic and perform no I/O.

Explicit partitions take precedence over `pareto_size`, `holdout`, and shuffling.

**When it stops.** GEPA searches until its budget of scored records (`max_metric_calls`) runs out, or earlier on `iterations`, `patience`, or the two stop rules below. The budget counts the seed on `D_pareto`, the parent and the child on each minibatch, and every child that reaches `D_pareto`. The final holdout comparison is not counted. Each scored record runs your task and every evaluator once. The budget is checked between iterations, so the last one can overshoot it by up to `pareto_size + 2 x minibatch_size` records. Setting `iterations` without `max_metric_calls` replaces the budget: the search then makes at most that many attempts (skipped minibatches don't count), or fewer on `patience` or a stop rule.

Once the best candidate's run of all-perfect minibatches has covered the whole feedback pool (or, as a safety net, after three full epochs of all-perfect minibatches in a row, whatever the parents), nothing is left to reflect on there. If that candidate also maxes `D_pareto`, the search stops with `SCORE_CEILING`. If `D_pareto` still fails (a few hard cases that all landed in `D_pareto`), reflection moves onto `D_pareto` records so the search keeps learning from the failures it can see. This departs from the GEPA paper and can overfit `D_pareto`; the holdout comparison still decides the verdict. If those minibatches show no failure either, the remaining failures look like task or judge noise and the search stops with `NO_FEEDBACK_FAILURES`. `result.stop_reason` says which rule stopped the search.

Use GEPA for multi-objective problems, larger datasets, or whenever you want the holdout to guard against overfitting.

> **Tip:**
>
> **Start small, then scale**
>
> Begin with `SimpleOptimizer` and a handful of `iterations` to confirm your task and evaluators behave, then switch to `GEPA` for the real run. A cheap `reflection_model` with a stronger `mutation_model` is a good default: cheap diagnosis, bold rewrites.

### Direction, weights, and gates

Two things steer the optimizer, and they live in different places:

- **Direction** is metric semantics on the [`Evaluator`](/studio/observability/evaluations/goals#direction-and-normalization) (`direction="maximize"` / `"minimize"`). Left unset it's inferred from the goal (`gte` → maximize, `lte` → minimize), else the optimizer maximizes it. `weight` and `min_value`/`max_value` (normalization window) also live here — a `weight=0` evaluator is a pure constraint, excluded from the objective.
- **Threshold** — an evaluator's [`Goal`](/studio/observability/evaluations/goals) (`Goal.gte(0.6)`, `Goal.lte(0.1)`, `Goal.between(...)`) acts as a **gate**: a candidate that violates any threshold cannot win on aggregate score alone. Gate-passers are always ranked ahead of gate-violators.

```python
evaluators=[
    Evaluator(name="coverage", scorer=coverage, goal=Goal.gte(0.6)),       # must keep facts
    Evaluator(name="conciseness", scorer=conciseness, goal=Goal.gte(0.4)), # must compress
]
```

This is how you encode "don't sacrifice factuality to win on brevity." A hard floor is a *constraint*, not a bigger vote — that's why it's a `goal`, not a `weight`. A weighted mean can be gamed (an empty `"."` summary can score high on conciseness while failing accuracy), but a gate ranks gate-passers ahead of gate-violators before the mean is compared.

> **Warning:**
>
> **When no candidate clears the gates**
>
> A candidate only *wins* (`verdict == "success"`) if it clears every gate. If none does, there is no winner: the result is `best_attempt` (a candidate outscored the baseline but still fails a gate — surfaced as `result.best_attempt`) or `no_change`. A failing threshold never masquerades as a win.

### Reading the result

`optimize()` returns an `OptimizeResult`:

```python
result = await client.evaluation.optimize(...)

result.show()          # prints the winner (or best attempt) + full trajectory to the terminal

result.verdict         # "success" | "best_attempt" | "no_change"
result.summary         # one-line human summary, e.g. "0.50 → 0.72  (+0.22, +44%, success)"
result.stop_reason     # why the search stopped (an `OptimizationStopReason`, a string enum):
                       # "budget_exhausted" | "score_ceiling" | "no_feedback_failures"
                       # | "patience_exhausted" | "max_iterations"

# On "success", the winner (else None); on "best_attempt", the closest try that beat the baseline
best = result.winner or result.best_attempt
if best is not None:
    best.system        # {"instruction": "...", "model": "..."} — the full config
    best.score         # aggregate objective
    best.gain          # absolute delta vs baseline (+ best.gain_pct)
    best.scores        # per-evaluator breakdown: value, distribution, goal
    best.run_url       # link to the run in Studio

result.baseline.score  # the seed's score (baseline/winner scored on the same held-out set)

# Every candidate explored, in generation order
for c in result.trajectory:
    print(c.gen, c.score, c.gate, c.changed)
```

Because the baseline, winner, and best attempt are scored on the same held-out set, the reported `gain` is honest — not an artifact of the search picking a lucky configuration.

On a `success` or `best_attempt`, the optimizer also writes a best-effort **change descriptor** to the persisted optimization: a short `summary` of what changed in the system prompt or config, and a `rationale` for why the winner is better. It is generated at finalize and shown in Studio next to the baseline-vs-winner comparison (it isn't part of the returned `OptimizeResult`). When a custom optimizer sends a code diff per trial, the descriptor reads the winner's patches instead of the parameter values, and Studio shows each patch per file (see [Code diffs on trials](#code-diffs-on-trials)).

### Custom mutators

By default, both optimizers propose candidates with a reflective LLM mutator: it diagnoses the failures, then rewrites the tunable slots. To take full control over how candidates are proposed, pass your own async function as the algorithm's `mutator`:

```python
from mistralai.evaluations import GEPA
from mistralai.evaluations.optimization import MutationRequest, MutationResult

async def rewrite_instruction(request: MutationRequest) -> MutationResult:
    failures = request.parent.failures  # worst records, with outputs, scores, and rationales
    rewritten = await propose_rewrite(request.parent.overrides["instruction"], failures, request.steer)
    return MutationResult(
        overrides={"instruction": rewritten},
        hypothesis="Name each fact type explicitly to stop the model from dropping dates.",
    )

result = await client.evaluation.optimize(
    ...,
    steer="Reduce hallucinations when the retrieved context doesn't contain the answer.",
    algo=GEPA(iterations=8, mutator=rewrite_instruction),
)
```

`SimpleOptimizer(mutator=...)` works the same way.

`MutationRequest` carries:

| Field | Description |
|-------|-------------|
| `parent` | The candidate being mutated: its `overrides` (current tunable values), `aggregate` and `per_evaluator` scores, `gate_report`, and `failures` |
| `tunables` | The slots you can change |
| `objectives` | What each evaluator measures, with its direction and target |
| `history` | Prior attempts, with their overrides and scores |
| `steer` | The `steer` passed to `optimize()`, if any |

`MutationResult` carries `overrides` (the new values for some or all tunable slots) and an optional `hypothesis`, a one-line description of what the change tries, shown on the candidate in Studio.

A custom mutator composes with `steer`: read `request.steer` to fold the goal into your own logic. `steer` is recorded on the optimization and shown in Studio whether or not your mutator uses it.

### Optimizer settings

Requires SDK **0.11.3+**.

`Optimizer.config()` returns the settings an optimizer runs with. `optimize()` records them on the
optimization, and Studio shows them in the **Settings** card of the optimization page.

```python
class Optimizer:
    def config(self) -> dict[str, JsonValue] | None:
        return None  # default: no settings recorded
```

`SimpleOptimizer` and `GEPA` return every parameter as you set it, `None` for the ones they derive
at run time (for example `GEPA`'s budget when `max_metric_calls` is `None`). A `mutator` or `split`
function is recorded as its qualified name (`"my_package.mutators.rewrite"`):

```python
GEPA(patience=4).config()
# {"iterations": None, "pareto_size": None, "minibatch_size": 3, "patience": 4, "holdout": 0.2,
#  "split": None, "random_seed": 0, "reflection_model": "mistral-small-latest",
#  "mutation_model": None, "mutator": None, "max_metric_calls": None}
```

A custom optimizer overrides `config()` to show its own settings:

```python
@dataclass
class MyOptimizer(Optimizer):
    rounds: int = 10
    model: str = "mistral-medium-latest"

    def config(self) -> dict[str, JsonValue]:
        return {"rounds": self.rounds, "model": self.model}
```

The result must be a `dict` of JSON values (strings, numbers, booleans, `None`, lists and dicts), at
most 1 MB as JSON. When `optimize()` starts, before the optimization is created, a result that is not a
`dict` raises `TypeError`, and values that are not JSON or over 1 MB raise `ValueError`.

> **Warning:**
>
> The settings are stored and shown to everyone who can see the optimization. Never put credentials in
> them: API keys, tokens, passwords, or URLs and commands that embed one.

### Replicas on one evaluation

Requires SDK **0.11.4+**.

A custom optimizer can run one evaluation with more generations per record than the search, e.g. 3
replicas on the final test split while train and validation run once. Pass `num_generations=` to
`ctx.evaluate(...)`; `None` (the default) keeps the `num_generations` given to `optimize()`.

```python
class MyOptimizer(Optimizer):
    async def search(self, ctx: OptimizeContext) -> OptimizationResult:
        groups = self.split_dataset(ctx.dataset, ["train", "val", "test"], rng=ctx.rng)
        ...
        val = await ctx.evaluate(overrides, dataset=groups["val"], gen=gen, parent_id=parent, observation_type="val")
        test = await ctx.evaluate(
            overrides, dataset=groups["test"], gen=gen, parent_id=parent, observation_type="test",
            num_generations=3,  # this run only: each test record runs 3 times
        )
```

- The run stays an observation of its trial, like any other `ctx.evaluate` run, and Studio shows
  each record's mean and standard deviation over its generations.
- The candidate's scores (`aggregate`, `per_evaluator`) average every generation.
  `pass@k` / `pass^k` statistics with `k=None` take this run's value.
- From 1 to 100, as in `evaluation.run()`. `TypeError` when it is not an `int`, `ValueError` out of
  range, raised before the trial is created or anything runs.
- `SimpleOptimizer` and `GEPA` don't use it: every candidate run takes `optimize()`'s value.

### Code diffs on trials

Requires SDK **0.11.3+**.

An optimizer whose candidates are code (one commit per candidate) can show each trial's change in
Studio. Pass `diff=` to `ctx.evaluate(...)`: one unified patch from the parent candidate to this
one, as `git diff <parent> <candidate>` prints it.

```python
patch = subprocess.run(
    ["git", "diff", "--no-renames", "--no-color", "--no-ext-diff", parent_commit, commit, "--", ":/"],
    capture_output=True, check=True,
).stdout.decode("utf-8", errors="replace")

candidate = await ctx.evaluate(overrides, gen=gen, parent_id=parent_gen, rationale=hypothesis, diff=patch)
```

- The diff belongs to the **trial** (one per `gen`). It is stored when the trial is created, on its
  first recorded observation. A later observation of the same `gen` (validation, test) may pass the same
  diff again: the first diff of a `gen` wins, later ones are ignored and `Candidate.diff` returns the
  first one.
- Studio splits it per file in the trial's **Diff** tab. The change descriptor written at the end
  reads the winner lineage's patches instead of the parameter values.
- `GIT binary patch` blocks are dropped: binary files stay listed by git's `Binary files ... differ` line,
  without content.
- Size: over `MAX_TRIAL_DIFF_BYTES` (256,000 UTF-8 bytes, exported by
  `mistralai.evaluations.optimization`), the SDK keeps whole files in patch order until the cap, warns
  once, and records the left-out paths on the trial. It never raises for size.
- A blank `diff` (`""`, whitespace only) counts as no diff.
- `TypeError` when `diff` is not a `str`, `ValueError` when it contains a NUL byte.
- With `record_trial=False` or `local=True`, nothing is sent: the cleaned patch is only returned on
  `Candidate.diff`.

#### The final diff

Once the search knows its result, call `ctx.set_final_diff(patch)` with the change from the baseline to
the winner (or best attempt), as `git diff <baseline> <winner>` prints it. Studio shows it under
**Optimized system**, the code counterpart of the baseline/winner comparison.

```python
ctx.set_final_diff(git_diff(baseline_commit, winner_commit))
return OptimizationResult(...)
```

- The last call wins. Nothing is sent until `search()` returns; the patch is then stored on the
  result's trial (`final_diff` in its metadata, next to its own `diff`).
- Ignored when the search ends without a winner nor best attempt, and with `local=True`.
- Same checks and size cap as `diff=`. A blank patch means no code change and clears an earlier call.
  Without a final diff, Studio shows the winner's own diff
  when its parent is the baseline, and points to the trajectory otherwise.

The trial's `metadata` holds the patch under `diff`, plus `diff_truncated: true` and
`diff_omitted_files: [...]` when the cap cut it.

### Sensitive records

`optimize()` takes `redaction=Redaction(input=[...])` like `run()` (SDK **0.11.7+**): every candidate run is recorded without those fields. An exact copy of one of their values in a hypothesis is replaced by `[redacted]` before the trial is recorded. The prompts the optimizer writes are recorded as they are. Refer to [Keep some fields local](/studio/observability/evaluations/advanced-guides/local-mode#keep-some-fields-local).

### Rate limits and retries

Optimizations fan out many model calls — one candidate is a full evaluation run, and each generation adds the reflective mutator's diagnose/rewrite calls — so under load you may hit `429 Too Many Requests`. Lowering `max_concurrency` helps but doesn't eliminate them: rate limits are account-wide.

Your `task` and scorers call the model through **your** `Mistral` client, so that's where to make them resilient — the SDK does not silently retry on your behalf. Configure retries once on the client, and every completion your task/scorer makes will back off and retry transient errors (`429`, `500`, `502`, `503`, `504`):

```python
from mistralai.client.utils import BackoffStrategy, RetryConfig
from mistralai.evaluations import Mistral

client = Mistral(
    api_key="…",
    retry_config=RetryConfig(
        strategy="backoff",
        backoff=BackoffStrategy(
            initial_interval=1_000,   # 1s, then 2s, 4s… (jitter added by the SDK)
            max_interval=30_000,      # cap each wait at 30s
            exponent=2.0,
            max_elapsed_time=60_000,  # give up after ~60s so a call fails cleanly instead of hanging
        ),
        retry_connection_errors=False,
    ),
)
```

The SDK already retries its **own** internal model calls (the optimizer's reflective mutator), so a transient 429 there won't abort the whole optimization. You only need to handle your own `task` and scorer calls.

#### Failed records

Before scoring a candidate, `optimize()` runs its failed records once more, so a transient error no longer drags the candidate's score down. What still fails is shown to the mutator next to the candidate's scores, for example `correctness: avg 0.900 on 6/10 records, 4 failed`. The gates are unchanged. This needs SDK **0.10.0+**.

Since SDK **0.12.0**, the retry keeps what succeeded. A generation whose task failed runs again. When only a scorer failed, that scorer runs again without calling the task. A record missing generations still runs again whole.

A record that still fails after the retry counts as missing, not as a zero. It is `None` in the candidate's `instance_scores` (SDK **0.12.0+**, `0.0` before). The mutator doesn't see it in the failures, so an outage isn't treated as a real low score.

In GEPA's Pareto dominance, `None` ranks below any score, `0.0` included, and at the same mean the winner is the candidate with fewer failed records.

A custom optimizer or mutator that reads `instance_scores` must skip `None` entries, keeping the positions aligned across candidates:

```python
scores = [s for s in candidate.instance_scores if s is not None]
mean = sum(scores) / len(scores) if scores else None
```

### Next steps
