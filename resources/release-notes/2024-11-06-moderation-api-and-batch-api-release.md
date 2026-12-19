# Moderation API and Batch API released

Source: /resources/release-notes/2024-11-06-moderation-api-and-batch-api-release

> 2024-11-06 · What's new · Models, API

We launched two new API services on La Plateforme to support content safety and high-volume asynchronous processing:

## New services

- **Moderation API** (`mistral-moderation-2411`): a dedicated classifier with an 8k context window that detects harmful text across multiple safety categories. Read the [Mistral Moderation blog post](https://mistral.ai/news/mistral-moderation).
- **Batch API**: submit large volumes of asynchronous inference requests at reduced cost, ideal for offline evaluations, bulk classification, and data pipelines.
