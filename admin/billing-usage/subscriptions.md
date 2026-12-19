# Subscription

Source: /admin/billing-usage/subscriptions

> Review your Mistral plan, seats, included monthly usage, and pay-as-you-go settings across Vibe, Studio, and the API.

Use Subscription to review the Mistral plan, seats, included monthly usage, and pay-as-you-go settings active on your Organization. Mistral plans are global: the same plan applies across Vibe, Studio, and API usage.

For the latest plan details, usage budgets, and model pricing, see [Mistral pricing](https://mistral.ai/pricing/).

### Open Subscription

Open [Admin Panel › Billing › Subscription](https://admin.mistral.ai/subscription).

In Subscription, you can review:

- your Mistral plan and seats;
- included monthly usage;
- current estimated usage;
- pay-as-you-go settings;
- Mistral Code seats, when they apply.

### Mistral plan

Your Mistral plan controls access across Vibe, Studio, and the API. Available plans include Free mode, Pro, Team, and Enterprise.

Free mode is the default state for new accounts. Paid plans add seats, features, and included monthly usage. For current plan features and limits, see [Mistral pricing](https://mistral.ai/pricing/).

You get one Organization in Free mode: your personal Organization, created when you sign up. Any other Organization you create needs a paid plan or [pay-as-you-go](#pay-as-you-go) before you can use it. To create another one, refer to [Create your Organization](/admin/set-up-organization/create-organization).

> **Tip:**
>
> Students and teachers can check whether they are eligible for a discount in the [student and teacher discount article](https://help.mistral.ai/en/articles/698530-i-m-a-student-or-a-teacher-am-i-eligible-for-a-discount).

### Included monthly usage

Pro and Team plans include both Vibe usage and API usage, as two separate monthly allowances. Free mode includes only Vibe usage. Enterprise allowances depend on your contract. Usage consumes these allowances first.

Usage made through non-Mistral products, such as third-party coding tools and harnesses, counts toward the API monthly usage.

When your included monthly usage is exhausted, access depends on your plan settings. If pay-as-you-go is enabled, additional usage draws from your prepaid credits. If it isn't enabled, usage can stop until the next billing period or until an admin changes the settings.

### Pay-as-you-go

Pay-as-you-go lets you extend usage beyond the included monthly usage. It is not a separate API or Vibe plan.

Pay-as-you-go is prepaid, so your Organization needs credits before you enable it. You can buy credits or redeem a gift code. For details, see [Credits](/admin/billing-usage/billing#credits).

To enable pay-as-you-go, open [Admin Panel › Billing › Subscription](https://admin.mistral.ai/subscription).

For exact model pricing, included usage, and feature availability, see [Mistral pricing](https://mistral.ai/pricing/).

#### Monthly overage spending cap

The **Monthly overage spending cap** sets the most your Organization can spend on pay-as-you-go each month, after the included monthly usage is used. Set it in [Admin Panel › Billing › Subscription](https://admin.mistral.ai/subscription), under **Pay-as-you-go & spending limit**. The cap appears only once pay-as-you-go is active, and not for sponsored or separately invoiced subscriptions. You need the **Admin** or **Billing** Organization role.

When the cap is reached, requests that would be billed as pay-as-you-go fail with HTTP status `402` and code `2300` until the next month begins or the cap is raised. Requests still covered by your included monthly usage are not blocked by the cap.

The cap counts only billed pay-as-you-go spend. To cap all spend, including included monthly usage, per Organization, Workspace, user, or API key, use [Limits](/admin/billing-usage/limits).

### Mistral Code and Vibe Code

Some Organizations still show Mistral Code seats. Mistral Code seats are legacy Enterprise seats for the coding assistant. Vibe Code covers the CLI, editor extensions, and coding workflows.

If you need to change the number of Mistral Code Enterprise seats, contact Mistral.

### Manage your plan

Use [Admin Panel › Billing › Subscription](https://admin.mistral.ai/subscription) to manage your Mistral plan, seats, included monthly usage, and pay-as-you-go settings.

If you cancel a paid plan, your personal Organization goes back to Free mode. Other Organizations need a new plan or pay-as-you-go to keep working.

For billing details, payment methods, credits, and invoices, see [Billing](/admin/billing-usage/billing). For spending limits, see [Limits](/admin/billing-usage/limits).
