# API key expiration policy

Source: /admin/identity-access/api-key-policy

> Set a maximum validity period for new API keys, and see how Organization and Workspace limits interact with existing keys.

This page is for Organization Admins and Workspace Admins who need to understand API key expiration policies. Use it to confirm what the policy controls, how Organization and Workspace limits interact, and what happens to existing API keys.

> **Info:**
>
> API key expiration policies are **off by default**. An Organization Admin must enable a policy before key creation is restricted.

### What the policy controls

An API key expiration policy sets a maximum validity period, in days, for newly created API keys. When a policy is active, new API keys cannot be created beyond the configured limit.

> **Note:**
>
> The policy applies only when a key is created. Existing keys, including keys without an expiration date, are not modified, shortened, revoked, or expired by a policy change.

Policy checks run on the server side for every creation path, including the `Admin Panel`, Studio, and the API. Client-side controls, such as the date picker, guide users, but server-side validation is the source of enforcement.

The policy applies uniformly across products within the Organization or Workspace, including Studio and Vibe Code keys. You can't set different limits for different products.

### How the policy sets a key's expiration date

When a policy is active:

- A key created without an expiration date gets the latest expiration date allowed by the policy. For example, if the maximum is 90 days, the key expires in 90 days.
- A key requested with an expiration date beyond the maximum gets the latest allowed expiration date. Choose a date within the maximum validity period if you need the key to expire sooner.
- The date picker only allows dates within the allowed range. Dates beyond the maximum are disabled, and the non-expiring option is unavailable.

If no policy applies, you can create a key without an expiration date.

If a key's expiration date differs from the one you requested, check whether an Organization Admin has set an Organization policy. Workspace Admins might not have visibility into Organization-level settings.

### Set or change a policy

Organization Admins can set the Organization policy from [Admin Panel › API › API Keys](https://admin.mistral.ai/organization/api-keys). Select `Edit` next to `API key expiration policy`, choose the maximum validity period, then select `Save`.

Workspace Admins can set a Workspace policy from [Admin Panel › Administration › Workspaces](https://admin.mistral.ai/organization/workspaces). Open the Workspace, go to the `API keys` tab, then set a Workspace maximum.

Managing a policy requires the `Manage API key policy` permission at the corresponding Organization or Workspace level.

### How Organization and Workspace limits interact

The Organization policy sets the ceiling. Workspace Admins can set a stricter, shorter maximum for their Workspace, but they can't set a maximum that exceeds the Organization limit. If you need a higher Workspace limit, contact your Organization Admin.

For example, if the Organization maximum is 90 days, a Workspace Admin can set a Workspace maximum of 30 or 60 days, but not 120 days. If only the Organization policy is set, Workspaces inherit that maximum.

> **Tip:**
>
> When both levels have a policy, the **shorter maximum** applies to newly created API keys.

### What happens to existing keys

Existing keys are not affected. A policy applies only to newly created keys, so current integrations keep working unless you revoke a key or the key reaches its original expiration date.

There is no remediation deadline for existing keys that do not match a new policy. To bring an existing key under the policy, create a replacement key with a compliant expiration date, migrate your integration, then revoke the old key.

### How policy changes are logged

Policy creations, updates, and removals are recorded in the Enterprise Audit Log with before and after values and the admin who made the change. See [Audit logs](/admin/monitor-comply/audit-logs).
