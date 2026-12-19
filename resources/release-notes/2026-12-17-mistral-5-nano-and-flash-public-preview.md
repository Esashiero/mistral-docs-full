# Mistral 5 Nano and Mistral 5 Flash in Public Preview

Source: /resources/release-notes/2026-12-17-mistral-5-nano-and-flash-public-preview

> 2026-12-17 · What's new · Major release, Models, API

*Public Preview · Mistral-Hosted & Open Weights*

Mistral 5 Nano and Mistral 5 Flash are available in Public Preview on the Mistral API and as open-weight releases. They are the first models jointly pretrained with NVIDIA through the Nemotron Coalition and post-trained by Mistral.

## Key capabilities

- **Mistral 5 Nano (**`mistral-5-nano` **/** `mistral-5-0-nano`**):** 95B total parameters (6.7B active) Mixture-of-Experts model built for high-volume, latency- and cost-sensitive reasoning and agentic workloads. Pricing: $0.105 / M input tokens ($0.0125 cached), $0.30 / M output tokens.
- **Mistral 5 Flash (**`mistral-5-flash` **/** `mistral-5-0-flash`**):** 422B total parameters (24.1B active) Mixture-of-Experts model built for agentic and coding workloads. Pricing: $0.21 / M input tokens ($0.025 cached), $0.60 / M output tokens.
- **Long context and multimodal input:** both models support text and image inputs, a 1M-token context window, and up to 256k output tokens, with function calling, structured outputs, batching, and connectors.
- **Open weights:** released under the Mistral Ecosystem Open Weight License on Hugging Face ([Mistral 5 Nano](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview), [Mistral 5 Flash](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)).

## Get started

Read the [Mistral 5 announcement](https://mistral.ai/news/mistral-5) and explore the [Mistral 5 Nano](/models/mistral-5-nano) and [Mistral 5 Flash](/models/mistral-5-flash) model pages.
