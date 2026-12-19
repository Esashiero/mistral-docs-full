# Spending limits in the Admin Panel

Source: /resources/release-notes/2026-11-12-spending-limits-in-admin-panel

> 2026-11-12 · What's new · Major release, Studio, API

*General Availability · Mistral-Hosted*

Organization and Workspace administrators can now set granular spending limits in the Admin Panel to control costs across their organization, workspaces, user groups, individual users, and API keys.

## Key capabilities

- **Five scopes:** configure limits per Organization, Workspace, User group (shared or per member), User (default for every user, per-user override, or exemption), and API key.
- **Flexible reset windows and product scoping:** set recurring windows by hours, days, weeks, months, or years (calendar-aligned, custom start date, or starting on first use), scoped to all usage or specific products.
- **Clear enforcement and alerts:** once spend reaches a limit, requests stop with HTTP `402` naming the limit and reset time; selected recipients receive email alerts at 90% and 100%.

## Get started

Configure your first cap in [Admin Panel › Billing › Limits](https://admin.mistral.ai/organization/spending-limits) and read the [Limits documentation](/admin/billing-usage/limits).
