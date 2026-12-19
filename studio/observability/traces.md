# Distributed tracing

Source: /studio/observability/traces

> Capture every request in your AI application as an OpenTelemetry trace, a tree of spans with inputs, outputs, latency, and token counts.

Every request in your AI application is captured as a **trace**: a tree of **spans** representing every step in the execution chain. Each span carries its input, output, latency, token counts, and status.

Traces are collected using [OpenTelemetry](https://opentelemetry.io/) and are supported across Mistral products and the Mistral SDK.

> **Info:**
>
> **Data retention:** traces are kept for **30 days**.

### In this section
