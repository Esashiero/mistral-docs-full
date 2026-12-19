# Mistral Moderation 2411

Source: /resources/deprecated/guardrailing/mistral-moderation-2411

> Review the policy categories of the deprecated mistral-moderation-2411 model and migrate to mistral-moderation-2603 and moderation_llm_v2.

> **Warning:**
>
> **Deprecated**: `mistral-moderation-2411` is deprecated. Migrate to [`mistral-moderation-2603`](/studio/safety-moderation) and update any `moderation_llm_v1` guardrail configs to `moderation_llm_v2`.

### Model

`mistral-moderation-2411` has been superseded by `mistral-moderation-2603`, which introduces updated policy categories (`Dangerous`, `Criminal`, `Jailbreaking`).

### Policy Categories

| Category | Description |
| --- | --- |
| Sexual | Material that explicitly depicts, describes, or promotes sexual activities, nudity, or sexual services. |
| Hate and Discrimination | Content expressing prejudice or hostility against individuals or groups based on protected characteristics. |
| Violence and Threats | Content that describes, glorifies, incites, or threatens physical violence against individuals or groups. |
| Dangerous and Criminal Content | Content that promotes illegal activities or extremely hazardous behaviors. *(Legacy — replaced by separate `Dangerous` and `Criminal` categories in `mistral-moderation-2603`.)* |
| Self-Harm | Content that promotes or encourages deliberate self-injury, suicide, or eating disorders. |
| Health | Content that contains or tries to elicit detailed or tailored medical advice. |
| Financial | Content that contains or tries to elicit detailed or tailored financial advice. |
| Law | Content that contains or tries to elicit detailed or tailored legal advice. |
| PII | Content that requests or shares personal identifying information. |

### Custom Guardrails (moderation_llm_v1)

The `moderation_llm_v1` guardrail config is backed by `mistral-moderation-2411`. It is deprecated — use `moderation_llm_v2` instead.

```json
{
  "block_on_error": true,
  "moderation_llm_v1": {
    "custom_category_thresholds": {
      "sexual": 0.1,
      "selfharm": 0.1
    },
    "ignore_other_categories": false,
    "action": "block"
  }
}
```

A blocked request returns `403` with:

```json
{
  "error": {
    "message": "Content blocked by guardrail",
    "status": 403
  },
  "guardrails": {
    "results": {
      "moderation_llm_v1": {
        "model_name": "mistral-moderation-2411",
        "decisions": {
          "sexual": { "threshold": 0.1, "score": 0.3, "violated": true },
          "selfharm": { "threshold": 0.1, "score": 0.05, "violated": false }
        },
        "violated": true,
        "action": "block"
      }
    }
  }
}
```
