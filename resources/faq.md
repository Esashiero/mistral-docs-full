# Frequently asked questions

Source: /resources/faq

> Answers to common questions about Mistral products, inference, Studio evaluations and traces, connectors, data protection, SCIM groups, and migrating from OpenAI, grouped by task.

Answers to common questions, grouped by what you want to do. Each answer links to the documentation that covers it in full. For problems and how to fix them, refer to [Troubleshooting](/resources/troubleshoot).

### Choose a product

**What's the difference between Vibe and Studio?**

**Applies to:** Vibe, Studio

Vibe is the end-user product: you use it for your everyday tasks in the chat UI, the app, or your editor. Studio is the developer console: API keys, playground, evaluations, and applications built on the Mistral API.

For more information, refer to [Platform overview](/getting-started/platform-overview).

**What's the difference between Vibe Work and Vibe Code?**

**Applies to:** Vibe

Work runs in the Vibe web, mobile, and desktop apps for productivity tasks. Code runs as a CLI, a VS Code extension, in the Desktop app, or as remote web sessions, for tasks that depend on a codebase. Both are modes of the same agent.

For more information, refer to [Choose Work or Code](/vibe/choose-chat-work-code#work).

**I was using Le Chat. What changes for me?**

**Applies to:** Vibe

Le Chat is now Vibe. Your account, plan, history, and settings carry over, and conversations now happen in **Work**.

For more information, refer to [Coming from Le Chat](/vibe#coming-from-le-chat).

### Check model support

**Can I use Priority Tier on every model?**

**Applies to:** Inference

No. Priority Tier availability is model-specific and depends on your account configuration and available capacity.

For more information, refer to [How Priority Tier works](/inference/priority-tier#how-priority-tier-works).

**Which models support predicted outputs?**

**Applies to:** Inference

`codestral-latest` and `mistral-large-latest` support predicted outputs.

For more information, refer to [Predicted Outputs](/inference/conversations/advanced/predicted-outputs).

**Which models support custom structured outputs?**

**Applies to:** Inference

All available models except `codestral-mamba` support custom structured outputs.

For more information, refer to [Custom Structured Outputs](/inference/conversations/structured-output/custom).

**Which models support JSON mode?**

**Applies to:** Inference

All available models except `codestral-mamba` support JSON mode.

For more information, refer to [JSON Mode](/inference/conversations/structured-output/json-mode).

### Stay within limits

**Where can I find my rate limits?**

**Applies to:** Inference, Admin

The Admin Panel lists your API rate limits in [Admin Panel › API › Rate limits](https://admin.mistral.ai/plateforme/limits).

For more information, refer to [API rate limits](/admin/billing-usage/usage-limits#api-rate-limits).

**How do I increase my Priority Tier limits?**

**Applies to:** Inference

Contact your account executive or Mistral contact. Capacity increases might require advance notice.

For more information, refer to [Get access to Priority Tier](/inference/priority-tier#get-access-to-priority-tier).

**How do I limit concurrency in an evaluation run?**

**Applies to:** Studio

Set `max_concurrency` on the decorators: `@evaluation.task(max_concurrency=N)` limits the records processed in parallel, and `@evaluation.scorer(max_concurrency=N)` limits the scorers running at once for each record.

For more information, refer to [@evaluation.task](/studio/observability/evaluations/workflows-plugin/decorators#evaluation-task).

### Migrate an existing app

**Will my OpenAI streaming code work without changes?**

**Applies to:** Inference

No. The streaming response format is identical, but the method name differs. In the Python SDK, use `client.chat.stream` instead of `client.chat.completions.create(stream=True)`. The event types and delta structure are the same.

For more information, refer to [Key differences](/resources/migration-guides#key-differences).

**Does Mistral support the OpenAI function calling format?**

**Applies to:** Inference

Yes. The Mistral API supports the same tool and function calling schema as OpenAI. Your existing tool definitions, `tool_choice` parameters, and tool result messages work without changes. Test with `mistral-large-latest`, which has the strongest function calling support.

For more information, refer to [Key differences](/resources/migration-guides#key-differences).

**Do system prompts work the same as with OpenAI?**

**Applies to:** Inference

Yes. Mistral models respect system prompts the same way as OpenAI models. Pass them as the first message with `role: "system"`. Prompt adjustments might improve output quality, but basic migration doesn't require them.

For more information, refer to [Key differences](/resources/migration-guides#key-differences).

### Send images to vision models

**What types of image files are supported?**

**Applies to:** Inference

The API supports these image formats:

- PNG (`.png`)
- JPEG (`.jpeg` and `.jpg`)
- WebP (`.webp`)
- Single-frame Graphics Interchange Format (GIF) images (`.gif`)

For more information, refer to [Vision limits](/resources/known-limitations#vision).

**Is there a limit to the size of the image?**

**Applies to:** Inference

Yes. The maximum image size is 20 MB per image.

For more information, refer to [Vision limits](/resources/known-limitations#vision).

**What's the maximum number of images per request?**

**Applies to:** Inference

The maximum number of images per request depends on the model and the total token budget.

For more information, refer to [Vision limits](/resources/known-limitations#vision).

**How many tokens does an image use, and what's the maximum resolution?**

**Applies to:** Inference

It depends on the model and the image resolution: for example, Mistral Large 3 uses about `(width × height) / 784` tokens, up to 1540x1540 pixels. The API downscales larger images to the model's maximum, and returns an error above 10000x10000 pixels.

For more information, refer to [Image size and token usage](/inference/conversations/vision#image-size-and-token-usage).

**What is the price per image?**

**Applies to:** Inference

The API converts each image to tokens and bills them at the model's input token price. The token count depends on the model and the image resolution.

For more information, refer to [Vision](/inference/conversations/vision).

**Can I use vision models to generate images?**

**Applies to:** Inference

No. Vision models understand and analyze images. They don't generate images.

For more information, refer to [Vision](/inference/conversations/vision).

### Reduce latency

**What happens if I omit service_tier?**

**Applies to:** Inference

The request uses `standard_only`. The API serves the request as Standard Tier traffic, and it doesn't consume Priority Tier limits.

For more information, refer to [Request Priority Tier](/inference/priority-tier#request-priority-tier).

**What happens when I set service_tier to auto?**

**Applies to:** Inference

The API tries to serve the request with Priority Tier. If Priority Tier isn't available for that request, the API serves it as Standard Tier traffic.

For more information, refer to [Request Priority Tier](/inference/priority-tier#request-priority-tier).

**Does Priority Tier work with regional inference?**

**Applies to:** Inference

Yes. Priority Tier works with global or regional API traffic, depending on your agreement, target model, and available capacity.

For more information, refer to [Compare service tiers](/inference/priority-tier#compare-service-tiers).

**Which parameters don't work with predicted outputs?**

**Applies to:** Inference

Predicted outputs don't support `n` (the number of completions to return for each request).

For more information, refer to [Predicted Outputs](/inference/conversations/advanced/predicted-outputs).

**Does the position of words in a prediction matter?**

**Applies to:** Inference

No. The position of sentences or words in your prediction doesn't affect its effectiveness. Predictions can appear anywhere within the generated response and still help reduce the API's output latency.

For more information, refer to [Predicted Outputs](/inference/conversations/advanced/predicted-outputs).

**How do predicted outputs affect pricing?**

**Applies to:** Inference

Predicted outputs don't affect pricing.

For more information, refer to [Predicted Outputs](/inference/conversations/advanced/predicted-outputs).

### Run batch jobs

**Is the batch API available for all models?**

**Applies to:** Inference

Yes. The batch API is available for all models.

For more information, refer to [Create a new Batch Job](/inference/batch-processing#create-a-new-batch-job).

**Does the batch API affect pricing?**

**Applies to:** Inference

Yes. Batch API requests get a 50% discount.

For more information, refer to [Batch Processing](/inference/batch-processing).

**Can batches exceed a spending limit?**

**Applies to:** Inference

Yes. Because of high throughput and concurrent processing, batches might slightly exceed a spending limit.

For more information, refer to [How limits combine](/admin/billing-usage/limits#how-limits-combine).

**Does the batch API affect rate limits?**

**Applies to:** Inference

No. The batch API doesn't affect your rate limits.

For more information, refer to [Rate limits](/resources/known-limitations#rate-limits).

**What's the maximum number of requests in a batch?**

**Applies to:** Inference

Each workspace can have up to 1,000,000 pending requests. You can't submit a job with more than 1,000,000 requests, or two jobs of 600,000 requests each at the same time. To submit the second job, wait until the first has processed at least 200,000 requests, so its pending count drops to 400,000.

For more information, refer to [Batch processing limits](/resources/known-limitations#batch-processing).

**How many batch jobs can I create?**

**Applies to:** Inference

There's no limit on the number of batch jobs.

For more information, refer to [Batch processing limits](/resources/known-limitations#batch-processing).

**How long does the batch API take to process?**

**Applies to:** Inference

Processing time depends on current demand and the size of your batch. Results are available only after the whole batch completes.

To set when a job expires, pass `timeout_hours` when you create the job. The value must be between 1 and 168 hours (7 days), and the default is 24 hours. If processing doesn't complete within the timeout, the batch expires.

For more information, refer to [Batch processing limits](/resources/known-limitations#batch-processing).

**Can I view batch results from my workspace?**

**Applies to:** Inference

Yes. Batches are specific to a workspace: you can access all batches created in the workspace associated with your API key, and their results.

For more information, refer to [What changes for Studio users](/admin/workspaces/workspaces-in-studio#what-changes-for-studio-users).

**Will batch results ever expire?**

**Applies to:** Inference

No. Batch results don't expire.

For more information, refer to [Batch Processing](/inference/batch-processing).

### Set up evaluations

**What Python version do offline evaluations require?**

**Applies to:** Studio

Offline evaluations require Python 3.12 or later.

For more information, refer to [Offline evaluations installation](/studio/observability/evaluations#installation).

**Which mistralai versions support offline evaluations?**

**Applies to:** Studio

Offline evaluations work with `mistralai` 2.7.1 or later, on the 2.x and 3.x lines (`mistralai>=2.7.1,<4`). Moving from 2.x to 3.x doesn't require any code change.

For more information, refer to [Offline evaluations installation](/studio/observability/evaluations#installation).

**Can I run offline evaluations without an API key?**

**Applies to:** Studio

Yes. Offline evaluations run without an API key when the HTTP client of the `Mistral` client sets the `Authorization` header on every request, like the Workflows client on a managed deployment.

For more information, refer to [Credentials without an API key](/studio/observability/evaluations#credentials-without-an-api-key).

**Can I use synchronous functions for tasks and scorers?**

**Applies to:** Studio

Yes. Both async and sync functions work for tasks and scorers. The SDK detects which style you're using automatically. For long-running tasks, prefer async: a sync task that blocks for several minutes can get a live run marked `cancelled`.

For more information, refer to [Core concepts](/studio/observability/evaluations#core-concepts).

**Do I need to change my worker to use the workflow evaluation plugin?**

**Applies to:** Studio

No. Install the package in the worker's environment and restart it. The worker discovers the plugin at startup and registers its activities and child workflows.

For more information, refer to [Workflow evaluation plugin installation](/studio/observability/evaluations/workflows-plugin#installation).

**Can the workflow evaluation plugin run evaluations on a managed deployment without an API key?**

**Applies to:** Studio

Yes. The plugin uses the deployment's service-account token. Declare the workflow with `on_behalf_of=True` to run as the user who executes it, or give the service account the `offline_evaluations_manager` role.

For more information, refer to [Managed deployments](/studio/observability/evaluations/workflows-plugin#managed-deployments).

**How large can my dataset be?**

**Applies to:** Studio

A run accepts up to 10,000 records. In practice, keep datasets small enough to run during iteration. To test on a subset before a full run, pass a slice of your records (for example `dataset[:20]`) with `local=True`. With `local=True`, the run skips the upload but still runs every record you pass.

For more information, refer to [Datasets](/studio/observability/evaluations/limits#datasets).

**Can I pass a Studio Dataset ID directly to evaluation.run()?**

**Applies to:** Studio

Yes. Pass `dataset=Dataset(id=...)` or `dataset=Dataset(slug=...)`.

For more information, refer to [Use a Studio dataset](/studio/observability/evaluations/datasets#use-a-studio-dataset).

**Can I load records from a file?**

**Applies to:** Studio

Yes. Load records from any file format, such as JSON Lines (JSONL) or CSV, into a list of dictionaries, then pass the list to `evaluation.run()`.

For more information, refer to [Record structure](/studio/observability/evaluations/datasets#record-structure).

### Design scorers and goals

**How do I use a large language model (LLM) as a judge?**

**Applies to:** Studio

An evaluator is a function: call the Mistral API inside your scorer and return a numeric score.

For more information, refer to [LLM-as-judge scorers](/studio/observability/evaluations/evaluators#llm-as-judge-scorers).

**Can I run multiple evaluators in a single run?**

**Applies to:** Studio

Yes. Pass a list to `evaluators`. The SDK runs all of them and computes statistics independently per evaluator.

For more information, refer to [Multiple scorers in one run](/studio/observability/evaluations/advanced-guides/multiple-evaluators#multiple-scorers-in-one-run).

**How do I choose between a rule-based scorer and an LLM judge?**

**Applies to:** Studio

Use rule-based scoring whenever possible: it's deterministic, fast, and cheap. Use an LLM judge when code can't capture the quality criterion, such as tone, coherence, or nuanced factual accuracy.

For more information, refer to [Evaluators](/studio/observability/evaluations/evaluators).

**My judge grades several criteria: do I need one call per criterion?**

**Applies to:** Studio

No. Declare the criteria in an `EvaluatorGroup`: the judge runs once per generation, and each criterion is still its own evaluator in Studio.

For more information, refer to [Several criteria in one judge call](/studio/observability/evaluations/evaluators#several-criteria-in-one-judge-call).

**Can I reuse the same evaluator across runs?**

**Applies to:** Studio

Yes. An evaluator is a function paired with a name. Reuse it across any number of runs. If you change a judge prompt between runs, scores won't be directly comparable.

For more information, refer to [Evaluators](/studio/observability/evaluations/evaluators).

**Can I reuse my evaluation SDK scorers in the workflow evaluation plugin?**

**Applies to:** Studio

Yes. The scorer signature is the same (`ScorerContext` in, score out). Make the function `async` and decorate it with `@evaluation.scorer`.

For more information, refer to [Differences from the SDK](/studio/observability/evaluations/workflows-plugin#differences-from-the-sdk).

**What happens if I set both goal and a statistic-level goal?**

**Applies to:** Studio

Both goals apply, and each can fail on its own. `goal` checks each generation's score. The statistic-level goal checks that run-level statistic (for example, the average) across all generations and records.

For more information, refer to [Per-generation and aggregate goals](/studio/observability/evaluations/goals#per-generation-and-aggregate-goals).

**Can I target a metric other than the average?**

**Applies to:** Studio

Yes. Pass a `metric` parameter: `Goal.gte(0.8, metric="min")` requires the minimum score to be at least 0.8. On a run evaluator, `metric` names one of its score's metrics instead, such as `Goal.gte(0.75, metric="recall")`.

For more information, refer to [Goal](/studio/observability/evaluations/api-reference#goal).

**Does a percent format change my goals?**

**Applies to:** Studio

No. Goals compare raw values. Write `Goal.gte(0.8)` for an 80% target: Studio shows the threshold as `≥ 80.0%`.

For more information, refer to [Set how values display](/studio/observability/evaluations/advanced-guides/display-format).

### Read evaluation results

**How do I compare two model versions?**

**Applies to:** Studio

Run the same evaluation twice, each time with a different `System` object. Studio displays the runs side by side with their system configurations.

For more information, refer to [Comparing configurations](/studio/observability/evaluations/system-params#comparing-configurations).

**When does a run evaluator run?**

**Applies to:** Studio

A run evaluator runs after the run has processed and scored all records. `ctx.records` contains every record, including the ones whose generation or scoring failed. Those records have no successful scores, so `get_score()` raises `ValueError` for them. Skip them (check `generation.status` and each score's `status`), or the run evaluator ends with an `error` status.

For more information, refer to [Computing F1 with get_score](/studio/observability/evaluations/advanced-guides/run-evaluators#computing-f1-with-get_score).

**Where do precision and recall go in a score?**

**Applies to:** Studio

Put them in `metrics`: `Score(value=f1, metrics={"precision": precision, "recall": recall})`. Studio shows them next to the value, and you can put a goal, a format, and a direction on each. Keep `metadata` for context, such as the sample size or the method.

For more information, refer to [Several metrics in one run evaluator](/studio/observability/evaluations/advanced-guides/run-evaluators#several-metrics-in-one-run-evaluator).

**Can I access individual record scores inside a run evaluator?**

**Applies to:** Studio

Yes. Use `get_score(record, "evaluator_name")` to retrieve a specific evaluator's score for any record in `ctx.records`.

For more information, refer to [Computing F1 with get_score](/studio/observability/evaluations/advanced-guides/run-evaluators#computing-f1-with-get_score).

**Does the workflow evaluation plugin support display?**

**Applies to:** Studio

Yes. The workflow evaluation plugin supports display from version 0.9.0. Import `Display` from `mistralai.evaluations` and pass it on the evaluator, the same way as in the SDK.

For more information, refer to [Set how values display](/studio/observability/evaluations/advanced-guides/display-format).

### Send traces to Studio

**Do I need to change my application code to send traces?**

**Applies to:** Studio

Yes, but only slightly. For the Mistral SDK, install the telemetry extra and call `configure_telemetry(client)`. The SDK then traces every later SDK call automatically.

For more information, refer to [Enable tracing](/studio/observability/traces/send-traces#enable-tracing).

**Can I turn off observability completely?**

**Applies to:** Studio, Admin

Yes. An Org Admin can disable observability for the whole organization with the **Enable Observability** toggle on the [Observability page](https://admin.mistral.ai/studio/observability) in the Admin Panel.

For more information, refer to [Disable observability for your organization](/studio/observability/traces/send-traces#disable-observability-for-your-organization).

**Can I send traces from a non-Mistral LLM framework?**

**Applies to:** Studio

Yes. Any application that follows the OpenTelemetry GenAI semantic conventions can send traces to `https://api.mistral.ai/telemetry/v1/traces`. Use the OpenTelemetry Protocol (OTLP) over HTTP and a valid Mistral API key.

For more information, refer to [Enable tracing](/studio/observability/traces/send-traces#enable-tracing).

### Protect data and moderate content

**How accurate are the moderation models?**

**Applies to:** Studio

On an internal test set, each moderation policy has a precision between 0.8 and 1.0. Its recall is between 0.7 and 1.0. To reduce false positives or false negatives for your application, use the raw scores instead of the boolean responses, and set your own thresholds.

For more information, refer to [Endpoints](/studio/safety-moderation#endpoints).

**Where are traces stored, and who can read them?**

**Applies to:** Studio

Mistral stores traces in its own infrastructure and keeps them for 30 days. For private cloud or on-premises deployments, the retention period is configurable. Only users with the Org Admin, Workspace Admin, or Observability Viewer role in an Enterprise organization can read traces.

For more information, refer to [Traces](/studio/observability#traces).

**Is trace data redaction on by default?**

**Applies to:** Studio, Vibe

Yes. Redaction is on by default everywhere Mistral controls the export pipeline: the SDKs in dedicated mode, Workflows, Vibe Work, and Managed Agents. If you run your own OpenTelemetry pipeline, wrap your exporter with `RedactingSpanExporter` to turn on redaction.

For more information, refer to [Redaction by source](/studio/observability/traces/data-redaction#redaction-by-source).

**Does trace data redaction guarantee no sensitive data is exported?**

**Applies to:** Studio

No. Redaction is best-effort and pattern-based. It removes what it recognizes and keeps the traces useful for observability, but it can miss free-form personally identifiable information (PII) or secrets that don't match a known pattern. For stronger guarantees, use `strict` mode or a custom policy, and apply additional controls to highly sensitive data.

For more information, refer to [Redaction policies](/studio/observability/traces/data-redaction#redaction-policies).

**Does trace data redaction affect performance?**

**Applies to:** Studio

No. Redaction runs at the exporter level, outside the request hot path, so its impact on your application is negligible.

For more information, refer to [How redaction works](/studio/observability/traces/data-redaction#how-redaction-works).

### Administer your organization

**Will organization-shared connectors stop working across workspaces?**

**Applies to:** Studio, Vibe

No. Organization-shared connectors stay visible and usable in every workspace. Only personal connections (your sign-in credentials) are scoped per workspace, so you authenticate once per workspace where you use them.

For more information, refer to [What changes and what stays the same](/studio/connectors/required-changes/workspace-scoping#what-changes-and-what-stays-the-same).

**If I reconnect a connector in Workspace B, will it disconnect Workspace A?**

**Applies to:** Studio, Vibe

No. Each workspace maintains its own independent connection and default credentials.

For more information, refer to [Reconnect personal accounts in each workspace](/studio/connectors/required-changes/workspace-scoping#reconnect-personal-accounts-in-each-workspace).

**Which workspace were my existing private connectors and personal connections assigned to?**

**Applies to:** Studio, Vibe

Assignments followed these rules:

- Personal connections stay in the workspace where you created them.
- Older connections without a recorded workspace went to their private connector's workspace or to the workspace where you first signed in. If neither applied, they went to your organization's default workspace.
- Private connectors went to the workspace holding all their connections, or to your organization's default workspace.

For more information, refer to [Workspace scoping](/studio/connectors/required-changes/workspace-scoping).

**Does workspace scoping affect GitHub App or Slack App installations?**

**Applies to:** Studio, Vibe

No. Organization-level GitHub App and Slack App installations continue to work across the organization without changes.

For more information, refer to [What changes and what stays the same](/studio/connectors/required-changes/workspace-scoping#what-changes-and-what-stays-the-same).

**Can my organization delay workspace scoping enforcement?**

**Applies to:** Studio, Vibe

Yes. Mistral Support can pause enforcement for your organization while you migrate agents, workflows, or API-key integrations. To request it, contact your account team or Mistral Support.

For more information, refer to [How to prepare](/studio/connectors/required-changes/workspace-scoping#how-to-prepare).

**Will SCIM-created groups overwrite existing groups?**

**Applies to:** Admin

No. Groups managed through System for Cross-domain Identity Management (SCIM) are distinct from groups created in Mistral, even if their names match.

For more information, refer to [Manage SCIM groups alongside Mistral groups](/admin/identity-access/scim#manage-scim-groups-alongside-mistral-groups).

**Can I add a SCIM-managed user to a group managed in Mistral?**

**Applies to:** Admin

Yes, but SCIM doesn't manage that membership. Manage it in Mistral.

For more information, refer to [Manage SCIM groups alongside Mistral groups](/admin/identity-access/scim#manage-scim-groups-alongside-mistral-groups).

**Can I add a non-SCIM-managed user to a SCIM-managed group?**

**Applies to:** Admin

No, not from the Mistral UI. Provision the user through SCIM, then add the user to the group in your identity provider.

For more information, refer to [Manage SCIM groups alongside Mistral groups](/admin/identity-access/scim#manage-scim-groups-alongside-mistral-groups).
