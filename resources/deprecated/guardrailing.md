# Moderation & Guardrailing (deprecated)

Source: /resources/deprecated/guardrailing

> Review the deprecated moderation model and safe_prompt flag, and migrate to the current moderation service and Custom Guardrails.

These pages document two deprecated moderation features: the `mistral-moderation-2411` model and the `safe_prompt` flag. For the current moderation service, see [Moderation & Guardrailing](/studio/safety-moderation).

### Migrate to the current features

| Deprecated                | Migrate to                                                                                                                                                |
| ------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `mistral-moderation-2411` | [`mistral-moderation-2603`](/studio/safety-moderation#moderation). Update any `moderation_llm_v1` guardrail configs to `moderation_llm_v2`.               |
| `safe_prompt`             | [Custom Guardrails](/studio/safety-moderation#custom-guardrails), which give more control over moderation categories and thresholds in your API requests. |

### In this section
