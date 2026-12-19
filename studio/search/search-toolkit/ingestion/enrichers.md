# Chunk enrichers

Source: /studio/search/search-toolkit/ingestion/enrichers

> Add custom metadata to chunks during ingestion.

Chunk enrichers add custom metadata to chunks during ingestion. Use them to attach information from external sources, classifications, tags, or any computed metadata.

### Available chunk enrichers

| Enricher | Purpose |
|----------|---------|
| **[Summary Enricher](#summary-enricher)** | Generate document summaries using an LLM |
| **[Spreadsheet Summary Enricher](#spreadsheet-summary-enricher)** | Summarize a workbook, or each of its sheets, using an LLM |
| **[Custom Enrichers](#creating-custom-enrichers)** | Add custom metadata from any source |

### Summary enricher

`SummaryEnricher` generates a document summary with an LLM and can add it as a chunk, to chunk metadata, and to document metadata. This can improve retrieval by giving each chunk context about the full document.

By default, `SummaryEnricher` is non-breaking: if summary generation fails, it logs the failure and returns the original chunks unchanged.

**Requirements**:

- A Mistral API key

**Usage**:

```python
import os

from mistralai.client import Mistral
from mistralai.search.toolkit.ingestion.enrichment import SummaryEnricher, SummaryConfig, SummarizeRequestConfig
from mistralai.search.toolkit.llm import MistralChat, LLMConfig

# Create LLM provider
mistral_client = Mistral(api_key=os.environ.get("MISTRAL_API_KEY", "your-api-key"))
llm = MistralChat(client=mistral_client, config=LLMConfig(model="mistral-small-latest"))

# Create enricher with default settings
enricher = SummaryEnricher(llm_provider=llm)

# Or customize the summary behavior
enricher = SummaryEnricher(
    llm_provider=llm,
    summary_config=SummaryConfig(
        request_config=SummarizeRequestConfig(
            prompt="Summarize this document in 3 sentences.",
            max_tokens=256,
        ),
    ),
)
```

**Parameters**:

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `llm_provider` | `ChatLLMProvider` | *(required)* | LLM provider for summarization |
| `summary_config` | `SummaryConfig \| None` | `None` | Configuration object (see `SummarizeRequestConfig` and `SummaryRequestOptions`) |

**SummarizeRequestConfig**:

Controls the LLM request for summary generation.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `model` | `str` | `"mistral-small-latest"` | Model to use for summarization |
| `prompt` | `str` | `"Summarize the document in less than 5 lines."` | Summarization prompt |
| `max_tokens` | `int` | `256` | Maximum tokens in the summary |
| `max_chars_per_call` | `int \| None` | `32768` | Char budget per LLM call; content above this is truncated or map-reduced (see `overflow_strategy`) |
| `overflow_strategy` | `OverflowStrategy` | `OverflowStrategy.TRUNCATE` | `TRUNCATE` cuts to `max_chars_per_call`; `MAP_REDUCE` splits into parts, summarizes each, then merges |
| `map_prompt` | `str` | `"Summarize this section of the document concisely."` | Prompt for each part in the map phase (map-reduce only) |
| `reduce_prompt` | `str` | `"Merge these section summaries into one coherent document summary."` | Prompt that merges the part summaries (map-reduce only) |
| `map_concurrency` | `int` | `10` | Max concurrent map-phase LLM calls (map-reduce only) |
| `temperature` | `float \| None` | `0.6` | LLM temperature |

**SummaryRequestOptions**:

Controls how the summary is injected into the pipeline output.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `include_summary_chunk` | `bool` | `True` | Prepend a dedicated summary chunk to the chunk list |
| `propagate_summary_to_chunks` | `bool` | `False` | Copy the summary into every chunk's `metadata["summary"]` |
| `populate_document_metadata` | `bool` | `True` | Store the summary in the document's metadata |
| `fail_on_generation_error` | `bool` | `False` | Raise on summary generation failure instead of logging and continuing |

### Spreadsheet summary enricher

`SpreadsheetSummaryEnricher` summarizes spreadsheets extracted by the [Structured spreadsheet extractor](/studio/search/search-toolkit/ingestion/extractors#structured-spreadsheet-extractor). It builds its LLM prompt from the extracted metadata (sheet names, row counts, column types, formula counts) and a small sample of each table, not from the full content, so LLM calls stay small.

Documents that aren't structured spreadsheets pass through unchanged, without an LLM call, so you can add the enricher to any pipeline. Like `SummaryEnricher`, it's non-breaking by default: if summary generation fails, it logs the failure and returns the original document unchanged.

#### Requirements

- A Mistral API key
- Documents extracted with `StructuredSpreadsheetExtractor` (install the `extractor-spreadsheet` extra)

#### Usage

```python
import os

from mistralai.client import Mistral
from mistralai.search.toolkit.ingestion.enrichment import (
    SpreadsheetSummaryConfig,
    SpreadsheetSummaryEnricher,
    SpreadsheetSummaryMode,
)
from mistralai.search.toolkit.llm import MistralChat, LLMConfig

# Create LLM provider
mistral_client = Mistral(api_key=os.environ.get("MISTRAL_API_KEY", "your-api-key"))
llm = MistralChat(client=mistral_client, config=LLMConfig(model="mistral-small-latest"))

# Create enricher with default settings (one summary per workbook)
enricher = SpreadsheetSummaryEnricher(llm_provider=llm)

# Or summarize each sheet, and write each summary into its sheet chunk's metadata
enricher = SpreadsheetSummaryEnricher(
    llm_provider=llm,
    config=SpreadsheetSummaryConfig(
        mode=SpreadsheetSummaryMode.SHEETS,
        propagate_to_chunks=True,
    ),
)
```

#### Modes

- **Document mode** (`SpreadsheetSummaryMode.DOCUMENT`, the default) makes one LLM call per workbook. It adds the summary as a `ChunkType.SUMMARY` chunk right after the workbook outline, and writes the summary and the ID of its chunk to the document metadata (`summary` and `summary_chunk_id`).
- **Sheets mode** (`SpreadsheetSummaryMode.SHEETS`) makes one LLM call per sheet, in parallel up to `concurrency`. Each summary follows its sheet chunk as a dedicated summary chunk (`include_sheet_summary_chunks`), goes into the sheet chunk's `metadata["summary"]` (`propagate_to_chunks`), or both.

#### Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `llm_provider` | `ChatLLMProvider` | *(required)* | LLM provider for summarization |
| `config` | `SpreadsheetSummaryConfig \| None` | `None` | Configuration object, defined in the `SpreadsheetSummaryConfig` table |

#### SpreadsheetSummaryConfig

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `request_config` | `SummarizeRequestConfig` | Spreadsheet prompt, `max_chars_per_call=4096` | LLM request settings. See [`SummarizeRequestConfig`](#summary-enricher). Map-reduce doesn't apply: the prompt is already a short brief. |
| `request_headers` | `dict[str, str]` | `{}` | Extra HTTP headers for LLM calls |
| `mode` | `SpreadsheetSummaryMode` | `DOCUMENT` | `DOCUMENT`: one summary per workbook. `SHEETS`: one summary per sheet |
| `include_summary_chunk` | `bool` | `True` | Add a summary chunk after the workbook outline (document mode) |
| `include_sheet_summary_chunks` | `bool` | `False` | Add a summary chunk after each sheet chunk (sheets mode). Each summary chunk is embedded, so this adds one embedding per sheet |
| `propagate_to_chunks` | `bool` | `False` | Write each summary into its sheet chunk's `metadata["summary"]` (sheets mode) |
| `populate_document_metadata` | `bool` | `True` | Store the summary in the document's metadata (document mode) |
| `fail_on_generation_error` | `bool` | `False` | Raise on summary generation failure instead of logging and continuing |
| `concurrency` | `int` | `10` | Maximum concurrent LLM calls in sheets mode. Must be at least `1` |

### Creating custom enrichers

Implement the `ChunkEnricher` interface to add custom metadata. `ChunkEnricher` is a `DocumentProcessor`: implement `enrich_chunk` to transform a single chunk, and `process` fans it out over the document's chunks:

```python
from mistralai.search.toolkit.context import IngestContext
from mistralai.search.toolkit.ingestion.enrichment import ChunkEnricher
from mistralai.search.toolkit.document import DocumentChunk, Document

class EntityTagger(ChunkEnricher):
    """Add entity tags to chunks."""

    async def enrich_chunk(
        self,
        document: Document,
        chunk: DocumentChunk,
        context: IngestContext = IngestContext(),
    ) -> DocumentChunk:
        entities = await self._extract_entities(chunk.content)
        updated_metadata = chunk.metadata.model_copy(update={"entities": entities})
        return chunk.model_copy(update={"metadata": updated_metadata})

    async def _extract_entities(self, text: str) -> list[str]:
        entities = []
        # ... entity extraction logic ...
        return entities

enricher = EntityTagger()
enriched_document = await enricher.process(document)

for chunk in enriched_document.chunks:
    print(f"Entities: {chunk.metadata.get('entities', [])}")
```

#### Batch enrichment patterns

`ChunkEnricher.process` already fans `enrich_chunk` out over the document's chunks with a bounded worker pool (`concurrency`, default 10). For external API calls, keep that work inside `enrich_chunk`:

```python
from mistralai.search.toolkit.context import IngestContext
from mistralai.search.toolkit.ingestion.enrichment import ChunkEnricher
from mistralai.search.toolkit.document import DocumentChunk, Document

class BatchEnricher(ChunkEnricher):
    """Batch API calls for efficiency."""

    def __init__(self) -> None:
        super().__init__(concurrency=20)  # raise the worker-pool size for external calls

    async def enrich_chunk(
        self,
        document: Document,
        chunk: DocumentChunk,
        context: IngestContext = IngestContext(),
    ) -> DocumentChunk:
        metadata = await self._fetch_metadata(chunk.content)
        return chunk.model_copy(
            update={"metadata": chunk.metadata.model_copy(update=metadata)}
        )

    async def _fetch_metadata(self, text: str) -> dict:
        # Call external API with batching/retries
        ...
```

### Combine multiple enrichers

Pass several processors to the `Pipeline`:

```python
from mistralai.search.toolkit.ingestion.pipelines import Pipeline

pipeline = Pipeline(
    loader=loader,
    extractor=extractor,
    text_splitter=splitter,
    embedder=embedder,
    stores=vector_store,
    processors=[
        SummaryEnricher(llm_provider=llm),
        EntityTagger(),
        CustomMetadataEnricher(),
    ],
)
```

Enrichers run in the order listed, and each one receives the output of the previous one. When `SummaryEnricher` comes first, the enrichers after it, and the embedder, also process its summary chunk.
