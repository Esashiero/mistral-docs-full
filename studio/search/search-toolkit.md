# Search Toolkit

Source: /studio/search/search-toolkit

> Understand the Search Toolkit Python framework for ingestion, retrieval, and evaluation, its components, and how to install it.

Search Toolkit is a Python framework for building information retrieval (IR) systems. It provides components for ingestion, retrieval, and evaluation. It works across backends, and every component can be swapped.

LLMs aren't trained on your private data. To ground their answers in your documents, you need a retrieval pipeline that ingests, indexes, and searches your content. Search Toolkit provides the building blocks for that pipeline.

### Key features

#### Ingestion

[Ingestion](/studio/search/search-toolkit/ingestion) includes:

- **Multi-format extraction**: PDF, DOCX, and PPTX through Mistral OCR, HTML, spreadsheets, emails, plain text
- **File loading**: Load from the local filesystem, S3, Google Cloud Storage, or Azure Blob Storage, or implement custom loaders for any source
- **Flexible chunking**: Character, token, markdown-aware, or separator-based splitting
- **Enrichment**: Enrich documents and chunks with custom metadata or LLM-generated summaries
- **Indexing**: Index into a Mistral Search Index

#### Retrieval

[Retrieval](/studio/search/search-toolkit/retrieval) includes:

- **Search**: Vector or hybrid search on the index in one call
- **Custom retrieval**: With `retrieve`, combine vector and keyword retrievers, match custom fields, and weight the fusion
- **Filters**: Narrow `retrieve` results by category, date, source, or any custom field

### Architecture

**Ingestion** transforms raw documents into searchable chunks. A `FileLoader` reads raw bytes from a source, a `DocumentExtractor` converts them into a structured document, a `TextSplitter` divides it into chunks, optional `DocumentProcessor` stages (such as a `ChunkEnricher` or `SummaryEnricher`) add metadata, and an `Embedder` produces vectors for indexing into a Mistral Search Index.

**Retrieval** finds relevant chunks for a given query. The search index runs the query through one of two methods: `search` for a vector or hybrid search, or `retrieve` for a retrieval query that you compose yourself, with filters.

`Pipeline` orchestrates ingestion. You can swap every ingestion component: use the built-in implementations or bring your own.

#### Components

| Component | Built-in options |
|-----------|-----------------|
| **File loaders** | `FilesystemFileLoader`, `S3FileLoader`, `GCSFileLoader`, `AzureBlobFileLoader`, custom loaders |
| **Extractors** | `MistralOCRExtractor`, `SmartPDFExtractor`, `PlainTextExtractor`, `PyMuPDFExtractor`, `HTMLExtractor`, `SpreadsheetExtractor`, `StructuredSpreadsheetExtractor`, `EmailExtractor`, `EmailWithAttachmentsExtractor`, `NumbersExtractor`, `LegacyOfficeExtractor`, `MistralAudioTranscriptionExtractor` |
| **Text splitters** | `CharacterTextSplitter`, `TokenTextSplitter`, `MarkdownTextSplitter`, `ParagraphTokenTextSplitter`, `MarkdownTokenTextSplitter`, `SeparatorTextSplitter` |
| **Enrichers** | `SummaryEnricher`, `SpreadsheetSummaryEnricher`, custom `ChunkEnricher` |
| **Embedders** | `MistralEmbedder`, custom `Embedder` |
| **Storage** | Mistral Search Index, Vespa, Postgres (pgvector), Qdrant, or custom vector store |
| **Retrieval** | `search` and `retrieve` on the index, with filters on `retrieve` |

### Installation and extras

Install the core package:

```bash
uv add mistralai-search-toolkit
```

The core package includes the [Mistral Search Index](/studio/search/search-toolkit/search-index/mistral-search-index) backend, the default storage for Search Toolkit pipelines. Self-hosted backends such as Vespa and Postgres ship as extras.

Optional extras add specialized functionality:

| Extra | Description |
|-------|-------------|
| `vespa` | Vespa plugin for vector storage and semantic search |
| `postgres` | PostgreSQL backend with pgvector and pg_textsearch |
| `extractor-pymupdf` | Advanced PDF extraction with PyMuPDF Pro |
| `extractor-spreadsheet` | Spreadsheet parsing (Excel, CSV, Apple Numbers) |
| `extractor-email` | Email file parsing (EML, MSG formats) |
| `html-converter-markdownify` | Convert HTML to Markdown |
| `text-splitter-langchain` | Additional text splitting strategies via LangChain |
| `storage-gcs` | Google Cloud Storage integration |
| `storage-azure` | Azure Blob Storage integration |
| `storage-s3` | Amazon S3 integration |

Install extras with the core package:

```bash
uv add "mistralai-search-toolkit[extractor-pymupdf]"
uv add "mistralai-search-toolkit[extractor-pymupdf,storage-s3]"
```

All packages are available on [PyPI](https://pypi.org/project/mistralai-search-toolkit/).

> **Info:**
>
> Requires **Python 3.12 to 3.14**. We recommend [uv](https://docs.astral.sh/uv/) for dependency management.

### Conventions

- **Everything is async.** Await every index, service, and pipeline call, and run them inside an `async` function or with `asyncio.run`.
- **Models are immutable.** `Document`, `DocumentChunk`, their metadata, and `SearchResult` are frozen Pydantic models. To change one, create a copy with `model_copy(update={...})`.
- **Pass request context in a context object.** Every ingestion and retrieval call takes an optional `IngestContext` or `RetrievalContext`. To pass tenant IDs, tracing spans, or per-request Mistral API headers through the stack without adding arguments, subclass these context classes.

#### Per-request Mistral API headers

To send extra HTTP headers to the Mistral API for one request, such as a tenant ID, add a `mistral_client_options` field of type `MistralClientOptions` to your `IngestContext` or `RetrievalContext` subclass. A context with this field satisfies the `MistralClientContext` protocol. `MistralEmbedder`, `MistralOCRExtractor`, `MistralAudioTranscriptionExtractor`, `MistralFileStore`, `MistralChat`, and the [Mistral Search Index](/studio/search/search-toolkit/search-index/mistral-search-index#per-request-headers) add these headers to their Mistral API calls. Components that call an LLM provider, such as `SummaryEnricher`, `SpreadsheetSummaryEnricher`, `LLMReRanker`, `LLMQueryRewriter`, and `LLMQueryExtension`, pass their context to it, so `MistralChat` sends the headers for them. A context header overrides a header of the same name set on the component, such as with the `headers` option of `MistralEmbedder`.

```python
from mistralai.search.toolkit import MistralClientOptions, RetrievalContext
from mistralai.search.toolkit.embedding import MistralEmbedder

class TenantContext(RetrievalContext):
    mistral_client_options: MistralClientOptions = MistralClientOptions()

embedder = MistralEmbedder()
context = TenantContext(
    mistral_client_options=MistralClientOptions(http_headers={"X-Tenant-Id": "tenant-a"})
)
vector = await embedder.embed_query("What is our refund policy?", context=context)
```

A header whose value changes during one call, such as a short-lived token, goes in `http_headers_provider` instead. It's an async callable that takes no arguments and returns the headers, and each component awaits it right before every request, retries and Batch API polls included. Its headers override `http_headers`. A component may await it from another task than the call that built the context, since `MistralEmbedder` sends a buffered batch from a task of its own, so the provider carries what it needs rather than reading context variables. If the provider raises, the component raises the same exception and doesn't send the request.

```python
from mistralai.search.toolkit import MistralClientOptions, RetrievalContext

class UserContext(RetrievalContext):
    mistral_client_options: MistralClientOptions = MistralClientOptions()

async def current_token() -> str:
    """Your token source, such as an exchange whose result you cache until it nears expiry."""
    return "token"

async def authorization() -> dict[str, str]:
    return {"Authorization": f"Bearer {await current_token()}"}

context = UserContext(mistral_client_options=MistralClientOptions(http_headers_provider=authorization))
```

If your own code merges a context's headers, call `resolve_mistral_http_headers(instance_headers, context)` before each request. `merge_mistral_http_headers` can't call a provider and raises a `TypeError` when the context has one.

### Check your setup

Before you build on a new index, check it end to end:

1. Check that `(await service.get_index_info(name)).status` is `ready`.
2. Ingest one document.
3. Check that a `search` or `retrieve` for a phrase from that document returns the document.

The [Quickstart](/studio/search/search-toolkit/quickstart) runs these three steps.

### Next steps
