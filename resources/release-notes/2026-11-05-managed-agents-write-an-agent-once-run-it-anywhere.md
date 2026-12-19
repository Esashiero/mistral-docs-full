# Managed Agents: write an agent once, run it anywhere

Source: /resources/release-notes/2026-11-05-managed-agents-write-an-agent-once-run-it-anywhere

> 2026-11-05 · What's new · Studio, API

*Public Preview · Mistral-Hosted*

Managed Agents runs autonomous agents you build in Python with the Agents SDK (`mistralai-agents`): define the model, instructions, tools, and environment once, then run the same code in your process, self-hosted with `agents serve`, or Mistral-managed with `agents deploy`. Once deployed, execution is durable and runs in the background: an agent works for hours or days, resumes from its last finished step after a crash, and a turn can wait for a person's approval and resume later. It takes the infrastructure work out of long-running, tool-using agents.

## Key Capabilities

- One codebase, three run modes: run in your process while developing, serve a self-hosted worker with `agents serve`, or deploy Mistral-managed with `agents deploy`; `agents init` scaffolds a working project.
- Durable, background execution: a task can run for hours or days, resumes from its last finished step after a crash, and can finish after your app exits; Mistral stores the session, so you host no database.
- Approvals and live control: choose which tool calls need approval from your code or a person, steer or interrupt a turn while it runs, and reopen a session after your app restarts.
- A composable harness: typed Python tools, per-session sandboxes hosted by Mistral, connectors and MCP servers, skills, secrets, guardrails, and custom hooks.
- Tracing in Studio with no setup: each turn is a trace with one span per model call and tool call.

## Get Started

Build your first agent [Managed Agents documentation](/studio/agents/overview)
