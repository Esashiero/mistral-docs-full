# Compare runs against a baseline

Source: /studio/observability/evaluations/advanced-guides/comparing-runs

> Compare evaluation runs with client.evaluation.compare(): verdicts per metric on the records both runs share, the records behind them, and a CI gate.

Requires SDK **0.11.6+**.

You changed a prompt or a model and ran your evaluation again. `compare()` tells you whether the new run is better
or worse than the one you trust, on the records both runs share, and whether a CI check should pass. It only reads
runs that already exist: nothing is launched.

### Compare runs

```python
import asyncio
import os

from mistralai.evaluations import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

async def main() -> None:
    report = await client.evaluation.compare(
        baseline="<baseline run id>",
        candidates=["<candidate run id>", "<another candidate run id>"],
    )
    print(report.to_markdown())
    print(report.url)  # the comparison in Studio

asyncio.run(main())
```

- `baseline` and each candidate are a run id, the `EvaluationRun` that `run()` returns, or an
  `EvaluationRunResponse`.
- All runs belong to the baseline's evaluation. A candidate from another evaluation raises
  `EvaluationRunNotInEvaluationError`.
- 1 to 10 candidates, no run twice, and the baseline is not a candidate (`ValueError` otherwise).

### Read the report

`compare()` returns a `ComparisonReport`. `report.candidates` keeps the order of the call, and
`report.candidate("<run id>")` finds one. Each `ComparedCandidate` holds:

- `summary`: one or two sentences, for example
  `Worse on actionability: 6 records go from pass to fail. Cost up 2.6x (outside the gate).`
- `gate`: the CI decision, `pass`, `fail` or `inconclusive`, with its `reasons` (`code`, `metric_id`, `message`).
- `metrics`: one row per evaluator statistic, with the baseline and candidate values on the common records, the
  `delta`, and a `verdict`.
- `records`: how many records were compared (`matched`), set aside, or only in one run.
- `comparability`: what may distort the comparison (a different dataset, a judge that changed, a run in error).
  It also warns, with the code `large_change_not_tested`, when a metric of the gate gets worse by at least
  10 points (share of records that meet the goal) or 10% of the baseline value (mean) but the test can't
  confirm it, usually because there are too few records. You get one warning per evaluator.
  The gate doesn't fail on it: refer to the records before you trust a `pass`.

#### Verdicts

A verdict says what a paired test supports, never more:

| Verdict | Meaning |
|---|---|
| `better`, `worse` | A paired test shows a difference (after correction across the metrics of the gate). |
| `no_detected_difference` | The test ran and found no difference. It does not prove the runs are equal. |
| `not_enough_data` | Too few common records to test. |
| `not_tested` | No test exists for this statistic (pass@k): the difference is shown without a verdict. |
| `not_comparable` | The metric changed between the runs (evaluator, goal or direction). |
| `changed` | A metric with no direction moved. |

Only the metrics of evaluators with a goal count in the gate (`counts_in_gate`). The others, such as cost or
latency, still get a verdict, shown under **Not counted in the verdict** in `to_markdown()`.

### Read the records behind a verdict

`report.records()` returns the record pairs of one candidate: each record of the baseline next to the same
record in the candidate, with their inputs, outputs, scores and rationales. Use it to see which records got
worse before fixing the prompt.

```python
records = await report.records(
    "run_43",
    change="worse",
    evaluator=actionability,
    order_by=actionability,
    limit=20,
)
print(records.change_counts)  # all=57 worse=7 better=2 unchanged=47 set_aside=1
for pair in records.pairs:
    actionability_change = pair.evaluator("actionability")
    print(pair.candidate.input, actionability_change.transition, actionability_change.deltas)
```

- `change` keeps the pairs that got `"worse"` (pass to fail, or a new error), `"better"` (fail to pass),
  `"unchanged"`, or `"set_aside"` (records the report sets aside, such as a record missing from one run). None
  keeps every pair.
- `evaluator` is the evaluator `change` looks at, as an `Evaluator` or its name. None looks at every evaluator:
  a record is then worse when at least one evaluator got worse.
- `order_by` puts the biggest drop of an evaluator's score first. Without it, pairs keep a stable order.
- `limit` caps the number of pairs. None, the default, reads every pair.
- `records.change_counts` counts every pair, whatever `change` and `limit` kept.

`records.to_pandas()` gives one row per pair, with `<evaluator>.transition`, `<evaluator>.baseline`,
`<evaluator>.candidate` and `<evaluator>.delta` columns. It needs pandas (`pip install pandas`).

### Check it in CI

```python
report = await client.evaluation.compare(baseline=nightly_run_id, candidates=[pr_run_id])
print(report.to_markdown())
report.raise_for_gate()
```

`raise_for_gate()` raises `ComparisonGateFailedError` when a candidate is worse on a metric of the gate, and
`ComparisonGateInconclusiveError` when nothing in the gate could be tested (too few common records, a run still
running or with too many errors). Both derive from `ComparisonGateError` and carry the `candidate`, its
`decision` and its `reasons`, so the CI knows which metric blocks without parsing a sentence:

```python
from mistralai.evaluations import ComparisonGateError

try:
    report.raise_for_gate()
except ComparisonGateError as error:
    for reason in error.reasons:
        print(reason.code, reason.metric_id, reason.message)
    raise
```

To let an inconclusive comparison pass with a warning, call `report.raise_for_gate(allow_inconclusive=True)`.

To branch on the outcome without an exception, read `report.decision`: the worst gate decision of the
candidates, `fail`, else `inconclusive`, else `pass`. It is the raw decision: `allow_inconclusive` only changes
what `raise_for_gate()` does.

```python
if report.decision == "fail":
    post_comment(report.to_markdown())
```

### Errors

- `EvaluationRunNotInEvaluationError`: a candidate is not in the baseline's evaluation, or is not visible to your
  API key.
- `ComparisonWorkLimitExceededError`: the runs hold too many scores to compare in one call. Compare fewer
  candidates at once.

Both derive from `ObservabilityAPIError`.
