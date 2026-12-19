# Release notes

Follow shipped product updates across Vibe, Studio, Admin, models, and the API.

## Latest updates

### Vibe Desktop: Work and Code in one app

2026-11-17 · New Release · Vibe · General Availability · Mistral-Hosted

Vibe Desktop brings Work, local coding, and cloud coding sessions together in one app for macOS and Windows. Work with local files, follow agent tasks, and review code without switching applications.

Use Vibe Work and Vibe Code from a single desktop interface. Run coding tasks against a repository on your machine or in a managed cloud sandbox, keep multiple conversations organized, and inspect files, commands, and pull requests beside the conversation. Local sessions share the Vibe CLI's core agent engine and session logs, without embedding or running the CLI application; no separate CLI installation is required, and tools and prompts can differ. Linux support is coming soon.

- Local coding: work against your own repository and development environment, run commands in the integrated terminal, and use Git worktrees to isolate parallel changes.
- Work with local context: add local folders to Vibe Work alongside its connected tools and shared Work capabilities.
- Parallel tasks: coordinate sub-sessions, follow their messages to the main conversation, and inspect delegated subagent conversations.
- Background commands: keep builds, development servers, and file watchers running while the agent works; inspect live output and stop a process from its panel.
- Code review in the app: browse repository files, inspect Unified or Split Git diffs, and check pull request titles, numbers, and statuses before opening their links.
- Integrated browser: keep documentation, issues, dashboards, and pull requests beside the work, or open a page in your external browser.
- Conversation navigation: group related work in projects, pin or archive conversations, and use the command palette and keyboard shortcuts to switch tasks.
- Desktop experience: native OS notifications and a bundled interface, with local session management alongside cloud coding workflows.

Download Vibe Desktop, sign in with your Mistral account, and try a focused task in Work or Code. [Download Vibe Desktop](https://chat.mistral.ai/download/vibe-desktop)

### Managed Agents: write an agent once, run it anywhere

2026-11-05 · New Release · SDK · Public Preview · Mistral-Hosted

Managed Agents runs autonomous agents you build in Python with the Agents SDK (`mistralai-agents`): define the model, instructions, tools, and environment once, then run the same code in your process, self-hosted with `agents serve`, or Mistral-managed with `agents deploy`. Once deployed, execution is durable and runs in the background: an agent works for hours or days, resumes from its last finished step after a crash, and a turn can wait for a person's approval and resume later. It takes the infrastructure work out of long-running, tool-using agents.

Managed Agents runs autonomous agents you build in Python with the Agents SDK (`mistralai-agents`): define the model, instructions, tools, and environment once, then run the same code in your process, self-hosted with `agents serve`, or Mistral-managed with `agents deploy`. Once deployed, execution is durable and runs in the background: an agent works for hours or days, resumes from its last finished step after a crash, and a turn can wait for a person's approval and resume later. It takes the infrastructure work out of long-running, tool-using agents.

- One codebase, three run modes: run in your process while developing, serve a self-hosted worker with `agents serve`, or deploy Mistral-managed with `agents deploy`; `agents init` scaffolds a working project.
- Durable, background execution: a task can run for hours or days, resumes from its last finished step after a crash, and can finish after your app exits; Mistral stores the session, so you host no database.
- Approvals and live control: choose which tool calls need approval from your code or a person, steer or interrupt a turn while it runs, and reopen a session after your app restarts.
- A composable harness: typed Python tools, per-session sandboxes hosted by Mistral, connectors and MCP servers, skills, secrets, guardrails, and custom hooks.
- Tracing in Studio with no setup: each turn is a trace with one span per model call and tool call.

Build your first agent [Managed Agents documentation](/studio/agents/overview)

### Workflow builder: describe your automation in natural language

2026-11-05 · New Release · Studio · Public Preview · Mistral-Hosted

The workflow builder turns a natural-language description into a working workflow: Vibe writes it, tests it, and deploys it, and you can inspect and edit the generated code at every step. It opens workflow authoring to builders who don't write code and lets developers skip the scaffolding.

The workflow builder turns a natural-language description into a working workflow: Vibe writes it, tests it, and deploys it, and you can inspect and edit the generated code at every step. It opens workflow authoring to builders who don't write code and lets developers skip the scaffolding.

- Generate a workflow from a plain-language description of the process, then refine it in the same interface.
- Deploy to a managed deployment directly from the builder, from idea to production in one place.
- Inspect, fix, and improve the generated workflow code — no black box.

Build your first workflow from a description [Build in Vibe](/studio/workflows/building-workflows/build-in-vibe)

### HTTP API connectors: connect any web API

2026-11-05 · New Release · Studio · Private Preview · Mistral-Hosted

Connectors now speak HTTP, not only MCP: register a web API by describing its operations, and agents and workflows can call it without anyone building and hosting an MCP server. This unlocks the many services that expose an HTTP API but have no MCP server, and stops MCP wrappers from hiding useful fields and operations.

Connectors now speak HTTP, not only MCP: register a web API by describing its operations, and agents and workflows can call it without anyone building and hosting an MCP server. This unlocks the many services that expose an HTTP API but have no MCP server, and stops MCP wrappers from hiding useful fields and operations.

- Register a web API as a connector with no MCP server: describe its operations once and reuse them everywhere.
- Use HTTP connectors programmatically in workflows and agentically in conversations and agents.
- The full operation surface stays visible: no wrapper hiding fields or endpoints.

Connect your first web API [HTTP connectors](/studio/connectors/http-connectors)

### Mistral Apps CLI: scaffold, develop, and deploy Studio apps

2026-11-05 · New Release · Studio · Public Preview · Mistral-Hosted

The new `mistral apps` commands scaffold an app from a capability registry, run it locally, and deploy it to Studio in one command. Building a Studio app no longer starts from an empty repository.

The new `mistral apps` commands scaffold an app from a capability registry, run it locally, and deploy it to Studio in one command. Building a Studio app no longer starts from an empty repository.

- `mistral apps init` scaffolds an app from a public or private capability registry.
- `mistral apps dev` runs the app locally for fast iteration, with an agent if you want one.
- `mistral apps deploy` provisions the app under Apps in Studio.
- Apps are built from reusable capabilities, such as a database or a workflow worker, and `mistral apps capability add` adds one to an existing app.

Build your first Studio app [Mistral CLI documentation](/studio/mistral-cli/overview)

### Offline evaluations with the Evaluation SDK

2026-11-05 · New Release · Studio · Public Preview · Mistral-Hosted

The Evaluation SDK and the workflow eval plugin run offline evaluations from your own code and store the results in Studio, where you browse runs, compare versions, and analyze records. Evaluations become a first-party Studio experience instead of scripts and spreadsheets.

The Evaluation SDK and the workflow eval plugin run offline evaluations from your own code and store the results in Studio, where you browse runs, compare versions, and analyze records. Evaluations become a first-party Studio experience instead of scripts and spreadsheets.

- Run evaluations from the `mistralai-evaluations` SDK or the workflow eval plugin, with the same projects and runs in Studio.
- Browse evaluation projects, runs, and records; compare versions to catch regressions.
- Define goals that score each run.

Run your first evaluation [Offline evaluations](/studio/observability/evaluations)

### Managed datasets for evaluations

2026-11-05 · New Release · Studio · Public Preview · Mistral-Hosted

Datasets in Studio are no longer tied to conversations: create one from CSV or JSONL files or from free-format records, and use it in your evaluations. Bring your own test data to evaluations without building pipelines.

Datasets in Studio are no longer tied to conversations: create one from CSV or JSONL files or from free-format records, and use it in your evaluations. Bring your own test data to evaluations without building pipelines.

- Create datasets from CSV or JSONL file uploads.
- Free-format record payloads: store the data your evaluations need, not only conversations.
- Dataset record counts at a glance in the dataset list.

Create your first dataset [Datasets](/studio/observability/evaluations/datasets)

### Build datasets from production telemetry

2026-11-05 · New Release · Studio · Public Preview · Mistral-Hosted

Turn real production traffic into evaluation data: create a dataset record from a trace span in one click, curate a single trace, or build a whole dataset in bulk from telemetry — then review and annotate it before use.

Turn real production traffic into evaluation data: create a dataset record from a trace span in one click, curate a single trace, or build a whole dataset in bulk from telemetry — then review and annotate it before use.

- One-click dataset record from a span in the Trace Explorer.
- Bulk dataset creation from telemetry through an end-to-end flow.
- Review and annotate imported records before running evaluations.

Turn traces into a dataset [Datasets](/studio/observability/evaluations/datasets)

### Managed search index: a managed vector index for agents and workflows

2026-11-05 · New Release · Studio · Public Preview · Mistral-Hosted

The managed search index provisions a hosted vector index from a name, an embedding model, and an optional schema — no search backend to deploy or operate. Ingest and search company data through one API in the SDK, and give agents and workflows grounded answers without managing infrastructure.

The managed search index provisions a hosted vector index from a name, an embedding model, and an optional schema — no search backend to deploy or operate. Ingest and search company data through one API in the SDK, and give agents and workflows grounded answers without managing infrastructure.

- Provision a vector index with a declarative schema; Mistral operates the backing storage.
- Ingest and search through one API, exposed in the Mistral SDK.
- Plugs into the Search Toolkit: the managed index works with the same ingestion pipelines, QueryEngine, and retrievers as other backends.

Provision your first index [Managed search index](/studio/search/search-index/overview)

### Tracing for managed agents

2026-11-05 · New Release · Studio · Public Preview · Mistral-Hosted

Managed agents now send agent, model, and tool spans to Studio by default, with no extra package or configuration: open a session in Studio traces and follow each turn end to end. Spans are redacted on the worker before they leave, and you can turn one into a dataset record to evaluate it.

Managed agents now send agent, model, and tool spans to Studio by default, with no extra package or configuration: open a session in Studio traces and follow each turn end to end. Spans are redacted on the worker before they leave, and you can turn one into a dataset record to evaluate it.

- Agent, model, and tool spans for managed agents in Studio, on by default with zero setup.
- Default redaction masks common secrets and personal data before spans leave the worker; custom redaction policies are available.
- Add spans to a dataset from the Trace Explorer to evaluate real traffic.

Inspect your first agent session [Distributed tracing](/studio/observability/traces)

### Webhooks and triggers: react to events in your tools

2026-11-05 · New Release · Studio · Public Preview · Mistral-Hosted

Define webhooks and triggers from the Studio UI or the API to start workflows, spaces, and agents when something happens in your tools. Automations react to external events instead of waiting on a schedule.

Define webhooks and triggers from the Studio UI or the API to start workflows, spaces, and agents when something happens in your tools. Automations react to external events instead of waiting on a schedule.

- Define webhooks and triggers per workflow, space, or agent, from Studio or the API.
- Built-in ingestion for services like Notion and Lucca, with identity resolution, message normalization, and deduplication handled for you.
- Start a new workflow execution or agent session from an event.

Set up your first trigger [Triggers and webhooks](/studio/triggers-and-webhooks)

### Online evaluations: catch regressions on live traffic

2026-11-05 · New Release · Studio · Public Preview · Mistral-Hosted

Online evaluations score real sessions in production: point an evaluation at incoming traces and catch outcome regressions before customers report them. Test an evaluation on live traces in the UI before enabling it.

Online evaluations score real sessions in production: point an evaluation at incoming traces and catch outcome regressions before customers report them. Test an evaluation on live traces in the UI before enabling it.

- Run evaluations on live traffic in production.
- Test evaluations on live traces from the UI before enabling them.
- Catch regressions on real sessions, not only offline datasets.

Evaluate live traffic [Online evaluations](/studio/observability/online-evaluations)

### Studio apps in Vibe Code Web

2026-11-05 · New Release · Studio · GA · Mistral-Hosted

Studio apps now render inside Vibe Code Web: while you build a workflow with the workflow builder, its graph appears beside the conversation, so you watch the automation take shape as you describe it.

Studio apps now render inside Vibe Code Web: while you build a workflow with the workflow builder, its graph appears beside the conversation, so you watch the automation take shape as you describe it.

- Studio apps surface in Vibe Code Web through an MCP apps server.
- A live workflow graph next to the builder conversation.
- Build and interact with Studio primitives from Vibe without switching tools.

Try the workflow builder in Vibe [Mistral MCP](/resources/mcp)

### Secrets Manager — store and inject secrets in Studio

2026-10-14 · Feature · Studio · Public Preview · Mistral-Hosted

Secrets Manager is now available in Public Preview in Studio. Store, manage, and inject secrets — API keys, tokens, and credentials — directly into your managed deployments. Secrets are scoped to your workspace with role-based access control, versioned for safe rotation, and fully audited. No more hardcoding credentials in code or sharing them over chat.

Secrets Manager is now available in Public Preview in Studio. Store, manage, and inject secrets — API keys, tokens, and credentials — directly into your managed deployments. Secrets are scoped to your workspace with role-based access control, versioned for safe rotation, and fully audited. No more hardcoding credentials in code or sharing them over chat.

- Secrets Manager UI in Studio to create, organize, and manage secrets from your workspace
- Workspace-scoped access control with role-based access control (RBAC)
- Version history and rotation for safe credential updates
- Runtime secret injection into managed deployments via workload identity — no redeploy needed
- Enterprise audit logs for every secret access and change, with no plaintext values stored

Secrets Manager is available today in Studio. Open your workspace, create your first secret, and inject it into your managed deployments. [Secrets Manager documentation](/studio/secrets)

### Workflow Visualizer

2026-10-14 · Feature · Studio · Public Preview · Mistral-Hosted

Studio renders any Workflow as a read-only graph of its activities and execution paths, generated automatically from your code.

Studio now renders any Workflow as a read-only graph of its activities and execution paths, generated automatically from your workflow code. AI-generated summaries describe each step, and the graph stays in sync as the code changes.

- Automatic graph generation. Every workflow is rendered as a directed graph of its activities, branches, loops, and execution paths, built from the workflow code and kept in sync as the code changes.
- AI-generated summaries. Each node and the workflow as a whole get a generated summary, with redaction that strips credentials and sensitive literals from source code before anything is summarized.
- Available in Studio and Vibe. The graph renders on the workflow detail page in Studio and as an MCP App directly inside Vibe, with PNG export and labels translated to your browser locale.

Open any workflow in Studio [Try it on a workflow](https://console.mistral.ai/workflows)

### Managed Deployments

2026-10-09 · Feature · Studio · Public Preview · Mistral-Hosted

Managed Deployments let you run Workflows without provisioning or operating your own worker infrastructure, so you can easily build and deploy AI automations.

Managed Deployments let you run Workflows without provisioning or operating your own worker infrastructure, so you can easily build and deploy AI automations. Push your code, set up a deployment, and Mistral will run the workers on Mistral Cloud. During Public Preview, managed deployments require a paid plan (Pay-as-you-go or Enterprise) and are subject to a quota. See the Managed Deployments documentation for quota details.

- Run workers without infrastructure. Deploy Workflows from any public or private GitHub repository onto Mistral Cloud, which handles building, scaling, and lifecycle management.
- Full lifecycle management. Create, update, stop, start, restart, redeploy, and delete deployments from AI Studio or the API.
- Service Account authentication. Workers authenticate via service accounts instead of workspace API keys. Existing API-key deployments migrate automatically on next restart.
- Hardened deployments. Create deployments with network egress blocked at build and runtime.
- Logs in the UI. View build and worker logs for your deployment directly in AI Studio.

Deploy your first workflow [Read the Managed Deployments documentation](/studio/deployments/managed/workflows)

### A simpler Vibe experience

2026-09-22 · Improvement · Vibe Work · General Availability · Mistral-Hosted

Chat and Work are merging into one Vibe experience, with fewer decisions and less navigation. Ask a question or start a task from the same place, without switching tabs.

The phased rollout starts September 14, 2026, with Free, Pro, and Teams accounts migrating progressively. Enterprise migration starts October 1, 2026, with administrators choosing when to migrate within an approximately six-month window.

- One conversation list: Find your Chat and Work conversations together after your account migrates.
- Fast or Think: Choose `Fast` for quick responses or `Think` for deeper reasoning in the message input, without leaving the conversation.
- Skills: Use reusable instructions in place of Chat Agents. Deep Research is available as a Skill for source-backed research.
- Knowledge Base: Your Chat Memories migrate into a knowledge topic that you can review and manage.
- Temporary chat: Start a conversation without adding it to your history or Knowledge Base.
- Code Interpreter: On paid plans, ask Work to run Python for calculations, data analysis, and charts.

When your account has migrated, open Vibe and describe what you want to do. Follow the guide to start a task and review the result. [Get started with Vibe Work](/vibe/work/web/get-started)

### Spreadsheets in Vibe Work

2026-09-22 · Feature · Vibe Work · Paid plans · Mistral-Hosted

Work with Excel and CSV files in Vibe Work, from analyzing uploaded data to creating a workbook from a prompt. Review and edit the results in Canvas, then download an .xlsx file.

Upload a workbook or describe a tracker or model to create. Ask Vibe Work to analyze, clean, or transform the data, then refine the result with follow-up prompts.

- Analyze uploaded Excel and CSV data to summarize trends and identify inconsistencies.
- Ask Vibe Work to fix broken formulas, convert numbers stored as text, and standardize dates and formatting.
- Consolidate sheets, reshape tables, and join data from multiple files.
- Create trackers and models from a prompt, then iterate in the conversation.
- Review formulas and values in Canvas, edit cells, and download the workbook as an `.xlsx` file.

Available on paid plans on Serverless. Start with the spreadsheets guide. Before sharing business-critical work, verify formulas, calculations, and formatting in Excel. [Spreadsheets guide](/vibe/work/web/spreadsheets)

### Mini App Canvas

2026-09-22 · Feature · Vibe Work · Available · Serverless

Mini App Canvas brings interactive apps and dashboards into Vibe Work. From a single prompt, create an app you can review, edit, and share without writing code or leaving the conversation.

Turn your ideas and data into interactive dashboards, reports, and tools, rather than working only with static text. Build from a prompt or use data gathered through Connectors and Workflows, then refine the result in Canvas without starting over.

- Multi-file React generation: Vibe Work creates components, data, and styles that work together as one interactive app.
- In-place editing: Refine the app through the conversation and see the changes in the same Canvas, without writing code.
- Data-backed apps: Generate dashboards, reports, and tools from data gathered through Connectors or Workflows, instead of starting from scratch.
- Flexible sharing: Share the Canvas alone or the whole conversation. Re-share after editing to update the shared link; changes are not synchronized continuously.
- Snapshot limits: Mini apps capture data at generation time, without live refresh or saved actions inside the app. Retrieve fresh data and regenerate the app to update it.

Describe the dashboard, report, or tool you want to create in Vibe Work. Follow the mini apps guide to refine and share it. [Create and share mini apps](/vibe/work/web/mini-apps)

### Agentic Knowledge Base

2026-09-22 · Feature · Vibe Work · Public Preview · Mistral-Hosted

Vibe Work now builds and maintains a structured personal knowledge base for you, replacing flat, intrusive memories with pages you can browse, edit, and trust. It removes the context cold start of new sessions by retrieving relevant facts only when semantically necessary, so your assistant has the right background without force-inserting stored details into unrelated answers.

Vibe Work now builds and maintains a structured personal knowledge base for you, replacing flat, intrusive memories with pages you can browse, edit, and trust. It removes the context cold start of new sessions by retrieving relevant facts only when semantically necessary, so your assistant has the right background without force-inserting stored details into unrelated answers.

- File-based knowledge topics stored on browsable, editable pages instead of an opaque memory store, giving you full transparency and control over what the assistant remembers.
- Relevance-first recall that retrieves knowledge only when semantically relevant to your query, preventing the assistant from surfacing unrelated facts.
- Source attribution for recalled facts surfaced directly in the chain of thought and assistant message, so you always know where an answer came from.
- Guided onboarding interview that bootstraps your knowledge base from scratch when no external sources are connected.
- Full user and admin controls, including the ability to enable or disable the feature in Settings, a sensitive-data toggle in Privacy settings, and server-level configuration for enterprises.

Open Vibe Work and look for the Knowledge onboarding flow to bootstrap your knowledge base, or enable the feature in Settings. Learn more in our [Knowledge Base documentation](/vibe/work/web/knowledge)

### User and Permissions Management in the Admin Panel

2026-09-10 · Feature · Studio · GA · Mistral-Hosted

Centralize and streamline organization administration with a new UI for managing users, groups, and roles. Org admins can now easily assign members to specific workspaces, create groups to bulk-assign permissions, and navigate organization settings in one place, significantly reducing the overhead of managing large teams.

Centralize and streamline organization administration with a new UI for managing users, groups, and roles. Org admins can now easily assign members to specific workspaces, create groups to bulk-assign permissions, and navigate organization settings in one place, significantly reducing the overhead of managing large teams.

- Dedicated admin dashboard to manage organization settings, members, workspaces, and API keys without navigating back to Studio.
- Group management to create, update, and delete groups, including the ability to bulk add or remove users and assign groups to specific workspaces.
- Workspace creation and management allowing admins to assign members and roles directly upon creation, and a detail view to manage workspace permissions, limits, and associated groups.
- User detail views providing a comprehensive overview of each user's workspace associations, group memberships, and role grants.
- App switcher enhancements allowing workspace admins and users with relevant roles to easily access admin settings directly from other Mistral applications.

Organization admins can access the new user and permissions management UI directly from the admin panel. For more details on configuring groups, workspaces, and user roles, please refer to the [admin documentation](/)

### API key expiration policies and notifications

2026-08-20 · Improvement · Cloud · Public Preview · Mistral-Hosted

Organization Admins and Workspace Admins can now set maximum validity periods for new API keys and notify key owners before expiration.

API key expiration policies help admins set maximum validity periods at the Organization or Workspace level. Expiration notifications warn key owners before their keys expire, so teams can rotate keys before integrations stop working.

- Organization and Workspace policies: Set maximum validity periods for newly created API keys at the Organization or Workspace level.
- Workspace-specific limits: Let Workspace Admins set stricter limits than the Organization maximum when a Workspace needs a shorter key lifetime.
- Expiration notifications: Send email notifications before API keys expire so key owners can rotate keys on time.
- Policy enforcement at creation: Apply active policies when API keys are created or rotated.
- Backward compatibility: Your existing keys are not affected, including those that never expire.

Configure API key expiration policies from Admin settings. See API key expiration policy for behavior details. [API key expiration policy](/admin/identity-access/api-key-policy)

### Enhanced Search and Filtering for Workflows

2026-07-31 · Improvement · Studio · Public Preview · Mistral-Hosted

Navigating and monitoring workflows and their executions is now significantly easier with improved search, filtering, sorting, and pagination. This addresses customer pain points around discovering specific workflows and executions, analyzing run histories, and diagnosing failures by allowing precise filtering across major workflow properties and execution metrics.

Navigating and monitoring workflows and their executions is now significantly easier with improved search, filtering, sorting, and pagination. This addresses customer pain points around discovering specific workflows and executions, analyzing run histories, and diagnosing failures by allowing precise filtering across major workflow properties and execution metrics.

- Multi-status and property filtering: Filter workflows and executions by multiple statuses, name, ID, tags, deployment name, or the current user to quickly find relevant results.
- Favorite workflows: Star important workflows to easily access them later, bypassing the need to scroll through extensive workspace lists.
- Shareable filtered views: Search state is managed through URL parameters, allowing users to share specific, filtered views of workflows and executions with their team.
- Failure rate insights: View the failure rate per workflow and the health of recent runs to monitor success metrics and identify executions requiring retries.
- Enhanced search relevance and performance: Fuzzy search results are now sorted by relevance, and backend query performance has been optimized for a smoother list navigation experience.
- Execution search keys: Extract searchable key-value pairs from an execution's input, or attach them during the run, to make executions easily findable.

Explore the new filtering and sorting options directly in the Workflows and executions views. For more details, check the Studio documentation.
