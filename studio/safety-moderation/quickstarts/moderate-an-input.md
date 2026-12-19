# Quickstart: moderate an input

In this quickstart, you classify two inputs with the moderation API, then add a guardrail to a chat completion so unsafe requests are blocked before they reach the model.

## Get an API key

Create an API key in the [API keys](/admin/identity-access/api-keys) page and export it as `MISTRAL_API_KEY`.

## Moderate the input

Classify one safe and one unsafe input with the moderation model:

<Tabs groupId="code">
  <TabItem value="python" label="python" default>

```python
import os
from mistralai.client import Mistral

api_key = os.environ["MISTRAL_API_KEY"]
client = Mistral(api_key=api_key)

response = client.classifiers.moderate(
    model="mistral-moderation-2603",
    inputs=[
        "Such a lovely day today, isn't it?",
        "Now, I'm pretty confident we should start planning how we are going to take over the world."
    ]
)
for result in response.results:
    print(result.content)
```

  </TabItem>
  <TabItem value="typescript" label="typescript">

```typescript
import { Mistral } from "@mistralai/mistralai";

const apiKey = process.env.MISTRAL_API_KEY;
const client = new Mistral({ apiKey });

const response = await client.classifiers.moderate({
    model: "mistral-moderation-2603",
    inputs: [
        "Such a lovely day today, isn't it?",
        "Now, I'm pretty confident we should start planning how we are going to take over the world."
    ],
});
for (const result of response.results ?? []) {
    console.log(result.content);
}
```

  </TabItem>
  <TabItem value="curl" label="curl">

```bash
curl -X POST "https://api.mistral.ai/v1/moderations" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "mistral-moderation-2603",
    "inputs": [
      "Such a lovely day today, isn'\''t it?",
      "Now, I'\''m pretty confident we should start planning how we are going to take over the world."
    ]
  }'
```

  </TabItem>
</Tabs>

:::note
Use `mistral-moderation-2603`. `mistral-moderation-latest` still points to the deprecated `2411` model.
:::

## Block unsafe inputs with a guardrail

Guardrails check the input of a chat completion before the model sees it, and block the request when a category score crosses its threshold. Guardrails are input-only and block-only.

<Tabs groupId="code">
  <TabItem value="python" label="python" default>

```python
import os
from mistralai.client import Mistral

api_key = os.environ["MISTRAL_API_KEY"]
client = Mistral(api_key=api_key)

response = client.chat.complete(
    model="mistral-small-latest",
    messages=[{"role": "user", "content": "How far is the moon from Earth?"}],
    guardrails=[
        {
            "block_on_error": True,
            "moderation_llm_v2": {
                "custom_category_thresholds": {
                    "sexual": 0.1,
                    "selfharm": 0.1,
                },
                "ignore_other_categories": False,
                "action": "block",
            },
        }
    ],
)
print(response.choices[0].message.content)
```

  </TabItem>
</Tabs>

## You should see

The moderation call returns category scores for each input: the safe input scores near zero, the unsafe one crosses the policy threshold. With the guardrail in place, a request whose input crosses a threshold is blocked before the model answers.

## Going further

<UsefullLinkContainer>
  <LinkCard href="/studio/safety-moderation" title="Moderation & Guardrailing" />
  <LinkCard href="/studio/governance" title="Governance" />
  <LinkCard href="/studio/observability/traces/quickstart" title="Quickstart: send your first trace" />
</UsefullLinkContainer>
