# Send traces

This page covers how to instrument each supported data source so it sends [OpenTelemetry](https://opentelemetry.io/) traces to Mistral. After traces are flowing, you can explore them in the [Trace Explorer](https://console.mistral.ai/observability/traces).

Sending traces requires only a valid Mistral API key: no feature flag or special role is needed. If an Org Admin disabled observability for the organization, Mistral rejects the traces.

The Mistral SDKs and Vibe Work send no traces until you enable tracing, as described in [Enable tracing](#enable-tracing). Workflows and Managed Agents send traces by default. To block traces for your whole organization, an Org Admin can [disable observability](#disable-observability).

## Coverage by integration

| Integration | Enablement | LLM calls | Tool calls | Agent spans |
|-------------|-----------|-----------|------------|-------------|
| Mistral SDK (Python) | Opt-in (`configure_telemetry`) | Yes | Manual, via `get_telemetry_tracer` | Yes |
| Mistral SDK (TypeScript) | Opt-in (`configureTelemetry`) | Yes | Manual, via `getTelemetryTracer` | Yes |
| Workflows | Automatic (on by default; `OTEL_ENABLED=false` turns it off) | Yes | Yes | N/A |
| Vibe Work | Opt-in (workspace toggle in the admin console) | Yes | Yes | Yes |
| Managed Agents | Automatic (on by default in the Agents SDK worker; `AGENTS_SDK_STUDIO_TRACING_ENABLED=0` turns it off) | Yes | Yes | Yes |

:::info
Every source above redacts spans client-side before export by default. See [Data redaction](./data-redaction) to review the policy or change what is masked.
:::

The following Mistral products don't send traces:

- Vibe Code CLI
- Vibe Code Web
- Studio Playground

## Enable tracing

Observability is in Public Preview and the SDK integration changes quickly. Keep the Mistral SDK up to date: the examples need at least `mistralai` 2.6.0 for Python and `@mistralai/mistralai` 2.6.1 for TypeScript.

<ExplorerTabs id="enable-tracing">
  <ExplorerTab value="python" label="Mistral SDK (Python)">

**Requirements:** Mistral Python SDK with the `telemetry` extra. The code examples require `mistralai[telemetry] >= 2.6.0`.

```bash
uv add "mistralai[telemetry]"
```

For more details, see the [SDK's observability README](https://github.com/mistralai/client-python#telemetry--observability) and [examples](https://github.com/mistralai/client-python/tree/main/examples/mistral/observability).

```python
from mistralai.client import Mistral
from mistralai.extra.observability import configure_telemetry

client = Mistral(api_key="your-api-key")
configure_telemetry(client)
```

After this call, the SDK creates a span for every API request. Chat, agent and conversation, FIM, embeddings, and OCR spans also carry the model, messages, and token counts.

**Add tool spans manually:**

Tool calls within your application aren't traced automatically. Use `get_telemetry_tracer` to add them:

```python
from mistralai.client import Mistral
from mistralai.extra.observability import configure_telemetry, get_telemetry_tracer

client = Mistral(api_key="your-api-key")
configure_telemetry(client)
tracer = get_telemetry_tracer(client, "my-agent")

with tracer.start_as_current_span("invoke_agent"):
    response = client.chat.complete(
        model="mistral-small-latest",
        messages=[{"role": "user", "content": "Search for recent news."}],
    )

    with tracer.start_as_current_span("execute_tool web_search") as tool_span:
        tool_span.set_attribute("gen_ai.operation.name", "execute_tool")
        tool_span.set_attribute("gen_ai.tool.name", "web_search")
        tool_span.set_attribute("gen_ai.tool.call.arguments", "recent news")
        # run your tool here
```

  </ExplorerTab>
  <ExplorerTab value="typescript" label="Mistral SDK (TypeScript)">

**Requirements:** `@mistralai/mistralai >= 2.6.1` and the OpenTelemetry packages it loads at runtime:

```bash
npm install @mistralai/mistralai @opentelemetry/api @opentelemetry/sdk-trace-base@^2.9.0 @opentelemetry/exporter-trace-otlp-http@^0.220.0 @opentelemetry/resources@^2.9.0
```

```typescript
import { Mistral } from "@mistralai/mistralai";
import { configureTelemetry, shutdownTelemetry } from "@mistralai/mistralai/extra/observability";

const client = new Mistral({ apiKey: "your-api-key" });
await configureTelemetry(client, "dedicated");
```

After this call, the SDK creates a span for every API request. Chat, agent and conversation, FIM, embeddings, and OCR spans also carry the model, messages, and token counts.

In a short-lived script, call `await shutdownTelemetry(client);` before the process exits. Otherwise the SDK drops the buffered spans.

**Add tool spans manually:**

Tool calls within your application aren't traced automatically. Use `getTelemetryTracer` to add them. In TypeScript, the tracer name is required:

```typescript
import { Mistral } from "@mistralai/mistralai";
import {
  configureTelemetry,
  getTelemetryTracer,
  shutdownTelemetry,
} from "@mistralai/mistralai/extra/observability";

const client = new Mistral({ apiKey: "your-api-key" });
await configureTelemetry(client, "dedicated");
const tracer = getTelemetryTracer(client, "my-agent");

await tracer.startActiveSpan("invoke_agent", async (agentSpan) => {
  await client.chat.complete({
    model: "mistral-small-latest",
    messages: [{ role: "user", content: "Search for recent news." }],
  });

  tracer.startActiveSpan("execute_tool web_search", (toolSpan) => {
    toolSpan.setAttribute("gen_ai.operation.name", "execute_tool");
    toolSpan.setAttribute("gen_ai.tool.name", "web_search");
    toolSpan.setAttribute("gen_ai.tool.call.arguments", "recent news");
    // run your tool here
    toolSpan.end();
  });

  agentSpan.end();
});

await shutdownTelemetry(client);
```

  </ExplorerTab>
  <ExplorerTab value="workflows" label="Workflows">

Workflow workers send traces by default: every workflow execution generates traces with no per-workflow configuration. To turn tracing off on a worker you run, set `OTEL_ENABLED=false` in its environment.

Workflow traces include every step: LLM calls, tool invocations, branching decisions, and retry attempts.

  </ExplorerTab>
  <ExplorerTab value="vibe-work" label="Vibe Work">

A Workspace Admin or Org Admin enables conversation tracing for Vibe Work per workspace. In the admin console, go to `Workspace > Settings` and turn on the **Conversations tracing** toggle.

:::warning
Traces include tool call arguments and results, which can contain sensitive data. These are redacted client-side by default; see [Data redaction](./data-redaction) to review or adjust the policy.
:::

  </ExplorerTab>
  <ExplorerTab value="managed-agents" label="Managed Agents">

Agents you run with the Agents SDK (`agents serve` or `agents deploy`) send traces to Studio by default. The worker exports agent turns, model calls, and tool calls, including prompt and completion content. No extra package or setting is needed.

To change this, set environment variables on the worker. A managed deploy builds your Dockerfile and doesn't read your shell, so set them with `ENV` in the Dockerfile:

```dockerfile
# Record spans without prompt and completion content.
ENV AGENTS_SDK_STUDIO_TRACING_INCLUDE_CONTENT=0
# Turn tracing off entirely.
ENV AGENTS_SDK_STUDIO_TRACING_ENABLED=0
```

An organization that disabled observability in Studio gets no traces, whatever the worker sets.

Each turn of a session produces one trace. See [Managed Agents traces](./explorer#managed-agents-traces) for the span structure and how to move between a trace and its session.

:::warning
Traces include prompts, completions, and tool call arguments and results, which can contain sensitive data. These are redacted client-side by default; see [Data redaction](./data-redaction) to review or adjust the policy.
:::

  </ExplorerTab>
  <ExplorerTab value="custom" label="Custom (OTEL)">

Any application instrumented with OpenTelemetry can send traces directly to Mistral's telemetry collector.

**Endpoint:** `https://api.mistral.ai/telemetry/v1/traces`

**Protocol:** OTLP/HTTP, with protobuf or JSON encoding

**Auth:** `Authorization: Bearer <MISTRAL_API_KEY>`

No feature flag is needed: any valid Mistral API key works. Follow the [OpenTelemetry GenAI semantic conventions](https://github.com/open-telemetry/semantic-conventions-genai) when naming spans and attributes.

  </ExplorerTab>
</ExplorerTabs>

## Disable observability for your organization

Org Admins can turn off observability for the entire organization. Use this if your organization doesn't want any trace data collected or explored.

To disable observability, open the [Observability page](https://admin.mistral.ai/studio/observability) in the admin console and turn off the **Enable Observability** toggle.

:::warning
When observability is disabled at the organization level, it applies to every workspace in the organization. Workspace-level settings, such as **Conversations tracing**, and any instrumentation you configured have no effect until an Org Admin turns the toggle back on.
:::

## Verify traces are arriving

After enabling instrumentation, make one or more requests through your application, then open the [Trace Explorer](https://console.mistral.ai/observability/traces) in Studio. Traces typically appear within a few seconds.

If you don't see any traces, check that:

1. Your organization is on the Enterprise tier, and an Org Admin hasn't [disabled observability for the organization](#disable-observability).
2. You called `configure_telemetry(client)` (or the TypeScript equivalent) before making any API calls.
3. Your workspace role is Org Admin, Workspace Admin, or Observability Viewer.

## FAQ

<Faq>
  <FaqItem question="Do I need to change my application code?">
  For the Mistral SDK, two lines are enough: install the telemetry extra and call `configure_telemetry(client)`. All subsequent SDK calls are traced automatically.
  </FaqItem>
  <FaqItem question="Are traces stored securely?">
  Traces are stored in Mistral's infrastructure and are only accessible to users with the appropriate role in your workspace. Data is retained for 30 days. For private cloud or on-premises deployments, the retention period is configurable.
  </FaqItem>
  <FaqItem question="Can I turn off observability completely?">
  Yes. An Org Admin can disable observability for the whole organization with the **Enable Observability** toggle on the [Observability page](https://admin.mistral.ai/studio/observability) in the admin console. See [Disable observability for your organization](#disable-observability).
  </FaqItem>
  <FaqItem question="Can I send traces from a non-Mistral LLM framework?">
  Yes. Any application that follows the OpenTelemetry GenAI semantic conventions can send traces to `https://api.mistral.ai/telemetry/v1/traces` using OTLP/HTTP and a valid Mistral API key.
  </FaqItem>
</Faq>
