# Retry failed records

Source: /studio/observability/evaluations/advanced-guides/retry-failed-records

> Retry only the failed records of an evaluation run and patch the results in place.

Evaluations can fail partially: a transient API error, a rate limit, or a bug in your scorer. Instead of rerunning the entire evaluation from scratch, the SDK lets you retry only the failed records and patch the results in place.

### Why it matters

A typical evaluation run can involve hundreds or thousands of LLM calls. If 5 out of 500 records fail, rerunning everything wastes time and money. `retry_failed_records()` identifies which records failed (at the generation or scoring level), reruns only those, and patches the original run so your results stay in one place in Studio.

### Basic workflow

```python
import asyncio
import os

from mistralai.evaluations import (
    Evaluation, Evaluator, Mistral, ScorerContext, System, TaskContext,
)

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

dataset = [
    {"prompt": "Say hello", "expected": "hello"},
    {"prompt": "Say goodbye", "expected": "goodbye"},
]

async def task(ctx: TaskContext):
    response = await client.chat.complete_async(
        model=str(ctx.system.params["model"]),
        messages=[{"role": "user", "content": ctx.input_record["prompt"]}],
    )
    return str(response.choices[0].message.content)

def scorer(ctx: ScorerContext):
    return 1 if ctx.input_record["expected"] in str(ctx.output).lower() else 0

async def main():
    system = System(name="mistral-small", params={"model": "mistral-small-latest"})

    # Step 1: run the evaluation
    run = await client.evaluation.run(
        evaluation=Evaluation(name="My Eval"),
        system=system,
        dataset=dataset,
        task=task,
        evaluators=[Evaluator(name="accuracy", scorer=scorer)],
    )

    # Step 2: if some records failed, retry them
    result = await client.evaluation.retry_failed_records(
        run_id=run.run_id,
        dataset=dataset,
        task=task,
        evaluators=[Evaluator(name="accuracy", scorer=scorer)],
        system=system,
    )
    print(f"Retried: {result.retried_count}, Patched: {result.patched_count}")

asyncio.run(main())
```

### Fixing the task before retrying

You don't have to retry with the same task. If failures were caused by a bug in your code, fix it and pass the corrected version. Keep everything else as in the original run: `num_generations`, the evaluators (names and `num_scores`), the run evaluators if you pass them, and the `system`. A mismatch raises a `ValueError`.

```python
# Fix the task, retry only the failed records
async def fixed_task(ctx: TaskContext):
    response = await client.chat.complete_async(
        model=str(ctx.system.params["model"]),
        messages=[{"role": "user", "content": ctx.input_record["prompt"]}],
    )
    return str(response.choices[0].message.content)

result = await client.evaluation.retry_failed_records(
    run_id=run.run_id,
    dataset=dataset,
    task=fixed_task,
    evaluators=[Evaluator(name="accuracy", scorer=scorer)],
    system=system,
)
```

### Failed records are not scored

Evaluators don't run on a failed generation, so it is missing from the statistics and goals (as is a failed score). A run where half the records failed can still show a perfect average. Only when no score succeeds at all does the run goal fail, with the reason (`0/4 scores, 4 scorer errors`). Check how many failed before reading the scores:

```python
run = await client.evaluation.run(...)
if run.failed_record_count:
    print(f"{run.failed_record_count}/{len(run.output_records)} records failed")
```

`run.show()` prints the same line, and the [workflow evaluation plugin](/studio/observability/evaluations/workflows-plugin) returns it as `EvalResult.failed_record_count`. This needs SDK **0.10.0+**.

### What happens

1. Studio selects the records to retry, server-side: records with no output, a generation count different from `num_generations`, a generation whose status is not `"success"`, a score whose status is not `"success"`, or missing scores for the supplied evaluators.
2. Only those records are re-processed with the provided task and evaluators.
3. Successful results are patched into the original run.
4. If you pass `run_evaluators` to this call, their scores are recomputed with the updated data. Run evaluators are not recomputed otherwise.

The original run in Studio is updated in place. No duplicate runs, no manual cleanup.

### Keeping record metadata

A patched record replaces the failed one whole, its metadata included. If the run derived per-record metadata with `record_metadata`, pass the same callback to the retry so the retried records get theirs (SDK **0.11.3+**):

```python
result = await client.evaluation.retry_failed_records(
    run_id=run.run_id,
    dataset=dataset,
    task=task,
    evaluators=[Evaluator(name="accuracy", scorer=scorer)],
    system=system,
    record_metadata=lambda ctx: {"output_len": len(str(ctx.record.generations[0].output))},
)
```

Without it, a retried record has no metadata.

### Runs that kept fields local

A run recorded with `redaction=` (SDK **0.11.7+**) keeps the same fields local when retried: nothing to pass. A run made with a `Redaction` subclass (its own `redact_text`) needs it back: `retry_failed_records(..., redaction=ExampleRedaction(...))`, because Studio doesn't store it. Studio matches your records by what it stored. Records that differ only by redacted fields can't be told apart, so the retry raises a `ValueError`. Give each record an `id` field that isn't redacted. Run scores aren't recomputed on such a run (`run_scores_recomputed=False`): Studio doesn't hold the fields the run evaluators read. Refer to [Keep some fields local](/studio/observability/evaluations/advanced-guides/local-mode#keep-some-fields-local).

### Where failed records show up

The run keeps a count of its uploaded records and of those whose task or at least one score failed. The API exposes it as `record_count` and `failed_record_count`.

Studio shows the count on the run list (for example, "3 failed"), on the run page next to the objectives, and in the run comparison. After a retry or a rescore, the count only includes the records that still fail. Runs created before this count existed don't show it until they are retried or rescored.

### API reference

`client.evaluation.retry_failed_records(...)` takes the following parameters:

| Parameter | Type | Description |
|-----------|------|-------------|
| `run_id` | `str` | **Required.** ID of the run containing failed records. |
| `dataset` | `Sequence[Mapping[str, Any]]` | **Required.** Same dataset used in the original run. |
| `task` | `TaskFunction` | **Required.** Task function (can be a corrected version). |
| `evaluators` | `list[Evaluator]` | **Required.** Evaluators to re-score with. |
| `run_evaluators` | `list[RunEvaluator]` | Run-level evaluators to recompute after patching. |
| `num_generations` | `int` | Number of generations per record (default: `1`). |
| `record_metadata` | `RecordMetadataFunction` | Callback deriving each retried record's metadata, as in `run()`. It replaces the failed record's metadata. |
| `system` | `System` | System params to inject into the task. |
| `max_concurrency` | `int` | Maximum concurrent generations (task call and scoring), across records (default: `10`). |
| `redaction` | `Redaction` | Only for a run made with a `Redaction` subclass: the same subclass, because Studio doesn't store its `redact_text`. A run with a plain `Redaction` reapplies it by itself (0.11.7+). Refer to [Keep some fields local](/studio/observability/evaluations/advanced-guides/local-mode#keep-some-fields-local). |
| `upload_batch_size` | `int` | Batch size for uploading patched results (default: `10`). |

It returns a `RetryFailedRecordsResult`:

| Field | Type | Description |
|-------|------|-------------|
| `run_id` | `str` | ID of the run that was retried. |
| `retried_count` | `int` | Number of records that were retried. |
| `patched_count` | `int` | Number of records successfully patched. |
| `run_scores_recomputed` | `bool` | Whether run-level scores were recomputed. |
| `records` | `dict[str, EvaluationRunRecord]` | The retried records (outputs, scores, metadata), by their ID in the run, in dataset order. `dataset_record_id` links each to its Studio dataset record. |
