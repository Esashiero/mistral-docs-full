# Voxtral Small

Source: /models/voxtral-small-25-07

> Audio and text understanding; transcribes, translates, and answers questions from speech with text output.

## Overview

- **Version:** `v25.07`
- **Status:** GA
- **License:** Apache 2.0
- **API model IDs:** `voxtral-small-2507`, `voxtral-small-latest`
- **Aliases:** `voxtral-small-25-07`, `voxtral-small-2507`, `voxtral-small-latest`
- **Released:** 2025-07-15
- **Context window:** 32K tokens
- **Input modalities:** Audio, Text
- **Output modalities:** Text
- **Ratings:** Speed: 3/4, Performance: 3/4
- **Availability:** /v1/chat/completions
- **Links:** [Playground](https://console.mistral.ai/build/playground) · [Blog](https://mistral.ai/news/voxtral) · [Technical Report](https://arxiv.org/pdf/2507.13264)

## Pricing

| Type | USD | EUR | Unit |
| --- | --- | --- | --- |
| Input | $0.004 | 0.0034€ | /Min |
| Input | $0.1 | 0.085€ | /M Tokens |
| Output | $0.3 | 0.34€ | /M Tokens |

## Features

- Structured Outputs
- Document QnA
- Prefix
- Chat Completions
- Batching
- Function Calling

## Weights

| Weights | License | Parameters (B) | Active (B) | Min GPU RAM | Context size |
| --- | --- | --- | --- | --- | --- |
| [Weights](https://huggingface.co/mistralai/Voxtral-Small-24B-2507) | [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0.txt) | 24 | 24 | bf16: 54 GB, fp8: 27 GB, fp4: 14 GB | 32K |
