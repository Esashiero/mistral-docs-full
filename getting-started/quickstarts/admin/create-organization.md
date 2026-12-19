# Create your organization

Source: /getting-started/quickstarts/admin/create-organization

> Create your organization, configure security policies, and invite your first team member in ~15 minutes.

Set up a Mistral organization from a new account through [Admin](https://admin.mistral.ai).

- Activate billing so API keys work
- Create your first workspace
- Invite team members and assign roles

Once complete, your team has working API keys and access to the platform.

**Time to complete:** ~15 minutes

### Prerequisites

- A Mistral AI account. [Create account](https://console.mistral.ai)
- A credit card. Paying by bank transfer, or buying the Mistral platform through AWS or Azure Marketplace, is arranged with our sales team.
- The email address of at least one colleague to invite.

### Step 1: Create your organization

Log in to [Studio](https://console.mistral.ai). New accounts are prompted to name their organization and redirected to Admin automatically.

Already have an account without an organization? Open [Admin](https://admin.mistral.ai) and follow the setup prompt.

### Step 2: Activate billing

Team members can create API keys before billing is set up. In Free mode, though, model requests made with those keys fail with HTTP status `402` (code `2314`) until you enable [pay-as-you-go](/admin/billing-usage/subscriptions#pay-as-you-go) with prepaid credits, or move to a plan that includes API usage.

Open [Admin Panel › Billing › Billing](https://admin.mistral.ai/organization/billing), click **Add payment method**, enter your billing details if asked, and add your card. To cap spend, set a [spending limit](/admin/billing-usage/limits) once billing is set up.

Billing takes 2–3 minutes to take effect. If team members report inactive API keys right after, ask them to wait and retry.

### Step 3: Create a workspace

Your default workspace is created automatically: skip this step if one workspace is enough.

Open [Admin Panel › Administration › Workspaces](https://admin.mistral.ai/organization/workspaces), click **Create workspace**, and give it a name (for example, "Engineering" or "Production").

### Step 4: Invite team members

Open [Admin Panel › Administration › Members](https://admin.mistral.ai/organization/members), click **Invite member**, enter the email address, and assign a role:

| Role | Permissions |
| --- | --- |
| **Admin** | Full control: organization settings, users, security, billing |
| **Billing** | Subscriptions, invoices, and payment methods only |
| **Member** | Uses models and creates API keys within their workspace |

### Step 5: Security and monitoring

As your team grows, control who can access what.

**Configure SSO:**
Enforce enterprise authentication with SAML-based SSO. Navigate to **Administration › Settings** in the Admin panel to configure your identity provider and define an **Allowed email domain** to block invites to personal or external addresses.

**Monitor audit logs:**
Open [Admin Panel › Administration › Audit logs](https://admin.mistral.ai/audit-logs) to track critical events. This gives you a record of when API keys were created, who was invited, and when billing settings changed.

### Verify

The invited team member receives an email within a few minutes. Once they accept, their status in [Admin Panel › Administration › Members](https://admin.mistral.ai/organization/members) changes from **Pending** to **Active**.

## Next quickstarts

Keep going with the next step.
