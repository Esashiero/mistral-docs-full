# Manage Workspace usage and limits

Source: /admin/workspaces/usage-limits

> Monitor Workspace consumption, set Workspace spending limits, and understand rate limits.

Each Workspace tracks its own API and Vibe consumption. Use Workspace-level usage and limits to understand which teams, products, or environments drive spend, then set spending limits that match their budget or risk profile.

### Monitor Workspace usage

Workspace usage is available from the Workspace detail view in the Admin Panel.

1. Open [Admin Panel › Administration › Workspaces](https://admin.mistral.ai/organization/workspaces).
2. Select the Workspace.
3. Open the **Usage** tab.

The usage view can show:

- month-to-date spend;
- token consumption;
- usage by model;
- usage by capability, such as OCR.

Studio also shows usage for the active Workspace directly in the console.

### Limit a Workspace's spend

A Workspace spending limit caps what is spent in one Workspace, by any member or API key. It counts the usage it applies to: **All usage**, unless you choose **API** or **Vibe**. Some monthly limits count API usage only, such as those saved with the earlier **Monthly spending limit** setting. See [What a limit counts](/admin/billing-usage/limits#what-a-limit-counts). By default, a Workspace has no spending limit.

1. Open [Admin Panel › Administration › Workspaces](https://admin.mistral.ai/organization/workspaces).
2. Select the Workspace.
3. Open the **Limits** tab.
4. Click **Add workspace limit**.
5. Choose what it applies to, its window, its amount, and who gets the emails.
6. Click **Save**.

You can also set a Workspace's limits on the [Admin Panel › Billing › Limits](https://admin.mistral.ai/organization/spending-limits) page, or set one when you create the Workspace. A Workspace can have several limits, for example one a day and one a month.

When a Workspace reaches a limit, its requests fail with HTTP status `402` until the limit resets or an admin raises it. For windows, emails, and how Workspace limits combine with other limits, see [Limits](/admin/billing-usage/limits).

### Understand rate limits

Rate limits apply at the Organization level and are shared across all Workspaces and API keys in that Organization. Their combined traffic counts against the same limits, so heavy traffic in a development Workspace can get production requests rate-limited. [Vibe and Mistral Code keys](/admin/identity-access/api-keys#api-key-types) are rate-limited per user instead.

Rate limits include:

- **Requests per second (RPS)**: maximum concurrent API requests.
- **Tokens per minute**: throughput limit for token processing.

View your current rate limits at [Admin Panel › API › Rate limits](https://admin.mistral.ai/plateforme/limits). For more details, see [Usage and rate limits](/admin/billing-usage/usage-limits).

Organization admins can add rate-limit rules for one Workspace in its **Quota** tab, under [Admin Panel › Administration › Workspaces](https://admin.mistral.ai/organization/workspaces). These rules apply on top of the Organization's limits, so they can only make that Workspace stricter.

### Cost-control patterns

Use Workspace-level usage and limits to model operational boundaries:

- **Environment isolation**: create separate Workspaces for development, staging, and production, each with its own spending limit.
- **Team budgets**: create one Workspace per team and set a spending limit that matches that team's monthly allocation.
- **Project billing**: create a dedicated Workspace for each customer project to attribute and cap costs per engagement.
- **Personal budgets**: give every user or every API key a daily or monthly limit. See [Limits](/admin/billing-usage/limits#kinds-of-spending-limits).

When a Workspace reaches its limit, only that Workspace is affected. Other Workspaces in the Organization continue operating normally.
