# Triggers and webhooks

Source: /studio/workflows/building-workflows/triggers-and-webhooks

> Start workflows from events in business tools and APIs.

Start a workflow when something happens in an external tool. A **webhook** is an HTTP endpoint that receives events from a third-party provider. A **trigger** binds an event source to an action — here, starting a workflow.

#### Supported providers

| Provider | `provider` value | Notes |
|----------|------------------|-------|
| Slack | `slack` | Signing secret from Slack app settings |
| GitHub | `github` | Webhook secret you set on both sides |
| GitLab | `gitlab` | Signing token generated in the GitLab webhook settings (starts with `whsec_`), not the secret token |
| Notion | `notion` | No secret on creation — Notion sends it during URL verification |
| Linear | `linear` | Signing secret Linear generates for the webhook |
| Microsoft Graph | `microsoft` | The `clientState` you set on the Graph subscription |
| Lucca | `lucca` | Secret Lucca returns once, when you create the webhook endpoint |
| Ashby | `ashby` | Secret you choose and set on both sides |
| WhatsApp | `whatsapp` | Meta app secret, plus a verify token you choose, sent as `url_verification_token` |
| Rootly | `rootly` | Signing secret Rootly shows once, when you save the endpoint |
| Google Pub/Sub | `google_pubsub` | No signing secret: `secret` is the email of the service account that authenticates the push subscription |
| Any sender that signs requests with a Hash-based Message Authentication Code (HMAC) | `custom` | Shared secret, plus `signature_header_name` and `signature_hash_algorithm` |

#### What you'll do

This guide walks through the end-to-end flow:

1. Create a webhook event source for Slack, GitHub, or Notion.
1. Create a workflow that accepts the webhook payload.
1. Create a trigger that maps the webhook to the workflow.
1. Configure the provider to send events to the generated webhook URL.
1. Send a real or signed test event and verify that the workflow starts.

### Prerequisites

- A [Mistral account](https://console.mistral.ai/) and an [API key](https://console.mistral.ai/api-keys), exported as `MISTRAL_API_KEY`.
- A deployed workflow that accepts a generic payload. Follow [Quickstart: build your first workflow](/studio/workflows/quickstarts) to create one, and [Quickstart: deploy a workflow to Mistral](/studio/deployments/managed/workflows/getting-started) to deploy it.

### Step 1: Create a webhook

Create a webhook event source from the [**Webhooks**](https://console.mistral.ai/webhooks) page in Studio, or with `POST /v1/webhooks`. In the API, the `provider` field selects the event source type, `secret` is the signing secret used to authenticate incoming events, and `owner_type` scopes the webhook to your workspace:

**Slack**

```bash
curl -X POST https://api.mistral.ai/v1/webhooks \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -d '{
    "provider": "slack",
    "name": "My Slack webhook",
    "secret": "your-slack-signing-secret",
    "owner_type": "workspace"
  }'
```

**GitHub**

```bash
curl -X POST https://api.mistral.ai/v1/webhooks \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -d '{
    "provider": "github",
    "name": "My GitHub webhook",
    "secret": "your-github-webhook-secret",
    "owner_type": "workspace"
  }'
```

**Notion**

Notion webhooks use a different signing-secret flow. **Do not include a `secret` or `signing_secret` field** in the creation payload — the secret is provisioned during Notion's URL verification in [Step 4](#step-4-configure-the-provider):

```bash
curl -X POST https://api.mistral.ai/v1/webhooks \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -d '{
    "provider": "notion",
    "name": "My Notion webhook",
    "owner_type": "workspace"
  }'
```

Save the webhook URL returned by the API. You register it on the provider side in [Step 4](#step-4-configure-the-provider).

> **Warning:**
>
> Never commit a real signing secret or paste one into a shared document. Use a temporary secret for testing, and rotate it by deleting and recreating the webhook if it is exposed.

### Step 2: Create a workflow

Create and deploy a workflow that accepts the webhook payload. See [Quickstart: build your first workflow](/studio/workflows/quickstarts).

The workflow receives the incoming HTTP request as its input. Nothing is mapped or templated — the input is the whole request:

```json
{
  "method": "POST",
  "path": "/",
  "headers": { "content-type": "application/json", "x-github-event": "pull_request" },
  "query_params": {},
  "body": { "action": "opened", "pull_request": { "..." : "..." } },
  "raw_body": "{\"action\":\"opened\", ...}"
}
```

| Field | Content |
|-------|---------|
| `method` | HTTP method of the delivery |
| `path` | Always `/` |
| `headers` | Lowercased request headers (`authorization`, `cookie`, `x-api-key`, and `proxy-authorization` are removed) |
| `query_params` | Query string parameters |
| `body` | The parsed JSON body, or `null` if the body isn't JSON |
| `raw_body` | The body as a UTF-8 string |

#### Typed inputs

The workflows triggers plugin (`mistralai-workflows-plugins-triggers`) provides typed input models for each provider:

| Provider | Import | Entrypoint type |
|----------|--------|-----------------|
| Slack | `from mistralai.workflows.plugins.triggers import slack` | `slack.Event` |
| GitHub | `from mistralai.workflows.plugins.triggers import github` | `github.Event` |
| Notion | `from mistralai.workflows.plugins.triggers import notion` | `notion.Event` |
| Linear | `from mistralai.workflows.plugins.triggers import linear` | `linear.Event` |
| Lucca | `from mistralai.workflows.plugins.triggers import lucca` | `lucca.Event` |
| Any other provider | `from mistralai.workflows.plugins.triggers import TriggerEvent` | `TriggerEvent` |

A provider `Event` validates into the class matching the payload (for example `github.PullRequestOpened`, `github.Push`, `slack.AppMentioned`), with `body` parsed into the provider's model. Events without a dedicated class validate as the provider's `EventReceived`, with an untyped body.

```python
import mistralai.workflows as workflows
from mistralai.workflows.plugins.triggers import github

@workflows.workflow.define(name="pr-triage")
class PrTriageWorkflow:
    @workflows.workflow.entrypoint
    async def run(self, event: github.Event) -> str:
        match event:
            case github.PullRequestOpened(body=body):
                # body.pull_request is typed
                ...
                return "ok"
            case _:
                return "ignored"
```

For other providers, `TriggerEvent` exposes the raw request with helpers to read a header and parse the body:

```python
from pydantic import BaseModel

import mistralai.workflows as workflows
from mistralai.workflows.plugins.triggers import TriggerEvent

class Payload(BaseModel):
    id: str

@workflows.workflow.define(name="on-event")
class OnEvent:
    @workflows.workflow.entrypoint
    async def run(self, event: TriggerEvent) -> None:
        if event.header("x-event-type") != "created":
            return
        payload = event.parse_body(Payload)
        ...
```

> **Warning:**
>
> Use the workflow **name** when creating the trigger, not the workflow ID. Make sure the intended deployment is active before testing. If multiple deployments are active, the trigger fails to start the workflow.

### Step 3: Create a trigger

Create a trigger that starts the workflow when the webhook receives an event, from the [**Triggers**](https://console.mistral.ai/triggers) page in Studio, or with `POST /v1/triggers`:

```bash
curl -X POST https://api.mistral.ai/v1/triggers \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -d '{
    "title": "My workflow trigger",
    "event_source_id": "<webhook-id-from-step-1>",
    "handler": "workflows",
    "action": {
      "primitive_id": "<workflow-name>",
      "type": "start_workflow"
    },
    "owner_type": "workspace",
    "filters": null
  }'
```

- `title`: a human-readable title for the trigger.
- `event_source_id`: the ID of the webhook created in Step 1.
- `handler`: `workflows` runs a workflow.
- `action`: `primitive_id` is the workflow name, and `type` is `start_workflow`.

Save the trigger ID for cleanup and debugging.

> **Note:**
>
> The workflow runs as the user who created the trigger, not as the person behind the provider event. Triggers can't start [on-behalf-of (OBO) workflows](/studio/workflows/building-workflows/on-behalf-of).

#### Optional filters

Filters restrict which events start the workflow. Filter expressions follow [JMESPath](https://jmespath.org/). Every event has an `event_type` field, whatever the provider, so you can always filter on it:

```python
# Slack
event_type == 'message.channels' && author == 'octocat' && channel != 'general'

# GitHub
event_type == 'pull_request' && repository.name == 'dashboard' && pusher.name == 'octocat'
```

> **Note:**
>
> The filter property is a double-quoted string, and filtered values (for example `'message.channels'`) must be single-quoted.

Filter syntax and normalized field names can vary by implementation version. If a filter is rejected or never matches, inspect the normalized event and compare it with the trigger-matching and event-schema behavior of the current API version.

### Step 4: Configure the provider

Use the webhook URL returned by the API to configure the provider. Provider-specific URL verification may be required before events are accepted.

**Slack**

Configure the request URL in your Slack app.

**GitHub**

Configure a repository or organization webhook with:

- The generated webhook URL.
- The same signing secret you used when creating the Mistral webhook.
- The event types you want to receive, such as `push` or `pull_request`.
- JSON as the payload format.

GitHub signs each delivery with the webhook secret.

**Notion**

Notion is the exception to the normal signing-secret flow:

1. Create the Notion webhook in the Mistral API **without** a `secret` or `signing_secret` field, as shown in Step 1.
1. In the Notion UI, register the generated webhook URL for the Notion subscription.
1. Notion sends a URL-verification webhook containing a `verification_token`.
1. The webhook service stores that token as the webhook's signing secret. Do not try to provide or calculate a secret yourself.
1. Retrieve the stored secret from the Mistral API:

```bash
curl -X GET "https://api.mistral.ai/v1/webhooks/<webhook-id>/signing-secret" \
  -H "Authorization: Bearer $MISTRAL_API_KEY"
```

1. Send the returned secret back to Notion through the Notion UI to complete the URL-verification process.

> **Warning:**
>
> Treat the returned Notion signing secret as sensitive. Once URL verification is complete, Notion can deliver events to the webhook, and the stored secret authenticates subsequent deliveries.

### Step 5: Send a test event

Send a real or signed test event from the provider, then verify that the workflow starts by checking its executions in the [Mistral Console](https://console.mistral.ai/). You can also check trigger activity through the API with `GET /v1/triggers/{trigger_id}/events`:

```bash
curl -X GET "https://api.mistral.ai/v1/triggers/<trigger-id>/events?limit=100" \
  -H "Authorization: Bearer $MISTRAL_API_KEY"
```

Each event is recorded with a status:

| Status | Meaning |
|--------|---------|
| `SUBMITTED` | The event matched and was handed to the handler |
| `SUBMISSION_FAILED` | The event matched but couldn't be handed to the handler |
| `TRIGGERED` | The action ran. The response includes a `url` linking to the run |
| `TRIGGER_FAILED` | The action couldn't be triggered, so it never ran. `detail` gives the reason |
| `SKIPPED` | The action wasn't run. `detail` gives the reason |

#### Delivery behavior

- **One run per delivery.** The execution ID is derived from the delivery's dedup key and the action, so retries and redeliveries never start the same workflow twice.
- **Retries.** Transient failures (no active deployment, rate limit, timeout, 5xx) are retried up to 4 times, after 60s, 180s, then 600s. Permanent failures (workflow not found, 4xx) are not retried. The event then shows as `TRIGGER_FAILED` with the reason in `detail`.
- **Asynchronous.** The provider gets its response once the event is accepted, before the workflow starts. The workflow's result is never sent back to the provider.

### Deactivate and activate a trigger

Deactivate a trigger to stop it from starting its workflow, without deleting it. Use **Deactivate trigger** on the trigger's page in Studio, or `POST /v1/triggers/{trigger_id}/deactivate`:

```bash
curl -X POST https://api.mistral.ai/v1/triggers/<trigger-id>/deactivate \
  -H "Authorization: Bearer $MISTRAL_API_KEY"
```

A deactivated trigger shows as **Deactivated** in Studio. In the API, its `state` is `deactivated_by_user` and `deactivated_at` gives the date. Events its webhook receives while it's deactivated are recorded as `SKIPPED` and not run.

The platform also deactivates a trigger automatically when its workflow fails to start several times in a row. Its `state` is then `deactivated_after_repeated_failures`. Check the `detail` of its `TRIGGER_FAILED` events, fix the cause, then activate it.

To activate a trigger, use **Activate trigger** in Studio, or `POST /v1/triggers/{trigger_id}/activate`. Events received from then on start the workflow.

```bash
curl -X POST https://api.mistral.ai/v1/triggers/<trigger-id>/activate \
  -H "Authorization: Bearer $MISTRAL_API_KEY"
```

Both calls return the trigger, unchanged if it's already in that state.

> **Note:**
>
> Both calls need the workspace permission to activate and deactivate triggers. Any member with it who can access the trigger can deactivate it. Only the trigger's creator can activate it, because the workflow runs as them.

### Clean up

Delete the trigger before deleting its webhook (the webhook returns 409 if triggers still reference it):

```bash
curl -X DELETE https://api.mistral.ai/v1/triggers/<trigger-id> \
  -H "Authorization: Bearer $MISTRAL_API_KEY"

curl -X DELETE https://api.mistral.ai/v1/webhooks/<webhook-id> \
  -H "Authorization: Bearer $MISTRAL_API_KEY"
```

The signing secret can't be changed after creation. To rotate it, create a new webhook, recreate your triggers on it, and update the URL and secret in the provider.

#### Managing webhooks

| Method | Path | Purpose |
|--------|------|---------|
| GET | `/v1/webhooks` | List webhooks |
| GET | `/v1/webhooks/{webhook_id}` | Get one webhook |
| DELETE | `/v1/webhooks/{webhook_id}` | Delete a webhook (409 if triggers still reference it) |

#### Managing triggers

| Method | Path | Purpose |
|--------|------|---------|
| GET | `/v1/triggers` | List triggers (filter with `event_source_id`, or with `handler` and `primitive_id` together) |
| GET | `/v1/triggers/{trigger_id}` | Get one trigger |
| GET | `/v1/triggers/{trigger_id}/events` | List recent events and their statuses |
| POST | `/v1/triggers/{trigger_id}/deactivate` | [Deactivate a trigger](#deactivate-and-activate-a-trigger) |
| POST | `/v1/triggers/{trigger_id}/activate` | [Activate a deactivated trigger](#deactivate-and-activate-a-trigger) |
| DELETE | `/v1/triggers/{trigger_id}` | Delete a trigger |

### In production

- Triggers start workflows on a deployment. To run the workflow on Mistral Cloud, follow [Quickstart: deploy a workflow to Mistral](/studio/deployments/managed/workflows/getting-started). See [Managed deployments](/studio/deployments/managed/workflows) for the full deploy path.
- Store credentials in [Secrets](/studio/deployments/managed/workflows/secrets) rather than in workflow code.

### Going further
