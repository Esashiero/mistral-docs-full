# Triggers: signal running workflows and pause or resume triggers

Source: /resources/release-notes/2026-12-16-triggers-signaling-and-activation

> 2026-12-16 · Improvement · Studio

*General Availability · Mistral-Hosted*

Workflow triggers now support relaying follow-up events to already-running workflows, pausing and resuming triggers on demand, and connecting to an expanded set of webhook providers.

## Key capabilities

- **Signal running workflows:** `mistralai-workflows-plugins-triggers` adds `Subscriber`, `route`, and provider key builders so a router workflow can forward follow-up events (such as Slack thread replies or PR reviews) as signals to long-lived handler workflows.
- **Deactivate and activate triggers:** pause or resume any trigger from Studio or via `POST /v1/triggers/{trigger_id}/deactivate` and `/activate`. Events received while deactivated are logged as `SKIPPED`; triggers that fail repeatedly to start are also automatically deactivated (`deactivated_after_repeated_failures`).
- **Expanded webhook providers:** documented support now includes Slack, GitHub, GitLab, Notion, Linear, Microsoft Graph, Lucca, Ashby, WhatsApp, Rootly, Google Pub/Sub, and custom HMAC-signed senders.

## Get started

See [Signaling workflows with triggers](/studio/workflows/building-workflows/signaling-with-triggers) and [Triggers and webhooks](/studio/workflows/building-workflows/triggers-and-webhooks).
