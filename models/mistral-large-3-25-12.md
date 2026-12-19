# Mistral Large 3

Source: /models/mistral-large-3-25-12

> Multimodal mixture-of-experts architecture; base and instruct releases.

> **Important:** This model is deprecated (2026-10-31). Use [Mistral Large 4](/llms/models/mistral-large-4-0/llms.txt) for new integrations.

## Overview

- **Version:** `v25.12`
- **Status:** Deprecated
- **License:** Apache 2.0
- **API model IDs:** `mistral-large-2512`
- **Aliases:** `mistral-large-3-25-12`, `mistral-large-2512`
- **Released:** 2025-12-02
- **Deprecated:** 2026-10-31
- **Retired:** 2027-04-30
- **Replacement:** [Mistral Large 4](/llms/models/mistral-large-4-0/llms.txt)
- **Context window:** 256K tokens
- **Input modalities:** Text, Image
- **Output modalities:** Text
- **Ratings:** Speed: 2/4, Performance: 4/4
- **Links:** [Playground](https://console.mistral.ai/build/playground) · [Blog](https://mistral.ai/news/mistral-3)

## Features

- Structured Outputs
- Function Calling
- Document QnA
- Prefix
- Chat Completions
- Batching
- Agents & Conversations
- Built-In Tools (Connectors)

## Weights

| Weights | License | Parameters (B) | Active (B) | Min GPU RAM | Context size |
| --- | --- | --- | --- | --- | --- |
| [Weights](https://huggingface.co/mistralai/Mistral-Large-3-675B-Instruct-2512) | [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0.txt) | 675 | 41 | bf16: 1800 GB, fp8: 900 GB, fp4: 450 GB, fp4 (16k): 360 GB | 256K |
