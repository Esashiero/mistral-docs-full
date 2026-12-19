# Read your results from code

Source: /studio/observability/evaluations/advanced-guides/read-results

> List projects, evaluations and runs, and search runs across evaluations, from the Evaluation SDK.

Requires SDK **0.11.6+**.

Every run is stored in Studio. To build your own report (a nightly summary, a small dashboard), read
the projects, evaluations and runs back from code with the same `client` you run evaluations with.

```python
import os

from mistralai.evaluations import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])
```

### List projects and evaluations

`project.beta.list()` and `evaluation.beta.list()` return one page at a time: `results`, the total `count`,
and `next`, which is `None` on the last page. A page holds 50 items by default and at most 100
(`page_size`). Your starred items come first, then the newest.

```python
projects = await client.project.beta.list(q="support")  # name or slug contains "support"
for project in projects.results:
    print(project.slug, project.created_at)

evaluations = await client.evaluation.beta.list("support-agent", page_size=100)
for evaluation in evaluations.results:
    print(evaluation.slug, evaluation.tags)
```

To read every page:

```python
page_number = 1
while True:
    page = await client.evaluation.beta.list("support-agent", page=page_number, page_size=100)
    for evaluation in page.results:
        ...
    if page.next is None:
        break
    page_number += 1
```

A listed project also carries `evaluations`, a short preview of its newest evaluations (id, name and slug).
It is capped: use `evaluation.beta.list()` for all of them.

### Read the runs of an evaluation

`evaluation.beta.list_runs()` returns the evaluation's runs, newest first. Each run carries its `status`,
whether its goals passed (`passed`, `goal_results`), its `statistics`, and how many records it covers:
`record_count` records uploaded, of which `failed_record_count` had a failed task or score. Failed tasks and
scores are left out of the statistics and goals.

```python
runs = await client.evaluation.beta.list_runs("nightly-support", page_size=1)
latest = runs.runs.results[0]
print(latest.status, latest.passed, f"{latest.failed_record_count}/{latest.record_count} failed")
latest.show()  # statistics, goals and run scores, as Studio shows them
```

`evaluation.beta.get_run(run_id)` reads one run, and `evaluation.beta.list_records(run_id)` its records with
their outputs and scores.

The run read with `get_run()` (or returned when you create one) carries its `evaluation`, its `project` and
`run_url`, its page in Studio (SDK **0.12.0+**):

```python
run = await client.evaluation.beta.get_run(run_id)
print(run.project.slug, run.evaluation.slug, run.run_url)
```

### Search runs across evaluations

To find runs across a whole project, use the run search of the public `mistralai` client. The `client` above
already has it, under `client.beta.observability.evaluations`. It filters on projects, evaluations, tags,
metadata, goal status, scores, system and creator.

```python
project = await client.project.beta.get("support-agent")

failed = client.beta.observability.evaluations.runs.search_all(
    page_size=50,
    evaluation_run_filter_input={
        "project_ids": [project.id],
        "tags": {"combinator": "or", "values": ["nightly"]},
        "goal_filters": {"filters": [{"values": ["failed"]}]},
    },
)
for run in failed.runs.results:
    print(run.evaluation.slug, run.name, run.created_at)
```

Each result names its evaluation and project (`run.evaluation`, `run.project`). In async code, call
`search_all_async` with the same arguments.

To sync results on a schedule, filter on status and last update. `statuses` keeps runs in any of the listed
statuses (`pending`, `running`, `completed`, `failed`, `cancelled`). `updated_since` keeps runs updated at or
after that time, so a run that started before your last check and finished after it is included. A datetime
without a timezone is read as UTC.

```python
from datetime import datetime, timezone

last_check = datetime(2026, 12, 1, 9, 0, tzinfo=timezone.utc)
finished = client.beta.observability.evaluations.runs.search_all(
    page_size=50,
    evaluation_run_filter_input={
        "project_ids": [project.id],
        "statuses": ["completed", "failed"],
        "updated_since": last_check,
    },
)
```

`statuses` and `updated_since` need a `mistralai` release that includes them.
