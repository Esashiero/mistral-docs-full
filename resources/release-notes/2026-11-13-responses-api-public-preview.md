# Responses API in Public Preview

Source: /resources/release-notes/2026-11-13-responses-api-public-preview

> 2026-11-13 · What's new · Major release, API

*Public Preview · Mistral-Hosted*

Build with Mistral models using the OpenAI Responses format through our stateless `/v1/responses` endpoint, making it easier to start new applications or bring existing Responses integrations to Mistral.

## Key capabilities

- **Multimodal and document inputs:** send text, image URLs or base64 images, and files (HTTPS URLs, base64 data URLs, or uploaded file IDs) in user messages and function results.
- **Structured outputs, streaming, and tools:** supports JSON mode and JSON Schema (`text.format`), streamed Responses events, client-executed function calling (including namespaces), and model-dependent reasoning (`reasoning.effort`).
- **Input token counting:** estimate request size before generation with `POST /v1/responses/input_tokens`.
- **Zero Data Retention and watermarking:** `/v1/responses` and `/v1/responses/input_tokens` are covered under Zero Data Retention and support opt-in text watermarking.

## Get started

Read the [Responses API guide](/inference/conversations/responses) and the [Responses API reference](/api/endpoint/responses).
