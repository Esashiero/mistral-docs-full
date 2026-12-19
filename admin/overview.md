# Admin overview

The <AppLink href="https://admin.mistral.ai" app="admin">Admin Panel</AppLink> is the control surface for your Organization. It brings together the main tools you need to set up your Organization, manage access, track usage, and automate administration.

## Open Admin

You can open Admin in two ways:

- Go directly to <AppLink href="https://admin.mistral.ai" app="admin">Admin Panel</AppLink>.
- From Vibe or Studio, open the main menu and select `Admin`.

:::info
You don't need to sign in again. Sessions are shared across Vibe, Studio, and the Admin Panel.
:::

:::note
You need an Organization admin or Workspace admin role to access Admin. The pages and actions you can use depend on your role.
:::

## How Admin fits together

While teams use **Vibe** to work with Mistral models and coding tools, and **Studio** to build applications with Mistral APIs and services, **Admin** is where you manage the resources behind that work. It defines who can access Mistral products, how teams and Workspaces are organized, how usage is tracked, and which policies apply.

At its core, the Admin model is built around three concepts:

- **Organization**: your company's top-level account.
- **Workspaces**: separate areas used to organize teams, products, environments, or budgets.
- **Members**: the people who belong to that Organization.

Members belong to an Organization and gain access to one or more Workspaces through roles, groups, and provisioning rules.

<div className="[&>div>img]:!border-0 [&>div>img]:!rounded-none [&>div>img]:!shadow-none">
<Image
  url={'/img/admin_overview.svg'}
  alt="Admin controls an Organization, its members, and Workspaces. Members access Workspaces through roles, groups, and SCIM provisioning. Workspaces organize access to Vibe and Studio. The Admin API provides programmatic control over the Organization, members, Workspaces, and access workflows."
  centered
  className="border-none!"
/>
</div>

:::info
The **Admin API** controls the same model programmatically. If you're on an Enterprise plan, you can use it to [automate administration](/admin/admin-api/overview), including Organization management, member lifecycle operations, Workspace administration, and access workflows.
:::

### Organization-level settings

Organization-level settings apply across the whole Organization, such as access, billing, and compliance settings:

- [Verify your domain](/admin/set-up-organization/verify-domain) before you configure sign-in methods.
- [Configure SAML SSO](/admin/set-up-organization/sign-in-method/saml-sso) if your Organization uses single sign-on.
- [Manage subscriptions](/admin/billing-usage/subscriptions) and [billing](/admin/billing-usage/billing).
- [Review audit logs](/admin/monitor-comply/audit-logs/overview) and [training opt-out](https://help.mistral.ai/en/articles/455207-can-i-opt-out-of-my-input-or-output-data-being-used-for-training).

### Members, roles, and groups

Members are the people in your Organization. Roles define what a member can view or change, and seats control access to paid products. For setup steps, see [Manage identity and access (RBAC)](/admin/identity-access/user-management).

:::tip
Use _role-based access control_ (_RBAC_) to grant only the permissions that each person needs. Groups help you manage access for multiple members at once. [System for Cross-domain Identity Management (SCIM)](/admin/identity-access/scim/overview), available in private preview, automates onboarding and offboarding from your identity provider.
:::

### Workspaces

Workspaces separate teams, products, environments, or business units inside the same Organization. Each Workspace can have its own members, usage, and limits.

Use Workspaces when teams need separate budgets, usage tracking, access boundaries, or product areas. For setup details, see [Create your first Workspace](/admin/workspaces/your-first-workspace).

## Get started

If you're setting up Admin for the first time, configure your Organization first. These settings apply to every member and Workspace. If you already know what you need, choose a section below:

<UsefullLinkContainer>
  <LinkCard href="/admin/set-up-organization/create-organization" title="Set up your Organization" description="Configure the Admin Panel, Organization settings, and sign-in methods." />
  <LinkCard href="/admin/identity-access/roles-permissions" title="Manage access" description="Invite members, assign roles, create groups, and configure SCIM provisioning." />
  <LinkCard href="/admin/workspaces/your-first-workspace" title="Create Workspaces" description="Separate teams, environments, feature access, API keys, and usage." />
  <LinkCard href="/admin/billing-usage/usage-limits" title="Review usage and limits" description="Track usage, spending limits, invoices, and API rate limits." />
  <LinkCard href="/admin/admin-api/overview" title="Automate administration" description="Enterprise plans only. Use the Admin API for provisioning, Workspaces, groups, keys, and usage metrics." />
  <LinkCard href="/admin/monitor-comply/audit-logs/overview" title="Monitor and comply" description="Review audit logs and privacy controls." />
</UsefullLinkContainer>
