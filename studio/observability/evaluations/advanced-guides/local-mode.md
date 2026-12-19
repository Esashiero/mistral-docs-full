# Iterate locally

Source: /studio/observability/evaluations/advanced-guides/local-mode

> Run evaluations with local=True to skip uploading results to Studio during development.

Set `local=True` to run evaluations without uploading results to Studio. This is useful for fast iteration during development.

### Usage

```python
run = await client.evaluation.run(
    dataset=dataset,
    task=task,
    evaluators=[Evaluator(name="accuracy", scorer=scorer)],
    local=True,
)
run.show(level="records")
```

In local mode:
- No data is sent to Studio.
- You don't need to specify a `project` or `evaluation`.
- Omitting `evaluation` also keeps the run local, even without `local=True`.
- Results stay in memory: read them from the returned run, print them with `run.show()`, or export them as JSON.

Local mode works for every organization, including those that aren't Enterprise organizations. Pass the dataset as a list of records: a Studio `Dataset` and a deployed agent are read from Studio, which is available to Enterprise organizations only.

### Keep some fields local

When only some fields are sensitive (an email body, a sender address), record the run in Studio without
them: pass `redaction=Redaction(...)` (SDK **0.11.7+**) instead of `local=True`. Studio shows the scores,
the statistics, and the other fields. The redacted ones never leave your machine. Your task and scorers still
receive every field.

```python
from mistralai.evaluations import Evaluation, Project, Redaction

dataset = [
    {"email": "Bonjour, je suis Jean Dupont, ma commande 4471...", "sender": "jean.dupont@example.com", "expected": "Order"},
    # ...
]

run = await client.evaluation.run(
    project=Project(name="Example"),
    evaluation=Evaluation(name="Email categorization"),
    dataset=dataset,
    task=categorize,  # reads ctx.input["email"] as usual
    evaluators=[Evaluator(name="exact_match", scorer=exact_match)],
    redaction=Redaction(input=["email", "sender"]),
)
# Studio gets {"expected": "Order"} as the input, the output and the scores.
```

#### What `Redaction` takes

- `input` (`list[str]`) lists the input record fields that aren't sent. A name no record has raises a
  `ValueError` before anything runs.
- `output` (`list[str] | bool`) lists the task output fields that aren't sent, or `True` to send no output.
  `Redaction(input=["email"], output=["summary"])` sends the output without its `summary`. An output that isn't
  a mapping, or that lacks one of the named fields, isn't sent at all: a misspelled name would otherwise send
  the field it meant.
- `rationales` (`bool`) sets whether score rationales and score metadata are sent, `False` by default. A
  rationale is the sentence a scorer returns with its score (`Score(value=0, rationale="...")`), and a large
  language model (LLM) judge often quotes the record in it: "Wrong category: Jean Dupont
  (jean.dupont@example.com) asks where order 4471 is". With `rationales=True` they are sent, with every exact
  copy of a redacted value (or of one of its lines) replaced by `[redacted]`. A paraphrase isn't caught: check
  what your judge writes before turning it on.

Error messages of the task and the scorers are always sent, with the same `[redacted]` replacement. The run
records the redacted field names (never their values) in `run_info["redaction"]`.

#### Redaction with `optimize()`, retries, and rescoring

The same parameter works with the other run methods:

- `optimize()` applies it to every candidate run, and to the hypotheses the optimizer records.
- `retry_failed_records()` applies the run's redaction by itself. The records of a redacted run must stay
  distinct after the redacted fields are left out (add an `id` field). Otherwise, `retry_failed_records()`
  can't match them and raises a `ValueError`.
- `rescore()` only reads what Studio stored, so a scorer that needs a redacted field can't run there.

#### Cleaning the text that is sent

Removing a field and masking exact copies doesn't cover a field you want recorded in Studio without its
personal data. It doesn't cover a judge that paraphrases either ("Mr Dupont" when the email says "Jean
Dupont"). For those, subclass `Redaction` and override `redact_text`. It receives every text sent to Studio:
the values of the fields still sent, the outputs, the rationales, score metadata, error messages, and
optimizer hypotheses. It returns the text to send instead. Use a regular expression, a personally
identifiable information (PII) detector, or a model.

```python
import re

from mistralai.evaluations import Redaction

EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
PHONE = re.compile(r"\+?\d[\d .-]{8,}\d")

class ExampleRedaction(Redaction):
    def redact_text(self, text: str) -> str:
        return PHONE.sub("[phone]", EMAIL.sub("[email]", text))

run = await client.evaluation.run(..., redaction=ExampleRedaction(input=["sender"], rationales=True))
# Studio shows "Bonjour, je suis Jean Dupont, joignable au [phone]..." as the email.
```

`redact_text` can be `async` (to call a model). It runs once per distinct text, at most 10 at a time, and a text
seen again reuses the first result. When it raises, the text is sent as `[redacted]`, never as it was. Return
the same text for the same input: `retry_failed_records()` finds a record by its input as it was sent. Studio
doesn't store your subclass, so pass it again to `retry_failed_records(..., redaction=ExampleRedaction(...))`.

### Keep outputs as the run goes

A local run is only in memory until it returns. To keep each case as soon as it is scored (so a crash
midway loses nothing), or to keep the outputs of every candidate of a local `optimize()`, pass a
callback (SDK **0.11.7+**). Refer to [Run your code during a run or an optimization](/studio/observability/evaluations/advanced-guides/callbacks).

### Recommended workflow

1. **Iterate locally**: set `local=True` and adjust your task and scorers until results look right.
2. **Push to Studio**: remove `local=True` (or set `local=False`) and add `project` and `evaluation` to track results over time.

```python
# Step 1: iterate locally
run = await client.evaluation.run(
    dataset=dataset,
    task=task,
    evaluators=[Evaluator(name="accuracy", scorer=scorer)],
    local=True,
)

# Step 2: happy with results, push to Studio
run = await client.evaluation.run(
    project=Project(name="My Project"),
    evaluation=Evaluation(name="My Eval"),
    dataset=dataset,
    task=task,
    evaluators=[Evaluator(name="accuracy", scorer=scorer)],
)
```

### JSON export

Export results as JSON for further processing:

```python
run.show(mode="json", level="records")
```
