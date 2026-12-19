# Compare runs in a workflow

Source: /studio/observability/evaluations/workflows-plugin/comparing-runs

> Compare evaluation runs from a workflow with evaluation.compare(), and fail the workflow on a regression.

Requires plugin **0.9.5+**.

`evaluation.compare()` compares runs from a workflow, as the SDK's `client.evaluation.compare()` does: is the new
run better or worse than the one you trust, on the records both runs share, and should the check pass. It only
reads runs that already exist: nothing is launched. The report, its verdicts and its CI decision are the SDK's: see
the SDK's [Comparing Runs](/studio/observability/evaluations/advanced-guides/comparing-runs) guide to read them.

### Compare a run to a baseline

A regression is a result, not a failure of the workflow: the workflow completes and tells you. Here a nightly
evaluation compares tonight's run to the one you trust and posts the report to Slack when it is worse:

```python
from mistralai.workflows import activity, workflow
from mistralai.workflows.plugins.evaluations import evaluation

@activity(name="post-to-slack")
async def post_to_slack(markdown: str) -> None:
    ...  # your Slack webhook or connector

@workflow.define(name="nightly-eval")
class NightlyEval:
    @workflow.entrypoint
    async def run(self, baseline_run_id: str) -> str:
        result = await evaluation.run(dataset=..., task=..., evaluators=[...])
        report = await evaluation.compare(baseline=baseline_run_id, candidates=[result])
        if report.decision != "pass":
            await post_to_slack(report.to_markdown())
        return report.decision  # "pass", "fail" or "inconclusive": the workflow completes either way
```

`report.decision` is the worst decision among the candidates: `fail` when one is worse, else `inconclusive` when
one could not be decided, else `pass`.

- `baseline` and each candidate are a run id or the result of `evaluation.run()` (or `evaluation.rescore()`).
- All runs belong to the baseline's evaluation, 1 to 10 candidates, no run twice, and the baseline is not a
  candidate. An invalid list fails the workflow at once with a `ValueError`.
- One `eval: compare runs` activity reads the comparison. A candidate from another evaluation, or runs with too many
  scores to compare at once, fail the workflow with Studio's reason.

`compare()` returns the SDK's `ComparisonReport`: `report.candidates`, `report.to_markdown()`, and `report.url` (the
comparison in Studio, when the console URL is known).

### Fail the workflow on a regression

When something only reads the workflow's status (a CI job that waits for it, for instance), make a regression fail
it: `report.raise_for_gate()` fails the workflow without retry when a candidate does not pass, with the reasons in
the failure message:

```text
Run #67 failed: Worse on answers_the_question (14 records from pass to fail).
- answers_the_question (avg): 0.956 → 0.559 (-0.397), 95% interval -0.551 to -0.244: worse.
```

A `fail` raises `ComparisonGateFailedError`, an `inconclusive` raises `ComparisonGateInconclusiveError` (or only
warns with `allow_inconclusive=True`), as in the SDK. Both fail the workflow instead of its workflow task, which
Temporal would retry forever. To decide yourself, catch them; import them from the plugin's sandbox-safe types:

```python
from mistralai.workflows.plugins.evaluations.types import ComparisonGateFailedError

try:
    report.raise_for_gate()
except ComparisonGateFailedError as error:
    regressions = [reason.message for reason in error.reasons]  # e.g. open a ticket from an activity
```
