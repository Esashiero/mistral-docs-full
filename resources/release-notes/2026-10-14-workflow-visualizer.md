# Workflow Visualizer

Source: /resources/release-notes/2026-10-14-workflow-visualizer

> 2026-10-14 · What's new · Studio

*Public Preview · Mistral-Hosted*

Studio renders any Workflow as a read-only graph of its activities and execution paths, generated automatically from your code.

## What's New

Studio now renders any Workflow as a read-only graph of its activities and execution paths, generated automatically from your workflow code. AI-generated summaries describe each step, and the graph stays in sync as the code changes.

## Key Capabilities

- Automatic graph generation. Every workflow is rendered as a directed graph of its activities, branches, loops, and execution paths, built from the workflow code and kept in sync as the code changes.
- AI-generated summaries. Each node and the workflow as a whole get a generated summary, with redaction that strips credentials and sensitive literals from source code before anything is summarized.
- Available in Studio and Vibe. The graph renders on the workflow detail page in Studio and as an MCP App directly inside Vibe, with PNG export and labels translated to your browser locale.

## Get Started

Open any workflow in Studio [Try it on a workflow](https://console.mistral.ai/workflows)
