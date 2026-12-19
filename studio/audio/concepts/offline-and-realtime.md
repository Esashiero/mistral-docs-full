# Offline and realtime audio

Source: /studio/audio/concepts/offline-and-realtime

> The two ways Mistral processes audio: recorded audio in a single request, or live audio in a streaming session, and what changes between them.

Every audio capability runs in one of two modes, and the question is whether the input exists before you call the API:

- **Offline**: you already have the whole input, such as a call recording, a podcast episode, or a script to voice. You send it in one request. The API processes all of it and returns the result: a full transcript, or a full audio file.
- **Realtime**: the input is still being produced, such as a microphone, a phone line, or text that a model is writing. You open a session and send the input in small pieces, for example 100 ms of audio at a time. The API sends results back as they're ready: partial transcripts, events such as the end of a speaker's turn, or chunks of speech.

Pick the mode first, before the model and the options: it decides how you connect, how fast results arrive, and which features you can use.

### Choose a mode

**Offline, realtime, or voice agents**

Answer the questions from the top.

<object
  data="/images/audio_offline_or_realtime.svg"
  type="image/svg+xml"
  aria-label="Choosing an audio mode: if the input is complete before you send it, use offline; if not and your app answers back by voice, use voice agents; otherwise, use realtime."
  className="w-full max-w-full h-auto"
>
  ![Choosing an audio mode: if the input is complete before you send it, use offline; if not and your app answers back by voice, use voice agents;
  otherwise, use realtime.](/images/audio_offline_or_realtime.svg)
</object>

If the audio or the text exists before you call the API, start offline: it's simpler, and the model hears the whole input before it answers. If it's being produced while the user waits, you need realtime. If your app also answers back by voice, use [voice agents](/studio/audio/voice-agents), which run the whole conversation for you. To choose the model for each mode, see the [Speech to Text](/studio/audio/speech-to-text) and [Text to Speech](/studio/audio/text-to-speech) overviews.

### What changes between the modes

The mode changes how you connect, what you get back, and which latency you measure.

| | Offline | Realtime |
| --- | --- | --- |
| Input | Complete, sent in one request | Live, sent in pieces during a session |
| Connection | One HTTP request | A WebSocket session that stays open |
| Result | One complete result, or the same result streamed in pieces | Incremental results and events while the session runs |
| Speed to watch | Time to the complete result, which grows with the length of the input | Delay between the input and its result, which you can tune |
| Only in this mode |  | Turn detection: knowing when a speaker has finished |
| Models | One model per capability, see the [Speech to Text](/studio/audio/speech-to-text) and [Text to Speech](/studio/audio/text-to-speech) overviews | A dedicated realtime model for speech to text. Text to speech uses the same model in both modes. |

> **Tip:**
>
> In realtime transcription, you choose the trade-off between speed and accuracy: a longer streaming delay gives the model more context before it commits to the text. The delay is a multiple of 80 ms, from 80 to 1,200 ms, or 2,400 ms. For what drives each delay, see [Latency](/studio/audio/concepts/latency).

### Across the three capabilities

Each capability supports the modes differently. Find yours, then follow the link to the article that covers it.

| Capability | Offline | Realtime |
| --- | --- | --- |
| Speech to text | Transcribe a recorded file. [File transcription](/studio/audio/speech-to-text/transcribe-files) | Transcribe live audio, with end-of-turn detection built in. [Realtime transcription](/studio/audio/speech-to-text/transcribe-in-realtime) |
| Text to speech | Generate speech for a complete text, and optionally stream the audio back as it's generated. [Speech generation](/studio/audio/text-to-speech/generate-speech) | Speak text as it's written. [Speak in realtime](/studio/audio/text-to-speech/speak-in-realtime) |
| Voice agents | Not applicable | Always realtime: a session chains realtime transcription, a model, and speech. [Voice agents](/studio/audio/voice-agents) |

> **Note:**
>
> Streaming the response of an offline request isn't the realtime mode. When you set `stream` on a transcription or speech request, the input is still complete when you send it: only the result arrives in pieces, so you see or hear it sooner. Realtime starts before the input is complete.

### Going further
