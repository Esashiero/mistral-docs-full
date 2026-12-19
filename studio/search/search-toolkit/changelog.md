# Changelog

All notable changes to Search Toolkit are documented here.

0.2.0

## 0.2.0

**Breaking changes**

*   Search Toolkit now requires `mistralai>=3.6.0,<4`. Projects that pin `mistralai` 2.x must upgrade it before they adopt this release.
*   Postgres: `PostgresApp.collection()` and `collections` now return the `PostgresCollection` union, which includes the new keyword-only collections. Typed callers must narrow the type before they read `embedding_model` or `hnsw_*`.

**Improvements**

*   Added `SmartPowerPointExtractor`, which routes `.pptx` and `.ppt` files between a local _Office Open XML_ (_OOXML_) parser (`PptxXmlExtractor`) and [`MistralOCRExtractor`](https://docs.mistral.ai/studio/search/search-toolkit/ingestion/extractors#mistral-ocr-extractor)
    . It follows the same pattern as the [Smart PDF extractor](https://docs.mistral.ai/studio/search/search-toolkit/ingestion/extractors#smart-pdf-extractor)
    . `PptxXmlExtractor` keeps slide boundaries and doesn't need a rendering engine.
*   Postgres: added keyword-only collections, which rank by BM25 alone and have no embedding column. Declare them with `PostgresKeywordCollectionSchema`. `PostgresKeywordSearchIndex` serves them.
*   Postgres: `bm25_column=...` places a collection's BM25 index on a custom text column instead of `content`.
*   Postgres: added a public `keyword_rank(table, query)` that ranks a collection's rows inside your own SQL statement. Stores expose their `table`.
*   Postgres: added `PostgresCollectionWriter`, which replaces and deletes a collection's documents on an `AsyncConnection` you own, inside your transaction.

**Bugfixes**

*   Postgres: CHECK constraint and index names stay stable when a collection's table is built into a `MetaData` that defines a naming convention.

**Security**

*   Raised the minimum versions of dependencies to address Dependabot alerts, including `pypdf>=6.21.4`.

0.1.0

## 0.1.0

**Breaking changes**

_Mistral Search Index_

*   The managed index backend is renamed to **[Mistral Search Index](https://docs.mistral.ai/studio/search/search-toolkit/search-index/mistral-search-index)
    **. The module `mistralai.search.toolkit.managed_index` becomes `mistralai.search.toolkit.mistral_search_index`, and `ManagedIndex`, `ManagedIndexService`, and `ManagedIndexInfo` become `MistralSearchIndex`, `MistralSearchIndexService`, and `MistralSearchIndexInfo`. The previous names have no deprecated aliases.
*   The backend calls `/v1/context/search-indexes` instead of `/v1/rag/managed_indexes`. In the `mistralai` SDK, the endpoints move from `client.beta.rag.managed_indexes` to `client.beta.context.search_indexes`.
*   The `top_k` of a Mistral Search Index query is capped at `100` by the server, even though the toolkit's `MAX_TOP_K` is now `1000`.

_Embedding_

*   [`MistralEmbedder`](https://docs.mistral.ai/studio/search/search-toolkit/ingestion/embedders#mistral-embedder)
     sets `max_concurrency` to `10` by default instead of leaving it unbounded. To restore the previous behavior, pass `max_concurrency=None`.

_Retrievers and filters_

*   Each backend now defines its own retriever and filter types. Import `KeywordRetriever`, `NearestNeighbourRetriever`, `RRFRetriever`, and the filters from the backend's own module, such as `mistralai.search.toolkit.mistral_search_index.retriever` or `mistralai.search.toolkit.plugins.postgres.retriever`. `mistralai.search.toolkit.search.retriever` now holds only the generic base classes (`CoreKeywordRetriever`, `CoreNearestNeighbourRetriever`, `CoreRRFRetriever`). `RetrievableIndex` is generic over the retriever union that the backend accepts.
*   Retriever models are frozen.
*   `KeywordRetriever` takes an `operator` of `"or"` (default) or `"and"`. Keyword queries previously required every term to match. They now match any term unless you pass `operator="and"`.

**Improvements**

*   A [`VectorSearchQuery`](https://docs.mistral.ai/studio/search/search-toolkit/retrieval)
     can carry a `filter` on chunk columns or on paths in the chunk metadata. The filter applies as part of the search, so `top_k` only counts matching chunks.
*   Postgres: `PostgresStoreIndex` implements `RetrievableIndex`, so it takes the retriever query DSL through `retrieve(...)`. `PostgresSearchQuery` is deprecated in favor of `retrieve(RRFRetriever(...))`. See [Hybrid search](https://docs.mistral.ai/studio/search/search-toolkit/search-index/postgres#search)
    .
*   Raised the toolkit's `MAX_TOP_K` from `100` to `1000`, for backends that accept it. A Mistral Search Index query stays capped at `100`.
*   `MistralChat.parse_chat` returns typed answers from GLM (`zai-glm-*`) models and from models that reply with a thinking chunk.
*   Added the `TABLE` chunk type. Structured-output parse errors now name their cause.
*   `sanitize_text` normalizes Unicode space separators, such as the non-breaking space, so they no longer break keyword search.

**Bugfixes**

*   Mistral Search Index: a document that the index rejects raises `DocumentRejectedError`, which isn't retryable, instead of failing the whole ingestion batch.
*   Mistral Search Index: ingestion fails with `IndexingError` when the response doesn't report every submitted document, instead of reporting a dropped document as indexed.
*   Postgres: the plugin runs against `pg_textsearch` 1.5 and logs a warning when the server runs an earlier version. See [pg\_textsearch versions](https://docs.mistral.ai/studio/search/search-toolkit/search-index/postgres#notes)
    .

0.0.14

## 0.0.14

**Breaking changes**

_Embedding model defaults and types_

*   The default [`VectorDType`](https://docs.mistral.ai/studio/search/search-toolkit/concepts/embedding-model#vector-config)
     on [`MistralEmbeddingModel`](https://docs.mistral.ai/studio/search/search-toolkit/concepts/embedding-model)
    , `CustomEmbeddingModel`, and `MistralEmbeddingPreset` switched from `FLOAT32` to `FLOAT16`, matching the storage-efficient default of the `halfvec` convention used by the Postgres plugin. Existing deployed Vespa apps that relied on the float32 default are pinned to `FLOAT32` to preserve their behavior; new apps, cookbooks, and plugin preset resolution adopt `FLOAT16`.
*   [`MistralEmbeddingModel`](https://docs.mistral.ai/studio/search/search-toolkit/concepts/embedding-model)
     and `CustomEmbeddingModel` dimensions are now capped at `4096`, enforced at the model rather than by each consumer that interpolates the value into pgvector DDL. Values above `4096` raise at construction.
*   Added `EmbeddingModelType` (`MISTRAL` / `CUSTOM`) as the `StrEnum` discriminator for the `EmbeddingModel` union, so downstream consumers reference the union variant without a local duplicate.

_Index protocols_

*   The three index base classes `StoreIndex`, `KeywordStoreIndex`, and `VectorStoreIndex` are now `@runtime_checkable` Protocols, matching the style of `NavigableIndex`, `VersionedIndex`, and `PatchableIndex`. Any structurally-conforming class is accepted, not just explicit subclasses. `VectorStoreIndex` gained an `embedding_model: EmbeddingModel` attribute as the structural marker that distinguishes vector stores from keyword stores under `isinstance` checks; on `VespaSearchIndex` and `PostgresStoreIndex` the read-only `@property` became a writeable instance attribute sourced from the same place.

**Improvements**

*   [`PyMuPDFExtractor`](https://docs.mistral.ai/studio/search/search-toolkit/ingestion/extractors)
     gained an opt-in `extract_tables=True` that renders detected tables as markdown, so a corpus with ruled financial tables keeps them without moving to OCR. Tables are appended to (not substituted into) the page text, and detection failures fall back to plain text for that page. Off by default.
*   Classified ingestion errors for retryability: deterministic input failures are now terminal instead of being retried, and provider 4xx no longer exhausts the batch retry budget. New terminal exceptions `UnsupportedContentError`, `MissingDependencyError`, and `HtmlConversionError` declare `is_retryable = False`; `OcrProviderException` reads `status_code` from its cause and treats 4xx as terminal (429 and 5xx remain retryable). Bare `ValueError` exceptions raised for unsupported content in the mimetype registry, email attachment, legacy office, and Mistral OCR paths now surface as `UnsupportedContentError`.
*   [`Pipeline.run`](https://docs.mistral.ai/studio/search/search-toolkit/ingestion#pipeline)
     accepts `Sequence` and `Iterator` inputs (lists, tuples, generators), not only lists.
*   `RoutedPipeline` exposes a read-only `pipelines` property returning a `MappingProxyType` over its protocol-to-pipeline dict, so callers can inspect routed pipelines without reaching into private state.
*   Vespa: the ANN candidate count is configurable. `max_candidates` forwards to the Vespa `targetHits` on the document-per-chunk query builder; unset preserves the existing `1000` default, and explicit values pass through unclamped. See [Manage ranking](https://docs.mistral.ai/studio/search/search-toolkit/search-index/vespa/query-profiles)
    .
*   Vespa: [`VespaSearchIndex`](https://docs.mistral.ai/studio/search/search-toolkit/search-index/vespa/anatomy)
     exposes a public async `aclose` so callers can close the index without touching the private client.
*   [`MistralEmbedder`](https://docs.mistral.ai/studio/search/search-toolkit/ingestion/embedders#mistral-embedder)
     skips tokenizer instantiation on the query path and caches the tokenizer process-wide via `lru_cache`, reducing query latency and per-instance cold-start cost. The ingestion (queued) path is unchanged.
*   The Postgres plugin is installable as an extra: `mistralai-search-toolkit[postgres]`, and included in the `all` extra. See the [Postgres](https://docs.mistral.ai/studio/search/search-toolkit/search-index/postgres)
     page.
*   `FilesystemStorage.list_objects(prefix=...)` lists under a prefix without scanning the whole store, turning a previously quadratic per-container listing into a flat-cost operation.
*   A typed `EmbeddingSizeMismatchError` (an `EmbeddingException`) carries `expected` / `actual` widths and the offending `chunk_id`. Both Vespa indexes validate each chunk's embedding width against the schema's `embedding_dimensions` before any write, so a misconfigured feed fails fast: on the per-chunk index, it fails before the destructive delete-then-insert.

**Bugfixes**

*   [`EmailWithAttachmentsExtractor`](https://docs.mistral.ai/studio/search/search-toolkit/ingestion/extractors)
     filters oversized EML and MSG attachments out of the extracted list before recursive dispatch, bounding retained memory for the returned list, recursive extraction, and rendering.
*   The `register-index` path now sends `embedding_dimensions` instead of storing `NULL`, so the dimensions badge shows correctly. Existing indexes are repaired on their next registration; the Vespa plugin now requires `mistralai>=2.10.0,<3`.

0.0.13

## 0.0.13

**Breaking changes**

_Embedding model on the schema_

*   [`create_schema()`](https://docs.mistral.ai/studio/search/search-toolkit/search-index/vespa/migration-helpers#creating-schemas)
     and `create_default_schema()` now take `embedding_model` (an [`EmbeddingModel`](https://docs.mistral.ai/studio/search/search-toolkit/concepts/embedding-model)
     or [`MistralEmbeddingPreset`](https://docs.mistral.ai/studio/search/search-toolkit/concepts/embedding-model#presets)
    ) instead of `embedding_dimensions: int`. `embedding_dimensions` is deprecated (emits a `DeprecationWarning` and builds a `CustomEmbeddingModel(name="unknown")` under the hood); passing both raises `ValueError`.
*   `VespaSchemaDefinition.embedding_dimensions` is replaced by `embedding_model: EmbeddingModel`, threading the full model config (name, dimensions, dtype, distance metric) through the schema layer. [`VespaSearchIndex`](https://docs.mistral.ai/studio/search/search-toolkit/search-index/vespa/anatomy#schemas)
     now exposes an `embedding_model` property.

**Improvements**

*   Added a **[Postgres search backend](https://docs.mistral.ai/studio/search/search-toolkit/search-index/postgres)
    ** (`mistralai-search-toolkit-plugins-postgres`) as a second index alongside Vespa. `PostgresStoreIndex` implements [`VectorStoreIndex`](https://docs.mistral.ai/studio/search/search-toolkit/search-index/custom-vector-stores)
     (dense and hybrid search), [`NavigableIndex`](https://docs.mistral.ai/studio/search/search-toolkit/search-index/custom-vector-stores#agentic-operations)
     (`navigate`/`read`/`grep`/`get_chunk`), and [`PatchableIndex`](https://docs.mistral.ai/studio/search/search-toolkit/search-index/custom-vector-stores#partial-updates)
     (partial updates). A `VectorSearchQuery` that carries both `query` and `embedding` runs BM25 (`pg_textsearch`) and HNSW (`pgvector`) retrieval fused by weighted reciprocal rank fusion; the new `PostgresSearchQuery` tunes `vector_weight` / `text_weight` / `rrf_k`. The `PostgresApp` mirrors the Vespa app's `get_search_index(config, collection)` shape, and collections are declared with `PostgresCollectionSchema(collection_name, document_type, embedding_model)`. Requires the `vector` and `pg_textsearch` extensions provisioned in the target database.
*   Added an [`EmbeddingModel`](https://docs.mistral.ai/studio/search/search-toolkit/concepts/embedding-model)
     abstraction (`embedding/models.py`) as the single source of truth for vector config: `MistralEmbeddingModel` and `CustomEmbeddingModel` (discriminated union via `EmbeddingModel`), the `MistralEmbeddingPreset` enum (`MISTRAL_EMBED_DIM_1024` / `MISTRAL_EMBED_DIM_256` / `MISTRAL_EMBED_DIM_128`) with `build_embedding_model()`, plus [`VectorDType`](https://docs.mistral.ai/studio/search/search-toolkit/concepts/embedding-model#vector-config)
     (`FLOAT32` / `FLOAT16`), `DistanceMetric` (`COSINE` / `INNER_PRODUCT` / `L2`), and a `VectorConfig` protocol.
*   [`SmartPDFExtractor`](https://docs.mistral.ai/studio/search/search-toolkit/ingestion/extractors#smart-pdf-extractor)
     and [`LegacyOfficeExtractor`](https://docs.mistral.ai/studio/search/search-toolkit/ingestion/extractors#legacy-office-extractor)
     now accept any [`DocumentExtractor`](https://docs.mistral.ai/studio/search/search-toolkit/ingestion/extractors#creating-custom-extractors)
     as an OCR delegate instead of requiring `MistralOCRExtractor`, so a deployment with no reachable Mistral API can supply its own engine.
*   Threaded `exclude_ids` through the retrieval layer: `QueryEngine.search(..., exclude_ids=...)` forwards to retrievers and onto the search query. `CachedQueryEngine`.search forwards it and bypasses the cache when exclusions are set.

**Bugfixes**

*   Updated `markdownify` from `>=0.14,<1` to `>=1.0.0,<2` and adapted the [custom converter](https://docs.mistral.ai/studio/search/search-toolkit/ingestion/extractors#html-extractor)
     to the 1.x API.

0.0.12

## 0.0.12

**Breaking changes**

_Checkpoint serialization_

*   A new `document/serialization.py` module introduces a `DocumentTypeRegistry` and stable type ids so that document classes can be round-tripped through an external service safely.

**Improvements**

*   Added `MistralClientConfig` and `build_mistral_client()` to centralize Mistral SDK client creation for whole pipelines.
*   Added [`SmartPDFExtractor`](https://docs.mistral.ai/studio/search/search-toolkit/ingestion/extractors#smart-pdf-extractor)
    , which chooses between PyMuPDF and Mistral OCR automatically for PDFs that already have a text layer.
*   Added `EmailWithAttachmentsExtractor`, which adds attachment text to the parent email's Markdown under an `## Attachments` section.
*   Improved error reporting for ingestion problems.

**Bugfixes**

*   Deterministic ingestion failures now fail faster.

**Chores**

*   Bumped `mistralai` to `>=2.9.1,<2.10`.
*   Bumped `dynaconf` from `>=3.2.11` to `>=3.3.4`.
*   Renamed the `mistralai.search.toolkit.embedders` module to `mistralai.search.toolkit.embedding`. A backward-compatible `embedders` shim re-exports public symbols and emits a `DeprecationWarning`. See the [Embedders](https://docs.mistral.ai/studio/search/search-toolkit/ingestion/embedders)
     page.

0.0.11

## 0.0.11

**Improvements**

*   For ingestion, made extraction checkpoints (saving snapshots between stages, for faster retrying) a backend-agnostic capability. [`Pipeline(checkpoint_store=...)`](https://docs.mistral.ai/studio/search/search-toolkit/ingestion#pipeline)
     accepts any `ObjectStorage` backend and saves checkpoints between the ingestion stages; `run_file(..., checkpoint_key=...)` loads and saves the extraction result so retries and re-ingestion skip re-extraction.
*   Introduced a `DocumentProcessor` protocol for ingestion, unifying [`TextSplitter`](https://docs.mistral.ai/studio/search/search-toolkit/ingestion/splitters)
    , [`Embedder`](https://docs.mistral.ai/studio/search/search-toolkit/ingestion/embedders)
    , and [`ChunkEnricher`](https://docs.mistral.ai/studio/search/search-toolkit/ingestion/enrichers)
    .
*   Added map-reduce summarization for long documents: `SummarizeRequestConfig` with `overflow_strategy: OverflowStrategy.MAP_REDUCE` can split a document, summarize the different parts, and merge them into a final summary. See the [Summary Enricher](https://docs.mistral.ai/studio/search/search-toolkit/ingestion/enrichers#summary-enricher)
    .
*   Added [OCR v4](https://docs.mistral.ai/studio/search/search-toolkit/ingestion/extractors#mistral-ocr-extractor)
     features: inline markdown table embedding in page chunks, per-chunk confidence scores, and basic bounding-box support.
*   Added a [`PatchableIndex`](https://docs.mistral.ai/studio/search/search-toolkit/search-index/custom-vector-stores#partial-updates)
     capability with `patch_chunk` and `patch_document` for partial updates on `DOCUMENT_PER_CHUNK` indices, avoiding a full re-index when only metadata changes.
*   Added `get_chunk(chunk_id)` to the [`NavigableIndex`](https://docs.mistral.ai/studio/search/search-toolkit/search-index/custom-vector-stores#agentic-operations)
     protocol.
*   Vespa: added `set_default_ranking_weights()` to bake default ranking-feature weights into a schema and its default query profile. See [Manage ranking](https://docs.mistral.ai/studio/search/search-toolkit/search-index/vespa/query-profiles)
    .
*   Vespa: added a phase-1 vector `closeness` ranking function for embedding fields, putting vector relevance into candidate selection. See [Ranking profiles](https://docs.mistral.ai/studio/search/search-toolkit/search-index/vespa/anatomy#ranking-profiles)
    .
*   Vespa: [`BoolField`](https://docs.mistral.ai/studio/search/search-toolkit/search-index/vespa/anatomy#fields)
     gained a `fast_search` option.

**Bugfixes**

*   Sanitize illegal Unicode code points (lone surrogates) from extracted content.

**Chores**
0.0.10

## 0.0.10

**Improvements**

*   Added embeddings batch API support for ingestion: [`MistralEmbedder`](https://docs.mistral.ai/studio/search/search-toolkit/ingestion/embedders#mistral-embedder)
    .`run_batch_embedding_job()` can be used to lower embedding costs for large ingestion jobs.
*   Added header-aware token-budgeted chunking for ingestion: new `ParagraphTokenTextSplitter` and `MarkdownTokenTextSplitter` splitters. See the [Text splitters](https://docs.mistral.ai/studio/search/search-toolkit/ingestion/splitters)
     page.
*   Added a [`NavigableIndex`](https://docs.mistral.ai/studio/search/search-toolkit/search-index/custom-vector-stores#agentic-operations)
     protocol with `navigate`, `read`, and `grep` methods for positional chunk navigation on `DOCUMENT_PER_CHUNK` indices.
*   Vespa: added YQL search on `DocumentPerChunkSearchIndex` via `VespaSearchQuery`, with ranking tuning and chunk-id exclusion (`exclude_ids`). See [Manage ranking](https://docs.mistral.ai/studio/search/search-toolkit/search-index/vespa/query-profiles)
    .

**Bugfixes**

*   Fixed [`TokenTextSplitter`](https://docs.mistral.ai/studio/search/search-toolkit/ingestion/splitters#token-text-splitter)
     reporting wrong offsets for repeated content.

**Chores**

*   Relaxed the toolkit `mistralai` constraint to `>=2.5.0,<2.7`.

0.0.9

## 0.0.9

**Breaking changes**

_Document model_

Search Toolkit now uses a unified document model built around `Document` and `DocumentChunk`, with a deterministic identity derived from a `source_id` and a `locator`. See the [Document model](https://docs.mistral.ai/studio/search/search-toolkit/concepts/document-model)
 page for full details.

*   Extractors now produce `DocumentChunk` objects directly; the separate _page_ representation has been removed.
*   `Document.id` and `DocumentChunk.id` are now computed deterministically from `source_id` (plus `locator` for chunks), making indexing idempotent. The explicit `id` field on `File` and `document_id` on `DocumentChunk` have been removed.
*   Added `source_id`, `locator`, `parent_ref`, and `chunk_type` as first-class fields, along with typed, extensible metadata models. The same identity contract is mirrored on `SearchResultChunk`.

_Vespa indexing model_

Vespa now indexes one chunk per document via the new `DOCUMENT_PER_CHUNK` indexing mode, which becomes the recommended model. The previous single-document model is deprecated.

*   Added the `DOCUMENT_PER_CHUNK` indexing mode, including default fields, ranking profiles, and the full write, delete, and search paths. See [Anatomy of a Vespa application](https://docs.mistral.ai/studio/search/search-toolkit/search-index/vespa/anatomy#schemas)
    .
*   Added an `IndexingMode` to the schema definition with deprecation hooks for migrating existing schemas.
*   The index API is split into a base `VespaSearchIndex` and a dedicated `SingleDocumentSearchIndex`; the single-document model is deprecated in favor of `DOCUMENT_PER_CHUNK`.
*   The schema `id_field` is deprecated and is no longer allowed for `DOCUMENT_PER_CHUNK` indexes.

_Other_

*   Renamed the `indices` module to `search`. Update imports accordingly.

**Improvements**

*   Added blob-storage `FileLoader` implementations for S3, Azure, and GCS, plus a `storage-s3` extra. See the [File loaders](https://docs.mistral.ai/studio/search/search-toolkit/ingestion/loaders)
     page.
*   Added OCR model literals and constants.
*   Vespa: extracted a dedicated `VespaClient` with improved error handling.
*   Vespa: added a backend-agnostic services definition, topology v2, and a translator, with automatic v2 topology generation for single-node Docker deployments.
*   Vespa: added Vespa-to-Vespa copy and index-to-streaming migration workflows.
*   Vespa: emit a metrics consumer in `services.xml`.
*   Vespa: warn when rank2 features are configured without rank1, and when ranking weights default to 0.

**Security**

*   Updated `langchain-core` to `~=1.4`.

**Bugfixes**

*   Vespa: rank by cosine similarity instead of euclidean distance.
*   Vespa: fix retrieval of the document count.
*   Vespa: thread `distribute_across_groups` into `load_topology_file`.
*   Vespa CLI: lazy-import index registration SDK models.
*   Treat truncated LLM responses as retryable and enrich `LLMException` / `SummaryGenerationError` for structured logging.
*   [OCR extractor](https://docs.mistral.ai/studio/search/search-toolkit/ingestion/extractors#mistral-ocr-extractor)
    : use mimetype metadata for filetype detection.
*   Added `text/x-file` and `text/x-script.python` MIME types to the registry.

0.0.8

## 0.0.8

Initial release of Search Toolkit as a tech preview.
