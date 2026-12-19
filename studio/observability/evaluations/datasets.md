# Datasets

Source: /studio/observability/evaluations/datasets

> Build the test cases that drive an offline evaluation, from Python dicts or Studio datasets.

A dataset is the set of test cases that drives an offline evaluation. In the [Evaluation SDK](/studio/observability/evaluations#installation), a dataset is either a **list of Python dicts**, where each dict is an input record and you define the keys to match what your task function expects, or a [Studio dataset](#use-a-studio-dataset) that the SDK fetches for you.

### Record structure

Each record is a plain dict. The keys are up to you:

```python
dataset = [
    {"sentence": "Hello, how are you?", "groundtruth": "English"},
    {"sentence": "Bonjour, comment ça va?", "groundtruth": "French"},
    {"sentence": "Hola, ¿cómo estás?", "groundtruth": "Spanish"},
]
```

In your task and scorer, access the record via `ctx.input_record`:

```python
from mistralai.evaluations import TaskContext, ScorerContext

async def task(ctx: TaskContext) -> str:
    return ctx.input_record["sentence"]  # access any key you defined

def scorer(ctx: ScorerContext) -> int:
    return 1 if ctx.input_record["groundtruth"].lower() == str(ctx.output).lower() else 0
```

### Use a Studio dataset

> **Note:**
>
> Studio datasets are in public preview. Behavior and limits can change during the preview.

If you curate records in Studio, pass the dataset to `evaluation.run()` with `Dataset`, by slug or by ID. The SDK fetches every record before the run starts:

```python
from mistralai.evaluations import Dataset, Evaluation, Evaluator, Project

run = await client.evaluation.run(
    project=Project(name="Language Detection"),
    evaluation=Evaluation(name="Managed Dataset Eval"),
    dataset=Dataset(slug="language-detection-golden-set"),
    task=task,
    evaluators=[Evaluator(name="accuracy", scorer=scorer)],
)
```

| Selector | Use it when |
|----------|-------------|
| `Dataset(slug="language-detection-golden-set")` | You want a readable, stable script. |
| `Dataset(id="018f879d-20cd-7e9f-a1bc-2f4f08b6f170")` | You already have the dataset UUID. |

Pass exactly one of `id` and `slug`. The dataset must already exist: selecting it by slug never creates it.

Each record's `payload` becomes the input record, as is: `ctx.input_record` holds the same dict an equivalent inline record would. For the language detection example, use Studio records shaped like this:

```python
payload = {"sentence": "Bonjour, comment ça va?", "groundtruth": "French"}
```

When importing those records from JSONL, wrap each payload in the Studio Dataset import format:

```json
{"payload":{"sentence":"Bonjour, comment ça va?","groundtruth":"French"},"properties":{}}
```

Record properties and source information aren't added to the input record. On runs saved to Studio, the run keeps the dataset ID, and each input record keeps the ID of the Studio record it came from.

> **Info:**
>
> **Studio datasets aren't snapshots.** Each run reads the records that exist when it starts. A dataset with more than 10,000 records fails before the run starts. Later edits to the dataset affect future runs only. If records are added or removed while the SDK fetches them, the run fails before it starts instead of running on an inconsistent set.

`Dataset` is accepted by `evaluation.run()` and, from SDK 0.9.0, by `evaluation.optimize()` (see [Optimization](/studio/observability/evaluations/optimization#a-first-optimization)). [Retry failed records](/studio/observability/evaluations/advanced-guides/retry-failed-records) takes a list of records.

#### Add records to a Studio dataset

To grow a Studio dataset from code, for example with the cases a pipeline collected, call `add_dataset_records()`. Select the dataset with `Dataset(id=...)` or `Dataset(slug=...)`. Each record is the record's payload: the dict a run reads as its input record.

```python
from mistralai.evaluations import Dataset

ids = await client.evaluation.add_dataset_records(
    dataset=Dataset(slug="customer-support-golden-set"),
    records=[
        {"input": "How do I reset my password?", "expected": "Settings > Security"},
        {"input": "Can I get a refund after 30 days?", "expected": "No"},
    ],
)
```

It returns the IDs of the new records, in order. The SDK sends the records in batches of up to 100 records and 9 MB, and each batch is added whole or not at all. The SDK gives every record an ID, so a batch it retries after a lost response isn't added twice. When a call fails, the batches sent before the failure stay in the dataset.

A run reads at most 10,000 records: to evaluate a larger dataset, run on slices of it (see [Run on part of a dataset](/studio/observability/evaluations/api-reference#run-on-part-of-a-dataset)). See [Limits](/studio/observability/evaluations/limits#datasets).

> **Info:**
>
> `add_dataset_records()` requires SDK **0.11.0+**. From a workflow, use the [plugin's `evaluation.add_dataset_records()`](/studio/observability/evaluations/workflows-plugin/api-reference#evaluation-add_dataset_records).

#### Transform records before the run

When your Studio records don't match the shape your task expects, or when you need a list of records, for example to optimize, fetch and transform them yourself.

Fetch the records with the Mistral SDK and adapt each record's `payload` yourself. The list endpoint is paginated. This helper fetches every page and validates records into a `LangItem` shape:

```python
from typing import Any, TypedDict

from mistralai.evaluations import Mistral

class LangItem(TypedDict):
    sentence: str
    groundtruth: str

def as_dict(value: Any) -> dict[str, Any]:
    if isinstance(value, dict):
        return value
    if hasattr(value, "model_dump"):
        return value.model_dump(mode="json")
    return dict(value)

def require_string(value: Any, *, record_id: str, field: str) -> str:
    if isinstance(value, str) and value:
        return value
    raise ValueError(f"Dataset record {record_id} is missing {field}")

def to_lang_item(record: Any) -> LangItem:
    payload = as_dict(record.payload)

    return {
        "sentence": require_string(payload.get("sentence"), record_id=record.id, field="payload.sentence"),
        "groundtruth": require_string(
            payload.get("groundtruth"),
            record_id=record.id,
            field="payload.groundtruth",
        ),
    }

async def fetch_eval_dataset(client: Mistral, dataset_id: str) -> list[LangItem]:
    dataset: list[LangItem] = []
    page = 1
    page_size = 100

    while True:
        result = await client.beta.observability.datasets.list_records_async(
            dataset_id=dataset_id,
            page_size=page_size,
            page=page,
        )
        records = result.records.results or []

        dataset.extend(to_lang_item(record) for record in records)

        if not result.records.next:
            break
        page += 1

    return dataset
```

Then pass the resulting list to `dataset`:

```python
import asyncio
import os

from mistralai.evaluations import (
    Evaluation, Evaluator, Mistral, Project, ScorerContext, TaskContext,
)

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

async def task(ctx: TaskContext) -> str:
    response = await client.chat.complete_async(
        model="mistral-small-latest",
        messages=[
            {
                "role": "user",
                "content": (
                    "What language is this sentence in? Reply with ONLY the language name. "
                    f"Sentence: {ctx.input_record['sentence']}"
                ),
            }
        ],
    )
    return str(response.choices[0].message.content)

def scorer(ctx: ScorerContext) -> int:
    groundtruth = ctx.input_record["groundtruth"].lower()
    predicted = str(ctx.output).lower()
    return 1 if groundtruth == predicted else 0

async def main():
    dataset_id = os.environ["MISTRAL_DATASET_ID"]
    dataset = await fetch_eval_dataset(client, dataset_id=dataset_id)

    run = await client.evaluation.run(
        project=Project(name="Language Detection"),
        evaluation=Evaluation(name="Managed Dataset Eval"),
        dataset=dataset,
        task=task,
        evaluators=[
            Evaluator(
                name="accuracy",
                description="1 if the detected language matches the groundtruth.",
                scorer=scorer,
            ),
        ],
        metadata={
            "studio_dataset_id": dataset_id,
            "record_count": len(dataset),
        },
    )
    run.show(level="records")

asyncio.run(main())
```

Validate the fields you need from `record.payload`, then return the exact dict shape your task and scorers expect.

### Type safety with TypedDict

Use `TypedDict` to make record schemas explicit and get IDE autocompletion:

```python
from typing import TypedDict

class LanguageRecord(TypedDict):
    sentence: str
    groundtruth: str

dataset: list[LanguageRecord] = [
    {"sentence": "Hello, how are you?", "groundtruth": "English"},
    {"sentence": "Bonjour, comment ça va?", "groundtruth": "French"},
]
```

### What to include in records

Records can contain anything your task or scorer needs:

| Field type | Purpose | Example |
|------------|---------|---------|
| Task inputs | What the task processes | `prompt`, `context`, `text`, `question` |
| Ground truth | Reference output for scoring | `expected`, `groundtruth`, `reference_answer` |
| Metadata | Extra context for scorers or LLM judges | `category`, `difficulty`, `grading_guidance` |

Include ground truth in records when you want to compare the task output against a known-good answer:

```python
dataset = [
    {
        "prompt": "What is the capital of France?",
        "expected": "Paris",
        "difficulty": "easy",
    },
    {
        "prompt": "Explain the difference between precision and recall.",
        "expected": "Precision measures true positives over predicted positives; recall measures true positives over actual positives.",
        "difficulty": "medium",
    },
]

def accuracy_scorer(ctx: ScorerContext) -> int:
    return 1 if ctx.input_record["expected"].lower() in str(ctx.output).lower() else 0
```

### Best practices

#### Keep datasets focused

A dataset built around a single task or capability produces clearer signals than a broad, mixed-topic collection. Maintain separate datasets for distinct evaluation goals (for example, `language_detection`, `qa_factual`, `code_generation`).

#### Curate for representativeness

- Include edge cases and failure modes, not easy examples alone.
- Balance your dataset: if 90% of records are easy cases, the evaluation won't reveal real problems.
- Remove records where even a human couldn't reliably score the response (ambiguous inputs add noise).

#### Version your datasets

Freeze your dataset between runs if you want to track performance over time. Even small changes to records can make runs incomparable. Studio datasets are mutable: each run reads their current records. Use meaningful names like `qa_baseline_2025_06` rather than `test_data`.

#### Ground truth quality matters

Inaccurate or ambiguous ground truth produces noisy scores. If you use an LLM judge (see [Evaluators](/studio/observability/evaluations/evaluators#llm-as-judge-scorers)), include a `grading_guidance` field to give the judge explicit scoring instructions per record.

### Organizing in Studio

The Evaluation SDK organizes results using **Projects**, **Evaluations**, and **Runs** in Studio, not by the dataset itself. Pass your dataset to `evaluation.run()`:

```python
from mistralai.evaluations import Evaluation, Project

run = await client.evaluation.run(
    project=Project(name="Language Detection"),
    evaluation=Evaluation(name="Accuracy Eval"),
    dataset=dataset,  # your list of dicts, or a Dataset
    task=task,
    evaluators=[...],
)
```

Tags and metadata on the run help you trace back which dataset version was used:

```python
run = await client.evaluation.run(
    # ...
    tags=["dataset:qa_baseline_2025_06", "model:mistral-small"],
    metadata={"dataset_version": "2025-06", "record_count": len(dataset)},
)
```
