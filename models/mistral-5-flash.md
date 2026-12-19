# Mistral 5 Flash

Source: /models/mistral-5-flash

> Mistral 5 Flash is an open-weight 422B (24B active) Mixture-of-Experts model jointly pretrained with NVIDIA through the Nemotron Coalition and post-trained by Mistral. Built for agentic and coding workloads, it combines frontier reasoning with high serving efficiency and a 1M-token context window.

## Overview

- **Version:** `v5.0`
- **Status:** Public Preview
- **License:** Mistral Ecosystem Open-Weight
- **API model IDs:** `mistral-5-flash`, `mistral-5-0-flash`
- **Aliases:** `mistral-5-flash`, `mistral-5-0-flash`
- **Released:** 2026-12-17
- **Context window:** 1M tokens
- **Max output tokens:** 256K tokens
- **Input modalities:** Text, Image
- **Output modalities:** Text, Reasoning
- **Links:** [Playground](https://console.mistral.ai/build/playground) · [Blog](https://mistral.ai/news/mistral-5) · [Hugging Face](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)

## Pricing

| Type | USD | EUR | Unit |
| --- | --- | --- | --- |
| Input | $0.21 | 0.1785€ | /M Tokens |
| Cached input | $0.025 | 0.0213€ | /M Tokens |
| Output | $0.6 | 0.51€ | /M Tokens |

## Features

- Chat Completions
- Function Calling
- Structured Outputs
- Agents & Conversations
- Built-In Tools (Connectors)
- Prefix
- Batching

## Weights

| Weights | License | Parameters (B) | Active (B) | Vision encoder (B) | Context size |
| --- | --- | --- | --- | --- | --- |
| [Weights](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview) | [Mistral Ecosystem Open Weight License](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md) | 422.1 | 24.1 | 1.6 | 1M |
