# Function calling: tool_call_id is now mandatory for tool messages

Source: /resources/release-notes/2024-05-23-mandatory-tool-call-id-in-function-calling

> 2024-05-23 · Improvement · API

For function calling requests, the `tool_call_id` field is now mandatory in all chat messages with the `tool` role across Mistral models.

Make sure every tool response message echoes the exact `id` returned by the corresponding assistant tool call so the model can reliably match results to invocations, especially when multiple tools are called in parallel.
