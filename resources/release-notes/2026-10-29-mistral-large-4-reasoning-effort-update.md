# Mistral Large 4 reasoning effort now supports low, medium, and high only

Source: /resources/release-notes/2026-10-29-mistral-large-4-reasoning-effort-update

> 2026-10-29 · Improvement · API, Models

**Mistral Large 4** (`mistral-large-4`, `mistral-large-4-0`) now supports `reasoning_effort` values `low`, `medium`, and `high`, and no longer accepts `none`. Mistral Large 4 always reasons: use `low` for the least reasoning.

## What changes

- Requests that set `reasoning_effort="none"` return HTTP 400.
- If you omit `reasoning_effort`, the model uses `high`.

## Learn more

See [Mistral Large 4 reasoning effort](/inference/conversations/reasoning#mistral-large-4-reasoning-effort).
