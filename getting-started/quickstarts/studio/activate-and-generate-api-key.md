# Quickstart: create your first API key

In this quickstart, you create an API key in <AppLink href="https://console.mistral.ai" app="studio">Studio</AppLink>, store it in an environment variable, and send a test request with it. It takes about 5 minutes. The other Studio quickstarts start from this key.

## Before you begin

- A <AppLink href="https://console.mistral.ai">Mistral account</AppLink> on a plan with API access — see [Set up billing](/admin/billing-usage/billing) to add a payment method.
- `curl`, to send the test request.

## 1. Create the key

1. Open the [Studio console](https://console.mistral.ai) and go to `API Keys` ([direct link](https://console.mistral.ai/api-keys)).
2. Select `New key`.

![Select New key on the API Keys page](/assets/quickstarts/studio/new-key-button.png)

3. Enter a `Name` that identifies the key, for example `quickstart`.
4. Set an `Expiration` date.
5. Choose a `Connector access scope`:
   - `Shared connectors only`: access only Connectors shared with the Workspace, not your private Connectors.
   - `Private and shared connectors`: access both your private Connectors and the Connectors shared with the Workspace.

![Configure the API key with a name, an expiration date, and a connector access scope](/assets/quickstarts/studio/new-key-modal.png)

:::warning
The full key appears only once. You can't retrieve it after you close the confirmation dialog.
:::

6. Create the key, then copy it and store it in a password manager or a secrets vault.

{/* PENDING (Gregory): label of the dialog's confirm button, and both screenshots, which date from 2026-03-24 and may still show the earlier `Create new key` label. */}

## 2. Store the key in an environment variable
The Mistral SDKs and the examples in these docs read the key from the `MISTRAL_API_KEY` environment variable. Set it in your terminal:

```bash
export MISTRAL_API_KEY="your-api-key"
```

The variable lasts for the current terminal session.

## 3. Send a test request

Send a chat completion request with the key:

```bash
curl https://api.mistral.ai/v1/chat/completions \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "mistral-small-latest",
    "messages": [{"role": "user", "content": "Hello, Mistral!"}]
  }'
```

## You should see

A JSON response with the model's reply in `choices[0].message.content`. The reply text varies between runs. The response also includes `id`, `created`, and `usage`.

```json
{
  "object": "chat.completion",
  "model": "mistral-small-latest",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Hello! How can I assist you today?"
      }
    }
  ]
}
```

If you get `{"detail":"Invalid API Key"}` with HTTP status `401`, check that `MISTRAL_API_KEY` holds the full key, in the terminal where you run `curl`.

:::tip
Set an expiration date on every key and rotate keys regularly: create a new key, switch your code to it, then delete the old one. Delete a key as soon as you stop using it or suspect it has leaked. If an admin manages API keys for your organization, see [API keys](/admin/identity-access/api-keys) in the Admin docs.
:::

## Going further

<UsefullLinkContainer>
  <LinkCard href="/inference/quickstarts/send-your-first-request" title="Send your first API request" />
  <LinkCard href="/getting-started/quickstarts/studio/test-model-playground" title="Compare models in the playground" />
  <LinkCard href="/studio/workflows/quickstarts/your-first-workflow" title="Build your first workflow" />
  <LinkCard href="/#quickstarts" title="All quickstarts" />
</UsefullLinkContainer>
