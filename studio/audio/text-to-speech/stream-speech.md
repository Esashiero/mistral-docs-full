# Stream speech

Source: /studio/audio/text-to-speech/stream-speech

> Stream the audio of a speech request as it's generated, play it before the whole file is ready, and measure the time to first audio.

Streaming sends the audio of a speech request in pieces while the rest is still being generated, so the listener hears the first words sooner. This page shows how to stream a request, play the audio as it arrives, and measure how long the listener waits.

> **Info:**
>
> To get one complete file instead, see [Speech generation](/studio/audio/text-to-speech/generate-speech). For what the listener waits for and where the time goes, see [Latency](/studio/audio/concepts/latency#speech-generation).

### How streaming works

A streamed request is a [speech generation](/studio/audio/text-to-speech/generate-speech) request with `stream` set to `true`. You still send the complete text in one request: only the audio comes back in pieces, as server-sent events.

| Event                | Fields                                | What your application does                                                       |
| -------------------- | ------------------------------------- | -------------------------------------------------------------------------------- |
| `speech.audio.delta` | `audio_data`: a base64 chunk of audio | Decode the chunk and pass it to your player, or append it to the file you write. |
| `speech.audio.done`  | `usage`                               | Stop reading: the audio is complete.                                             |

The chunks arrive in order. Put together, they make one audio file in the `response_format` you asked for, the same as the file of a request without streaming.

> **Note:**
>
> Streaming the response doesn't make the request a realtime session: the text must be complete when you send it. To speak text while it's still being written, see [Stream text as it's written](#stream-text-as-it-s-written).

#### Marking streamed speech

When a streamed request sets `watermarking` to `true`, the audio carries a watermark. Streamed speech can't carry Content Credentials (C2PA). To get a file with Content Credentials, send the request without streaming, in WAV, MP3, or FLAC. See [Mark generated speech](/studio/audio/text-to-speech/generate-speech#mark-generated-speech) and [Mark outputs and check content](/inference/watermarking).

For how Mistral marks outputs, see [Output marking and detection](/resources/ai-act-output-marking).

### Stream a request

The following script streams a request, records when the first chunk arrives, and saves all the chunks to one MP3 file:

**python**

```python
import base64
import os
import time
from pathlib import Path

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

chunks = []
first_audio = None
start = time.perf_counter()

with client.audio.speech.complete(
    model="voxtral-mini-tts-3-0",
    input=(
        "Thanks for calling. Your order shipped this morning and should arrive on Thursday. "
        "You'll get a tracking link by email within the hour."
    ),
    voice_id="gb_jane_neutral",
    response_format="mp3",
    stream=True,
) as stream:
    for event in stream:
        if event.event == "speech.audio.delta":
            if first_audio is None:
                first_audio = time.perf_counter() - start
            chunks.append(base64.b64decode(event.data.audio_data))
        elif event.event == "speech.audio.done":
            print(f"Usage: {event.data.usage}")

output = Path("streamed.mp3")
output.write_bytes(b"".join(chunks))
print(f"First audio after {first_audio:.2f} s, {len(chunks)} chunks, total {time.perf_counter() - start:.2f} s")
print(f"Saved {output.resolve()}")
```

**typescript**

```typescript
import { writeFileSync } from 'node:fs'
import { resolve } from 'node:path'

import { Mistral } from '@mistralai/mistralai'

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY })

const chunks: Buffer[] = []
let firstAudio: number | undefined
const start = performance.now()

const stream = await client.audio.speech.complete({
  model: 'voxtral-mini-tts-3-0',
  input:
    'Thanks for calling. Your order shipped this morning and should arrive on Thursday. ' + "You'll get a tracking link by email within the hour.",
  voiceId: 'gb_jane_neutral',
  responseFormat: 'mp3',
  stream: true,
})

for await (const event of stream) {
  if (event.data.type === 'speech.audio.delta') {
    firstAudio ??= (performance.now() - start) / 1000
    chunks.push(Buffer.from(event.data.audioData, 'base64'))
  } else if (event.data.type === 'speech.audio.done') {
    console.log('Usage:', event.data.usage)
  }
}

const output = resolve('streamed.mp3')
writeFileSync(output, Buffer.concat(chunks))
const total = (performance.now() - start) / 1000
console.log(`First audio after ${firstAudio?.toFixed(2)} s, ${chunks.length} chunks, total ${total.toFixed(2)} s`)
console.log(`Saved ${output}`)
```

### Play audio as it arrives

To start playback before the whole file is ready, decode each `speech.audio.delta` and pass the bytes to a player that accepts a stream, in the order they arrive.

Most players keep a small buffer of audio before they start, and that buffer sets a trade-off:

| Player buffer | The listener gets      | The risk                                   |
| ------------- | ---------------------- | ------------------------------------------ |
| Smaller       | The first sound sooner | Gaps in playback if the next chunk is late |
| Larger        | Smooth playback        | A longer wait before the first sound       |

> **Tip:**
>
> Start with your player's default buffer and reduce it only if the first sound comes too late. Test on the network your users have, not only on a fast connection.

#### Measure the time to first audio

The time to first audio is what the listener waits for. Measure it in two places:

1. From sending the request to the first `speech.audio.delta`, as the example does. This is the wait for the API and the network.
2. From sending the request to the first sound in your player. This adds the player buffer, and it's the wait the listener notices.

, so measure it over many requests and watch the slowest ones, not only the average. For the full method, see [Latency](/studio/audio/concepts/latency#measure-from-your-application).

### Stream text as it's written

Streaming sends complete text and receives audio in pieces. If the text is still being written — for example, from a model streaming tokens — and the listener should hear it as it's produced, use a realtime TTS session instead: a WebSocket that takes text in pieces and sends speech back in real time.

See [Speak in realtime](/studio/audio/text-to-speech/speak-in-realtime).

### Going further
