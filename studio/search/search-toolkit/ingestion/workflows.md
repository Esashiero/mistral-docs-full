# Ingest with workflows

Source: /studio/search/search-toolkit/ingestion/workflows

> Run Search Toolkit ingestion as durable Mistral Workflows with per-stage retries and per-document failure reporting.

Run the same ingestion pipeline as a durable workflow in [Mistral Workflows](/studio/workflows) instead of in a single Python process. The `mistralai-workflows-plugins-search` package exposes the pipeline stages as workflow activities. A run survives worker restarts, resumes at the stage that failed, and records a bad document as a failure instead of restarting the whole run.

> **Info:**
>
> For production ingestion, workflows are the recommended default. Use the in-process `Pipeline` for local experiments and small corpora.

```bash
pip install mistralai-workflows-plugins-search
```

The plugin requires `mistralai-workflows` 4.x and `mistralai-search-toolkit` 0.3.1 or later.

### Workflow topology

```text
IngestDocumentsWorkflow
├── plan_batches          routes refs into batches — no document content
└── IngestBatchWorkflow   one child workflow per batch, homogeneous by mimetype
    ├── extract           references → documents
    ├── split             documents → chunks
    ├── process           chunk enrichers, summarisers, ...
    └── embed_and_index   embed (unbounded), then index (bounded)
```

`IngestDocumentsWorkflow` (`search-ingest-documents`) never touches document content. It routes your files through a registered [`RoutedPipeline`](/studio/search/search-toolkit/ingestion#route-files-by-type), cuts them into batches, and starts one `IngestBatchWorkflow` (`search-ingest-batch`) child per batch, in waves of `max_concurrent_batches`. Each child runs the `extract`, `split`, `process`, and `embed_and_index` stages as activities with independent retry boundaries, so a failure resumes at the stage that failed.

### Set up a worker

A `Pipeline` holds live clients and credentials, so it can't travel in a workflow payload. Register your pipelines and routers by name in the worker, and the activities resolve them from worker state:

```python
import asyncio

from mistralai.search.toolkit.clients.mistral import build_mistral_client
from mistralai.search.toolkit.document import Document
from mistralai.search.toolkit.embedding import (
    MODEL_1024_EMBEDDING,
    MistralEmbedder,
    MistralEmbeddingPreset,
)
from mistralai.search.toolkit.ingestion.extractors import (
    MistralAudioTranscriptionExtractor,
    MistralOCRExtractor,
)
from mistralai.search.toolkit.ingestion.loaders import FilesystemFileLoader
from mistralai.search.toolkit.ingestion.pipelines import Pipeline
from mistralai.search.toolkit.ingestion.pipelines.routed_pipeline import RoutedPipeline
from mistralai.search.toolkit.ingestion.text_splitters import CharacterTextSplitter
from mistralai.search.toolkit.mistral_search_index import MistralSearchIndexService
from mistralai.search.toolkit.mistral_search_index.schema import MistralSearchIndexCollectionSchema
from mistralai.workflows import run_worker
from mistralai.workflows.plugins.search import (
    IngestBatchWorkflow,
    IngestDocumentsWorkflow,
    pipeline_registry,
)

# The schema of the index you created.
SCHEMA = MistralSearchIndexCollectionSchema.from_document_type(
    collection_name="my_index",
    document_type=Document,
    embedding_model=MistralEmbeddingPreset.MISTRAL_EMBED_DIM_1024,
)

def build_pipelines() -> dict[str, Pipeline]:
    # Authenticates with MISTRAL_SA_TOKEN_PATH, or else MISTRAL_API_KEY.
    mistral_client = build_mistral_client()
    # Builds the store from the schema, without reading the index.
    # All pipelines in a router must target the same store.
    vector_store = MistralSearchIndexService(client=mistral_client).search_index_from_schema(SCHEMA)

    return {
        "ocr": Pipeline(
            loader=FilesystemFileLoader(),
            extractor=MistralOCRExtractor(client=mistral_client),
            text_splitter=CharacterTextSplitter(chunk_size=512),
            embedder=MistralEmbedder(client=mistral_client, model_name=MODEL_1024_EMBEDDING),
            stores=vector_store,
        ),
        "audio": Pipeline(
            loader=FilesystemFileLoader(),
            extractor=MistralAudioTranscriptionExtractor(client=mistral_client),
            text_splitter=CharacterTextSplitter(chunk_size=512),
            embedder=MistralEmbedder(client=mistral_client, model_name=MODEL_1024_EMBEDDING),
            stores=vector_store,
        ),
    }

async def main() -> None:
    pipelines = build_pipelines()

    # Every pipeline the router can return must also be registered by name,
    # otherwise plan_batches raises UnregisteredPipelineError.
    for protocol, pipeline in pipelines.items():
        pipeline_registry.register(protocol, pipeline)
    pipeline_registry.register_router("docs", RoutedPipeline(pipelines))

    await run_worker([IngestDocumentsWorkflow, IngestBatchWorkflow])

asyncio.run(main())
```

The router keys on the protocol, not the MIME type: in the worker example, `application/pdf` routes to the `ocr` pipeline and audio files route to the `audio` pipeline. See [Route files by type](/studio/search/search-toolkit/ingestion#route-files-by-type) for the full list of supported file types and protocols. The workflow reports a file whose protocol has no pipeline in the router as unroutable instead of raising an error — one unsupported file doesn't fail the whole run.

You can also address each registered pipeline directly by name: start `search-ingest-batch` with `"pipeline_name": "audio"` to ingest a batch of audio files without going through the router.

> **Info:**
>
> Each pipeline must target a single store, and every pipeline in a router must target the same store — registration raises otherwise. If your extractors or stores use a custom `Document` subclass, register it with `document_type_registry.register("<stable-id>", YourDocument)`. Choose an id you never change, or ingestion fails loudly rather than silently downgrading your fields.

`SCHEMA` declares the index the pipelines write to, as in [Declare a collection](/studio/search/search-toolkit/search-index/mistral-search-index#declare-a-collection). It must match the index on the server, which must exist before the first ingestion.

### Ingest into a Mistral Search Index as the user

A [Mistral Search Index](/studio/search/search-toolkit/search-index/mistral-search-index) only accepts calls made by a user, but a worker on a [managed deployment](/studio/deployments/managed/workflows/how-it-works#service-account-authentication) authenticates as its deployment's service account. To ingest into one from such a worker, set `SEARCH_PLUGIN_ON_BEHALF_OF=true` in the worker's environment. Both workflows then run [on behalf of](/studio/workflows/building-workflows/on-behalf-of) the user who starts them, which requires a [hardened deployment](/studio/deployments/self-hosted/hardened-workflows).

Every stage then sends that user's identity token, refreshed before it expires, with each Mistral API call the pipeline makes: the Mistral embedder, the OCR and audio transcription extractors, the `MistralChat` provider of the summary enrichers, and the Mistral Search Index. The whole ingestion acts as that user.

- **Build the pipeline's clients with `build_mistral_client()`** as in the worker example, or with `get_mistral_client()` from `mistralai.workflows.client`. Don't use `get_mistral_client(run_as=RunAs.DEPLOYMENT)`: it sends the worker's credentials on every request, so every call acts as the deployment again.
- **Build the store with `search_index_from_schema`** as in the worker example. The worker builds its pipelines at startup, before any user starts a run, and a service account can't read the index.
- **The user who starts an ingestion must be allowed to write to the index.** `plan_batches` reads the index UUID as that user at the start of every run, so a run whose user can't see the index fails there, before any batch starts.
- **Only a user can start an ingestion.** A schedule, or an API key that a service account owns, can't start an on-behalf-of workflow. See [Constraints](/studio/workflows/building-workflows/on-behalf-of#constraints).

A worker with a mounted service-account token (`MISTRAL_SA_TOKEN_PATH`), as on every managed deployment, logs a warning on its first run that ingests into a Mistral Search Index without on-behalf-of. A worker whose pipeline clients use a user's API key doesn't need on-behalf-of, and can ignore the warning.

### Start an ingestion

Start `search-ingest-documents` with a router name and document references. References carry a path, not file content:

```python
from mistralai.client import Mistral

client = Mistral(api_key="...")

execution = client.workflows.execute_workflow(
    workflow_identifier="search-ingest-documents",
    input={
        "router_name": "docs",
        "refs": [
            {"path": "/data/report.pdf", "name": "report.pdf"},
            {"path": "/data/notes.md", "name": "notes.md", "source_id": "notes-001"},
        ],
    },
    wait_for_result=True,
)
```

The result accounts for every document: `total_documents`, `indexed_documents`, `indexed_chunks`, and a `failures` list. Each failure names the document that didn't reach the index, with the stage and message that failed it.

### Tune throughput

`IngestionExecutionPolicy` travels from the parent workflow down to every activity, so throughput is a per-run input rather than a code change:

| Field                            | Default | Governs                                                                                                    |
| -------------------------------- | ------- | ---------------------------------------------------------------------------------------------------------- |
| `batch_size`                     | 30      | Documents per child workflow                                                                               |
| `max_concurrent_batches`         | 5       | Child workflows in flight per wave                                                                         |
| `extract_concurrency`            | 5       | Documents extracted at once — usually the optical character recognition (OCR) rate limit                                                   |
| `split_concurrency`              | 10      | Documents split at once                                                                                    |
| `process_concurrency`            | 10      | Documents through the processor chain at once                                                              |
| `index_concurrency`              | 5       | Documents indexed at once                                                                                  |
| `environmental_failure_fraction` | 0.5     | First-attempt recoverable failures (fraction of the batch) at which a stage escalates to an activity retry |

Pass it in the input, for example `"policy": {"batch_size": 10}`.

> **Warning:**
>
> Workflows caps the payload between activities at 2 MB, and a typical ingestion batch exceeds that. We recommend enabling [payload offloading](/studio/workflows/building-workflows/payload-offloading) for all ingestion workflows. If you can't enable it, lower `batch_size` to around 10.

### Error handling

Each stage retries an individual document with growing delays. The whole activity is also retried under a longer backoff when a large enough fraction of the batch fails its first attempt (`environmental_failure_fraction`). The run records a document that still fails in `failures`, along with its attempt count.

Exceptions raised by your own code can declare `is_retryable = False` to become a per-document failure immediately. The workflow treats an error without the attribute as retryable.

### Timeouts

Stage and workflow timeouts are deployment knobs read from the environment at worker startup — changing one takes a worker restart:

| Variable                                        | Default | Applies to                |
| ----------------------------------------------- | ------- | ------------------------- |
| `SEARCH_PLUGIN_EXTRACT_TIMEOUT_MINUTES`         | 30      | `extract`                 |
| `SEARCH_PLUGIN_SPLIT_TIMEOUT_MINUTES`           | 10      | `split`                   |
| `SEARCH_PLUGIN_PROCESS_TIMEOUT_MINUTES`         | 30      | `process`                 |
| `SEARCH_PLUGIN_EMBED_AND_INDEX_TIMEOUT_MINUTES` | 30      | `embed_and_index`         |
| `SEARCH_PLUGIN_PLAN_BATCHES_TIMEOUT_MINUTES`    | 5       | `plan_batches`            |
| `SEARCH_PLUGIN_CORPUS_EXECUTION_TIMEOUT_HOURS`  | 12      | `IngestDocumentsWorkflow` |

If you raise `batch_size`, raise the stage timeouts with it — the two aren't linked automatically.
