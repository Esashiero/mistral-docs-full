# Workspace scoping

Source: /studio/connectors/required-changes/workspace-scoping

> Understand how workspace scoping isolates private connectors and personal connections, what changes on enforcement, and how to prepare.

Workspace scoping isolates private connectors and personal connections in Studio and Vibe and rolls out across deployments starting on 6 January 2027. Legacy organization-wide connections (other than GitHub App and Slack App installations) are deprecated and retire on the same schedule. Replace them with workspace-shared connections or personal sign-ins.

### Workspace scoping rollout schedule

Workspace scoping for Studio and Vibe connectors and the retirement of legacy organization-wide connections take effect on the following schedule by deployment:

| Deployment | Enforcement |
| --- | --- |
| Mistral Serverless | 6 January 2027 |
| Mistral Managed Private Cloud | 15 January 2027 |
| Virtual Private Cloud or self-hosted | Mistral AI Suite (MAIS) 2027.2 |

### What changes and what stays the same

Workspace scoping prevents credentials and private connectors created in one workspace from carrying over into another workspace with different members, permissions, or API keys.

| Resource | Before enforcement | After enforcement | Action needed |
| --- | --- | --- | --- |
| Personal connections (credentials) on any connector, including organization-shared connectors | One sign-in works across all workspaces in the organization. | Pinned to one home workspace. Appears disconnected in other workspaces. Tool calls fail with `401`. | Reconnect in each workspace where you use the connector. |
| Private (user-owned) connectors | Accessible from any workspace in the organization. | Pinned to one home workspace. Hidden from lists and returns `404` in other workspaces. | Share with the organization or recreate in each workspace that needs it. |
| Legacy organization-wide connections (other than GitHub App and Slack App installations) | Shared credentials act as a fallback across all workspaces. | Retired and hidden from lists. Fallback calls fail with `401`. | Replace with workspace-shared connections or personal sign-ins. |
| Organization-shared connectors | Available in all workspaces. | Unchanged. | None (only personal sign-ins become per-workspace). |
| Workspace-shared connectors and connections | Available only in the owning workspace. | Unchanged. | None. |
| GitHub App and Slack App organization installations | Work across the organization. | Unchanged. | None. |
| Organization-level administrator controls (activation, blocks, tool restrictions) | Apply across the organization. | Unchanged. | None. |

### How to prepare

Complete these steps before workspace scoping enforcement begins for your deployment, as listed in [Rollout schedule](#rollout-schedule). Studio and Vibe save new connections in the workspace where you create them, so those connections keep working after enforcement begins. If your organization needs temporary relief while migrating automated workloads, contact Mistral Support. Support can pause enforcement for your organization while you finish migrating.

#### Reconnect personal accounts in each workspace

If you use more than one workspace in your organization:

1. List the workspaces you use, including the workspaces your API keys belong to.
2. Open **Connectors** in each workspace and check every connector you rely on.
3. Sign in again in each workspace where you need the connector. Each workspace keeps its own connection, so you don't need to remove the existing one.
4. Run one agent or workflow per workspace to confirm tool calls succeed.

#### Update private connectors used across workspaces

If you own a custom private connector that your team uses in more than one workspace:

1. Decide whether everyone in your organization needs access to the connector.
2. If they do, ask an organization administrator to share it with the organization so it stays available in every workspace.
3. If not, recreate the connector in each workspace that needs it and connect it there.
4. Update any agents, workflows, or scripts that reference the old connector ID.

#### Replace legacy organization-wide connections

Legacy organization-wide connections stop working even in single-workspace organizations. If you are an organization administrator:

1. Open **Admin Panel › Administration › Connectors** and check each connector's organization credentials. Any shared credential other than a GitHub App or Slack App installation is a legacy organization-wide connection.
2. Choose a replacement: a workspace-shared connection in each workspace that needs it, or personal sign-ins for each user.
3. Configure the replacement and test it with a user who has never signed in personally.
4. Notify your team before enforcement begins for your deployment (as listed in [Rollout schedule](#rollout-schedule)) so they know the legacy organization-wide connection will stop working.

#### Audit agents, workflows, and API keys

If your team runs automated workloads:

1. Map each agent, workflow, or script to the workspace its [API key](/admin/identity-access/api-keys) belongs to.
2. Confirm that workspace has its own active connection for every connector the automation calls.
3. Replace hard-coded connector IDs or connection names that belong to another workspace.
4. Run each updated agent, workflow, or script to confirm tool calls succeed without `401` or `404` errors.

### Related pages
