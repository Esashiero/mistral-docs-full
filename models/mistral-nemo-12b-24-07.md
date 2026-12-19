# Mistral NeMo

Source: /models/mistral-nemo-12b-24-07

> State-of-the-art Mistral model trained specifically for code tasks.

> **Important:** This model is deprecated (2026-05-22). Use [Ministral 3 (8B)](/llms/models/ministral-3-8b-25-12/llms.txt) for new integrations.

## Overview

- **Version:** `v24.07`
- **Status:** Deprecated
- **License:** Open
- **API model IDs:** `open-mistral-nemo-2407`, `open-mistral-nemo`
- **Aliases:** `mistral-nemo-12b-24-07`, `open-mistral-nemo-2407`, `open-mistral-nemo`
- **Released:** 2024-07-18
- **Deprecated:** 2026-05-22
- **Retired:** 2026-07-31
- **Replacement:** [Ministral 3 (8B)](/llms/models/ministral-3-8b-25-12/llms.txt)
- **Context window:** 128K tokens
- **Input modalities:** Text
- **Output modalities:** Text
- **Ratings:** Speed: 3/4, Performance: 2/4
- **Links:** [Blog](https://mistral.ai/news/mistral-nemo)

## Features

- Structured Outputs
- Function Calling
- Document QnA
- Prefix
- Chat Completions
- Batching

## Weights

| Weights | License | Parameters (B) | Active (B) | Min GPU RAM | Context size |
| --- | --- | --- | --- | --- | --- |
| [Instruct Weights](https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407) | [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0.txt) | 12 | 12 | bf16: 56 GB, fp8: 28 GB, fp4: 14 GB | 128K |
| [Base Weights](https://huggingface.co/mistralai/Mistral-Nemo-Base-2407) | [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0.txt) | 12 | 12 | bf16: 56 GB, fp8: 28 GB, fp4: 14 GB | 128K |
| [FP8 Instruct Weights](https://huggingface.co/mistralai/Mistral-Nemo-Instruct-FP8-2407) | [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0.txt) | 12 | 12 | bf16: 56 GB, fp8: 28 GB, fp4: 14 GB | 128K |
