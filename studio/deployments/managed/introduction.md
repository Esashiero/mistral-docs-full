# Introduction

A **managed deployment** runs your code on Mistral Cloud. You point Studio at your code, and Mistral builds, runs, scales, and recovers it. You never manage servers, and you never put an API key in your code: the platform injects a rotating service-account token into the workload.

Managed deployments cover the three things you build in Studio (agents, workflows, and apps) with the same lifecycle: deploy, verify, update, observe. To try it, follow [Quickstart: deploy a workflow to Mistral](/studio/deployments/managed/workflows/getting-started).

:::info
Managed deployments for workflows are in **public preview**. The feature and its limits may change.
:::

To deploy a model rather than an agent, workflow, or app, see [Inference > Deployment](/inference/deployment).

## What you can deploy

| System | Page |
| --- | --- |
| Workflows | [Managed deployments for workflows](/studio/deployments/managed/workflows) |
| Agents | [Managed deployments for agents](/studio/agents/getting-started/deploy-it) |
| Apps | [Managed deployments for apps](/studio/deployments/managed/apps) |

## How it works

Every managed deployment works through three mechanisms:

- **Build**: Mistral Cloud builds your code into a runnable image.
- **Authentication**: each deployment runs under its own [service account](/admin/identity-access/service-accounts). The platform injects a rotating token, and the SDK reads it and handles rotation. Your code never touches credentials.
- **Injection**: the platform sets the deployment name and the server URL, so the workload connects and registers without configuration.

The specifics (which repository the image is built from, which command starts the workload, how secrets are bound) differ per system and are covered on each system's page.

## Environment variables and secrets

Configure environment variables on the deployment. For credentials, use the workspace [Secrets Manager](/studio/secrets): bind a secret to an environment variable, and the workload reads the value from its environment at boot. The deployment configuration stores the reference, never the value.

Secret values are resolved when the workload starts. To pick up a changed value, restart the deployment.

## Release stage

- **Workflows**: public preview.

## Going further

<UsefullLinkContainer>
  <LinkCard href="/studio/deployments/managed/workflows" title="Workflows" />
  <LinkCard href="/studio/agents/getting-started/deploy-it" title="Agents" />
  <LinkCard href="/studio/deployments/managed/apps" title="Apps" />
  <LinkCard href="/studio/secrets" title="Secrets Manager" />
  <LinkCard href="/studio/deployments/self-hosted/introduction" title="Self-hosted deployments" />
  <LinkCard href="/inference/deployment" title="Deploy a model" />
</UsefullLinkContainer>
