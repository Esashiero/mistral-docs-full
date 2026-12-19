# Function calling and JSON mode in the API

Source: /resources/release-notes/2024-02-26-function-calling-and-json-mode

> 2024-02-26 · What's new · API

We introduced two new structured generation capabilities on the Mistral API, initially available for Mistral Small and Mistral Large, enabling reliable integration with external tools and downstream parsers.

## New capabilities

- [Function calling](/inference/conversations/function-calling): connect Mistral Small and Mistral Large to external tools, APIs, and databases by letting the model emit structured tool call arguments.
- [JSON mode](/inference/conversations/structured-output/json-mode): enforce valid JSON outputs directly from Mistral Small and Mistral Large for predictable data extraction and application workflows.
