# Voxtral Mini Transcribe 2, Voxtral Mini Transcribe Realtime, context biasing, and diarization

Source: /resources/release-notes/2026-02-04-voxtral-mini-transcribe-2-and-realtime

> 2026-02-04 · What's new · Models, API

We released our second generation of speech-to-text transcription models alongside major upgrades to the Audio Transcriptions API. Read the [Voxtral Transcribe 2 blog post](https://mistral.ai/news/voxtral-transcribe-2) for benchmarks and details.

## New models

- **Voxtral Mini Transcribe 2** (`voxtral-mini-2602`): state-of-the-art batch audio transcription.
- **Voxtral Mini Transcribe Realtime** (`voxtral-mini-transcribe-realtime-2602`): streaming live transcription with configurable latency.

## Audio Transcriptions API features

- `context biasing`: guide transcription accuracy on domain-specific vocabulary, product names, and proper nouns.
- `diarize`: automatically identify and separate individual speakers in multi-speaker audio.
