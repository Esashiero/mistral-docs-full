# Governance

Source: /studio/governance

> Workspaces, roles, workload identities, credentials, data handling, guardrails, limits, and audit: what platform teams set once for every Studio project.

Governance covers the rules that platform teams set once and that apply to everything built in Studio: who can build and deploy, which identities workloads run as, where credentials live, how data is handled, what models may say, how much teams can spend, and who did what.

Most of these rules live in the [Admin Panel](https://admin.mistral.ai), and the [Admin documentation](/admin) is the reference for each of them. This page maps them to the Studio features they govern. Builders don't need to set any of this up to start building.

### Workspaces

Everything in Studio belongs to a workspace: API keys, agents, workflows, deployments, secrets, usage, limits, and observability data. Switching workspace in Studio switches all of them. Use separate workspaces to isolate teams or environments, such as development, staging, and production.

When workspaces don't isolate enough, Enterprise accounts group several organizations.

### Roles and access

Access follows predefined roles at two independent scopes: the organization and each workspace. Permissions are additive: a user gets everything their roles grant. For Studio, the workspace roles that matter most are:

| Workspace role        | In Studio                                                     |
| --------------------- | ------------------------------------------------------------- |
| Developer             | Access to Studio and its features                             |
| Workspace Contributor | All product features, without administration or observability |
| Admin                 | Everything above, plus workspace administration               |
| Observability Viewer  | Access to the observability features                          |

To manage access at scale, assign roles to groups rather than to individual users, and sign members in with your identity provider.

- [Roles and permissions](/admin/identity-access/roles-permissions): every organization and workspace role, and what it grants.
- [Groups](/admin/identity-access/groups) and [user management](/admin/identity-access/user-management)
- [SAML SSO](/admin/set-up-organization/sign-in-method/saml-sso) (Enterprise) and [domain verification](/admin/set-up-organization/verify-domain)

### Workload identities and API keys

Run production workloads, such as workflow workers, under a service account rather than a person's API key. The workload keeps working when that person's key is rotated or when they leave, and audit logs name the workload. In your own Kubernetes cluster, workload identity federation lets the worker authenticate with short-lived tokens instead of a stored key.

API keys belong to a workspace and use its resources. An expiration policy caps how long new keys stay valid, and each key's connector access scope decides whether it can use private connectors.

- [Service accounts](/admin/identity-access/service-accounts)
- [Workload identity federation](/admin/identity-access/workload-identity)
- [API keys](/admin/identity-access/api-keys), including the [connector access scope](/admin/identity-access/api-keys#api-key-scope)
- [API key expiration policy](/admin/identity-access/api-key-policy)

### Credentials and connectors

Secrets Manager stores the credentials that managed deployments read at runtime. Secrets are scoped to a workspace: every member sees their names, and creating, editing, or deleting them requires the Developer role or a role that includes it. Secret values are write-only.

Organization admins connect shared apps once in the Admin Panel and decide which connector tools members can use in Studio and Vibe.

- [Secrets Manager](/studio/secrets)
- [Connectors in Admin](/admin/identity-access/connectors), and [Connectors](/studio/connectors) for the developer side

### Deployments

A hardened deployment restricts which users and service accounts can register workflows on it, so no one can replace a production workflow by accident. Hardening is required for on-behalf-of workflows, which act as the user who triggers them. Managed deployments created in Studio are hardened by default, with an opt-out at creation.

### Data handling

With zero data retention (ZDR), Mistral doesn't store the inputs and outputs of supported stateless API requests. ZDR doesn't cover stateful products, such as agents, conversations, libraries, files, and batch processing files, because they must store data to work. ZDR is separate from opting out of model training.

Traces sent to observability are redacted on the client before export, by default, and are kept for 30 days. Reading them requires an Enterprise organization and a role with observability access.

- [Zero data retention](/admin/monitor-comply/zero-data-retention), including [how ZDR differs from training opt-out](/admin/monitor-comply/zero-data-retention#how-zdr-differs-from-training-opt-out)
- [Data redaction](/studio/observability/traces/data-redaction) and [Observability](/studio/observability)

### Guardrails

Guardrails check what goes in and out of a model. Declare moderation rules in chat completion and conversation requests, or in an agent's configuration. For custom pipelines, the moderation API returns raw scores per policy category.

- [Moderation and guardrails](/studio/safety-moderation)

### Content marking

Content marking marks speech generated by members in the text-to-speech playground as AI-generated with an audio watermark and Content Credentials (C2PA). It's off by default. An Organization admin enables it for the whole organization, and members can't turn it off for their own clips. API and SDK requests are marked only when they set `watermarking` to `true`.

- [Content marking in Studio](/studio/governance/content-marking): what Studio marks, and how to check a file.
- [Content marking setting](/admin/monitor-comply/content-marking) in Admin
- [Output marking and detection](/resources/ai-act-output-marking)

### Usage and limits

Each workspace tracks its own consumption. Set spending limits per workspace, user, or API key to cap a team, a person, or an application, and use the organization usage dashboard to see where spend comes from. Rate limits apply per organization and are shared by all its workspaces. Organization admins can add stricter rules for one workspace. Vibe and Mistral Code keys are rate-limited per user.

- [Limits](/admin/billing-usage/limits)
- [Workspace usage and limits](/admin/workspaces/usage-limits)
- [Usage and rate limits](/admin/billing-usage/usage-limits) for the organization

### Audit

Audit logs record who did what, and when, across Studio and Vibe: sign-ins, API key creation and deletion, and actions on resources, whether a user, an API key, or the system performed them. Audit logs are available on Enterprise plans and enabled by default for all workspaces.

To automate administration, the Admin API (Enterprise) manages users, groups, workspaces, API keys, and limits, and retrieves usage and audit logs.

- [Audit logs](/admin/monitor-comply/audit-logs) and the [event reference](/admin/monitor-comply/audit-logs/reference)
- [Admin API](/admin/admin-api)

### Going further
