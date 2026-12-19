# Admin API overview

The Admin API is an Enterprise-only feature that lets Organization administrators and solutions engineers automate account management. Use it to provision users, manage Workspaces and groups, rotate API keys, set spend and rate limits, and retrieve usage and audit logs.

:::info[Enterprise plans only]
The Admin API is available only on Enterprise plans, and access isn't self-serve. On other plans, you can't create an Admin API key, and a standard API key doesn't work with admin endpoints. To request access, contact your Mistral account team or [our sales team](https://mistral.ai/contact).
:::

:::note
The Admin API is in **Preview**. Endpoints and fields can change as we refine the API.
:::

## Concepts

Most Admin docs describe one Organization. Some Enterprise customers also have an **Enterprise Account**, which groups several Organizations when they need stronger isolation between groups of users than Workspaces provide.

The <AppLink href="https://admin.mistral.ai/" path={["Admin Panel"]} /> manages Enterprise Accounts, their Organizations, their members, and each Organization's **Admin API keys**. For the product model, see [Enterprise Accounts](/admin/set-up-organization/enterprise-accounts).

:::note
An **Enterprise Account** is not the same as an Organization on an **Enterprise plan**. The Enterprise plan is a billing tier that unlocks features like the Admin API for a single Organization. An Enterprise Account is an administrative layer that links multiple Organizations and is only available to Enterprise plan customers.
:::

A **user group** bundles users so you can manage them together. For example, create a group, add members, then assign the group to a Workspace with a given role. See [Groups](/admin/identity-access/groups).

## Authentication

The Admin API uses a dedicated **Admin API key**, created in the Admin Panel (enterprise section) and passed in the `x-api-key` header. A user's standard API key never grants admin access. See [Authentication and Admin API keys](/admin/admin-api/authentication) for details.

## Capabilities

Use the Admin API to manage:

- **Users and invitations**: see [User management](/admin/identity-access/user-management)
- **Groups**: see [Groups](/admin/identity-access/groups)
- **Workspaces**: see [Your first Workspace](/admin/workspaces/your-first-workspace)
- **API keys**: see [API keys](/admin/identity-access/api-keys)
- **Spend and rate limits**: see [Usage and limits](/admin/billing-usage/usage-limits)
- **Usage**: see [Usage metrics with the Admin API](/admin/admin-api/usage-metrics)
- **Audit logs**: see [Audit logs](/admin/monitor-comply/audit-logs/overview)

## Roles and permissions

Endpoints that assign roles accept role names in `role_names` (for example `member`, `organization_admin`, or `workspace_contributor`) or role UUIDs in `roles`. List the available roles and their UUIDs with `GET /v1/admin/roles`.

:::note
Singular role fields (`role`, `role_name`, `workspace_role`, `workspace_role_name`) and legacy role codes (`A`, `M`, `B`) are deprecated. Use `roles` or `role_names`, which support assigning multiple roles to a user.
:::

For the full role model, see [Roles and permissions](/admin/identity-access/roles-permissions).

## In this section

<UsefullLinkContainer>
  <LinkCard href="/admin/admin-api/authentication" title="Authentication and Admin API keys" />
  <LinkCard href="/admin/admin-api/manage-users" title="Manage users" />
  <LinkCard href="/admin/admin-api/manage-workspaces" title="Manage Workspaces" />
  <LinkCard href="/admin/admin-api/manage-groups-roles" title="Manage groups and roles" />
  <LinkCard href="/admin/admin-api/user-provisioning" title="User provisioning" />
  <LinkCard href="/admin/admin-api/usage-metrics" title="Usage metrics" />
  <LinkCard href="/admin/admin-api/api-reference" title="API reference" />
</UsefullLinkContainer>
