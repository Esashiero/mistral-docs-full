# Deployments

A **deployment** is the running instance of what you built: an agent, a workflow, or an app, executing and reachable by its users. Studio offers three ways to run it:

- **Local development**: you run the worker on your own machine, against the platform. For iterating, not for production.
- **Self-hosted**: you run the workers on your own infrastructure (virtual machines, Kubernetes, your private cloud), and Mistral orchestrates them.
- **Managed**: Mistral runs everything. You point Studio at your code, and Mistral Cloud builds, runs, scales, and recovers it. Nothing to host.

Deploying a model is a different decision, covered under [Inference > Deployment](/inference/deployment).

To deploy your first workflow to Mistral Cloud, follow [Quickstart: deploy a workflow to Mistral](/studio/deployments/managed/workflows/getting-started).

## What a deployment is

Across agents, workflows, and apps, a deployment answers the same three questions:

- **Where does it run?** On your machine (local), on infrastructure you operate (self-hosted), or on Mistral Cloud (managed).
- **How is it reached?** Through the platform: executions, triggers, and webhooks route to the deployment, and Studio observes it.
- **Who is it for?** The users, services, and schedules that call it.

Every deployment is named. The name is how the platform routes work to the right running instance, and how you find it in the console, the API, and your traces.

## Local, self-hosted, managed

| | Local development | Self-hosted | Managed |
| --- | --- | --- | --- |
| Where the code runs | Your machine | Your infrastructure | Mistral Cloud |
| Who operates it | You | You | Mistral |
| What the platform provides | Orchestration: routing, durability, observability | Orchestration: routing, durability, scaling across your workloads | Build, run, scale, recover |
| Authentication | Your workspace API key | Workspace API key or service account | A service-account token is injected; no API key in your code |
| Best for | Iterating on a workflow or agent | Data residency, private networks, existing compute, cost control | Shipping fast, with nothing to operate |

Local and self-hosted differ in where the code runs, not how it runs: the same worker code and the same deployment name work in both. Self-hosted and managed differ in who operates the infrastructure.

Start local while you build. Move to self-hosted when you need control over where the code runs. Move to managed when you want nothing to operate. The deployment concepts, the routing, and the observability stay the same.

:::info
Self-hosting a deployment is not the same as running the whole Studio platform on your own premises. See the [on-premises documentation](https://docs-onprem.mistral.ai).
:::

## What stays the same

Whichever way you run, the lifecycle is the same:

1. **Build or start**: package your code (managed), or start your workloads (local and self-hosted).
2. **Deploy**: the deployment registers what it can run and becomes active.
3. **Run**: executions, triggers, and webhooks route to it.
4. **Update**: ship a new version; the platform rolls it out.
5. **Observe**: executions, logs, and traces are visible in Studio.

Secrets, environment variables, and permissions behave the same way in all three modes: credentials come from [Secrets Manager](/studio/secrets), and access follows your [workspace roles](/admin/identity-access/roles-permissions).

## Access control

For workflows, you can restrict which users and service accounts can register workers on a deployment. This is called a [hardened deployment](/studio/deployments/self-hosted/hardened-workflows). Hardening is required for [on-behalf-of workflows](/studio/workflows/building-workflows/on_behalf_of), which act with the triggering user's permissions. Managed deployments created in Studio are hardened by default. For agents, `agents deploy` hardens the deployment only when the agent acts on behalf of the session's user, unless you pass `--hardened` or `--no-hardened`: see [Hardened deployments](/studio/agents/learn/where-it-runs/deploy#hardened-deployments).

## Starting points

Pick the path that matches what you want to run:

<UsefullLinkContainer>
  <LinkCard href="/studio/deployments/managed/introduction" title="Managed deployments" description="Mistral runs your agents, workflows, and apps. Nothing to host." />
  <LinkCard href="/studio/deployments/self-hosted/introduction" title="Self-hosted deployments" description="Run agents, workflows, and apps on your own infrastructure." />
  <LinkCard href="/studio/triggers-and-webhooks" title="Triggers and webhooks" description="Start workflows from events." />
</UsefullLinkContainer>

Or go straight to deploying a specific system:

<UsefullLinkContainer>
  <LinkCard href="/studio/deployments/managed/workflows" title="Managed deployments for workflows" />
  <LinkCard href="/studio/agents/getting-started/deploy-it" title="Managed deployments for agents" />
  <LinkCard href="/studio/deployments/managed/apps" title="Managed deployments for apps" />
  <LinkCard href="/studio/deployments/self-hosted/workflows" title="Self-host workflows" />
  <LinkCard href="/studio/agents/learn/where-it-runs/serve" title="Self-host agents" />
</UsefullLinkContainer>

## Going further

<UsefullLinkContainer>
  <LinkCard href="/studio/secrets" title="Secrets Manager" />
  <LinkCard href="/studio/observability" title="Observability" />
  <LinkCard href="/studio/workflows/concepts/deployments" title="Deployments concept (workflows)" />
  <LinkCard href="/inference/deployment" title="Deploy a model" />
</UsefullLinkContainer>
