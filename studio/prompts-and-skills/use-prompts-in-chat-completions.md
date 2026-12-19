# Use prompts in chat completions

[Prompts](/studio/prompts-and-skills/overview) store, version, and share prompt templates centrally in Studio. A chat completion request doesn't reference a stored prompt directly: you fetch the prompt through the [Prompts API](/api/endpoint/beta/prompts), then pass its content as a message. This guide shows how to use a stored prompt as the system message in a chat completion.

## Use a stored prompt

Fetch the prompt by its ID, or by its name with the `prompt:` prefix, such as `prompt:coding-assistant`. Then pass its content as the system message.

<Tabs groupId="code">
  <TabItem value="python" label="python" default>
    <Tabs groupId="sdk-version">
      <TabItem value="v1" label="V1">

```python
# Not available in the V1 SDK (mistralai 1.x).
# This feature requires the V2 SDK: pip install "mistralai>=2", then use the V2 tab.
# Migration guide: https://docs.mistral.ai/resources/migration-guides
```

      </TabItem>
      <TabItem value="v2" label="V2" default>

```python
import os
from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

prompt = client.beta.prompts.get(prompt_id="prompt:coding-assistant")
system_content = prompt.definition.content

response = client.chat.complete(
    model="mistral-large-latest",
    messages=[
        {"role": "system", "content": system_content},
        {"role": "user", "content": "Help me debug this function."},
    ],
)
print(response.choices[0].message.content)
```

      </TabItem>
    </Tabs>
  </TabItem>
  <TabItem value="typescript" label="typescript">

```typescript
import { Mistral } from '@mistralai/mistralai';

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY });

const prompt = await client.beta.prompts.get({ promptId: 'prompt:coding-assistant' });
const systemContent = prompt.definition?.content ?? '';

const response = await client.chat.complete({
  model: 'mistral-large-latest',
  messages: [
    { role: 'system', content: systemContent },
    { role: 'user', content: 'Help me debug this function.' },
  ],
});
console.log(response.choices[0]?.message?.content);
```

  </TabItem>
</Tabs>

## Template variables

Prompts can contain `{{variable}}` placeholders, listed in the prompt's `definition.variables`. Replace them before passing the content to the completion.

For example, take a prompt stored as follows:

```text
You are a coding assistant. You specialize in {{language}}.
```

Replace `{{language}}` before you pass the content:

<Tabs groupId="code">
  <TabItem value="python" label="python" default>
    <Tabs groupId="sdk-version">
      <TabItem value="v1" label="V1">

```python
# Not available in the V1 SDK (mistralai 1.x).
# This feature requires the V2 SDK: pip install "mistralai>=2", then use the V2 tab.
# Migration guide: https://docs.mistral.ai/resources/migration-guides
```

      </TabItem>
      <TabItem value="v2" label="V2" default>

```python
prompt = client.beta.prompts.get(prompt_id="prompt:coding-assistant")
system_content = prompt.definition.content.replace("{{language}}", "Python")
```

      </TabItem>
    </Tabs>
  </TabItem>
  <TabItem value="typescript" label="typescript">

```typescript
const prompt = await client.beta.prompts.get({ promptId: 'prompt:coding-assistant' });
const systemContent = (prompt.definition?.content ?? '').replace('{{language}}', 'Python');
```

  </TabItem>
</Tabs>

## Pin a version

Without a version or an alias, `get` returns the latest version of the prompt. To keep production behavior from changing each time someone saves a new version, pin a version number or an alias.

<Tabs groupId="code">
  <TabItem value="python" label="python" default>
    <Tabs groupId="sdk-version">
      <TabItem value="v1" label="V1">

```python
# Not available in the V1 SDK (mistralai 1.x).
# This feature requires the V2 SDK: pip install "mistralai>=2", then use the V2 tab.
# Migration guide: https://docs.mistral.ai/resources/migration-guides
```

      </TabItem>
      <TabItem value="v2" label="V2" default>

```python
# Pin by version number
pinned = client.beta.prompts.get(prompt_id="prompt:coding-assistant", version=3)

# Pin by alias
production = client.beta.prompts.get(prompt_id="prompt:coding-assistant", alias="production")
```

      </TabItem>
    </Tabs>
  </TabItem>
  <TabItem value="typescript" label="typescript">

```typescript
// Pin by version number
const pinned = await client.beta.prompts.get({ promptId: 'prompt:coding-assistant', version: 3 });

// Pin by alias
const production = await client.beta.prompts.get({ promptId: 'prompt:coding-assistant', alias: 'production' });
```

  </TabItem>
</Tabs>

:::tip
Use named aliases, such as `production` or `staging`, to decouple your code from version numbers. You can update which version an alias points to from Studio without changing your application. For more information, see [Versions and aliases](/studio/prompts-and-skills/versions-and-aliases).
:::
