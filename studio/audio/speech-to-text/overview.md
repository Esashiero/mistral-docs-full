# Speech to Text

Speech to text turns recorded files and live audio into text, with speaker labels, timestamps, and custom vocabulary. This page helps you choose the mode, the model, and the features that fit your application.

## Choose your mode

Start from the audio you have. Each case has its own page, and a quickstart to make a first call:

- **Transcribe a recorded file (offline).** Send a call recording, a meeting, or a podcast episode in one request, and get the full transcript, with timestamps and speaker labels if you ask for them. Read [File transcription](/studio/audio/speech-to-text/transcribe-files), or start with the [quickstart](/studio/audio/speech-to-text/quickstarts/transcribe-a-file).
- **Transcribe live audio (realtime).** Stream audio from a microphone or a phone line over a WebSocket, and get the text while people speak, with events that mark the end of each turn. Read [Realtime transcription](/studio/audio/speech-to-text/transcribe-in-realtime), or start with the [quickstart](/studio/audio/speech-to-text/quickstarts/transcribe-in-realtime).
- **Answer by voice (voice agent).** When your application talks back, a voice agent runs realtime transcription, a model, and speech for you. Read [Voice agents](/studio/audio/voice-agents/overview), or start with the [quickstart](/studio/audio/voice-agents/quickstarts/build-a-voice-agent).

:::tip
Not sure which one fits? The decision chart on [Offline and realtime audio](/studio/audio/concepts/offline-and-realtime#choosing) answers it in two questions.
:::

## Choose your model

Once you know the mode, the model is a small choice: offline has two models, and realtime has one. Each row names the mode it serves:

| Model | Mode | What it's for |
| --- | --- | --- |
| [Voxtral Mini Transcribe 3](/models/voxtral-mini-transcribe-3-0) | Offline | An efficient, low-latency model that performs well in most settings. It supports every offline feature. Start with it. |
| [Voxtral Small Transcribe 3](/models/voxtral-small-transcribe-3-0) | Offline | A larger model for the most accurate transcripts. Switch to it when the transcripts still have errors that [custom vocabulary](/studio/audio/concepts/custom-vocabulary) doesn't fix. |
| [Voxtral Mini Transcribe Realtime 3](/models/voxtral-mini-transcribe-realtime-3-0) | Realtime | Streams audio and returns the text while people speak, for agentic use cases such as voice agents. It supports a configurable delay and end-of-turn detection. |
| [Audio in chat completions](/studio/audio/audio-in-chat) | Chat | A chat model that hears the audio and answers in text, such as a summary or a translation. At launch, use `voxtral-small-latest` (Voxtral 2). |

:::caution
 To move your requests to the new models, see [Migrate from Voxtral 2](/studio/audio/migrate-from-voxtral-2).
:::

## Features by mode

The mode decides which features you can use. Each feature links to the page with its settings:

| Feature | Offline | Realtime |
| --- | --- | --- |
| [Speaker labels (diarization)](/studio/audio/speech-to-text/diarize-speakers) | Yes, with segment timestamps | Yes |
| [Speaker references](/studio/audio/speech-to-text/diarize-speakers#speaker-references) |  | Yes, with diarization |
| [Context biasing](/studio/audio/speech-to-text/bias-context-and-vocabulary) | Yes | Yes |
| [Language](/studio/audio/speech-to-text/transcribe-files#pin-the-language), see the [supported languages](/studio/audio/specs-and-limits/languages) | Pin it, or let the model detect it | Pin it in the [session configuration](/studio/audio/speech-to-text/transcribe-in-realtime#session-fields), or let the model detect it |
| [Segment timestamps](/studio/audio/speech-to-text/transcribe-files#timestamps) | Yes, per segment. Word timestamps aren't available. | No: realtime segments carry a speaker label, but no start or end time. You can infer the end time from the frame alignment (if a word is emitted at 480ms with a 240ms delay, it ended at 240ms). |
| [Turn detection](/studio/audio/speech-to-text/turn-detection) | No | Yes |
| [Streaming response](/studio/audio/speech-to-text/transcribe-files#stream-the-response) | Yes: the text of a complete file arrives in pieces | Not applicable: results always arrive as events |

:::caution
Diarization and turn detection can't share a realtime session: a session that sets both returns an error. Both work in realtime, in separate sessions. For details, see [Diarization and turn detection](/studio/audio/speech-to-text/diarize-speakers#diarization-and-turn-detection).
:::

## Next steps

<UsefullLinkContainer>
  <LinkCard href="/studio/audio/speech-to-text/quickstarts/transcribe-a-file" title="Quickstart: transcribe an audio file" />
  <LinkCard href="/studio/audio/speech-to-text/quickstarts/transcribe-in-realtime" title="Quickstart: transcribe speech in realtime" />
  <LinkCard href="/studio/audio/speech-to-text/transcribe-files" title="File transcription" />
  <LinkCard href="/studio/audio/speech-to-text/transcribe-in-realtime" title="Realtime transcription" />
</UsefullLinkContainer>
