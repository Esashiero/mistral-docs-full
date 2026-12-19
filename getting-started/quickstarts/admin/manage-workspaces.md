# Manage workspaces and API keys

Source: /getting-started/quickstarts/admin/manage-workspaces

> Create isolated workspaces, generate API keys, and set usage limits for your team. ~10 minutes.

Organize your Mistral account with workspaces, API keys, and spending controls.

- **Workspaces** isolate API keys and usage metrics by team or environment
- **API keys** are scoped to a workspace for tracking and access control
- **Spending limits** prevent unexpected costs per workspace

**Time to complete:** ~10 minutes

### Prerequisites

- Admin role in your Mistral organization

### Step 1: Create a workspace

Workspaces separate API keys, usage metrics, and spending limits. Use them to separate development from production, or to track usage by team. All workspaces are billed together on your Organization's invoices.

1. Open [Admin Panel › Administration › Workspaces](https://admin.mistral.ai/organization/workspaces).
2. Click **Create workspace**.
3. Enter a name: for example, `Production` or `ML Research`.
4. Optionally add an icon and description for easy identification.
5. Click **Create**.

Create at least two workspaces (development and production) so test traffic doesn't consume production quotas.

### Step 2: Add members to the workspace

Control who has access to each workspace independently.

1. Open the workspace you just created.
2. Click **Add members**.
3. Select team members from your organization.
4. Assign their workspace role:

| Role | Permissions |
| --- | --- |
| **Admin** | Full workspace control: manage members, keys, settings, view usage |
| **Member** | Use API keys |

5. Click **Confirm**.

### Step 3: Generate API keys

Each workspace has its own API keys. Usage is tracked per workspace and billed to the Organization.

1. Open [Studio › API keys](https://console.mistral.ai/api-keys).
2. Select the target workspace from the workspace dropdown.
3. Click **Create new key**.
4. Name the key descriptively: for example, `prod-backend` or `staging-chatbot`.
5. Copy the key immediately. It's shown only once.

```bash
# Set the key as an environment variable
export MISTRAL_API_KEY="your-key-here"
```

> **Warning:**
>
> Never commit API keys to source control. Use environment variables or a secrets manager to store them.

### Step 4: Set a spending limit

Prevent unexpected costs by setting a spending limit per workspace.

1. Open [Admin Panel › Administration › Workspaces](https://admin.mistral.ai/organization/workspaces) and select the workspace.
2. Open the **Limits** tab and click **Add workspace limit**.
3. Keep the window at 1 month and enter an amount in your Organization's billing currency: for example, `500`.
4. Click **Save**. When the workspace reaches the limit, its requests return `402` until the limit resets on the 1st of the month or an admin raises it.

To limit each user or API key too, see [Limits](/admin/billing-usage/limits).

### Verify

Your workspace setup is complete if:

- The workspace appears in the workspace dropdown in [Studio](https://console.mistral.ai)
- Team members added to the workspace can see it in their console
- API keys generated for the workspace return successful responses
- Usage appears under the correct workspace in [Admin Panel › API › Usage](https://admin.mistral.ai/organization/usage)

Test a key with a quick API call:

```bash
curl https://api.mistral.ai/v1/models \
  -H "Authorization: Bearer $MISTRAL_API_KEY"
```

A successful response returns a JSON list of available models.

## Next quickstarts

Keep going with the next step.

### Going further
