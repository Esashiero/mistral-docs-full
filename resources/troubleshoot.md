# Troubleshooting

Source: /resources/troubleshoot

> Fix API key, billing, rate limit, and request errors that apply to every Mistral product, and find the troubleshooting page for your product.

Find your symptom, then follow its fix. This page covers problems that apply to every product. For problems with one product, refer to its page: [agents](/resources/troubleshoot/studio-agents), [workflows and deployments](/resources/troubleshoot/studio-workflows), [audio and optical character recognition (OCR)](/resources/troubleshoot/studio-audio-ocr), [evaluations and traces](/resources/troubleshoot/studio-evaluations), [Vibe](/resources/troubleshoot/vibe), or the [Admin Panel](/resources/troubleshoot/admin).

For general questions, refer to [Frequently asked questions (FAQ)](/resources/faq). For HTTP status codes and API error codes, refer to the [Error glossary](/resources/error-glossary).

### API keys, sign-in, and permissions

Authentication errors occur when a request or a `mistral` CLI command has no valid API key or sign-in, or when the user behind the key lacks the access the request needs.

**Requests fail with 401 'Invalid API Key'**

**Applies to:** Inference, Studio, Admin

**Cause:** The API key is missing, invalid, expired, or revoked.

**Fix:** Send the key in an `Authorization: Bearer YOUR_API_KEY` header, and check that the key is active in your API keys. For Admin APIs, such as web search domain filtering, use an Organization-scoped API key.

For more information, refer to [401: Unauthorized](/resources/error-glossary#n401-unauthorized) and [API keys](/admin/identity-access/api-keys).

**A command or script says it needs a Mistral API key**

**Applies to:** Studio

**Cause:** The command or script found no Mistral API key. `mistral agents` prints `` `mistral agents` needs a Mistral API key. ``, and your own script raises `KeyError: 'Required environment variable is not set: MISTRAL_CLIENT_API_KEY'`.

**Fix:** Set `MISTRAL_API_KEY` in `.env`, export it, or save it with `mistral login --api-key`. A key exported in your shell takes precedence over `.env`. To make your own script read `.env`, run it with `uv run --env-file .env`.

For more information, refer to [3. Chat with the agent](/studio/agents/getting-started/quickstart#n3-chat-with-the-agent).

**The CLI prints 'Sign in with mistral login first'**

**Applies to:** Studio

**Fix:** Run `mistral login`. On a machine without a browser, save an API key with `mistral login --api-key -`, which reads the key from standard input.

For more information, refer to [2. Sign in](/studio/mistral-cli/quickstart#n2-sign-in).

**Requests fail with 403 Forbidden or a permission error**

**Applies to:** Inference, Studio, Admin

**Cause:** The user behind the API key doesn't have the access the request needs. For example, the operation needs a Workspace role, or an Admin API needs the Organization Admin role.

**Fix:** Ask a Workspace administrator or an Organization administrator for the matching access, then retry.

For more information, refer to [403: Forbidden](/resources/error-glossary#n403-forbidden).

### Billing and rate limits

Billing and rate limit errors occur when a billing condition blocks your Organization's requests, or when requests exceed a rate limit or the model's capacity.

**Requests fail with 402 Payment required**

**Applies to:** Inference, Studio, Vibe

**Cause:** A billing condition on your Organization blocks the request, such as no credits left or a spending limit reached.

**Fix:** Read the `message` field, which says which condition applies. For a spending limit, wait until it resets, or ask an administrator to raise it on the **Limits** page.

For more information, refer to [402: Payment required](/resources/error-glossary#n402-payment-required) and [Limits](/admin/billing-usage/limits).

**Requests fail with 429 Too many requests**

**Applies to:** Inference, Studio

**Cause:** You exceeded a rate limit, or the model is out of capacity. The `code` field says which.

**Fix:** For per-second and per-minute limits and for capacity errors, retry with exponential backoff. For a 429 from a third-party service, such as Microsoft Graph behind a connector, wait and retry: the limit belongs to that service.

For more information, refer to [429: Too many requests](/resources/error-glossary#n429-too-many-requests).

### API requests

Request errors occur when a request has an invalid field, when the service is unavailable, or when Standard Tier serves a request that you meant for Priority Tier.

**Requests fail with 422 and a detail list**

**Applies to:** Inference, Studio

**Cause:** A request field is missing, has the wrong type, or has a value the endpoint doesn't accept.

**Fix:** In each `detail` item, find the field that `loc` names and read what `msg` says is wrong. Fix the field, then send the request again.

For more information, refer to [422: Validation error](/resources/error-glossary#n422-validation-error).

**Requests fail with 503 Service unavailable**

**Applies to:** Inference, Studio, Admin

**Cause:** The service is temporarily unavailable, or the model is out of capacity.

**Fix:** Retry with exponential backoff. If the error persists, check the Mistral status page or contact support.

For more information, refer to [503: Service unavailable](/resources/error-glossary#n503-service-unavailable).

**Requests return service_tier: standard**

**Applies to:** Inference

**Cause:** The request didn't set `service_tier` to `auto`. If you omit `service_tier`, the request defaults to `standard_only` and runs as Standard Tier traffic.

**Fix:** Set `service_tier` to `auto` on requests that need Priority Tier. If responses still return `standard`, check the other conditions for Priority Tier: an active entitlement, an eligible model, your Priority Tier limits, and available capacity.

For more information, refer to [How Priority Tier works](/inference/priority-tier#how-priority-tier-works).
