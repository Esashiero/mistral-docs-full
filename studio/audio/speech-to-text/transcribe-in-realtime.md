# Realtime transcription

Realtime transcription turns live audio into text while the person is still speaking. Use it in agentic applications: transcribe a user's microphone or phone stream, then pass the transcript to a model that generates the assistant's response.

This page explains how a session runs from start to finish, how to configure it, how to read its events, and how to trade speed for accuracy.

:::info
If the audio is already recorded, use [File transcription](/studio/audio/speech-to-text/transcribe-files) instead. To choose between the two, see [Offline and realtime audio](/studio/audio/concepts/offline-and-realtime). For a first live transcript in a few minutes, follow the [realtime quickstart](/studio/audio/speech-to-text/quickstarts/transcribe-in-realtime).
:::

## Understand the lifecycle

A session is one WebSocket connection that goes through four stages, always in the same order. Your application sends the audio, and the API sends the text back while the audio still flows.

<DiagramFrame label="Session lifecycle">

Read from top to bottom: each arrow is one message, from your application on the left or from the API on the right.

<LinkedDiagram
  src="/img/audio_realtime_session_lifecycle.svg"
  alt="Realtime session lifecycle: connect, then session.created; session.update, then session.updated; input_audio.append and transcription.text.delta, repeated while audio flows; then input_audio.end and transcription.done with the full transcript."
  viewBox={[1100, 640]}
  links={[]}
/>

</DiagramFrame>

At each stage, your application does the following:

| Stage | You send | You receive | What your application does |
| --- | --- | --- | --- |
| [Open](#connect) | A connection with the model and your API key | `session.created`, with the default settings | Wait for it before you send anything else. |
| [Configure](#configure) | `session.update`, with your settings | `session.updated`, with the settings the session applies | Check the values. They're fixed from the first audio chunk. |
| Stream | `input_audio.append`, one chunk of audio at a time | `transcription.text.delta`, with each piece of new text | Add each piece of text to the end of the transcript you show. |
| [Finish](#finish) | `input_audio.end`, when the audio stops | `transcription.done`, with the full transcript | Save the full transcript, then close the connection. |

If the API rejects a message, it sends an `error` event at that stage instead. See [Common issues](#common-issues).

## Connect to a session

A session is a WebSocket connection to the realtime endpoint, with the model in the query string:

```text
wss://api.mistral.ai/v1/audio/transcriptions/realtime?model=voxtral-mini-transcribe-realtime-3
```

The connection authenticates with your Mistral API key, sent as `Authorization: Bearer <your API key>`. To create a key, open [API keys](https://console.mistral.ai/api-keys).

With the Python or TypeScript SDK, `connect()` opens the connection and returns once the session is created:

<Tabs groupId="code">
  <TabItem value="python" label="python" default>

```python
import asyncio
import os

from mistralai.client import Mistral

async def main():
    client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])
    async with await client.audio.realtime.connect(
        model="voxtral-mini-transcribe-realtime-3",
    ) as connection:
        print(connection.session.model_dump_json(indent=2))

asyncio.run(main())
```

  </TabItem>
  <TabItem value="typescript" label="typescript">

```typescript
import { RealtimeTranscription } from "@mistralai/mistralai/extra/realtime";

const client = new RealtimeTranscription({ apiKey: process.env.MISTRAL_API_KEY });
const connection = await client.connect("voxtral-mini-transcribe-realtime-3");

console.log(JSON.stringify(connection.session, null, 2));
await connection.close();
```

  </TabItem>
</Tabs>

## Configure the session

Send your settings in a `session.update` message, before the first audio chunk. The session answers with `session.updated`, which echoes every setting it applies:

```json
{
  "type": "session.update",
  "session": {
    "audio_format": { "encoding": "pcm_s16le", "sample_rate": 24000 },
    "target_streaming_delay_ms": 480,
    "language": "en",
    "context_bias": ["Northwind", "Quillara", "Alder Creek Design", "Rotterdam"]
  }
}
```

The following script sends these settings, streams a WAV file in chunks of 100 ms, and prints the transcript as it arrives.

:::note
The Voice Agents SDK sends `language`, `context_bias`, and `turn_detection` through the `stt` config. For raw WebSocket sessions without the SDK, send `session.update` with `websockets` in Python and `ws` in TypeScript.
:::

<Tabs groupId="code">
  <TabItem value="python" label="python" default>

```python
import asyncio
import base64
import json
import os
import wave

import websockets

MODEL = "voxtral-mini-transcribe-realtime-3"
URL = f"wss://api.mistral.ai/v1/audio/transcriptions/realtime?model={MODEL}"
HEADERS = {"Authorization": f"Bearer {os.environ['MISTRAL_API_KEY']}"}
AUDIO_FILE = "customer_call.wav"  # 16-bit mono PCM WAV

async def send_audio(ws, path):
    with wave.open(path, "rb") as wav:
        while chunk := wav.readframes(wav.getframerate() // 10):
            await ws.send(json.dumps({"type": "input_audio.append", "audio": base64.b64encode(chunk).decode()}))
    await ws.send(json.dumps({"type": "input_audio.end"}))

async def main():
    with wave.open(AUDIO_FILE, "rb") as wav:
        sample_rate = wav.getframerate()

    async with websockets.connect(URL, additional_headers=HEADERS) as ws:
        print(json.loads(await ws.recv())["type"])  # session.created

        await ws.send(json.dumps({
            "type": "session.update",
            "session": {
                "audio_format": {"encoding": "pcm_s16le", "sample_rate": sample_rate},
                "target_streaming_delay_ms": 480,
                "language": "en",
                "context_bias": ["Northwind", "Quillara", "Alder Creek Design", "Rotterdam"],
            },
        }))
        sender = asyncio.create_task(send_audio(ws, AUDIO_FILE))

        async for message in ws:
            event = json.loads(message)
            if event["type"] == "session.updated":
                print("session.updated:", json.dumps(event["session"]))
            elif event["type"] == "transcription.text.delta":
                print(event["text"], end="", flush=True)
            elif event["type"] == "transcription.done":
                print("\ntranscription.done")
                break
            elif event["type"] == "error":
                print("error:", event["error"]["message"])
                break
        sender.cancel()

asyncio.run(main())
```

  </TabItem>
  <TabItem value="typescript" label="typescript">

```typescript
import { readFileSync } from "node:fs";

import WebSocket from "ws";

const MODEL = "voxtral-mini-transcribe-realtime-3";
const URL = `wss://api.mistral.ai/v1/audio/transcriptions/realtime?model=${MODEL}`;
const HEADERS = { Authorization: `Bearer ${process.env.MISTRAL_API_KEY}` };
const AUDIO_FILE = "customer_call.wav"; // 16-bit mono PCM WAV

function readWav(path: string) {
  const wav = readFileSync(path);
  let sampleRate = 0;
  let pcm = Buffer.alloc(0);
  for (let offset = 12; offset < wav.length; ) {
    const id = wav.toString("ascii", offset, offset + 4);
    const size = wav.readUInt32LE(offset + 4);
    if (id === "fmt ") sampleRate = wav.readUInt32LE(offset + 12);
    if (id === "data") pcm = wav.subarray(offset + 8, offset + 8 + size);
    offset += 8 + size + (size % 2);
  }
  return { sampleRate, pcm };
}

function sendAudio(ws: WebSocket, pcm: Buffer, sampleRate: number) {
  const chunkBytes = (sampleRate / 10) * 2; // 100 ms of 16-bit mono audio
  for (let i = 0; i < pcm.length; i += chunkBytes) {
    const audio = pcm.subarray(i, i + chunkBytes).toString("base64");
    ws.send(JSON.stringify({ type: "input_audio.append", audio }));
  }
  ws.send(JSON.stringify({ type: "input_audio.end" }));
}

const { sampleRate, pcm } = readWav(AUDIO_FILE);
const ws = new WebSocket(URL, { headers: HEADERS });

ws.on("message", (message) => {
  const event = JSON.parse(message.toString());
  if (event.type === "session.created") {
    console.log(event.type);
    ws.send(JSON.stringify({
      type: "session.update",
      session: {
        audio_format: { encoding: "pcm_s16le", sample_rate: sampleRate },
        target_streaming_delay_ms: 480,
        language: "en",
        context_bias: ["Northwind", "Quillara", "Alder Creek Design", "Rotterdam"],
      },
    }));
    sendAudio(ws, pcm, sampleRate);
  } else if (event.type === "session.updated") {
    console.log("session.updated:", JSON.stringify(event.session));
  } else if (event.type === "transcription.text.delta") {
    process.stdout.write(event.text);
  } else if (event.type === "transcription.done") {
    console.log("\ntranscription.done");
    ws.close();
  } else if (event.type === "error") {
    console.log("error:", event.error.message);
    ws.close();
  }
});
```

  </TabItem>
</Tabs>

:::caution
The settings are fixed once audio has started. A `session.update` sent after the first `input_audio.append` returns the error `Session fields cannot be changed after audio has started.` To change a setting, open a new session.
:::

### Session fields

`session.update` takes the following fields. Send only the ones you want to change: the others keep the default that `session.created` reports.

| Field | Type | Default | Use it to |
| --- | --- | --- | --- |
| `audio_format` | Object: `encoding`, `sample_rate` | `pcm_s16le` at `16000` Hz | Describe the audio you send: 16-bit signed little-endian PCM, mono, at the sample rate of your source. The format is inferred automatically from the PCM payload if you don't set it. |
| `target_streaming_delay_ms` | Integer | 480 ms (recommended starting point) | Trade speed for accuracy: a multiple of 80 from 80 to 1200, or 2400. See [Control latency](#control-latency). |
| `language` | String, a two-letter ISO 639-1 code such as `"en"` | Not set | Pin the language of the audio. Leave it out and the model detects the language. See [Languages](/studio/audio/specs-and-limits/languages). |
| `context_bias` | Array of strings | `[]` | Help the model spell names and terms. See [Context bias](/studio/audio/speech-to-text/bias-context-and-vocabulary#realtime). |
| `diarize` | Boolean | `false` | Label each piece of text with its speaker. See [Diarize speakers](/studio/audio/speech-to-text/diarize-speakers#realtime). |
| `speaker_references` | Object: a name for each base64 audio clip | Not set | Name known speakers, up to 8 clips of 3 to 15 seconds. Requires `diarize`. See [Diarize speakers](/studio/audio/speech-to-text/diarize-speakers#speaker-references). |
| `turn_detection` | Object | Not set | Know when the user starts and finishes speaking. See [Turn detection](/studio/audio/speech-to-text/turn-detection). |

:::caution
`diarize` and `turn_detection` can't be used in the same session: the session returns the error `Diarization is not compatible with turn detection.`
:::

## Events: receive updates and finish

Everything the API sends arrives as a JSON message with a `type`. Read the `type` first, then the fields of that event:

| Event | Fields | Sent when |
| --- | --- | --- |
| `session.created` | `session` | The connection opens, with the default settings. |
| `session.updated` | `session` | After each `session.update`, with the settings the session applies. |
| `transcription.text.delta` | `text` | New text is ready, as the audio flows. |
| `transcription.segment` | `text`, `speaker_id`, `start`, `end` | With `diarize` on, instead of `transcription.text.delta`. See [Diarize speakers](/studio/audio/speech-to-text/diarize-speakers#realtime). |
| `turn.start`, `turn.eager_end`, `turn.resume`, `turn.end` | `time_s`, and `end_reason` on `turn.end` | With `turn_detection` on, at the moments of each turn. See [Turn detection](/studio/audio/speech-to-text/turn-detection#events). |
| `transcription.done` | `text`, `segments`, `language`, `model`, `usage` | After `input_audio.end`, once all the audio is transcribed. |
| `error` | `error.message`, `error.code` | The API rejects a message or a setting. |

### Show the text as it arrives

Each `transcription.text.delta` adds new text after the text already sent. A delta never corrects earlier text, so your application only appends: there's nothing to replace.

- **Show** each delta as soon as it arrives. It's final when you receive it.
- **Append** it as is. Deltas carry their own spaces and punctuation, such as `" for"` or `"."`, so don't add separators.
- **Save** the `text` of `transcription.done` as the transcript of record.

:::tip
To show fast text first and replace it with more accurate text later, you need two sessions on the same audio. See [Variable transcription rate](#variable-transcription-rate).
:::

### Finish the session

When the audio stops, send `input_audio.end`. The API sends the last deltas, then `transcription.done` with the full transcript. Close the connection once you've received it.

## Control latency

The model uses a configurable delay to control how long it waits between the moment a word is spoken and the moment it's transcribed:

- A **shorter** delay transcribes the speech sooner, but less accurately.
- A **longer** delay gives the model more context: the text is more accurate, but arrives later.

`target_streaming_delay_ms` sets this delay for the session. Use a multiple of 80 from 80 to 1200 (80, 160, 240, and so on), or 2400. A value outside this range returns an error. Start with 480 ms, which balances latency and accuracy. The Python SDK can set it with `update_session()`, along with the audio format.

:::info
For where the delay fits in the wait your users notice, see [Latency](/studio/audio/concepts/latency#realtime-transcription). Turn events don't wait for the delay: see [Turn detection](/studio/audio/speech-to-text/turn-detection#text-timing).
:::

### Variable transcription rate

 Readers see words at once, and the text they keep is the accurate one. Live captions and note-taking benefit most.

## Common issues

Most issues come back as an `error` event with a message. These are the ones specific to live sessions:

| Error or symptom | Cause | Fix |
| --- | --- | --- |
| `Session fields cannot be changed after audio has started.` | A `session.update` sent after the first audio chunk | Send every setting before the first `input_audio.append`. To change one, open a new session. |
| `target_streaming_delay_ms must be one of the trained values` | A delay outside 80 to 1200, other than 2400 | Pick a multiple of 80 from 80 to 1200, or 2400. See [Control latency](#control-latency). |
| `Diarization is not compatible with turn detection.` | `diarize` and `turn_detection` in the same session | Keep one of them. See [Turn detection](/studio/audio/speech-to-text/turn-detection). |
| `Speaker references require diarization, set diarize=true.` | `speaker_references` without `diarize` | Set `diarize` to `true`. |
| An error that mentions `Invalid language alpha2 code` | A `language` that isn't a two-letter ISO 639-1 code | Use a code such as `"en"` or `"fr"`. |
| Latency measured on a file doesn't match live use | The file is sent faster than real time | To measure latency, send each chunk at the pace of the audio, for example 100 ms of audio every 100 ms. |

For other errors, see [Troubleshooting](/studio/audio/speech-to-text/troubleshooting).

## Going further

<UsefullLinkContainer>
  <LinkCard href="/studio/audio/speech-to-text/turn-detection" title="Turn detection" />
  <LinkCard href="/studio/audio/speech-to-text/diarize-speakers" title="Label speakers live" />
  <LinkCard href="/studio/audio/concepts/latency" title="Latency" />
  <LinkCard href="/studio/audio/speech-to-text/troubleshooting" title="Troubleshooting" />
</UsefullLinkContainer>
