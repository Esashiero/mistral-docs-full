# Guardrailing documentation fix: safe_prompt parameter

Source: /resources/release-notes/2024-01-11-guardrailing-safe-prompt-documentation-fix

> 2024-01-11 · Improvement · API

We corrected an error in the [guardrailing documentation](/studio/safety-moderation), which previously referred to the safety parameter as `safe_mode` instead of `safe_prompt`.

Use `safe_prompt` in your API requests to enable the built-in system safety prompt, especially now that strict parameter validation rejects unknown fields.
