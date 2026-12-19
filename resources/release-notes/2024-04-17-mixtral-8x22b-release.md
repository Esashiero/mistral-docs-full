# Mixtral 8x22B available on the API

Source: /resources/release-notes/2024-04-17-mixtral-8x22b-release

> 2024-04-17 · What's new · Models, API

Mixtral 8x22B (`open-mixtral-8x22b`, also available as `open-mixtral-8x22b-2404`) is now available. Mixtral 8x22B is a sparse Mixture-of-Experts open model with 141B total parameters (39B active) and a 64k context window, offering strong multilingual, math, and coding performance. Check the [release blog](https://mistral.ai/news/mixtral-8x22b/) for benchmarks and details.

## API note

- When using function calling with `open-mixtral-8x22b`, `tool_call_id` must not be `null`.
