# Concepts

Studio is organized around a recommended loop: build a system, give it context, test it, deploy it, observe it in production, and improve it. Each stage has components that serve it. They're reusable from one project to the next and made to combine: an agent, a workflow, and an app can share the same connector, secret, or evaluation. Some components are still in preview, or available to Enterprise-tier organizations only: each component's page gives its status.

This page explains each stage of the loop, which components serve it, and where to start.

## The loop

<DiagramFrame label="The Studio loop">

Read the loop clockwise from Build. Govern applies to every stage.

<LinkedDiagram
  src="/img/studio_loop.svg"
  alt="The Studio loop: Build, then Context, Test and evaluate, Deploy, Observe, and Improve, which leads back to Build. Govern spans every stage."
  viewBox={[1000, 460]}
  links={[
    { href: '/studio/concepts#build', label: 'Build', x: 40, y: 30, width: 260, height: 100 },
    { href: '/studio/concepts#context', label: 'Context', x: 370, y: 30, width: 260, height: 100 },
    { href: '/studio/concepts#test-and-evaluate', label: 'Test and evaluate', x: 700, y: 30, width: 260, height: 100 },
    { href: '/studio/concepts#deploy', label: 'Deploy', x: 700, y: 210, width: 260, height: 100 },
    { href: '/studio/concepts#observe', label: 'Observe', x: 370, y: 210, width: 260, height: 100 },
    { href: '/studio/concepts#improve', label: 'Improve', x: 40, y: 210, width: 260, height: 100 },
    { href: '/studio/concepts#govern', label: 'Govern', x: 40, y: 350, width: 920, height: 80 },
  ]}
/>

Every stage and component is optional: start with the ones your system needs, and add the others later.

</DiagramFrame>

## Build

You write the system itself. An agent decides each next step from its instructions, context, and tools. A workflow runs your business rules as deterministic code. An app gives people an interface to review, approve, and act. To decide which one fits each part of your process, see [Choose what to build](/studio/choose-what-to-build).

| Component | What it gives you | Start here |
| --- | --- | --- |
| Agents SDK | Agents in Python, with a harness for their tools, connectors, skills, and approvals | [Agents](/studio/agents/overview) |
| Workflows | Durable processes in Python: state, retries, schedules, and human steps | [Workflows](/studio/workflows/overview), [quickstart](/studio/workflows/quickstarts/your-first-workflow) |
| Apps | Applications built from ready-made capabilities, with sign-in and hosting | [Apps](/studio/apps/overview), [quickstart](/studio/apps/quickstart) |
| Secrets Manager | Credentials stored once and referenced by name, never copied into code | [Secrets Manager](/studio/secrets) |

:::tip
You can build from code, from the console, or with a coding agent through the [Mistral CLI](/studio/mistral-cli/overview) and the [Mistral MCP](/resources/mcp) server.
:::

## Context

You give the system what it needs to know about your company: live access to your tools and data, your documents, and the instructions your teams reuse. You set each source up once, and every agent, workflow, and app can use it.

| Component | What it gives you | Start here |
| --- | --- | --- |
| Connectors | Tools from your systems, over MCP or HTTP APIs | [Connectors](/studio/connectors/overview), [quickstart](/studio/connectors/quickstart) |
| Libraries and Agentic Search | Your documents, ready to search from an agent or a workflow | [Libraries](/studio/search/libraries), [quickstart](/studio/search/libraries/quickstart) |
| Search index | A search index that Studio hosts for you | [Search index](/studio/search/search-index/overview), [quickstart](/studio/search/search-index/quickstarts/create-and-query-an-index) |
| Search Toolkit | The building blocks to run your own ingestion and retrieval | [Search Toolkit](/studio/search/search-toolkit/overview), [quickstart](/studio/search/search-toolkit/quickstart) |
| Prompts and Skills | Versioned instructions and know-how, shared by name across systems | [Prompts and Skills](/studio/prompts-and-skills/overview), [quickstart](/studio/prompts-and-skills/quickstart) |

:::tip
An organization admin connects shared apps once and decides which connector tools members can use in Studio and Vibe: see [Connectors in Admin](/admin/identity-access/connectors).
:::

## Test and evaluate

Before anything ships, you check that the system does what you expect. You run it on a set of cases, score the results, and compare versions, so a change that fixes one case doesn't break another.

:::info
[Offline evaluations](/studio/observability/evaluations) and their datasets are available to **Enterprise-tier organizations** only. They're on by default for these organizations.
:::

| Component | What it gives you | Start here |
| --- | --- | --- |
| Offline evaluations | Evaluations in code: cases, evaluators, and scores for each version | [Offline evaluations](/studio/observability/evaluations), [quickstart](/studio/observability/evaluations/quickstart) |
| Datasets | The cases an evaluation runs on, imported or built from production | [Datasets](/studio/observability/evaluations/datasets) |
| Evaluations for workflows | Evaluate a workflow with the same tools | [Workflows plugin](/studio/observability/evaluations/workflows-plugin) |

:::tip
Keep the evaluation next to the system it tests, so you or your coding agent run it on every change.
:::

## Deploy

You run the system where your users and your data are. The same code runs on your machine while you build, on your own infrastructure, or managed by Mistral, and the platform routes each run to it.

| Component | What it gives you | Start here |
| --- | --- | --- |
| Deployments | The three ways to run a system, and what stays the same between them | [Deployments](/studio/deployments) |
| Managed deployments | Mistral builds, runs, and scales your code: nothing to host | [Managed deployments](/studio/deployments/managed/introduction), [quickstart](/studio/deployments/managed/workflows/getting-started) |
| Self-hosted deployments | You run the workers on your infrastructure, and Mistral orchestrates them | [Self-hosted deployments](/studio/deployments/self-hosted/introduction) |
| Triggers and webhooks | Workflow executions that start from an event in Slack, GitHub, Notion, and other tools | [Triggers and webhooks](/studio/triggers-and-webhooks) |

:::tip
Apps run locally while you build, then deploy to Mistral Cloud: there's no self-hosted path for apps. Agents and workflows run in all three modes.
:::

## Observe

You see what the system does in production. Agent and workflow workers send a trace of each run by default, and your own code can send traces over OpenTelemetry. A trace records model calls, tool calls, agent steps, and workflow transitions, so you find where a failure started and why.

:::info
Distributed tracing and the trace explorer are part of [Observability](/studio/observability), which is in **Public Preview** and available to **Enterprise-tier organizations** only. It's on by default for these organizations. If your organization isn't on the Enterprise tier, contact your Mistral representative.
:::

| Component | What it gives you | Start here |
| --- | --- | --- |
| Distributed tracing | Traces from agents, workflows, and your own code, sent over OpenTelemetry | [Send traces](/studio/observability/traces/send-traces), [quickstart](/studio/observability/traces/quickstart) |
| Trace explorer | Search and inspect traces and spans in the console | [Explore traces](/studio/observability/traces/explorer) |
| Workflow observability | Executions, events, and metrics for each workflow | [Workflow observability](/studio/workflows/observability) |

:::tip
Your traces also feed the next stage: the hard cases you find here become the dataset you improve on.
:::

## Improve

You turn what happened in production into the next version. You collect the cases that went wrong, change a prompt, a model, a tool, or the code, and compare the new version with the current one before you release it.

:::info
Datasets, optimization, and online evaluations are available to **Enterprise-tier organizations** only, like the rest of [Observability](/studio/observability). They're on by default for these organizations.
:::

| Component | What it gives you | Start here |
| --- | --- | --- |
| Datasets from traces | Real cases from production, added to an evaluation dataset | [Datasets](/studio/observability/evaluations/datasets) |
| Optimization | A search over a system's parameters, scored by its evaluation | [Optimization](/studio/observability/evaluations/optimization) |
| Versions and aliases | New prompt and skill versions, promoted with an alias when they pass | [Versions and aliases](/studio/prompts-and-skills/versions-and-aliases) |

:::tip
[Online evaluations](/studio/observability/online-evaluations) score production traces with LLM judges after they're ingested, next to the offline evaluations you run before a release. To try them, see [Quickstart: score your first span](/studio/observability/online-evaluations/quickstart).
:::

## Govern

Platform teams set the rules once, and every stage follows them: who can build and deploy, which connections and models each team uses, what the system may say or do, and who did what.

| Component | What it gives you | Start here |
| --- | --- | --- |
| Governance | Roles and permissions across workspaces, and who can manage secrets | [Governance](/studio/governance) |
| Moderation and guardrails | Checks on what goes in and out of a model | [Moderation and guardrails](/studio/safety-moderation), [quickstart](/studio/safety-moderation/quickstarts/moderate-an-input) |
| Roles and audit logs | Organization roles, and a record of who did what (audit logs: Enterprise plans) | [Roles and permissions](/admin/identity-access/roles-permissions) and [audit logs](/admin/monitor-comply/audit-logs/overview) |

:::tip
Builders don't need to set any of this up to start: the rules apply to what they build, in every stage.
:::

## How components combine

Take one agent built with the Agents SDK. Its harness holds what it can use, and its runs feed the stages that come after it:

<DiagramFrame label="One agent, many components">

Each box opens the page that explains the component.

<LinkedDiagram
  src="/img/studio_agent_composition.svg"
  alt="An agent's harness holds a connector, a skill, a secret, and an approval step; the agent's traces become a dataset, and an evaluation on that dataset tests the next version of the agent."
  viewBox={[1030, 390]}
  links={[
    { href: '/studio/connectors/overview', label: 'Connectors', x: 40, y: 70, width: 200, height: 80, rx: 8 },
    { href: '/studio/prompts-and-skills/overview', label: 'Prompts and Skills', x: 290, y: 70, width: 200, height: 80, rx: 8 },
    { href: '/studio/secrets', label: 'Secrets Manager', x: 540, y: 70, width: 200, height: 80, rx: 8 },
    { href: '/studio/agents/overview', label: 'Agents SDK: permissions and approvals', x: 790, y: 70, width: 200, height: 80, rx: 8 },
    { href: '/studio/agents/overview', label: 'Agents SDK', x: 40, y: 230, width: 200, height: 80 },
    { href: '/studio/observability/traces', label: 'Distributed tracing', x: 290, y: 230, width: 200, height: 80 },
    { href: '/studio/observability/evaluations/datasets', label: 'Datasets', x: 540, y: 230, width: 200, height: 80 },
    { href: '/studio/observability/evaluations', label: 'Offline evaluations', x: 790, y: 230, width: 200, height: 80 },
  ]}
/>

The agent reaches your systems through a connector, follows a skill your team wrote once, and reads its credentials from a secret by reference. Before a sensitive tool call, it pauses until a person approves. Its traces show every step; the hard cases become a dataset, and the evaluation on that dataset tests the next version. Traces, datasets, and evaluations are available to **Enterprise-tier organizations** only: see [Observability](/studio/observability).

</DiagramFrame>

The same components work from the other systems. A workflow uses the same connectors, secrets, and evaluations, and can run an agent as one of its steps. An app runs agents and workflows behind its interface, where people review results, give feedback, and act on them.

{/* Sources (Oct 12): harness = Agents SDK docs (docstral mistralai-agents 1.1.0rc8: Harness holds tools, hooks, connectors/MCP, local skills, sandbox; permissions "allow, deny, or approve tool calls"; connectors_mcp; projects_skills; managed_deployment "bind secret references, never values"); traces to datasets to evaluations = blog draft ("Turn failures into evaluations ... compare the new version with the current deployment before releasing it") and the launch Improve pillar; workflows running agents = What & Why ("agent as a durable step in deterministic code"); apps = blog draft (human-facing application layer). */}

## Next steps

<UsefullLinkContainer>
  <LinkCard href="/studio/choose-what-to-build" title="Choose what to build" />
  <LinkCard href="/studio/components" title="All components" />
  <LinkCard href="/studio" title="Studio overview" />
</UsefullLinkContainer>

{/* Concept page (layer 1, Context) — Studio v2 (PR #967). Written Oct 12 from the plan validated by Gregory: one page (D42), the loop first (same clickable diagram as the Overview, here linking to each stage section), then the seven stages with the same format and depth (what happens, a Component / What it gives you / Start here table, one `:::tip` callout that replaced the "Good to know" line on Nov 2). On Nov 2, Gregory decided that observability and evaluations are for Enterprise-tier organizations only: one `:::info` callout under the intro of Test and evaluate, Observe, and Improve, and one sentence in How components combine, worded like /studio/observability and /studio/observability/evaluations. Workflow observability and Versions and aliases are left unmarked (scope not confirmed), then how components combine around one Agents SDK agent (studio_agent_composition.svg). No code: concept page. "Building blocks" isn't used as a concept (D41); "Managed Agents", "Mistral Runtime", and "Context Registry" aren't used until naming is settled with PMM. Start-here links point to section overviews; switch them to the section quickstarts once the Quickstarts categories land. Nov 2 review (Gregory approved): the loop is a recommended practice, not something every system follows (same wording as /studio#the-loop); the intro no longer says the components are ready for production. Verified Nov 2 against this branch: observability Public Preview and Enterprise-tier only, online evaluations public preview, triggers start workflows only, apps have no self-hosted path, agents run in all three modes. Still to verify: Agents SDK stage at launch (RC in this branch) and the Harness wording (deprecated in 1.1.0rc15), datasets from traces (no page documents the flow yet), connector credentials from Secrets Manager (DOC-616), HTTP connectors release stage (not stated on /studio/connectors/http-connectors). */}
