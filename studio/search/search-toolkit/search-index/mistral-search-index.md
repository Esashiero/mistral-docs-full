# Mistral Search Index

Source: /studio/search/search-toolkit/search-index/mistral-search-index

> Store and search your Search Toolkit chunks in a Mistral Search Index, with no database to operate.

Use [Search Index](/studio/search/search-index), the search storage hosted by Mistral, to store and search the chunks of your Search Toolkit pipelines. `MistralSearchIndex` implements `VectorStoreIndex`, `NavigableIndex`, and `RetrievableIndex`, so it uses the same pipeline interfaces as the Vespa and Postgres backends. You don't provision or operate a database: the index lives in your Mistral workspace.

The client ships with the core package and doesn't need an optional extra:

```bash
uv add mistralai-search-toolkit
```

> **Note:**
>
> Search Index is in public preview. Its API, behavior, and tooling can change during the preview, and an update can require changes to your code.

### How it works

Three objects make up the client, all in `mistralai.search.toolkit.mistral_search_index`:

- **`MistralSearchIndexCollectionSchema`**: declares the index name, the embedding model, and the custom fields derived from your `Document` subclass.
- **`MistralSearchIndexService`**: manages the index lifecycle (`create_index`, `update_index`, `delete_index`, `get_index_info`, `index_exists`) and resolves an existing index to a store with `get_search_index`, or builds one from your schema with `search_index_from_schema`.
- **`MistralSearchIndex`**: indexes, deletes, searches, retrieves, and navigates documents. Pass it to `Pipeline(stores=...)` for ingestion, and query it with `search` and `retrieve`.

The server is the source of truth: `get_search_index` reads the schema and embedding model from the index, so a process that only queries doesn't need the schema declaration. Don't construct `MistralSearchIndex` yourself. Get it from `get_search_index` instead, so that it matches the index on the server.

If the process can't read the index when it builds the store, call `search_index_from_schema(schema)` instead. It builds the store from your `MistralSearchIndexCollectionSchema` without a server call, so the schema must match the index on the server: a mismatch shows up as rejected documents or failed searches, not when you build the store. On such a store, `index_uuid` is `None` until you call `await store.read_uuid(context)`, which reads the index UUID from the server on every call, with the context's headers.

### Authentication

`MistralSearchIndexService()` builds a `Mistral` client from the `MISTRAL_SA_TOKEN_PATH` environment variable, a service-account token file as a [workload identity](/admin/identity-access/workload-identity#deploy-the-worker) worker mounts, or else from `MISTRAL_API_KEY`, and raises `RuntimeError` if neither is set. To call an API endpoint other than `https://api.mistral.ai`, set `MISTRAL_API_URL`. To reuse a client that you already configured, pass it in:

```python
from mistralai.client import Mistral
from mistralai.search.toolkit.mistral_search_index import MistralSearchIndexService

service = MistralSearchIndexService(client=Mistral(api_key="..."))
```

To create an index, you need the workspace `create_search_indexes` permission. For the permission model, see [Create an index](/studio/search/search-index/basic-operations#create-an-index).

#### Per-request headers

Every `MistralSearchIndex` call and every `MistralSearchIndexService` method that calls the server sends the [per-request Mistral API headers](/studio/search/search-toolkit#per-request-mistral-api-headers) of its context. `MistralSearchIndex` methods take the context as their `context` argument, and the service methods as a `context` keyword argument: an `IngestContext` for `create_index`, `update_index`, and `delete_index`, and a `RetrievalContext` for `get_index_info`, `index_exists`, and `get_search_index`. Without a context, the request carries only the client's headers.

### Declare a collection

Derive the schema from your document type with `from_document_type`. As with the other backends, `embedding_model` takes an `EmbeddingModel` or a `MistralEmbeddingPreset`, described in [Embedding model](/studio/search/search-toolkit/concepts/embedding-model):

```python
from typing import Annotated, Sequence

from mistralai.search.toolkit.document import Document, DocumentChunk
from mistralai.search.toolkit.embedding import MistralEmbeddingPreset
from mistralai.search.toolkit.mistral_search_index.schema import (
    MistralSearchIndexCollectionSchema,
    MistralSearchIndexField,
    MistralSearchIndexFieldType,
)

class ReportChunk(DocumentChunk):
    page: Annotated[int | None, MistralSearchIndexField(indexed=True)] = None

class ReportDocument(Document):
    title: str
    category: Annotated[str, MistralSearchIndexField(type=MistralSearchIndexFieldType.KEYWORD, indexed=True)]
    chunks: Sequence[ReportChunk] = []

SCHEMA = MistralSearchIndexCollectionSchema.from_document_type(
    collection_name="reports",
    document_type=ReportDocument,
    embedding_model=MistralEmbeddingPreset.MISTRAL_EMBED_DIM_1024,
)
```

| Field | Type | Purpose |
|--------|------|---------|
| `collection_name` | `str` | Index name. It must start with a lowercase letter, contain only lowercase letters, digits, and single underscores, end with a letter or digit, and be at most 32 characters. Names are unique per workspace. |
| `document_type` | `type[Document]` | Your `Document` subclass. The fields that it and its chunk type add to the base models become typed fields on the index. |
| `embedding_model` | `EmbeddingModel \| MistralEmbeddingPreset` | Embedding model, which sets the dimensions, dtype, and distance metric. You can't change it after you create the index. |

#### Match the embedder to the index

The embedding model is fixed when you create the index. Every embedding that you send must come from the same model, with the same dimensions, both at ingestion and for queries that you embed yourself. If they don't match, the request fails. Pair the preset with the matching `MistralEmbedder` model:

| Preset | Dimensions | Embedder |
|--------|------------|----------|
| `MISTRAL_EMBED_DIM_128` | 128 | `MistralEmbedder()` (the default model) |
| `MISTRAL_EMBED_DIM_256` | 256 | `MistralEmbedder(model_name=MODEL_256_EMBEDDING)` |
| `MISTRAL_EMBED_DIM_1024` | 1024 | `MistralEmbedder(model_name=MODEL_1024_EMBEDDING)` |

The `MODEL_*_EMBEDDING` constants come from `mistralai.search.toolkit.embedding`. `MistralEmbedder()` without a model name uses the 128-dimension model, so pass `model_name` if the index uses another preset.

#### Custom fields

Every field that your `Document` or `DocumentChunk` subclass adds to the base model becomes a typed field on the index. Document fields describe a whole document, and chunk fields describe one passage. The toolkit handles the base fields (`source_id`, `content`, `chunks`, `metadata`, and the others).

The toolkit infers each field's type from its annotation:

| Annotation | Field type | Indexed by default |
|------------|------------|--------------------|
| `str` | `text` | yes |
| `StrEnum` | `keyword` | yes |
| `int` | `long` | no |
| `float` | `float` | no |
| `bool` | `bool` | no |
| `datetime` | `timestamp` | no |
| `list[T]` | `T[]` (`keyword[]` for a list of `StrEnum`) | no |
| `dict`, a Pydantic model | `json` | no |

A field is required unless its annotation allows `None`. `MistralSearchIndexField(type=..., indexed=..., required=..., default=..., ignore=...)` overrides any inferred value, and `ignore=True` keeps a field out of the index:

```python
from datetime import datetime
from enum import StrEnum

from mistralai.search.toolkit.mistral_search_index.schema import MistralSearchIndexField, MistralSearchIndexFieldType

class Category(StrEnum):
    BILLING = "billing"
    SHIPPING = "shipping"

class Article(Document):
    title: str                                                   # text, full-text searchable
    category: Category                                           # keyword, exact match
    sku: Annotated[str, MistralSearchIndexField(type=MistralSearchIndexFieldType.KEYWORD)]
    published_at: Annotated[datetime | None, MistralSearchIndexField(indexed=True)] = None
    internal_note: Annotated[str | None, MistralSearchIndexField(ignore=True)] = None
```

- **Use `keyword` for identifiers** such as SKUs, codes, or tags: a `str` defaults to `text`, which is tokenized for keyword search.
- **Unsupported types fail early.** A field whose type has no mapping raises `ValueError` when you build the schema. To fix it, add a `MistralSearchIndexField(type=...)` override or set `ignore=True`.
- **Required fields are checked locally.** Before each write, the schema checks that every required custom field is set, so a missing field fails before the request is sent.

For field naming rules and system fields, see [Custom fields](/studio/search/search-index/basic-operations#custom-fields). To filter on custom fields, see [Filters](/studio/search/search-toolkit/retrieval/filters).

### Manage the index

Create, update, and delete operations run asynchronously on the server. `create_index` returns while the index is still provisioning, so wait for it to be ready before you write to it:

```python
import asyncio

from mistralai.search.toolkit.mistral_search_index import MistralSearchIndexService
from mistralai.search.toolkit.mistral_search_index.models import MistralSearchIndexStatus

service = MistralSearchIndexService()

if not await service.index_exists("reports"):
    info = await service.create_index(SCHEMA)
    while info.status == MistralSearchIndexStatus.PROVISIONING:
        await asyncio.sleep(1)
        info = await service.get_index_info("reports")
    if info.status != MistralSearchIndexStatus.READY:
        raise RuntimeError(f"provisioning failed: {info.status_message}")

store = await service.get_search_index("reports")  # -> MistralSearchIndex
```

`update_index(schema)` pushes an expanded schema. Updates are additive: you can add optional fields or turn on `indexed`. To change anything else, recreate the index. `delete_index(name)` removes the index and all its documents.

### Indexing

Use the store in an ingestion pipeline:

```python
from mistralai.search.toolkit.embedding import MODEL_1024_EMBEDDING, MistralEmbedder
from mistralai.search.toolkit.ingestion.extractors import MistralOCRExtractor
from mistralai.search.toolkit.ingestion.loaders import FilesystemFileLoader
from mistralai.search.toolkit.ingestion.pipelines import Pipeline
from mistralai.search.toolkit.ingestion.text_splitters import MarkdownTextSplitter, MarkdownTextSplitterConfig

pipeline = Pipeline(
    loader=FilesystemFileLoader(),
    extractor=MistralOCRExtractor(),
    text_splitter=MarkdownTextSplitter(MarkdownTextSplitterConfig()),
    processors=[ReportEnricher()],  # your processor that sets title, category, and page
    embedder=MistralEmbedder(model_name=MODEL_1024_EMBEDDING),
    stores=store,
)
await pipeline.run(documents=["docs/report.pdf"])
```

The index doesn't compute embeddings at ingestion, so every chunk must carry one. Keep an embedder in the pipeline that uses the model of the index (`MISTRAL_EMBED_DIM_1024` in this example). If a `Pipeline` writes to a vector index without an embedder, it raises an error when you build it. The `source_id` of a document is its identity: indexing the same `source_id` again replaces the document and its chunks.

`index_document` raises `DocumentRejectedError`, a subclass of `IndexingError`, when the server rejects the document for a deterministic reason, such as a missing field or text that the index can't store. The message lists each failing field. The error isn't retryable: fix the data before you send the document again. A pipeline reports the document as failed and continues with the rest of the batch. `delete_document(doc_id)` takes the document ID, not the source ID, and raises `DocumentNotFoundError` if no document matches.

### Search

#### Vector and hybrid search

`search(VectorSearchQuery)` builds the retriever for you:

- With only an `embedding`, it runs a nearest-neighbor retriever.
- With both `query` and `embedding`, it fuses a keyword retriever and a nearest-neighbor retriever with reciprocal rank fusion.

```python
from mistralai.search.toolkit.search import VectorSearchQuery

results = await store.search(
    VectorSearchQuery(query="quarterly revenue", embedding=vec, top_k=10)
)
```

The query also honors `exclude_ids`, `exclude_source_ids`, and `approximate_options=ApproximateQueryOptions(max_candidates=...)`. Keyword matching runs on `content` only, and every result includes its custom fields. Because the keyword side is a `KeywordRetriever`, a `query` of more than 20 words, split on spaces and punctuation, raises a validation error before the request is sent.

#### Retrieve

For a full walkthrough, see [Retrieval](/studio/search/search-toolkit/retrieval). To filter on your fields, match keywords on a custom field, or tune the fusion, call `retrieve` with a retriever from `mistralai.search.toolkit.mistral_search_index.retriever`:

```python
from mistralai.search.toolkit.mistral_search_index.retriever import (
    In,
    KeywordRetriever,
    NearestNeighbourRetriever,
    RRFRetriever,
)

results = await store.retrieve(
    RRFRetriever(
        top_k=10,
        filter=In(field="category", values=["financial", "legal"]),
        retrievers=[
            KeywordRetriever(query="termination clauses", top_k=10),
            KeywordRetriever(query="termination clauses", field="title", top_k=10),
            NearestNeighbourRetriever(query="termination clauses", top_k=10),
        ],
        weights=[1.0, 2.0, 1.0],
    )
)
```

| Retriever | Purpose |
|-----------|---------|
| `NearestNeighbourRetriever` | Approximate nearest-neighbor search over the chunk embeddings. With a Mistral embedding model, pass `query`, and the server embeds it. With a custom model, pass `query_embedding`. |
| `KeywordRetriever` | Full-text match on `content`, or on another indexed `text` field through `field`. `operator` is `"or"` (default) or `"and"`. |
| `RRFRetriever` | Fuses the rankings of its child retrievers with reciprocal rank fusion. `weights` and `rank_constant` tune it, and its `filter` applies to every child. |

Every retriever takes a [`filter`](/studio/search/search-toolkit/retrieval/filters) built from `Equal`, `In`, `Range`, `Contains`, `And`, `Or`, and `Not`. The top-level `top_k` is capped at `100`. For the limits and score semantics, see [Query an index](/studio/search/search-index/basic-operations#query-an-index).

#### Navigation

`MistralSearchIndex` implements `NavigableIndex`: `navigate`, `read`, `grep`, and `get_chunk` walk a source document in reading order instead of by relevance. These methods are the primitives behind [Agentic Search](/studio/search/agentic-search). For each method and when to use it, see [Document navigation](/studio/search/search-toolkit/retrieval/document-navigation).

### Limitations

- **No partial updates.** `MistralSearchIndex` doesn't implement `PatchableIndex` or `VersionedIndex`. To change a document, index it again.
- **Status checks.** Document and query calls on an index that isn't `ready` fail. The service raises `IndexNotFoundError` when a lifecycle call targets an index that doesn't exist or that you can't access.

### See also
