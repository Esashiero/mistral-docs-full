# Studio

Mistral Studio is one place to build AI agents, workflows, and apps, run them in production, and improve them on real usage. You compose them from shared components, connect them to your company's data and tools, and deploy them without assembling the infrastructure yourself. Once a system runs, you can trace what it does and evaluate each change on real cases before you ship the next version (Enterprise-tier organizations).

Agents and workflows run on Mistral's cloud or on your own infrastructure, and apps run on Mistral Cloud. Secrets, permissions, and guardrails are built in.

This section is for developers: you build, deploy, and run through code you control, with the SDKs, the API, the Mistral CLI, and the coding agent you already use.

{/* Intro sources (Oct 12 live pull): Launch page key message ("Studio is one place to build AI agents, workflows, and apps, run them in production, and improve them on real usage — with enterprise control built in"); blog draft intro ("compose agents, workflows, and AI applications, connect them to company data and tools, and deploy them without having to assemble infrastructure ... trace its behavior, evaluate changes, and improve each version"); What & Why personas (P0 developers, P1 domain experts, CIOs reassurance only, "no new governance surface marketed"). Narrative challenge: .vibe/exports/docs-studio-v2-writing-intro-challenge.md, approved by Gregory on Oct 12. */}

<UsefullLinkContainer>
  <LinkCard href="/studio#get-started" title="Run a first agent" />
  <LinkCard href="/studio#what-you-can-build" title="See what you can build" />
  <LinkCard href="/studio#the-loop" title="Follow the loop" />
</UsefullLinkContainer>

:::info
To build an agent, use the Agents SDK. The Agents API guides have moved to the **Deprecated** section, and durable agents in Workflows are about to be deprecated. [Existing Agents API users](/studio/agents/overview#existing-agents-api-users) lists the API guides and what does not carry over to the SDK.
:::

## Get started

### 1. Create an API key

Agents, workflows, and API requests authenticate with an API key from your Studio workspace.

1. Open the [Studio console](https://console.mistral.ai) and go to `API Keys` ([direct link](https://console.mistral.ai/api-keys)).
2. Select `New key`, give the key a name, and set an expiration date.
3. Copy the key. It appears only once.
4. Store the key in the `MISTRAL_API_KEY` environment variable, where the SDKs and the examples read it:

```bash
export MISTRAL_API_KEY="your-api-key"
```

:::tip
Set an expiration date on every key and rotate keys regularly: create a new key, switch your code to it, then delete the old one. Delete a key as soon as you stop using it or suspect it has leaked. If an admin manages API keys for your organization, see [API keys](/admin/identity-access/api-keys) in the Admin docs.
:::

### 2. Install the SDKs

The Agents SDK and the Workflows SDK are Python packages, and both need Python 3.12, 3.13, or 3.14 (`>=3.12,<3.15`). Create a project with [uv](https://docs.astral.sh/uv/getting-started/installation/), and add both SDKs to it:

```bash
uv init --python 3.12 my-project
cd my-project
uv add mistralai-agents mistralai-workflows
```

### 3. Run your first system

<ExplorerTabs id="first-system">
  <ExplorerTab value="agent" label="Run an agent">

Define an agent with a model and instructions, then run one turn on your machine. Save the code as `hello_agent.py` in your project, and run it with `uv run hello_agent.py`:

```python
import asyncio

from mistralai.agents import agents

agent = agents.Agent(
    name="hello-agent",
    model="mistral-medium-latest",
    instructions="You are a friendly assistant. Answer in one sentence.",
)

async def main() -> None:
    state = await agent.run("What can you help me with?")
    match state:
        case agents.Completed(output=answer):
            print(answer)
        case agents.Failed(error=error):
            print("The run failed:", error.message)

asyncio.run(main())
```

If the run fails, for example because the API key is wrong, the script prints the error instead of the answer.

The wording and length of the answer change from run to run. For example:

```console
I can help you with a wide range of tasks, including writing code, analyzing data, managing files, automating workflows, searching for information, and integrating with external tools or services.
```

:::tip
To run the agent in production, package it as a project and [deploy it](/studio/deployments) with the `agents` command of the SDK, on your infrastructure or managed by Mistral, without changing the agent code. To give it tools, connectors, and skills, continue with the [Agents SDK](/studio/agents/overview).
:::

  </ExplorerTab>
  <ExplorerTab value="workflow" label="Run a workflow">

A workflow is code that runs on a worker. The worker registers the workflow with Studio, then runs each execution that you start. Save the code as `worker.py`:

```python
import asyncio
from datetime import timedelta

from pydantic import BaseModel

from mistralai.workflows import activity, run_worker, workflow


class GreetingInput(BaseModel):
    name: str


@activity(start_to_close_timeout=timedelta(seconds=15))
async def format_greeting(name: str) -> str:
    return f"Hello, {name}!"


@workflow.define(name="greeting")
class GreetingWorkflow:
    @workflow.entrypoint
    async def run(self, input: GreetingInput) -> str:
        return await format_greeting(input.name)


if __name__ == "__main__":
    asyncio.run(run_worker([GreetingWorkflow]))
```

Start the worker. It keeps running and waits for executions:

```bash
export DEPLOYMENT_NAME="greeting-worker"
uv run worker.py
```

In a second terminal, start an execution of the `greeting` workflow. With `wait_for_result`, the request returns when the execution completes:

```bash
curl -X POST https://api.mistral.ai/v1/workflows/greeting/execute \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"input": {"name": "Ada"}, "wait_for_result": true}'
```

The response holds the value that the workflow returned:

```json
{
  "workflow_name": "greeting",
  "execution_id": "84c6bcbfdef65c2381e97a1e8d998d85...",
  "result": {
    "result": "Hello, Ada!"
  }
}
```

:::tip
To scaffold a complete project with a worker and helper commands, follow [Your first workflow](/studio/workflows/quickstarts/your-first-workflow).
:::

  </ExplorerTab>
  <ExplorerTab value="app" label="Scaffold an app">

An app gives people an interface to an AI system. The Mistral CLI scaffolds it from ready-made capabilities and runs it on your machine. The CLI needs [bun](https://bun.sh/docs/installation) and git, and the app runs its services in [Docker](https://docs.docker.com/get-started/get-docker/).

Install the Mistral CLI. The script installs `mistral` in `~/.mistral/bin` and offers to add that directory to your shell profile, or prints the line to add if you decline. If bun is missing, it offers to install it:

```bash
curl -fsSL https://mistral.ai/cli/install.sh | bash
```

The current terminal doesn't pick up the new `PATH` yet. Reload the profile that the installer names, `~/.zshrc` on zsh, or open a new terminal, then check the install:

```bash
source ~/.zshrc
mistral --version
```

Sign in, then scaffold the app and start it:

```bash
mistral login
mistral init my-app --preset app
cd my-app
mistral dev
```

`mistral login` opens your browser to sign in. `mistral init --preset app` creates a web frontend, a Python API, a Postgres database, and a workflow worker. Set `MISTRAL_API_KEY` in the generated `.env` file, then `mistral dev` starts the app behind a local gateway and prints its URL.

:::tip
To deploy the app and publish it to Vibe, follow [Quickstart: build your first app](/studio/apps/quickstart).
:::

  </ExplorerTab>
</ExplorerTabs>

## What you can build

Studio builds three kinds of systems. Choose by the shape of the process:

| If the process | Build | Why |
| --- | --- | --- |
| Depends on what it finds at each step, such as an investigation across monitoring tools, code, and tickets | An [agent](/studio/agents/overview) | An agent reasons over its instructions, context, and tools to decide each next step. |
| Follows defined business rules, such as sorting support requests and routing each one to the right team | A [workflow](/studio/workflows/overview) | A workflow is deterministic code: Studio keeps its state and retries the steps that fail. A workflow can include agent steps. |
| Needs people to review results, give feedback, or approve an action | An [app](/studio/apps/overview) | An app is an application with its own backend, authentication, and access controls, usually with an interface where people review results, give feedback, and guide the AI system. |

A process can combine all three. People can also use your agents and workflows in [Vibe](/vibe) before you build an app for them. To compare the three in detail, see [Choose what to build](/studio/choose-what-to-build).

Domain experts can describe a process in plain language and get a first version of the workflow, which developers then refine in code: see [Build in Vibe](/studio/workflows/building-workflows/build-in-vibe).

{/* Sources (Oct 12): the three scenarios are the launch use cases of the blog draft v3 (incident investigation, support triage, talent acquisition), kept generic. Workflow: "Studio preserves execution state and supports retries when steps fail" (blog v3), deterministic (D40). App: widened from D40 with the blog draft ("a human-facing application layer with the backend, authentication, and access controls required to put an AI system in front of users") and the Apps decision ("not merely an agent with a UI", a frontend is optional), approved by Gregory on Oct 12. Vibe: blog v3 ("Employees can use agents and workflows through Vibe, Slack, or existing applications before teams build a dedicated app") and the launch Iterate pillar. Agent: D40 working draft, to validate with Maxime. "Managed Agents" (launch name) is not used yet: the Agents SDK is the only way to build agents (D43); naming to settle with PMM. */}

## What you don't have to build

Every system you build needs the same production services. Studio provides them once, and each project reuses them:

- **Runtime**: [deployments](/studio/deployments) run agents and workflows on your machine while you build, on your own infrastructure, or managed by Mistral. Apps run on Mistral Cloud.
- **Company context**: [Connectors](/studio/connectors/overview) reach your tools and data, [Libraries](/studio/search/libraries) and [Agentic Search](/studio/search/agentic-search) supply your documents, and [prompts and skills](/studio/prompts-and-skills/overview) keep versioned instructions and know-how that agents and workflows reuse.
- **Controls**: [Secrets Manager](/studio/secrets) stores credentials, [governance](/studio/governance) sets who can use which data, tools, and models, and [moderation and guardrails](/studio/safety-moderation) check what goes in and out of a model.
- **Traces and evaluations**: [observability](/studio/observability) shows model calls, tool calls, agent activity, and workflow runs in one view, and [evaluations](/studio/observability/evaluations) compare versions on real cases before a release. Both are available to **Enterprise-tier organizations** only.

Once an admin connects an app for the organization or shares a connector with the workspace, the next project can reuse it: an agent, a workflow, and an app can call the same connector without rebuilding the integration.

## Where Studio fits

Studio is one part of the Mistral platform. If you need something else, start from the matching section:

| To | Go to |
| --- | --- |
| Call a model directly, with chat completions, embeddings, or batch jobs | [Inference](/inference) |
| Use AI at work, in Vibe Work or Vibe Code, including the agents, conversational workflows, and apps your team publishes | [Vibe](/vibe) |
| Manage the organization: workspaces, members, roles, API keys, and audit logs | [Admin](/admin) |

The Studio console shows what runs, such as executions, traces, and evaluations, and lets you create some resources without code. You can build in the console, in code, or with a coding agent, and switch between them.

{/* Sources (Oct 12): deployment modes = Alex's Deployments overview (#998: local development, self-hosted, managed). Observability "one view" and evaluations "against real cases" = blog v3 ("Resolve production issues faster", "Validate changes before release"). Reuse = blog v3 ("Turn every project into a foundation for the next", SharePoint example). Governance scope = blog v3 ("Decide which data, tools, and models each team can use"). */}

## The loop

Studio is organized around a recommended loop: build a system, give it context, test it, deploy it, observe it in production, and improve it, then start the next version from Build.

<DiagramFrame label="The Studio loop">

Read the loop clockwise from Build. Govern applies to every stage.

<LinkedDiagram
  src="/img/studio_loop.svg"
  alt="The Studio loop: Build, then Context, Test and evaluate, Deploy, Observe, and Improve, which leads back to Build. Govern spans every stage."
  viewBox={[1000, 460]}
  links={[
    { href: '/studio/choose-what-to-build', label: 'Build: choose what to build', x: 40, y: 30, width: 260, height: 100 },
    { href: '/studio/connectors/overview', label: 'Context: Connectors', x: 370, y: 30, width: 260, height: 100 },
    { href: '/studio/observability/evaluations', label: 'Test and evaluate: offline evaluations', x: 700, y: 30, width: 260, height: 100 },
    { href: '/studio/deployments', label: 'Deploy: Deployments', x: 700, y: 210, width: 260, height: 100 },
    { href: '/studio/observability/traces', label: 'Observe: distributed tracing', x: 370, y: 210, width: 260, height: 100 },
    { href: '/studio/observability/evaluations/datasets', label: 'Improve: datasets', x: 40, y: 210, width: 260, height: 100 },
    { href: '/studio/governance', label: 'Govern: Governance', x: 40, y: 350, width: 920, height: 80 },
  ]}
/>

Each component is optional: use the ones your system needs at each stage. A workflow with no evaluation yet still deploys, and you can add evaluations later. Testing, observing, and improving rely on [observability](/studio/observability) and [evaluations](/studio/observability/evaluations), which are available to **Enterprise-tier organizations** only.

</DiagramFrame>

## Understand the concepts

Before you design a system, read what happens at each stage of the loop, which components serve it, and how to choose between an agent, a workflow, and an app.

<UsefullLinkContainer>
  <LinkCard href="/studio/concepts" title="Concepts" />
  <LinkCard href="/studio/components" title="All components" />
  <LinkCard href="/studio/choose-what-to-build" title="Choose what to build" />
</UsefullLinkContainer>

## Start with a quickstart

Pick the system closest to your project and follow its quickstart. Every Studio quickstart is also listed in [Quickstarts](/#quickstarts) on the home page.

<UsefullLinkContainer>
  <LinkCard href="/studio/workflows/quickstarts/your-first-workflow" title="Build your first workflow" />
  <LinkCard href="/getting-started/quickstarts/studio/build-an-agent-end-to-end" title="Build and deploy an agent end to end" />
  <LinkCard href="/studio/apps/quickstart" title="Build your first app" />
</UsefullLinkContainer>

Every component has its own quickstart, by stage of the loop:

- **Set up**: [create your first API key](/getting-started/quickstarts/studio/activate-and-generate-api-key), [install the Mistral CLI and create a project](/studio/mistral-cli/quickstart).
- **Build**: [build your first workflow](/studio/workflows/quickstarts/your-first-workflow), [build your first app](/studio/apps/quickstart).
- **Context**: [add a connector](/studio/connectors/quickstart), [create a library and ask it a question](/studio/search/libraries/quickstart), [create and query an index](/studio/search/search-index/quickstarts/create-and-query-an-index), [build a RAG pipeline](/studio/search/search-toolkit/quickstart), [create and use a prompt](/studio/prompts-and-skills/quickstart).
- **Test and evaluate**: [run your first evaluation](/studio/observability/evaluations/quickstart).
- **Deploy**: [deploy a workflow to Mistral](/studio/deployments/managed/workflows/getting-started).
- **Observe and improve**: [send your first trace](/studio/observability/traces/quickstart), [score your first span with online evaluations](/studio/observability/online-evaluations/quickstart).
- **Govern**: [moderate an input](/studio/safety-moderation/quickstarts/moderate-an-input).
- **Voice**: [transcribe an audio file](/studio/audio/speech-to-text/quickstarts/transcribe-a-file), [transcribe speech in realtime](/studio/audio/speech-to-text/quickstarts/transcribe-in-realtime), [generate speech](/studio/audio/text-to-speech/quickstarts/generate-speech), [build a voice agent](/studio/audio/voice-agents/quickstarts/build-a-voice-agent).

### Build with a coding agent

A coding agent, such as Vibe, Claude Code, or Codex, can build Studio systems for you. The [Mistral CLI](/studio/mistral-cli/overview) gives it commands to sign in, pick the workspace, and scaffold and run apps and workflows, and the [Mistral MCP](/resources/mcp) server exposes your workspace as tools.

{/* Mistral CLI scope (Nov 2, Gregory's `mistral --help` on public v0.16.0): init, dev, apps, workflows, login, logout, whoami, context, upgrade. No top-level deploy, skills, prompts, evals, or observability in the public build. Widen this sentence when they ship publicly. */}

{/* Overview (layer 1, Context) — Studio v2 (PR #967). Written Oct 12 on the model of the Audio overview (#912):
   intro + audience + "Not a developer?" tip + shortcut cards + deprecation callout, then Get started (API key,
   install, first run in ExplorerTabs, one tab per kind of system), then the decision table (What you can build,
   the Audio "Meet the models" slot), What you don't have to build, the clickable loop, concept cards, and the
   end-to-end guides last (the Audio use-case slot, D30). Same structural exception as the Audio hub: no final
   Going further, Get started routes and the end-to-end guides close the page. "Who it is for" from the skeleton
   is folded into the intro (developers, platform teams) and the tip (domain experts, what & why §2).
   Boundaries: Concepts owns the per-stage explanation; Choose what to build owns the comparison; each section
   quickstart owns its full steps. The Get started snippets must stay identical to their quickstarts.
   Verify at the end: agent and workflow tabs rerun on the launch versions (run Oct 12 on agents 1.1.0rc8 and
   workflows 3.15.0), apps init and apps dev run (need bun), apps deploy and publish public at launch or tip removed,
   mistralai version conflict with Audio settled, Mistral CLI install and public commands confirmed, product name settled,
   agent one-liner and deprecation wording confirmed by Maxime, templates added to Go end to end only if DOC-620
   ships them publicly. */}
