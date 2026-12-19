# Limits

Source: /studio/observability/evaluations/limits

> Limits enforced by the evaluations API, what happens when you exceed them, and how to restructure an evaluation.

The evaluations API enforces limits to keep the service stable under large or high-fan-out evaluations. They are set well above typical usage, so most evaluations never reach them.

This page lists every limit, what happens when you exceed it, and how to restructure an evaluation that does.

### Payload size

| Limit | Value | Applies to |
| --- | --- | --- |
| Request body size | **25 MB** | Any single HTTP request |
| JSON field size | **1 MB** | Each `input`, `output`, score `value`, and `metadata` object |
| Record size | **5 MB** | One output record (all its generations, scores, and metadata combined) |

A request over the body limit is rejected with **`413`**. An oversized field or record is rejected with **`422`** at validation. To store large blobs (documents, images, long transcripts), reference them by URL or ID instead of inlining them into a record.

How to fix each error:

- **`413`**: the whole request is over the body limit. Lower `upload_batch_size` to send fewer records per request.
- **`422` on a JSON field**: the 1 MB limit applies to each field of each record, not to a batch. A smaller batch doesn't help: shrink the oversized field itself.

#### Upload failures during a run

`evaluation.run()` and `evaluation.optimize()` upload results while they execute. The SDK handles upload failures in two ways:

- **Invalid payload or refused write** (`400`, `413`, `422`, or `403`): the run stops at the first rejected upload instead of processing the remaining records, and is marked `failed`. The error is raised as is, whatever `max_concurrency`. A `403` stops the run from SDK **0.11.0**: before, it was retried.
- **Any other failure** (network errors, `5xx`, and other `4xx` such as `401`, `404`, `408`, `409`, or `429`): the SDK retries the upload. A batch that still fails after 5 attempts fails the run. To change that number, set the `MISTRAL_EVAL_UPLOAD_MAX_FAILED_ATTEMPTS` environment variable (an integer of at least 1).

When an upload gets no answer (a timeout or a `504`, for example), the server may already have stored the batch. The SDK re-sends the same batch unchanged and treats a `409` on that re-send as "already uploaded", so the run continues. Only a `409` with the error code `EVALUATION_RUN_OUTPUT_RECORD_CONFLICT` (record uploads) or `EVALUATION_RUN_RETRY_CONFLICT` (failed-record patches) counts: any other `409` is retried like the other `4xx` errors above. Such a batch is never failed fast or counted against the retry limit.

Calls to the evaluations API use a timeout of at least 60 seconds. A longer `Mistral(timeout_ms=...)` still applies.

> **Info:**
>
> Fail-fast uploads and safe re-sends require SDK **0.9.0+**.

#### Reading API errors

A failed API call raises `ObservabilityAPIError` with `status_code`, `error_code`, and `details`. For validation failures (`422`), the message names the offending fields, and `details` lists them as `{"loc": [...], "msg": "..."}` entries:

```txt
API request failed with status 422 (VALIDATION_ERROR): records.0.input: JSON field exceeds the maximum allowed size of 1000000 bytes
```

The submitted values are never included in the message, in `details`, or in the SDK debug logs.

```python
from mistralai.evaluations import ObservabilityAPIError

try:
    ...
except ObservabilityAPIError as error:
    print(error.status_code, error.error_code, error.details)
```

A `403` has two causes, and the error message tells them apart:

- **The message says the feature is available only to Enterprise organizations: your organization isn't one.** Offline evaluations, datasets, and judges are available to Enterprise organizations only, so no role or permission fixes it. To get access, [contact sales](https://mistral.ai/contact). In the meantime, you can [run evaluations locally](/studio/observability/evaluations/advanced-guides/local-mode) with `local=True`: nothing is sent to Studio. This message requires SDK **0.11.0+**. Before, the error asked you to grant a role or to use `on_behalf_of=True`, which doesn't help.
- **Any other `403`: the caller lacks a permission.** The message names the caller (user or service account), the permissions involved (offline evaluations, datasets, or judges), and how to fix it on a managed workflow deployment: run the workflow with `on_behalf_of=True`, or grant the deployment's service account the `offline_evaluations_manager` role (`requested_roles` in the deployment API, `service_account_roles` in the Mistral MCP). It also includes the server's detail when there is one. See [Managed deployments](/studio/observability/evaluations/workflows-plugin#managed-deployments). This needs SDK **0.10.0+**. Before, the error asked you to check the API key, which was misleading for a service account that has no key.

A local run (`local=True`) where every generation failed because an API refused the task's credentials (HTTP `401` or `403`) raises `EvaluationRunAuthError` instead of returning a run that measured nothing. Its `run` attribute holds the completed run, with each record's error. This requires SDK **0.11.5+**.

A `5xx` on an upload raises `ObservabilityUnknownOutcomeError`: the server may or may not have stored the data. It's a subclass of `ObservabilityAPIError`, so an `except ObservabilityAPIError` block also catches it.

### Fan-out (per run)

An evaluation run expands into `records × generations × evaluators` score rows, so each factor is capped:

| Limit | Value | Applies to |
| --- | --- | --- |
| Input records per run | **10,000** | Records uploaded to one run |
| Generations per run | **100,000** | Total generations across the whole run |
| Evaluators per run | **250** | `evaluators` + `run_evaluators` on a run |
| `num_generations` | **1–100** | Generations produced per record |
| `num_scores` (per evaluator) | **1–100** | Scores produced per evaluator per generation |
| Generations per output record | **100** | Generations attached to one record |
| Scores per generation | **500** | Scores attached to one generation |

Exceeding any of these returns a **`422`**: either a "list too long" error or, for the per-run totals, a validation error naming the current count and the maximum.

### Batch sizes

| Endpoint | Max items per call |
| --- | --- |
| Upload input records | **500** |
| Upload output records | **500** |
| Patch failed records | **500** |
| Upload run scores | **100** |

The SDK batches uploads for you, so you normally don't manage this. If you call the API directly, keep each request within these bounds.

### Datasets

| Limit | Value | Applies to |
| --- | --- | --- |
| Records per add | **100** | One call that adds records to a dataset |
| Add request size | **10 MB** | All the records of one add call combined |
| Records per file import or copy | **10,000** | One import from a file, or one copy from another dataset |
| Records read by a run | **10,000** | The records a run reads from a dataset |
| Record payload size | **1 MB** | The `payload` of each record you add, update, or import from a file |

When you add or update a record, a payload over 1 MB is rejected with **`422`**, and the error names the record: for an add call, `records.3.payload` is the fourth record. A file import is accepted first and runs as a task: a line over 1 MB makes the task fail, and its error lists the line numbers. Records stored before this limit can still be read, listed, and exported, and copying a dataset keeps them.

[`add_dataset_records()`](/studio/observability/evaluations/datasets#add-records-to-a-studio-dataset) splits the records into calls within these limits for you. A dataset with more than 10,000 records fails before the run starts: to evaluate a larger one, run on slices of it with `Dataset(..., records=RecordRange(offset=, limit=))` (see [Run on part of a dataset](/studio/observability/evaluations/api-reference#run-on-part-of-a-dataset)).

To evaluate large blobs such as decks, images, or PDFs, upload them with the [Files API](/api/endpoint/files) and store the `file_id` in the record instead of inlining the content.

### String fields

| Field | Max length |
| --- | --- |
| Score `rationale` | 5,000 characters (truncated by the SDK) |
| Score `error` | 2,000 characters |
| Names (project, evaluation, run, evaluator) | 100 characters |
| Optimization `steer` | 4,000 characters |

### Reads and export

| Operation | Limit |
| --- | --- |
| Record export | **1,500,000 rows** (truncated beyond, with a warning) |
| On-demand filtered statistics | **500,000 matching scores** (rejected beyond: narrow the filter) |
| List pages (records, runs, projects, evaluations, and others) | **100 per page** maximum (50 by default). The two run-search endpoints allow up to **1,000 per page**. |

### Too many evaluators

The evaluators-per-run cap (250) is the one most likely to affect an evaluation that scores **many nodes or branches** of a workflow graph.

A common anti-pattern is one evaluator per node. For example, an `accuracy` metric split into `accuracy/MyWorkflow::node_1`, `accuracy/MyWorkflow::node_2`, and so on. This attaches hundreds of evaluators to every record, even though each record only exercises a handful of nodes. Most of the resulting score rows are empty placeholders.

Instead, use **one evaluator per metric, with the node as a dimension** in the score's `metadata` (or in the score `name`). Emit a score only for the nodes a record actually touches. You keep the same per-node breakdown, stay well under the cap, and avoid creating thousands of empty scores.

### Need a higher limit?

These values are server-side defaults that protect shared infrastructure. If your use case needs a higher limit, contact your Mistral representative instead of working around it.

### Next steps
