# Usage and rate limits

Source: /admin/billing-usage/usage-limits

> Monitor Organization usage and review API rate limits.

Use this page to understand how your Organization consumes Mistral services and which rate limits apply. It covers the usage dashboard and API rate limits. To cap what your Organization, Workspaces, users, or API keys spend, see [Limits](/admin/billing-usage/limits).

### Open usage and rate limits

Use these Admin Panel pages depending on what you need to check or change:

| Task | Admin Panel page |
| --- | --- |
| Review usage and cost breakdowns | [Admin Panel › API › Usage](https://admin.mistral.ai/organization/usage) |
| Review API rate limits | [Admin Panel › API › Rate limits](https://admin.mistral.ai/plateforme/limits) |
| Set spending limits | [Admin Panel › Billing › Limits](https://admin.mistral.ai/organization/spending-limits) |

### Usage dashboard

The usage dashboard shows Organization usage for a selected billing period. Use it to understand spend, identify heavy usage areas, and decide whether to adjust [spending limits](/admin/billing-usage/limits) or rate limits.

The dashboard can show:

- total cost;
- cost per day;
- completion usage;
- Vibe usage beyond quota;
- OCR usage;
- Agents and Connectors usage;
- Libraries API usage;
- Audio usage;
- Document Library storage.

#### Usage breakdowns

Use breakdowns to find where usage comes from. Depending on the service, the dashboard can break usage down by:

- model;
- input and output tokens;
- API or capability;
- Workspace;
- storage and Libraries.

> **Note:**
>
> On Enterprise plans, you can also retrieve usage programmatically with the [Admin API](/admin/admin-api/usage-metrics). The Admin API isn't available on other plans. Use the usage dashboard instead.

### Spending limits

To stop requests once spend reaches an amount you choose, set spending limits for the Organization, Workspaces, users, or API keys. See [Limits](/admin/billing-usage/limits).

The **Monthly overage spending cap** on the Subscription page is separate: it caps only the pay-as-you-go spend billed after your included monthly usage. See [Monthly overage spending cap](/admin/billing-usage/subscriptions#monthly-overage-spending-cap).

### API rate limits

API rate limits define how much traffic your Organization can send. They are shown in [Admin Panel › API › Rate limits](https://admin.mistral.ai/plateforme/limits).

#### Completion rate limits

Completion rate limits are listed per model and include:

- **Tokens per minute**: the token throughput limit for the model.
- **Requests per second**: the request throughput limit for the model.

#### Audio rate limits

Audio limits apply to audio API consumption and can include:

- audio seconds per minute;
- audio seconds per month.

#### Document OCR rate limits

Document OCR limits apply to OCR API consumption and can include pages per minute.

#### Document limits

Document limits control document upload and download behavior. They can include:

- maximum file size for document uploads;
- whether users can download documents from Libraries.

### Plan, usage, and limits

Your Mistral plan defines the included monthly usage and limits available to your Organization.

- **Free mode** includes a monthly allowance for trying Vibe and Studio, but no API usage. You can create API keys in [Studio › API keys](https://console.mistral.ai/api-keys). Model requests made with these keys, such as chat completions, fail with HTTP status `402` (code `2314`). The requests fail until you enable pay-as-you-go with prepaid credits, or move to a plan that includes API usage: Pro or Team.
- **Pay-as-you-go** lets you extend usage beyond included monthly usage, and this extra usage draws from your [prepaid credits](/admin/billing-usage/billing#credits). It isn't a separate plan for the API.

For current pricing and model availability, see [Mistral pricing](https://mistral.ai/pricing/). To review your plan, included monthly usage, and pay-as-you-go settings, see [Subscriptions](/admin/billing-usage/subscriptions).

### Request higher limits

If you need higher limits, contact [support](https://help.mistral.ai) with:

- the models or APIs you plan to use;
- the target requests per second;
- the expected tokens per minute and tokens per month;
- a short description of your use case.
