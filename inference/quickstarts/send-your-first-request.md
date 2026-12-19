# Quickstart: send your first API request

In this quickstart, you send a chat completion request to a Mistral model and print its answer, in Python, TypeScript, or curl. It takes about 5 minutes. For everything a chat completion request accepts, see [Chat completions](/inference/conversations/chat-completion).

## Before you begin

- A Mistral API key, exported as `MISTRAL_API_KEY`. To create one, see [Create your first API key](/getting-started/quickstarts/studio/activate-and-generate-api-key).
- For Python: Python 3.10 or later and [uv](https://docs.astral.sh/uv/getting-started/installation/).
- For TypeScript: [Node.js](https://nodejs.org/) and npm.
- For curl: nothing else.

## Set up your environment

Create a project and install the Mistral SDK:

<Tabs groupId="language">
  <TabItem value="python" label="Python" default>

```bash
uv init first-request --python 3.12 && cd first-request
uv add mistralai
```

  </TabItem>
  <TabItem value="typescript" label="TypeScript">

The SDK is published as an ES module, so the project needs `"type": "module"`. `tsx` runs the TypeScript file directly.

```bash
mkdir first-request && cd first-request
npm init -y && npm pkg set type=module
npm install @mistralai/mistralai
npm install --save-dev tsx
```

  </TabItem>
  <TabItem value="curl" label="curl">

No setup: curl sends the request directly.

  </TabItem>
</Tabs>

## 1. Write the request

The request names a model and sends one user message:

<Tabs groupId="language">
  <TabItem value="python" label="Python" default>

Create `quickstart.py`:

```python
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

response = client.chat.complete(
    model="mistral-small-latest",
    messages=[
        {"role": "user", "content": "In one sentence, what is an API key?"},
    ],
)

print(response.choices[0].message.content)
```

  </TabItem>
  <TabItem value="typescript" label="TypeScript">

Create `quickstart.ts`:

```typescript
import { Mistral } from "@mistralai/mistralai";

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY });

const response = await client.chat.complete({
  model: "mistral-small-latest",
  messages: [
    { role: "user", content: "In one sentence, what is an API key?" },
  ],
});

console.log(response.choices[0].message.content);
```

  </TabItem>
  <TabItem value="curl" label="curl">

The request is the `-d` body of the command in the next step.

  </TabItem>
</Tabs>

## 2. Send it

<Tabs groupId="language">
  <TabItem value="python" label="Python" default>

```bash
uv run quickstart.py
```

  </TabItem>
  <TabItem value="typescript" label="TypeScript">

```bash
npx tsx quickstart.ts
```

  </TabItem>
  <TabItem value="curl" label="curl">

```bash
curl https://api.mistral.ai/v1/chat/completions \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "mistral-small-latest",
    "messages": [
      {"role": "user", "content": "In one sentence, what is an API key?"}
    ]
  }'
```

  </TabItem>
</Tabs>

## You should see

A one-sentence answer, printed in your terminal. The wording varies between runs:

```text
An API key is a unique identifier used to authenticate and authorize access to an API.
```

With curl, the answer is the `content` field of `choices[0].message` in the JSON response.

If the request fails, check the error:

| Error | Cause | Fix |
| --- | --- | --- |
| `401` with `{"detail":"Invalid API Key"}` | `MISTRAL_API_KEY` is missing, incomplete, or revoked. | Run `echo $MISTRAL_API_KEY` in the same terminal, then export the full key again. |
| `429 Too Many Requests` | You hit a rate limit. | Wait, then retry with exponential backoff. |

## Going further

<UsefullLinkContainer>
  <LinkCard href="/inference/quickstarts/call-your-own-functions" title="Quickstart: call your own functions" />
  <LinkCard href="/inference/quickstarts/get-structured-output" title="Quickstart: get structured output" />
  <LinkCard href="/inference/quickstarts/analyze-an-image" title="Quickstart: analyze an image" />
  <LinkCard href="/inference/conversations/chat-completion" title="Chat completions" />
</UsefullLinkContainer>
