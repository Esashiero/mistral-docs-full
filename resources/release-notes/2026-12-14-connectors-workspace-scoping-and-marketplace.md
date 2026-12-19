# Connectors: workspace scoping rollout and Marketplace submissions

Source: /resources/release-notes/2026-12-14-connectors-workspace-scoping-and-marketplace

> 2026-12-14 · Improvement · Studio, Vibe Work

*Action required before enforcement · Serverless Jan 6, 2027 · Private Cloud Jan 15, 2027 · MAIS 2027.2*

Two updates for Studio and Vibe connectors: workspace scoping begins rolling out in January 2027 to isolate private connectors and personal credentials per workspace, and connector builders can now submit connectors to be listed in the official Mistral Marketplace.

## What’s changing

- **Workspace scoping enforcement:** personal connections and private (user-owned) connectors will be pinned to one home workspace instead of carrying over across workspaces. Legacy organization-wide connections (other than GitHub App and Slack App installations) are deprecated and will retire on the same schedule — replace them with workspace-shared connections or personal sign-ins.
- **Rollout dates:** January 6, 2027 on Mistral Serverless; January 15, 2027 on Mistral Managed Private Cloud; MAIS 2027.2 for VPC and self-hosted deployments.
- **Mistral Marketplace submissions:** teams building custom MCP connectors can now apply to publish them in the official Mistral Marketplace for all Mistral users.

## Get started

Review the migration checklist in [Workspace scoping](/studio/connectors/required-changes/workspace-scoping), or apply via the [Connectors documentation](/studio/connectors/management).
