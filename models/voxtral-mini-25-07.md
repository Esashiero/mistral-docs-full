# Voxtral Mini

Source: /models/voxtral-mini-25-07

> Low-latency speech recognition for edge and devices.

> **Important:** This model is deprecated (2026-02-27). Use [Voxtral Mini Transcribe 2](/llms/models/voxtral-mini-transcribe-26-02/llms.txt) for new integrations.

## Overview

- **Version:** `v25.07`
- **Status:** Deprecated
- **License:** Open
- **Aliases:** `voxtral-mini-25-07`
- **Released:** 2025-07-15
- **Deprecated:** 2026-02-27
- **Retired:** 2026-05-31
- **Replacement:** [Voxtral Mini Transcribe 2](/llms/models/voxtral-mini-transcribe-26-02/llms.txt)
- **Context window:** 32K tokens
- **Input modalities:** Audio, Text
- **Output modalities:** Text
- **Ratings:** Speed: 4/4, Performance: 2/4
- **Availability:** /v1/chat/completions
- **Links:** [Playground](https://console.mistral.ai/build/playground) · [Blog](https://mistral.ai/news/voxtral) · [Technical Report](https://arxiv.org/pdf/2507.13264)

## Features

- Structured Outputs
- Document QnA
- Prefix
- Chat Completions
- Batching

## Weights

| Weights | License | Parameters (B) | Active (B) | Min GPU RAM | Context size |
| --- | --- | --- | --- | --- | --- |
| [Weights](https://huggingface.co/mistralai/Voxtral-Mini-3B-2507) | [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0.txt) | 4 | 4 | bf16: 14 GB, fp8: 7 GB, fp4: 4 GB | 32K |
