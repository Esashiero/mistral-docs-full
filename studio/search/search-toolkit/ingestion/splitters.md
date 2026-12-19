# Text splitters

Source: /studio/search/search-toolkit/ingestion/splitters

> Divide documents into retrievable DocumentChunk objects for indexing.

Text splitters divide documents into retrievable `DocumentChunk` objects. The choice of splitter affects retrieval quality.

### Available text splitters

| Splitter | Best for |
|----------|----------|
| **[Character Text Splitter](#character-text-splitter)** | Simple text, quick prototyping |
| **[Token Text Splitter](#token-text-splitter)** | Token-aware chunking, LLM context management |
| **[Markdown Text Splitter](#markdown-text-splitter)** | Markdown documents, structured content with headers |
| **[Separator Text Splitter](#separator-text-splitter)** | Custom splitting logic, hierarchical text |
| **[Paragraph Token Text Splitter](#paragraph-token-text-splitter)** | Token-budgeted chunks that keep paragraphs whole |
| **[Markdown Token Text Splitter](#markdown-token-text-splitter)** | Markdown documents, with a token budget and no extra dependency |
| **[Custom Splitters](#creating-custom-splitters)** | Any splitting strategy |

> **Info:**
>
> Each sub-chunk inherits the type and metadata of the chunk it comes from, such as `page_number` and any custom keys. Only its `locator`, `start_offset`, and `end_offset` change. Non-content chunks, such as summaries and image annotations, pass through unsplit.

### Chunk size guidance

Chunk size affects retrieval quality and LLM context usage. Choose it based on your use case:

| LLM Context | Chunk Size | Overlap | Use case |
|-------------|-----------|---------|----------|
| 4k tokens | 300-500 chars | 50-100 chars | Memory-constrained, fast retrieval |
| 8k tokens | 500-1000 chars | 100-200 chars | Balanced retrieval quality |
| 32k+ tokens | 1000-2000 chars | 200-500 chars | Rich context, complex retrieval |
| Code/technical | 500-1000 chars | 100-200 chars | Preserve logical units |
| Legal/financial | 1000-2000 chars | 200-500 chars | Full context for interpretation |

**Rule of thumb**: ~400-600 characters ≈ 100-150 tokens. Adjust based on domain complexity and retrieval precision needs.

**Chunk overlap benefits**:
- Prevents semantic boundaries from splitting related concepts
- Improves context when chunks are used individually
- Increases index size and query latency proportionally

### Character text splitter

`CharacterTextSplitter` splits text by character count, with no overlap. Use it for simple text and quick prototyping.

**Example**:

```python
from mistralai.search.toolkit.ingestion.text_splitters import CharacterTextSplitter

splitter = CharacterTextSplitter(
    chunk_size=500,     # Characters per chunk
)
chunks = (await splitter.process(document)).chunks
```

**Parameters**:

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `chunk_size` | `int` | `1000` | Maximum number of characters per chunk |

### Token text splitter

`TokenTextSplitter` counts tokens with a Mistral tokenizer, for precise control over chunk size in tokens.

**Example**:

```python
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer
from mistralai.search.toolkit.ingestion.text_splitters import TokenTextSplitter

splitter = TokenTextSplitter(
    chunk_size=1000,                  # Tokens per chunk
    chunk_overlap=200,                # Token overlap
    tokenizer=MistralTokenizer.v1(),  # Embedding tokenizer
)

chunks = (await splitter.process(document)).chunks
```

**Configuration options**:

| Option | Type | Default | Purpose |
|--------|------|---------|---------|
| `chunk_size` | int | 512 | Target tokens per chunk |
| `chunk_overlap` | int | 50 | Tokens of overlap between chunks |
| `model_name` | str | "mistral-embed" | Model whose tokenizer is resolved when `tokenizer` is unset |
| `tokenizer` | `MistralTokenizer \| None` | None | Tokenizer instance; takes precedence over `model_name` |

**When to use**:
- Precise token budgeting for LLM context windows
- Consistent chunks across different text densities
- When working with specific token limits

### Markdown text splitter

`MarkdownTextSplitter` splits markdown documents at header boundaries. It splits on headers first, then runs a `SeparatorTextSplitter` on each section. Its configuration extends `SeparatorTextSplitterConfig` with configurable header levels.

**Requirements**:

Install the `text-splitter-langchain` extra:

```bash
uv add "mistralai-search-toolkit[text-splitter-langchain]"
```

**Example**:

```python
from mistralai.search.toolkit.ingestion.text_splitters import MarkdownTextSplitter, MarkdownTextSplitterConfig

config = MarkdownTextSplitterConfig(
    headers_to_split_on=[
        ("#", "h1"),
        ("##", "h2"),
        ("###", "h3"),
    ],
    strip_headers=False,    # Keep headers in chunks
    chunk_size=1000,        # Inherited from SeparatorTextSplitterConfig
    chunk_overlap=200,      # Inherited from SeparatorTextSplitterConfig
)

splitter = MarkdownTextSplitter(config=config)
chunks = (await splitter.process(document)).chunks
```

**Parameters** (`MarkdownTextSplitterConfig`):

`MarkdownTextSplitterConfig` extends `SeparatorTextSplitterConfig`, adding:

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `headers_to_split_on` | `list[tuple[str, str]]` | `[("#", "Header 1"), ("##", "Header 2"), ("###", "Header 3")]` | Markdown headers to split on. Each tuple is `(header_prefix, label)`. |
| `strip_headers` | `bool` | `False` | Remove header lines from chunk content |

All parameters from `SeparatorTextSplitterConfig` are also available (`chunk_size`, `chunk_max_size`, `chunk_overlap`, `chunk_separators`, `keep_separator`, `strip_whitespace`).

### Separator text splitter

`SeparatorTextSplitter` splits text recursively on a list of separators. Use it for custom document structures where you need control over split points.

**Requirements**:

Install the `text-splitter-langchain` extra:

```bash
uv add "mistralai-search-toolkit[text-splitter-langchain]"
```

**Example**:

```python
from mistralai.search.toolkit.ingestion.text_splitters import SeparatorTextSplitter, SeparatorTextSplitterConfig

config = SeparatorTextSplitterConfig(
    chunk_size=1000,          # Target size (characters)
    chunk_max_size=1500,      # Maximum size (characters)
    chunk_overlap=200,        # Overlap (characters)
    chunk_separators=[        # Tried in order
        "\n\n",    # Paragraphs first
        "\n",      # Then lines
        ". ",      # Then sentences
        " ",       # Then words
        "",        # Finally characters
    ],
)

splitter = SeparatorTextSplitter(config=config)
chunks = (await splitter.process(document)).chunks
```

**Parameters** (`SeparatorTextSplitterConfig`):

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `chunk_size` | `int` | `2048` | Target chunk size in characters |
| `chunk_max_size` | `int \| None` | `None` | Maximum chunk size, to avoid cutting inside a word. `None` uses `chunk_size`. |
| `chunk_overlap` | `int` | `0` | Overlap between chunks in characters |
| `chunk_separators` | `list[str]` | `["\n\n", "\n", ".", ", ", ",", " ", "\t"]` | Separators, tried from left to right |
| `keep_separator` | `bool \| "start" \| "end"` | `"end"` | Whether and where to keep separators in chunks |
| `strip_whitespace` | `bool` | `False` | Strip leading and trailing whitespace from each chunk |

**Features**:
- Tries separators in order
- Respects max size even if splitting fails
- Merges small chunks when possible
- Returns start/end offsets

### Paragraph token text splitter

`ParagraphTokenTextSplitter` packs whole paragraphs into chunks up to a token budget, counted with the Mistral tokenizer that `MistralEmbedder` uses. A paragraph larger than the hard cap is split into token windows. Each chunk is an exact slice of the source text, so character offsets stay accurate.

#### Example

```python
from mistralai.search.toolkit.ingestion.text_splitters import (
    ParagraphTokenTextSplitter,
    ParagraphTokenTextSplitterConfig,
)

splitter = ParagraphTokenTextSplitter(
    config=ParagraphTokenTextSplitterConfig(chunk_size=512),
)
chunks = (await splitter.process(document)).chunks
```

#### Parameters (`ParagraphTokenTextSplitterConfig`)

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `chunk_size` | `int` | `1024` | Target tokens per chunk: paragraphs are added until the next one would exceed it |
| `chunk_max_size` | `int \| None` | `None` | Hard token cap: a single paragraph above it is split into token windows. `None` uses `chunk_size`. |
| `chunk_overlap` | `int` | `0` | Token overlap between the windows of a split paragraph. Packed paragraphs don't overlap. |
| `separator` | `str` | `"\n\n"` | Paragraph boundary |

`chunk_size` is a target, not a hard limit: the separators between packed paragraphs aren't counted, so a chunk can exceed it by a few tokens. Leave some headroom under your embedding model's input limit.

### Markdown token text splitter

`MarkdownTokenTextSplitter` splits markdown at its headers, merges adjacent small sections up to `chunk_size` tokens, then splits each group with `ParagraphTokenTextSplitter`. The first chunk of each section keeps its header, which gives retrieval more context. Unlike `MarkdownTextSplitter`, it needs no extra and budgets in tokens rather than characters.

Only `#`-style headers are recognized: setext headers (text underlined with `===` or `---`) are not, and headers inside fenced code blocks are ignored.

#### Example

```python
from mistralai.search.toolkit.ingestion.text_splitters import (
    MarkdownTokenTextSplitter,
    MarkdownTokenTextSplitterConfig,
)

splitter = MarkdownTokenTextSplitter(
    config=MarkdownTokenTextSplitterConfig(chunk_size=512),
)
chunks = (await splitter.process(document)).chunks
```

#### Parameters (`MarkdownTokenTextSplitterConfig`)

`MarkdownTokenTextSplitterConfig` extends `ParagraphTokenTextSplitterConfig`, adding:

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `headers_to_split_on` | `list[tuple[str, str]]` | `[("#", "Header 1"), ("##", "Header 2"), ("###", "Header 3")]` | Markdown headers to split on. Each tuple is `(header_prefix, label)`. |
| `strip_headers` | `bool` | `False` | Remove header lines from chunk content |

### Creating custom splitters

Implement the `TextSplitter` protocol:

```python
from mistralai.search.toolkit.context import IngestContext
from mistralai.search.toolkit.ingestion.text_splitters import TextSplitter
from mistralai.search.toolkit.ingestion.text_splitters.models import TextFragment

class ParagraphSplitter(TextSplitter):
    """Split text into chunks by paragraphs."""

    def __init__(self, max_paragraphs_per_chunk: int = 3):
        self.max_paragraphs_per_chunk = max_paragraphs_per_chunk

    def split_text(self, text: str, context: IngestContext = IngestContext()) -> list[TextFragment]:
        paragraphs = text.split("\n\n")
        fragments = []
        offset = 0

        for i in range(0, len(paragraphs), self.max_paragraphs_per_chunk):
            chunk_paragraphs = paragraphs[i:i + self.max_paragraphs_per_chunk]
            content = "\n\n".join(chunk_paragraphs)

            fragments.append(TextFragment(
                content=content,
                start_offset=offset,
                end_offset=offset + len(content),
            ))
            offset += len(content) + 2

        return fragments

splitter = ParagraphSplitter(max_paragraphs_per_chunk=3)
fragments = splitter.split_text("First paragraph.\n\nSecond paragraph.\n\nThird paragraph.")
```
