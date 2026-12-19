# Encryption

Source: /studio/workflows/building-workflows/encryption

> Encrypt workflow inputs, activity I/O, and signal data with AES-GCM before they leave your worker, and rotate keys without downtime.

Encrypt all payloads (workflow inputs, activity I/O, signal data) before they leave your worker. The platform stores ciphertext, and only your workers can decrypt.

| Mode | Workflow input | Activity I/O | Stored in our database |
|------|----------------|---------------|------------------|
| Default | cleartext | cleartext | yes (cleartext) |
| Encryption | ciphertext | ciphertext | yes (ciphertext) |

> **Info:**
>
> Encryption can be combined with [payload offloading](/studio/workflows/building-workflows/payload-offloading) and [compression](/studio/workflows/building-workflows/compression). Payloads are compressed and offloaded before encryption runs last, so the orchestrator only ever sees an encrypted reference.

### Prerequisites

Install the encryption extra:

```bash
uv add "mistralai[workflow-payload-encryption]"
```

This pulls in `cryptography`, which the SDK uses for AES-GCM encryption.

### Generate a key

Generate a 256-bit AES-GCM key:

**Python**

```python
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

key = AESGCM.generate_key(bit_length=256)
print(key.hex())
```

Store the key in your secret manager. Anyone with this key can read your workflow data.

### Configure your workers

Two modes are available:

- `full`: encrypt every payload.
- `partial`: encrypt only fields typed as `EncryptedStrField`.

**Full encryption**

```bash
TEMPORAL_PAYLOAD_ENCRYPTION__MODE=full
TEMPORAL_PAYLOAD_ENCRYPTION__MAIN_KEY=<your_hex_key>
```

**Partial encryption**

```bash
TEMPORAL_PAYLOAD_ENCRYPTION__MODE=partial
TEMPORAL_PAYLOAD_ENCRYPTION__MAIN_KEY=<your_hex_key>
```

```python
from mistralai.extra.workflows.encoding import EncryptedStrField

class PIIPayload(BaseModel):
    user_id: str                  # cleartext
    ssn: EncryptedStrField        # encrypted
```

Encrypted payloads appear as `<encrypted>` in execution traces and the Studio UI.

#### Custom task events

Event payloads use `MODE` by default. `TEMPORAL_PAYLOAD_ENCRYPTION__CUSTOM_EVENT_MODE` overrides it for custom task events (`CUSTOM_TASK_*`) only. With `full` encryption, set it to `partial`. Readers without the key, such as Studio, can then read the fields of these events that aren't `EncryptedStrField`. Workflow payloads and the other events stay fully encrypted:

```bash
TEMPORAL_PAYLOAD_ENCRYPTION__MODE=full
TEMPORAL_PAYLOAD_ENCRYPTION__CUSTOM_EVENT_MODE=partial
TEMPORAL_PAYLOAD_ENCRYPTION__MAIN_KEY=<your_hex_key>
```

#### Failure messages

With `full` encryption, failure messages and stack traces are encrypted in the stored execution history too, and failure events carry only the error type, such as `ValueError`. Workflow code and clients holding the key still read the full message. Readers without the key, such as Studio, show "Encoded failure". Code that parses failure messages without the key must use the error type instead. Failures written by workers on Workflows SDK v3 releases before 3.17.0 stay readable.

This covers the stored execution history and failure events only. OTel spans and worker logs can still carry the same exception text in cleartext: see [What encryption does not cover](#what-encryption-does-not-cover).

#### What encryption doesn't cover

Encryption applies to payloads and to stored failure attributes. It does not apply to telemetry exported by your worker: OTel spans (exception messages, stack traces, and error status descriptions recorded on spans and span events), worker logs (including tracebacks logged with `exc_info`), and your worker's stdout can still contain exception messages and stack traces in cleartext with `full` mode.

To keep that telemetry free of exception text:

Set `OTEL_REDACTION=strict` on the worker, which redacts `exception.*` attributes and error messages on spans and span events, and replaces error status descriptions and log bodies. Refer to [Data redaction](/studio/observability/traces/data-redaction).
Or set `OTEL_ENABLED=false` to disable telemetry export entirely. Refer to [Workflows observability](/studio/workflows/observability).

> **Warning:**
>
> `OTEL_REDACTION=strict` doesn't redact console and stdout tracebacks. Check where your worker sends its stdout before relying on `full` encryption alone.

#### Platforms that require encryption

A platform can require a minimum encryption mode. A worker configured below it refuses to start with the error `worker_payload_encryption_required`, after logging the required mode and the `TEMPORAL_PAYLOAD_ENCRYPTION__*` settings to set. This check runs during configuration discovery, which is on by default. With configuration discovery disabled, the API refuses the worker's registration with [`WF_1104`](/studio/workflows/managing-workflows-in-production/error-codes#wf_1104) `403` instead. The API refuses to start an execution whose input is not encrypted as required, with [`WF_1303`](/studio/workflows/managing-workflows-in-production/error-codes#wf_1303).

### Key rotation

To rotate without downtime, follow these steps:

+ **Generate a new key** using the method shown earlier.
+ **Promote the new key** and keep the old one as a secondary so workers can still decrypt in-flight executions:

```bash
TEMPORAL_PAYLOAD_ENCRYPTION__MAIN_KEY=<new_key>
TEMPORAL_PAYLOAD_ENCRYPTION__SECONDARY_KEY=<old_key>
```

+ **Wait** for workflows started before the rotation to finish. The wait depends on your retention plus workflow duration (default is 30 days).
+ **Remove the old key** by unsetting `SECONDARY_KEY`.
