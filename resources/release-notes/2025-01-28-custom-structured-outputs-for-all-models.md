# Custom structured outputs available for all models

Source: /resources/release-notes/2025-01-28-custom-structured-outputs-for-all-models

> 2025-01-28 · What's new · API

We released [custom structured outputs](/inference/conversations/structured-output/custom) across all models on the Mistral API.

You can now pass a JSON Schema (or Pydantic / Zod definition via our SDKs) to guarantee that model responses strictly adhere to your exact schema, types, and required fields—going beyond basic JSON mode.
