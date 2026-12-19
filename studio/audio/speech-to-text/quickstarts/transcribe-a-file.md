# Quickstart: transcribe an audio file

This tutorial will show you how to transcribe audio from a file. To transcribe prerecorded audio from other sources, see [File transcription](/studio/audio/speech-to-text/transcribe-files). To transcribe streaming audio in real time, see [the realtime quickstart](/studio/audio/speech-to-text/quickstarts/transcribe-in-realtime).

## Get an API key

First, you'll need a Mistral API key. If you don't have one, then go to [Studio](https://console.mistral.ai). Navigate to the [API keys section](https://console.mistral.ai/api-keys) and create a new API key.

Store your API key in the `MISTRAL_API_KEY` environment variable:

```bash
export MISTRAL_API_KEY="your-api-key"
```

## Install the SDK

To use Python or TypeScript, install the Mistral SDK. The curl example needs no install.

<Tabs groupId="code">
  <TabItem value="python" label="python" default>

```bash
pip install mistralai
```

  </TabItem>
  <TabItem value="typescript" label="typescript">

```bash
npm install @mistralai/mistralai
```

  </TabItem>
</Tabs>

## Transcribe your audio

To follow along without a file of your own, download the sample recording, a 3-minute speech in English:

<audio controls>
  <source src="/audio/obama.mp3" type="audio/mp3"/>
  Your browser does not support the audio element.
</audio>

```bash
curl -O https://docs.mistral.ai/audio/obama.mp3
```

Use this code to transcribe speech from an audio file to text. The speech can be in multiple languages.

<Tabs groupId="code">
  <TabItem value="curl" label="curl" default>

```bash
curl https://api.mistral.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -F model=voxtral-mini-transcribe-3 \
  -F file=@obama.mp3
```

  </TabItem>
  <TabItem value="python" label="python">

```python
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

with open("obama.mp3", "rb") as audio:
    transcription = client.audio.transcriptions.complete(
        model="voxtral-mini-transcribe-3",
        file={"file_name": "obama.mp3", "content": audio},
    )

print(transcription.text)
```

  </TabItem>
  <TabItem value="typescript" label="typescript">

```typescript
import { readFileSync } from "node:fs";

import { Mistral } from "@mistralai/mistralai";

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY });

const transcription = await client.audio.transcriptions.complete({
  model: "voxtral-mini-transcribe-3",
  file: { fileName: "obama.mp3", content: readFileSync("obama.mp3") },
});

console.log(transcription.text);
```

  </TabItem>
</Tabs>

## You should see

The curl example returns the full JSON response, and the SDK examples print its `text` field. The transcript of the sample recording is shortened here with `[...]`:

<Tabs groupId="code">
  <TabItem value="curl" label="curl" default>

```json
{
  "model": "voxtral-mini-transcribe-3",
  "text": "This week, I traveled to Chicago to deliver my final farewell address to the nation, following in the tradition of presidents before me. It was an opportunity to say thank you. [...] Thanks, everybody. God bless you, and God bless the United States of America.",
  "language": null,
  "segments": [],
  "usage": {
    "prompt_audio_seconds": 203,
    "prompt_tokens": 3,
    "total_tokens": 3262,
    "completion_tokens": 634,
    "prompt_tokens_details": {
      "cached_tokens": 0,
      "audio_tokens": 2625
    },
    "service_tier": "standard"
  },
  "finish_reason": null
}
```

  </TabItem>
  <TabItem value="python" label="python">

```text
This week, I traveled to Chicago to deliver my final farewell address to the nation, following in the tradition of presidents before me. It was an opportunity to say thank you. [...] Thanks, everybody. God bless you, and God bless the United States of America.
```

  </TabItem>
  <TabItem value="typescript" label="typescript">

```text
This week, I traveled to Chicago to deliver my final farewell address to the nation, following in the tradition of presidents before me. It was an opportunity to say thank you. [...] Thanks, everybody. God bless you, and God bless the United States of America.
```

  </TabItem>
</Tabs>

## Going further

<UsefullLinkContainer>
  <LinkCard href="/studio/audio/speech-to-text/diarize-speakers" title="Separate speakers" />
  <LinkCard href="/studio/audio/speech-to-text/bias-context-and-vocabulary" title="Improve accuracy on your vocabulary" />
  <LinkCard href="/studio/audio/speech-to-text/transcribe-files" title="File transcription in depth" />
</UsefullLinkContainer>
