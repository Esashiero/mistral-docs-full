# Compression

Source: /studio/workflows/building-workflows/compression

> Compress workflow inputs, activity I/O, and signal data on your workers to cut network bytes and stay under the 2MB payload limit.

Compress all payloads (workflow inputs, activity I/O, signal data) before they leave your worker. The platform stores the compressed bytes, and your workers decompress them transparently on the way back in.

| Mode | Workflow input | Activity I/O |
|------|----------------|---------------|
| Default | uncompressed | uncompressed |
| Compression | compressed | compressed |

Compression reduces the bytes that cross the network and count against the **2MB limit** on workflow inputs, activity inputs, and activity outputs. A payload that compresses under 2MB no longer needs [payload offloading](/studio/workflows/building-workflows/payload-offloading), which removes the blob-storage round trip and its replay cost.

> **Info:**
>
> Compression composes with [encryption](/studio/workflows/building-workflows/encryption) and [payload offloading](/studio/workflows/building-workflows/payload-offloading). Each payload is compressed first, then offloaded if it is still above the offloading threshold, then encrypted. Decoding reverses that order automatically.

### Prerequisites

Install the compression extra:

```bash
uv add "mistralai[workflow-payload-compression]"
```

This pulls in `zstandard`, which the SDK uses for compression, and `msgpack`, which stores the algorithm settings next to the compressed bytes.

### How it works

A payload is compressed only when it is worth it:

- The payload size is at least `min_size_bytes` (default: 1MB).
- The compressed result is smaller than the original. If compression does not shrink the payload, the original bytes are sent instead.

When a payload is compressed, the SDK records the algorithm and level used with the compressed bytes. Decoding reads those settings from the payload itself, so a worker can decompress a payload even if its own configured level differs, or if compression is not configured at all. You never need to keep the encode-time and decode-time configuration in sync.

### Configuration

Compression requires configuration on **both the client and the worker** since payloads can be compressed when starting a workflow (client-side) and when passing data between activities (worker-side).

#### Worker configuration

Set these env vars on your workers. Providing the compression block enables the feature. There is no separate `ENABLED` flag. The default minimum size is 1MB and the default level is 3. Tune them with `TEMPORAL_PAYLOAD_COMPRESSION__MIN_SIZE_BYTES` and `TEMPORAL_PAYLOAD_COMPRESSION__ALGORITHM_CONFIG__LEVEL`. When you set `LEVEL`, also set `TEMPORAL_PAYLOAD_COMPRESSION__ALGORITHM_CONFIG__ALGORITHM=zstd`: a worker with `LEVEL` alone fails configuration validation. Workflows SDK v4 reads only these nested names: a bare `MIN_SIZE_BYTES` is ignored.

```bash
TEMPORAL_PAYLOAD_COMPRESSION__MIN_SIZE_BYTES=1048576             # 1MB (default)
TEMPORAL_PAYLOAD_COMPRESSION__ALGORITHM_CONFIG__ALGORITHM=zstd   # zstd (default)
TEMPORAL_PAYLOAD_COMPRESSION__ALGORITHM_CONFIG__LEVEL=3          # 1-22 (default: 3)
```

`level` accepts a zstd compression level from `1` to `22`. Higher levels compress more at the cost of more CPU time. Level 3 is a good default for most workloads.

#### Client configuration

When using the Mistral Python SDK to start workflows whose input may be large, configure compression on the client too. Call `configure_workflow_encoding` before starting a workflow:

**Python**

```python
import asyncio

from mistralai.client import Mistral
from mistralai.extra.workflows import (
    WorkflowEncodingConfig,
    configure_workflow_encoding,
)
from mistralai.extra.workflows.encoding import (
    PayloadCompressionConfig,
    ZstdCompressionConfig,
)

async def main():
    client = Mistral(api_key="your_api_key")

    await configure_workflow_encoding(
        WorkflowEncodingConfig(
            payload_compression=PayloadCompressionConfig(
                min_size_bytes=1024 * 1024,  # 1MB (default)
                algorithm_config=ZstdCompressionConfig(level=3),
            )
        ),
        client=client,
    )

    execution = client.workflows.execute_workflow(
        workflow_identifier="my-workflow",
        input={"large_data": "..."},  # Compressed if >= 1MB
    )
    print(execution)

if __name__ == "__main__":
    asyncio.run(main())
```

### Combining with offloading and encryption

Compression, offloading, and encryption are independent. Enable any combination. When more than one is active, the SDK applies them in a fixed order so payloads always round-trip correctly:

+ **Compress** the payload if it is above the compression threshold.
+ **Offload** the (now smaller) payload to blob storage if it is still above the offloading threshold.
+ **Encrypt** the result last.

Because compression runs first, it can pull a payload back under the 2MB limit and skip offloading entirely. This avoids the blob-storage upload and the replay-time download that offloading would otherwise require.

**Python**

```python
from mistralai.extra.workflows import WorkflowEncodingConfig
from mistralai.extra.workflows.encoding import (
    BlobStorageConfig,
    PayloadCompressionConfig,
    PayloadEncryptionConfig,
    PayloadEncryptionMode,
    PayloadOffloadingConfig,
)

config = WorkflowEncodingConfig(
    payload_compression=PayloadCompressionConfig(),
    payload_offloading=PayloadOffloadingConfig(
        storage_config=BlobStorageConfig(
            storage_provider="s3",
            bucket_name="workflow-payloads",
        ),
    ),
    payload_encryption=PayloadEncryptionConfig(
        mode=PayloadEncryptionMode.FULL,
        main_key="<your_hex_key>",
    ),
)
```
