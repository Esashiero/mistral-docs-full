# Data redaction

Spans capture the input and output of each operation, including prompts, responses, and tool call arguments and results. This data can contain secrets or personally identifiable information (PII). To limit what leaves your environment, Mistral applies **client-side redaction**: spans are scrubbed on the machine that produces them, before they are exported to Mistral.

Redaction is **on by default** across Mistral products and SDKs. It is best-effort and based on regular expressions, so it removes the patterns it recognizes while keeping the structure of your spans intact. The one exception is when you run your own OpenTelemetry pipeline, where you opt in explicitly: see the **Custom (OTEL)** tab in [Configure redaction](#configure).

:::warning
Redaction is a safety net, not a guarantee. The default policy targets common secret and PII patterns, but it can miss free-form PII or secrets that do not match a known pattern. Do not rely on it as the only control for highly sensitive data.
:::

## How redaction works

Redaction runs at the OpenTelemetry exporter level, so it applies to every span regardless of how the span was created. Each span attribute is inspected and rewritten according to the active policy before the span is sent. The original, unredacted span never leaves the process.

Because it runs on the client, redaction adds no extra round trip and keeps sensitive data off the network entirely.

## Redaction policies

Every surface exposes the same three modes. The SDKs additionally let you supply your own policy.

| Mode               | What it does                                                                                                                                                                    | Trade-off                                                                                       |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| `default` (on)     | Content-oriented. Scans string values and redacts matched secrets and PII (API tokens, emails, card-like sequences, IPv4 addresses) while keeping attribute keys and structure. | Preserves most observability value. Best-effort, so it can miss patterns outside the known set. |
| `strict`           | Key-oriented. Redacts whole values for sensitive keys and all non-primitive values, then scans the remaining values for secret patterns.                                        | Very conservative. Erases most prompt and response content.                                     |
| `none`             | No redaction. Spans are exported as captured.                                                                                                                                   | Full fidelity. Use only in trusted environments.                                                |
| Custom (SDKs only) | Supply your own policy or a per-attribute callback that decides how each value is masked.                                                                                       | Full control. You own the logic.                                                                |

## Redaction by source

| Source                   | Default | Configurable                                                         |
| ------------------------ | ------- | -------------------------------------------------------------------- |
| Mistral SDK (Python)     | On      | Fully (including a custom callback policy)                           |
| Mistral SDK (TypeScript) | On      | Fully (including a custom callback policy)                           |
| Workflows                | On      | Yes on workers you run; hosted workers only in dedicated deployments |
| Vibe Work                | On      | Only in dedicated deployments                                        |
| Managed Agents           | On      | Fully (including a custom policy on the agent)                       |
| Custom (OTEL)            | Off     | Fully (including a custom callback policy)                           |

## Configure redaction

<ExplorerTabs id="configure-redaction">
  <ExplorerTab value="python" label="Mistral SDK (Python)">

Redaction is on by default in dedicated mode. Pass the `redaction` argument to change it:

```python
from mistralai.client import Mistral
from mistralai.extra.observability import (
    configure_telemetry,
    AttributeRedactionPolicy,
)

client = Mistral(api_key="your-api-key")

configure_telemetry(client)                                        # default policy
configure_telemetry(client, redaction=AttributeRedactionPolicy())  # strict, key-oriented
configure_telemetry(client, redaction=False)                       # disabled
configure_telemetry(                                               # custom per-attribute callback
    client,
    redaction=lambda key, value: None if "email" in key else value,
)
```

:::info
If you point the SDK at your own OpenTelemetry setup instead of letting it manage tracing, the SDK no longer owns the exporter and the `redaction` argument has no effect. Redact in your own pipeline instead (see the **Custom (OTEL)** tab).
:::

For more detail, see the [redaction section of the SDK README](https://github.com/mistralai/client-python#redaction) and the [observability examples](https://github.com/mistralai/client-python/tree/main/examples/mistral/observability).

  </ExplorerTab>
  <ExplorerTab value="typescript" label="Mistral SDK (TypeScript)">

Redaction is on by default in dedicated mode. Pass the `redaction` option to change it:

```typescript
import { Mistral } from "@mistralai/mistralai";
import {
  configureTelemetry,
  AttributeRedactionPolicy,
} from "@mistralai/mistralai/extra/observability";

const client = new Mistral({ apiKey: "your-api-key" });

await configureTelemetry(client); // default policy
await configureTelemetry(client, "dedicated", { redaction: new AttributeRedactionPolicy() }); // strict
await configureTelemetry(client, "dedicated", { redaction: false }); // disabled
await configureTelemetry(client, "dedicated", {
  // custom callback
  redaction: (key, value) => (key.includes("email") ? undefined : value),
});
```

:::info
If you point the SDK at your own OpenTelemetry setup instead of letting it manage tracing, the SDK no longer owns the exporter and the `redaction` option has no effect. Redact in your own pipeline instead (see the **Custom (OTEL)** tab).
:::

For more detail, see the [redaction section of the SDK README](https://github.com/mistralai/client-ts#redaction) and the [observability examples](https://github.com/mistralai/client-ts/tree/main/examples/src/observability).

  </ExplorerTab>
  <ExplorerTab value="workflows" label="Workflows">

Set the `OTEL_REDACTION` environment variable on the Workflows worker:

```bash
OTEL_REDACTION=default  # default | strict | none
```

Redaction applies to every span before OTLP export.

On workers you run yourself, set this variable directly. On Mistral-hosted workers the default policy is applied for you and is not configurable, except in dedicated deployments where the level is set for the whole deployment.

  </ExplorerTab>
  <ExplorerTab value="vibe-work" label="Vibe Work">

Vibe Work traces are redacted with the default policy before they leave Mistral's infrastructure. In Mistral's hosted service this is managed for you and is not configurable. In a dedicated deployment, the redaction level is set for the whole deployment.

  </ExplorerTab>
  <ExplorerTab value="managed-agents" label="Managed Agents">

Set the `AGENTS_SDK_STUDIO_TRACING_REDACTION` environment variable on the Agents SDK worker. A managed deploy doesn't read your shell, so set it with `ENV` in the Dockerfile:

```dockerfile
ENV AGENTS_SDK_STUDIO_TRACING_REDACTION=default  # default | strict | none
```

To keep prompt and completion content out of traces altogether, set `AGENTS_SDK_STUDIO_TRACING_INCLUDE_CONTENT=0`. Spans then carry timing, token counts, and status only.

To choose what your agent redacts, pass `redaction` to the agent instead. It takes a policy from `mistralai.agents.redaction`, a `(key, value)` function, or a list of them, applied in order, and replaces the environment variable:

```python
import re

from mistralai.agents import agents, redaction

TICKET_ID = re.compile(r"\bACME-\d+\b")


def drop_tool_results(key, value):
    return None if key == "gen_ai.tool.call.result" else value


agent = agents.Agent(
    model="mistral-large-4",
    redaction=[
        # The default patterns without card numbers and IP addresses, plus your own.
        redaction.RegexRedactionPolicy([*redaction.DEFAULT_TOKEN_PATTERNS, redaction.EMAIL_PATTERN, TICKET_ID]),
        drop_tool_results,  # return None to drop an attribute
    ],
)
```

A function receives messages, tool arguments, and tool results as dictionaries and lists. To rewrite the text inside them, wrap it in `redaction.CallbackRedactionPolicy(..., recursive=True)`. Pass `redaction=[]` to turn redaction off.

:::warning
**Keep policies fast and self-contained.** Policies run in the agent loop as each span is recorded. A slow policy blocks the turn, and one that reads files or calls a service can be refused, which drops the value.
:::

  </ExplorerTab>
  <ExplorerTab value="custom" label="Custom (OTEL)">

If you own the OpenTelemetry pipeline, redaction is not applied automatically. Wrap your span exporter with `RedactingSpanExporter` from the Mistral SDK to redact spans before they are exported:

```python
import os

from mistralai.extra.observability import RedactingSpanExporter, default_redaction_policy
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.trace.export import BatchSpanProcessor

exporter = OTLPSpanExporter(
    endpoint="https://api.mistral.ai/telemetry/v1/traces",
    headers={"Authorization": f"Bearer {os.environ['MISTRAL_API_KEY']}"},
)
processor = BatchSpanProcessor(RedactingSpanExporter(exporter, default_redaction_policy()))
```

The TypeScript SDK exposes the same `RedactingSpanExporter` from `@mistralai/mistralai/extra/observability`.

  </ExplorerTab>
</ExplorerTabs>

## FAQ

<Faq>
  <FaqItem question="Is redaction on by default?">
    Yes, everywhere Mistral controls the export pipeline: the SDKs in dedicated mode, Workflows,
    Vibe Work and Managed Agents. If you run your own OpenTelemetry pipeline, wrap your exporter
    with `RedactingSpanExporter` to enable it.
  </FaqItem>
  <FaqItem question="Does redaction guarantee no sensitive data is exported?">
    No. Redaction is best-effort and pattern-based. It removes what it recognizes while preserving
    observability value, but it can miss free-form PII or secrets that do not match a known pattern.
    Use `strict` mode or a custom policy for stronger guarantees, and apply additional controls to
    highly sensitive data.
  </FaqItem>
  <FaqItem question="Does redaction affect performance?">
    It runs at the exporter level, outside the request hot path, so the impact on your application
    is negligible.
  </FaqItem>
</Faq>
