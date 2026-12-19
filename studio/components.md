# All components

Studio is one place to build agents, workflows, and apps, connect them to your data, deploy them, and improve them on real usage. Read [Concepts](/studio/concepts) first for the model; use this page as a catalog to find a component and see where to start.

## Components by step of the loop

**Developer tools**

| Component | What it gives you | Start here |
| --- | --- | --- |
| [Mistral CLI](/studio/mistral-cli/overview) | Sign in, pick the workspace, scaffold, run, and deploy from your terminal | [Quickstart: install the Mistral CLI and create a project](/studio/mistral-cli/quickstart) |

**Build**

| Component | What it gives you | Start here |
| --- | --- | --- |
| [Agents](/studio/agents/overview) | Model, instructions, and tools that decide each step | [Agents SDK overview](/studio/agents/overview) |
| [Workflows](/studio/workflows/overview) | Durable processes with retries and explicit steps | [Quickstart: build your first workflow](/studio/workflows/quickstarts/your-first-workflow) |
| [Apps](/studio/apps/overview) | Scaffolded applications with capabilities, deployed to Studio | [Quickstart: build your first app](/studio/apps/quickstart) |
| [Secrets Manager](/studio/secrets) | Store secrets once and inject them at runtime | [Secrets Manager](/studio/secrets) |

**Context**

| Component | What it gives you | Start here |
| --- | --- | --- |
| [Connectors](/studio/connectors/overview) | Your systems as tools over MCP or HTTP | [Quickstart: add a connector](/studio/connectors/quickstart) |
| [Agentic Search](/studio/search/agentic-search) | Search as an agent capability | [Agentic Search](/studio/search/agentic-search) |
| [Libraries](/studio/search/libraries) | Company documents, searchable by your agents | [Quickstart: create a library and ask it a question](/studio/search/libraries/quickstart) |
| [Managed search index](/studio/search/search-index/overview) | A vector index without operating a search backend | [Quickstart: create and query an index](/studio/search/search-index/quickstarts/create-and-query-an-index) |
| [Search Toolkit](/studio/search/search-toolkit/overview) | Build search pipelines in code | [Quickstart: build a RAG pipeline](/studio/search/search-toolkit/quickstart) |
| [Prompts and Skills](/studio/prompts-and-skills/overview) | Versioned prompts and reusable instructions | [Quickstart: create and use a prompt](/studio/prompts-and-skills/quickstart) |

**Test and evaluate**

| Component | What it gives you | Start here |
| --- | --- | --- |
| [Offline evaluations](/studio/observability/evaluations) | Run evaluations on datasets, compare versions | [Quickstart: run your first evaluation](/studio/observability/evaluations/quickstart) |
| [Datasets](/studio/observability/evaluations/datasets) | Test data from files, records, or production traces | [Datasets](/studio/observability/evaluations/datasets) |

**Deploy**

| Component | What it gives you | Start here |
| --- | --- | --- |
| [Managed deployments](/studio/deployments/managed/introduction) | Mistral runs your workers | [Quickstart: deploy a workflow to Mistral](/studio/deployments/managed/workflows/getting-started) |
| [Self-hosted deployments](/studio/deployments/self-hosted/introduction) | You run the workers, Mistral orchestrates | [Self-host workflows](/studio/deployments/self-hosted/workflows) |
| [Triggers and webhooks](/studio/triggers-and-webhooks) | Start workflows, agents, and apps from events | [Start a workflow from a webhook](/studio/workflows/building-workflows/triggers-and-webhooks) |

**Observe and improve**

| Component | What it gives you | Start here |
| --- | --- | --- |
| [Distributed tracing](/studio/observability/traces) | Follow each request across agents, workflows, and apps | [Quickstart: send your first trace](/studio/observability/traces/quickstart) |
| [Online evaluations](/studio/observability/online-evaluations) | Catch regressions on live traffic | [Quickstart: score your first span](/studio/observability/online-evaluations/quickstart) |

**Govern**

| Component | What it gives you | Start here |
| --- | --- | --- |
| [Governance](/studio/governance) | Workspaces, roles, credentials, audit | [Governance](/studio/governance) |
| [Moderation & guardrails](/studio/safety-moderation) | Classify and block unsafe content | [Quickstart: moderate an input](/studio/safety-moderation/quickstarts/moderate-an-input) |

## Where shared components meet

Connectors, libraries, prompts and skills, secrets, and observability are shared: the same connector works in an agent, a workflow, and an app. Each component page lists its **Use it from** section with the integrations it supports — check there before combining components.

## Going further

<UsefullLinkContainer>
  <LinkCard href="/studio/concepts" title="Concepts" />
  <LinkCard href="/studio/choose-what-to-build" title="Choose what to build" />
</UsefullLinkContainer>
