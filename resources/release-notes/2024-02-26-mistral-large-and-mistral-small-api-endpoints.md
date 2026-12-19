# Mistral Large, Mistral Small, and updated API model endpoints

Source: /resources/release-notes/2024-02-26-mistral-large-and-mistral-small-api-endpoints

> 2024-02-26 · What's new · Models, API

We launched Mistral Large (`mistral-large-2402`), our flagship enterprise model with leading reasoning and chat performance, alongside an updated Mistral Small (`mistral-small-2402`) designed for high-efficiency workloads. Both models feature a 32k context window and are detailed in the [release announcement](https://mistral.ai/news/mistral-large).

At the same time, we renamed 3 existing model endpoints and introduced versioned `-latest` aliases to clarify model naming across open and commercial offerings.

## Endpoint changes

- `open-mistral-7b` (aka `mistral-tiny-2312`): renamed from `mistral-tiny`. The `mistral-tiny` endpoint will be deprecated in three months.
- `open-mixtral-8x7B` (aka `mistral-small-2312`): renamed from `mistral-small`. The `mistral-small` endpoint will be deprecated in three months.
- `mistral-small-latest` (aka `mistral-small-2402`): new enterprise small model for cost-efficient latency.
- `mistral-medium-latest` (aka `mistral-medium-2312`): previous `mistral-medium` dated and tagged as `mistral-medium-2312`. The `mistral-medium` endpoint will be deprecated in three months.
- `mistral-large-latest` (aka `mistral-large-2402`): our new flagship model with leading performance.
