# Studio Pricing

Source: /admin/billing-usage/studio-pricing

> Self-serve prices for Studio features on Mistral Cloud: per-execution Workflows rates, how executions are counted, and how usage draws on your monthly included budget.

> **Info:**
>
> These rates apply only to self-serve pay-as-you-go accounts on Mistral Cloud. Enterprise, Private Cloud, and On-Premises deployments use separate commercial packaging and pricing. To discuss Enterprise pricing, [contact the sales team](https://mistral.ai/contact).

### Workflows pricing

Workflow executions are billed from 1 February 2027. The rate depends on where your workers run: $0.04 per execution on self-hosted workers and $0.10 per execution on [Managed Deployments](/studio/deployments/managed/workflows).

#### Execution rates

| SKU | Workers | Price (USD) |
| --- | --- | --- |
| Workflow Executions | Self-hosted: you run the workers, Mistral hosts orchestration | $0.04 per execution |
| Managed Workflow Executions | [Managed Deployments](/studio/deployments/managed/workflows): Mistral hosts orchestration and workers | $0.10 per execution |

The deployment determines the rate:

- An execution that runs on a Managed Deployment is billed at the Managed Workflow Execution rate. This includes executions routed to a Managed Deployment's task queue, even when a self-hosted worker also polls that queue.
- All other executions run on self-hosted workers and are billed at the Workflow Execution rate.

Other billing rules:

- Model inference (tokens), built-in tools, and connectors called during a workflow are billed separately at standard API rates.
- There are no separate worker-hour charges. For Managed Deployments, compute and worker hosting are included in the per-execution rate. A Managed Deployment that receives no executions over a sustained period can be scaled to zero. Workspace deployment limits apply.
- These rates apply only to custom workflows you build and run with Mistral Workflows. Workflows that run inside Mistral products don't incur Workflow Execution charges.

#### How executions are counted

Every workflow execution started in your Workspace counts as one billed execution.

Retries and blocked starts don't add executions:

- Step (activity) retries and task retries within a running workflow don't create a new execution.
- Executions blocked by a spending limit or an exhausted budget never run and aren't billed.

The following each count as a separate execution:

- Standard starts through the API, an SDK, Studio, webhooks, or direct client calls
- Child workflows: each child workflow started counts as its own execution
- Scheduled and cron runs: each triggered occurrence counts as one execution
- Continue-as-new cycles: each continuation creates a new execution run
- Manual resets and workflow-level retries: restarting or retrying an entire workflow execution creates a new run

#### Monthly included budget and pay-as-you-go

For self-serve organizations, Workflows usage draws down your Organization's shared monthly included budget first. For the allowances included with each plan, refer to [Included monthly usage](/admin/billing-usage/subscriptions#included-monthly-usage).

- Within your monthly allowance: executions are covered by your included monthly credit at no additional charge.
- Beyond your monthly allowance, with pay-as-you-go enabled: executions continue, and overage is billed at the per-execution rates.
- Beyond your monthly allowance, without pay-as-you-go: new workflow starts pause until the next billing cycle or until you enable [pay-as-you-go](/admin/billing-usage/subscriptions#pay-as-you-go).

#### Spending limits and usage tracking

- Spend checks: before a workflow execution starts, Mistral checks your Organization and Workspace spending limits and available balance. When a limit is reached, Mistral blocks new starts with a billing error (`WF_1116`). Executions that are already running aren't interrupted.
- Usage and invoices: track execution counts and spend in the [usage dashboard](/admin/billing-usage/usage-limits). Billed executions appear on your invoice as `Workflows • Executions` and `Managed Workflows • Executions`.

### Enterprise, Private Cloud, and high volume

Enterprise accounts, Private Cloud, and On-Premises deployments aren't billed under the self-serve rates on this page. Enterprise agreements use dedicated packaging and custom pricing.

To discuss Enterprise packaging, [contact our sales team](https://mistral.ai/contact).

### Related pages

- [Subscription](/admin/billing-usage/subscriptions): plans, included monthly usage, and pay-as-you-go
- [Billing](/admin/billing-usage/billing): payment methods, credits, and invoices
- [Limits](/admin/billing-usage/limits): spending limits for Organizations, Workspaces, users, and API keys
- [Usage and rate limits](/admin/billing-usage/usage-limits): the usage dashboard and API rate limits
- [Managed deployments](/studio/deployments/managed/workflows): Mistral-hosted workflow workers
- [Workflows overview](/studio/workflows): what Mistral Workflows is and when to use it
