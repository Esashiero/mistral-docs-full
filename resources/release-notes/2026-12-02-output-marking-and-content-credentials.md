# Output marking and Content Credentials

Source: /resources/release-notes/2026-12-02-output-marking-and-content-credentials

> 2026-12-02 · What's new · Major release, API, Studio, Vibe Work

*General Availability · Serverless & MAIS 2026.11 (Private Cloud rollout in progress)*

Mistral now embeds machine-readable provenance markers in AI-generated text, images, and audio, paired with a verification tool at [mistral.ai/verify](https://mistral.ai/verify/), to help meet AI transparency regulations including EU AI Act Article 50(2) and the California AI Transparency Act.

## Key capabilities

- **Two independent marking layers:** C2PA-standard Content Credentials (signed file metadata for supported formats such as PDF, PNG, JPEG, WAV, and MP3) and imperceptible watermarks in generated text and audio.
- **Privacy-preserving:** Content Credentials do not include your username, organization, prompt, or model name, and marking sends no data to third parties.
- **Product behavior:** always on in Vibe (cannot be turned off); opt-in per request on the API and SDKs (`/v1/chat/completions`, `/v1/responses`, audio endpoints); opt-in per organization in the Studio TTS playground.

## Get started

Read the [Output marking and detection overview](/resources/ai-act-output-marking), or go straight to the guides for the [API](/inference/watermarking), [Studio](/studio/governance/content-marking), or [Vibe](/vibe/work/web/content-credentials).
