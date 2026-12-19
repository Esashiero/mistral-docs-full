# Tracing for managed agents

Source: /resources/release-notes/2026-11-05-tracing-for-managed-agents

> 2026-11-05 · What's new · Studio

*Public Preview · Mistral-Hosted*

Managed agents now send agent, model, and tool spans to Studio by default, with no extra package or configuration: open a session in Studio traces and follow each turn end to end. Spans are redacted on the worker before they leave, and you can turn one into a dataset record to evaluate it.

## Key Capabilities

- Agent, model, and tool spans for managed agents in Studio, on by default with zero setup.
- Default redaction masks common secrets and personal data before spans leave the worker; custom redaction policies are available.
- Add spans to a dataset from the Trace Explorer to evaluate real traffic.

## Get Started

Inspect your first agent session [Distributed tracing](/studio/observability/traces)
