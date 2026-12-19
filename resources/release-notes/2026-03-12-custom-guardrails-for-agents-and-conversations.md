# Custom Guardrails support for Agents, Conversations, and Chat Completions

Source: /resources/release-notes/2026-03-12-custom-guardrails-for-agents-and-conversations

> 2026-03-12 · What's new · API, Studio

We added [Custom Guardrails](/studio/safety-moderation#custom-guardrails) support across Agents, Conversations, and Chat Completions so you can enforce tailored safety policies at both agent and per-request levels.

## Where you can configure guardrails

- Configure guardrails directly on an Agent using the `guardrails` parameter.
- Pass guardrails per request on `POST /v1/conversations` using the `guardrails` field.
- Pass guardrails per request on `POST /v1/chat/completions` using the `guardrails` field.
