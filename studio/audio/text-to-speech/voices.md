# Voices

Source: /studio/audio/text-to-speech/voices

> Browse the preset voices and manage the voices saved in your workspace through the API.

This page lists the preset voices you can pass to a speech request, and shows how to list, hear, create, and manage voices through the API.

> **Info:**
>
> For what a voice sets and how preset, cloned, and saved voices differ, see [Voices](/studio/audio/concepts/voices) in Concepts.

API reference — Voices endpoints

### Voice library

Mistral provides two sets of preset voices. Pass the voice ID to any speech request.

#### Voxtral 3 voices

The following voices come with Voxtral 3. Play a sample to hear a voice before you choose it.

| Voice | Voice ID | Language | Gender | Sample |
| --- | --- | --- | --- | --- |
| Sheila | `voice_478` | English (US) | Female |  |
| Margaret | `voice_447` | English (US) | Female |  |
| Rob | `voice_485` | English (US) | Male |  |
| James | `voice_3150` | English (US) | Male |  |
| Mary | `voice_1787` | English (UK) | Female |  |
| Sky | `voice_1786` | English (UK) | Female |  |
| David | `voice_1788` | English (UK) | Male |  |
| Harriet | `voice_590` | English (UK) | Female |  |
| Fred | `voice_591` | English (UK) | Male |  |
| Hugo | `voice_3149` | English (UK) | Male |  |
| Howard | `voice_3147` | English (UK) | Male |  |
| Marie | `voice_592` | French | Female |  |
| Manon | `voice_3137` | French | Female |  |
| Lea | `voice_589` | French | Female |  |
| Camille | `voice_3141` | French | Female |  |
| Elena | `voice_483` | Spanish | Female |  |
| Heidi | `voice_481` | German | Female |  |
| Lorenzo | `voice_482` | Italian | Male |  |
| Gabriela | `voice_480` | Portuguese | Female |  |
| Maryam | `voice_479` | Arabic | Female |  |
| Jordi | `voice_3143` | Catalan | Male |  |
| Ananya | `voice_3139` | Hindi | Female |  |
| Himanshu | `voice_3153` | Hindi | Male |  |
| Olivia | `voice_3146` | Hungarian | Female |  |
| Haruto | `voice_3133` | Japanese | Male |  |
| Sung | `voice_3136` | Korean | Male |  |
| Jin | `voice_3135` | Korean | Male |  |
| Lotte | `voice_3145` | Dutch | Female |  |
| Lars | `voice_3134` | Norwegian | Male |  |
| Leon | `voice_3154` | Polish | Male |  |
| Irina | `voice_3155` | Romanian | Female |  |
| Tatiana | `voice_3132` | Russian | Female |  |
| Oran | `voice_3138` | Turkish | Male |  |
| Taras | `voice_3140` | Ukrainian | Male |  |
| Huong | `voice_3144` | Vietnamese | Female |  |
| Mei | `voice_3142` | Chinese | Female | Beijing:  Sichuan:  |

#### Voxtral 2 preset voices

Voxtral 3 still accepts these presets. Each speaker comes in several variants, one per emotion: choose the variant that matches the delivery you want.

| Speaker | Language | Voice IDs |
| --- | --- | --- |
| Paul | English, US (`en_us`) | `en_paul_neutral`, `en_paul_happy`, `en_paul_cheerful`, `en_paul_excited`, `en_paul_confident`, `en_paul_sad`, `en_paul_frustrated`, `en_paul_angry` |
| Jane | English, UK (`en_gb`) | `gb_jane_neutral`, `gb_jane_confident`, `gb_jane_curious`, `gb_jane_confused`, `gb_jane_sarcasm`, `gb_jane_sad`, `gb_jane_shameful`, `gb_jane_jealousy`, `gb_jane_frustrated` |
| Oliver | English, UK (`en_gb`) | `gb_oliver_neutral`, `gb_oliver_cheerful`, `gb_oliver_excited`, `gb_oliver_confident`, `gb_oliver_curious`, `gb_oliver_sad`, `gb_oliver_angry` |
| Marie | French (`fr_fr`) | `fr_marie_neutral`, `fr_marie_happy`, `fr_marie_excited`, `fr_marie_curious`, `fr_marie_sad`, `fr_marie_angry` |

> **Tip:**
>
> With the Voxtral 3 voices, you keep one voice and set the emotion inline instead. See [Emotion and pace tags](/studio/audio/text-to-speech/emotion-tags).

### Use a voice ID

Pass the voice ID as `voice_id` in a speech request. A preset voice has a slug, such as `gb_jane_neutral` or `voice_478`. A voice saved in your workspace has no slug: use the ID that the API returns when you create it. If the ID doesn't match any voice, the request fails with a `404` error.

> **Info:**
>
> For a complete request, see the [quickstart](/studio/audio/text-to-speech/quickstarts) or [Speech generation](/studio/audio/text-to-speech/generate-speech).

### Manage voices

The voices API covers the preset voices and the voices saved in your workspace. The following table shows what each operation applies to.

| Operation | SDK method | Applies to |
| --- | --- | --- |
| List voices | `voices.search` | Preset voices and your saved voices. The `type` field tells them apart: `preset` or `custom`. |
| Hear a voice | `voices.get_sample_audio` |  |
| Create a voice | `voices.create` | A new saved voice, cloned from a recording |
| Get, rename, delete | `voices.get`, `voices.update`, `voices.delete` | Your saved voices |

**List voices**

**python**

```python
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

# List all preset voices
page = client.audio.voices.search(page_size=50, type_="preset")
while page is not None:
    for voice in page.result.data:
        languages = ", ".join(voice.languages or []) or "-"
        print(f"{voice.slug or voice.id:<38} {voice.name:<28} {voice.type:<7} {languages}")
    page = page.next()

# Filter by language and gender
page = client.audio.voices.search(
    language=["fr"],
    gender=["female"],
)
for voice in page.result.data:
    print(f"{voice.name}: {voice.slug}")

# Search by name
page = client.audio.voices.search(query="Marie")
for voice in page.result.data:
    print(f"{voice.name}: {voice.slug}")
```

**typescript**

```typescript
import { Mistral } from "@mistralai/mistralai";

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY });

// List all preset voices
for await (const page of await client.audio.voices.search({ pageSize: 50, type: "preset" })) {
  for (const voice of page.result.data ?? []) {
    const languages = (voice.languages ?? []).join(", ") || "-";
    console.log(`${(voice.slug ?? voice.id).padEnd(38)} ${voice.name.padEnd(28)} ${voice.type.padEnd(7)} ${languages}`);
  }
}

// Filter by language and gender
for await (const page of await client.audio.voices.search({ language: ["fr"], gender: ["female"] })) {
  for (const voice of page.result.data ?? []) {
    console.log(`${voice.name}: ${voice.slug}`);
  }
}

// Search by name
for await (const page of await client.audio.voices.search({ query: "Marie" })) {
  for (const voice of page.result.data ?? []) {
    console.log(`${voice.name}: ${voice.slug}`);
  }
}
```

**Hear a voice**

**python**

```python
import os
from pathlib import Path

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

response = client.audio.voices.get_sample_audio(voice_id="gb_jane_neutral")
try:
    output = Path("gb_jane_neutral_sample.wav")
    output.write_bytes(response.read())
finally:
    response.close()
print(f"Saved {output.resolve()} ({response.headers['content-type']})")
```

**typescript**

```typescript
import { writeFile } from "node:fs/promises";
import { resolve } from "node:path";

import { Mistral } from "@mistralai/mistralai";

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY });

const stream = await client.audio.voices.getSampleAudio({ voiceId: "gb_jane_neutral" });
const audio = Buffer.from(await new Response(stream).arrayBuffer());

const output = "gb_jane_neutral_sample.wav";
await writeFile(output, audio);
console.log(`Saved ${resolve(output)} (${audio.length} bytes)`);
```

**Create**

**python**

```python
import base64
import os
from pathlib import Path

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

sample = Path("voice_sample.mp3")
voice = client.audio.voices.create(
    name="Support agent",
    sample_audio=base64.b64encode(sample.read_bytes()).decode(),
    sample_filename=sample.name,
    languages=["en"],
)
print(f"Created voice {voice.id} ({voice.name})")
```

**typescript**

```typescript
import { readFile } from "node:fs/promises";

import { Mistral } from "@mistralai/mistralai";

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY });

const sample = "voice_sample.mp3";
const voice = await client.audio.voices.create({
  name: "Support agent",
  sampleAudio: (await readFile(sample)).toString("base64"),
  sampleFilename: sample,
  languages: ["en"],
});
console.log(`Created voice ${voice.id} (${voice.name})`);
```

**Get, update, delete**

**python**

```python
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])
voice_id = os.environ["VOICE_ID"]

voice = client.audio.voices.get(voice_id=voice_id)
print(f"Found {voice.id}: {voice.name}, languages {voice.languages}")

voice = client.audio.voices.update(voice_id=voice_id, name="Support agent (EU)")
print(f"Renamed to {voice.name}")

client.audio.voices.delete(voice_id=voice_id)
print(f"Deleted {voice_id}")
```

**typescript**

```typescript
import { Mistral } from "@mistralai/mistralai";

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY });
const voiceId = process.env.VOICE_ID ?? "";

let voice = await client.audio.voices.get({ voiceId });
console.log(`Found ${voice.id}: ${voice.name}, languages ${JSON.stringify(voice.languages)}`);

voice = await client.audio.voices.update({
  voiceId,
  voiceUpdateRequest: { name: "Support agent (EU)" },
});
console.log(`Renamed to ${voice.name}`);

await client.audio.voices.delete({ voiceId });
console.log(`Deleted ${voiceId}`);
```

The examples read the recording from `voice_sample.mp3` in the working directory, and the voice ID to manage from the `VOICE_ID` environment variable. Saved voices carry a `retention_notice` field (default 30 days, min 1, max 365). Set it when creating or updating a voice via the API. Voices created from the AI Studio UI default to 30 days.

> **Note:**
>
> To list voices, use `voices.search`. The SDK marks `voices.list` as deprecated.

> **Info:**
>
> For the recording to provide and how to use a cloned voice, see [Voice cloning](/studio/audio/text-to-speech/voice-cloning).

Saved voices can be shared within your workspace. Sharing is managed in AI Studio: workspace admins control whether a voice is private or shared with the workspace. The `sharing_scope` field in the voice list response indicates the current scope (`private`, `workspace`, or `global`). The sharing API endpoints are internal for now; sharing is done through the AI Studio interface.

### Going further
