# Document extractors

Source: /studio/search/search-toolkit/ingestion/extractors

> Extract content from File objects into Document objects for processing.

Document extractors turn a `File` into a `Document` that the rest of the pipeline processes. Each file type needs its own extraction logic: PDFs can go through OCR, while spreadsheets need tabular extraction.

Built-in extractors (except `LegacyOfficeExtractor`, which re-creates the file after conversion) stamp `file.source_id` onto the produced `Document` and its chunks, and the document ID is computed deterministically from it. See the [Document model](/studio/search/search-toolkit/concepts/document-model) for details.

### Available document extractors

| Extractor | File types |
|-----------|-----------|
| **[Mistral OCR Extractor](#mistral-ocr-extractor)** | PDF, DOCX, PPTX, ODT, EPUB, images (PNG, JPEG, GIF, WebP) |
| **[PyMuPDF Extractor](#pymupdf-extractor)** | PDF, EPUB (and DOCX, PPTX, DOC, PPT, HWP, HWPX with Pro) |
| **[Smart PDF Extractor](#smart-pdf-extractor)** | PDF |
| **[Smart PowerPoint Extractor](#smart-powerpoint-extractor)** | PPTX, PPT |
| **[PPTX XML Extractor](#pptx-xml-extractor)** | PPTX |
| **[Mistral Audio Transcription Extractor](#mistral-audio-transcription-extractor)** | MP3, WAV, M4A, FLAC, OGG |
| **[Plain Text Extractor](#plain-text-extractor)** | TXT, MD, CSV, JS, PY (and other text/code files) |
| **[HTML Extractor](#html-extractor)** | HTML, HTM |
| **[Spreadsheet Extractor](#spreadsheet-extractor)** | XLS, XLSX, XLSM, XLSB, ODS, ODF |
| **[Structured Spreadsheet Extractor](#structured-spreadsheet-extractor)** | XLSX, XLSM, XLTX, XLS, XLSB, ODS |
| **[Email Extractor](#email-extractor)** | EML, MSG |
| **[Email With Attachments Extractor](#email-with-attachments-extractor)** | EML, MSG, with their attachments |
| **[Numbers Extractor](#numbers-extractor)** | NUMBERS |
| **[Legacy Office Extractor](#legacy-office-extractor)** | DOC, PPT, HWP, HWPX |
| **[Custom Extractors](#creating-custom-extractors)** | Any source |

### Mistral OCR extractor

`MistralOCRExtractor` uses the Mistral OCR API to extract structured text and images from PDF, DOCX, PPTX, ODT, and EPUB files, and from images. We recommend it for scanned and image-heavy documents.

**Requirements**:

- A Mistral API key

**Installation**: Core library (no extra required)

**Example**:

```python
import os

from mistralai.client import Mistral
from mistralai.search.toolkit.ingestion.extractors import MistralOCRExtractor

mistral_client = Mistral(
    api_key=os.environ.get("MISTRAL_API_KEY", "your-api-key"),
    server_url=os.environ.get("MISTRAL_SERVER_URL"),  # Optional
)
extractor = MistralOCRExtractor(
    client=mistral_client,
    include_image_base64=True,      # Include image data
    include_image_annotation=True,  # Add image annotations
)
document = await extractor.extract(file)
```

**Parameters**:

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `client` | `Mistral \| None` | `None` | Mistral client. When `None`, the extractor builds one from `MISTRAL_SA_TOKEN_PATH` (a service-account token file, read again for every request) or else `MISTRAL_API_KEY`, and the optional `MISTRAL_API_URL` |
| `model_name` | `str` | `"mistral-ocr-latest"` | OCR model name |
| `timeout_seconds` | `int` | `900` | Request timeout in seconds |
| `strip_page_markdown` | `bool` | `True` | Strip leading/trailing whitespace from page markdown |
| `populate_content` | `bool` | `True` | Populate the document `content` field |
| `include_image_base64` | `bool` | `False` | Include base64 image data in the document |
| `include_image_annotation` | `bool` | `False` | Add image annotations to page markdown |
| `max_file_size_bytes` | `int \| None` | `None` | Maximum file size before splitting into parts |
| `pages_split_size` | `int \| None` | `None` | Number of pages per split when file exceeds `max_file_size_bytes` |
| `pages_group_size` | `int \| None` | `None` | Number of pages per API request |
| `http_headers` | `Mapping[str, str] \| None` | `None` | Custom HTTP headers forwarded to the OCR API |
| `image_limit` | `int \| None` | `None` | Maximum number of images to extract, sent with each OCR request |
| `pages` | `Sequence[int] \| None` | `None` | Specific pages to extract (0-based page indexes) |
| `embed_tables` | `bool \| None` | `None` | Inline markdown tables in the page content instead of `[tbl-0.md](tbl-0.md)` placeholders. When unset, `True` with `use_bounding_blocks` and `False` otherwise. Setting it to `False` with `use_bounding_blocks` raises `ValueError` |
| `use_bounding_blocks` | `bool` | `False` | Extract typed blocks from each page, one chunk per block. Requires a model that supports bounding blocks; other models raise `ValueError` |
| `compute_confidence_score_per_chunk` | `bool` | `False` | Request word confidence scores and add `average_confidence_score` and `minimum_confidence_score` to each chunk's metadata |

**Features**:

- OCR for scanned documents and images
- Markdown output with structure preservation
- Image reference tracking and optional base64 encoding
- Configurable page extraction (specific pages or page ranges)
- Optional inline markdown tables (`embed_tables`)
- Optional confidence scores (`compute_confidence_score_per_chunk`). The scores cover the whole page, or the whole block with `use_bounding_blocks`. A text splitter copies them unchanged to every chunk it splits from that page or block: they aren't recomputed for each smaller chunk's text.
- Large file handling with automatic splitting. Each part keeps only the fonts and images its own pages use. When a single page can't fit within `max_file_size_bytes`, the extractor raises `UnsplittablePdfError` (from `mistralai.search.toolkit.ingestion.errors`). The error isn't retryable, and it subclasses `RuntimeError`.

### PyMuPDF extractor

`PyMuPDFExtractor` extracts text and metadata from a document's native text layer in-process via the PyMuPDF (`fitz`) C library. It needs no API call or network round trip, and has no per-page billing: the only cost is local CPU. Use it for PDFs and other files that already carry an extractable text layer.

It does **not** perform OCR: scanned or image-only documents produce empty output. Use `MistralOCRExtractor` for those, or `SmartPDFExtractor` to route between the two automatically. Embedded images and bounding-box annotations are not returned. Document metadata (title, author, subject, dates) is surfaced from the document's built-in metadata dict.

**Installation**:

```bash
uv add "mistralai-search-toolkit[extractor-pymupdf]"
```

A PyMuPDF Pro license unlocks DOCX, PPTX, DOC, PPT, HWP, and HWPX in addition to PDF and EPUB.

**Example**:

```python
import os

from mistralai.search.toolkit.ingestion.extractors import PyMuPDFExtractor

extractor = PyMuPDFExtractor(
    pymupdf_pro_license_key=os.environ.get("PYMUPDF_PRO_LICENSE_KEY"),  # Optional
    content_type="application/pdf",               # Optional; defaults to the file's mimetype metadata
)
document = await extractor.extract(file)
```

**Parameters**:

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `pymupdf_pro_license_key` | `str \| None` | `None` | PyMuPDF Pro license key. Unlocks DOCX, PPTX, DOC, PPT, HWP, and HWPX. |
| `content_type` | `str \| None` | `None` | MIME type hint passed to PyMuPDF as the file type. When unset, the extractor uses the file's `mimetype` metadata, so one instance can serve several file types. Without either, PyMuPDF infers the type. |
| `extract_tables` | `bool` | `False` | Render detected tables as markdown. Adds a table-detection pass for each page, which is slower than plain extraction. |

### Smart PDF extractor

`SmartPDFExtractor` routes each PDF between local extraction and OCR based on the quality of its text layer. Most Office-exported PDFs carry a native text layer and do not need the expensive OCR route; scanned documents do. `SmartPDFExtractor` decides per document which delegate to use.

The extractor runs local extraction to completion and judges the finished document rather than a leading-pages sample. The local route is `PyMuPDFExtractor`; the OCR route is any `DocumentExtractor` you inject, so an air-gapped or gateway-fronted deployment can supply a self-hosted engine in place of `MistralOCRExtractor`. The chosen delegate's document is returned unchanged. Its own type, `extractor_type`, and metadata are preserved, so a caller that receives a `PyMuPDFDocument` gets the richer metadata PyMuPDF surfaces.

PDF only: any other input is rejected.

**Installation**: No extra of its own, but the local delegate needs the PyMuPDF extra and the OCR delegate needs its own:

```bash
uv add "mistralai-search-toolkit[extractor-pymupdf]"
```

**Example**:

```python
import os

from mistralai.client import Mistral
from mistralai.search.toolkit.ingestion.extractors import (
    MistralOCRExtractor,
    PyMuPDFExtractor,
    SmartPDFExtractor,
)

ocr_extractor = MistralOCRExtractor(
    client=Mistral(api_key=os.environ["MISTRAL_API_KEY"]),
)
extractor = SmartPDFExtractor(
    pymupdf_extractor=PyMuPDFExtractor(content_type="application/pdf"),
    ocr_extractor=ocr_extractor,
    min_chars_per_page=200.0,  # Default; below this, route to OCR
)
document = await extractor.extract(file)
```

**Parameters**:

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `pymupdf_extractor` | `PyMuPDFExtractor` | *(required)* | Local extractor. Construct it with `content_type="application/pdf"` or leave it unset; a delegate configured for another format fails on first use. |
| `ocr_extractor` | `DocumentExtractor` | *(required)* | OCR delegate for scanned documents and whenever local bytes are unavailable. Any `DocumentExtractor` is accepted, not only `MistralOCRExtractor`. It receives the file as it arrived, so `file.raw` can be empty and the delegate must resolve the bytes itself. |
| `min_chars_per_page` | `float` | `200.0` | Mean extractable characters per page at or above which the local result is accepted. Below it, the document routes to OCR. A line of prose is 70 to 90 characters, so a lower threshold risks accepting stamped scans (Bates numbers, "page 3 of 40") as text-bearing. Misrouting a scan indexes it empty and silently; misrouting a text document only costs an OCR call, so the default leans conservative. |
| `bytes_loader` | `Callable[[File], bytes \| Awaitable[bytes]] \| None` | `None` | Resolves the file's bytes when `file.raw` is empty. Required for the local route in deployments that pass documents by reference: `PyMuPDFExtractor` reads `file.raw` and nothing else, so without a loader every such document routes to OCR. The loaded bytes are used for the local attempt only: the OCR delegate always receives the file as it arrived. |

**Routing**:

1. If `force_route` is set to `ocr` on the context, skip the assessment and use OCR.
2. Otherwise load local bytes. If they are unavailable and `force_route` is `pymupdf`, raise. If they are unavailable otherwise, route to OCR.
3. Run local extraction. If it fails and `force_route` is `pymupdf`, raise. If it fails otherwise, fall back to OCR.
4. Measure the finished document. If `force_route` is `pymupdf` or the mean chars/page meets `min_chars_per_page`, return the local document. Otherwise route to OCR.

A loader failure returns `None` rather than propagating: OCR resolves the file from `file.path` without `raw`, so the document is still extracted rather than dropped over an infrastructure fault the fallback is immune to. When OCR is reached and fails, the error propagates: the branches that reach it have already established that no usable local text exists.

**Forcing a route**: Subclass `IngestContext` and add a `smart_pdf_options` field to override routing per request. A single nullable `force_route` (rather than a pair of booleans) keeps the contradictory "both true" state unrepresentable.

```python
from mistralai.search.toolkit.context import IngestContext
from mistralai.search.toolkit.ingestion.extractors.smart_pdf import (
    PdfRoute,
    SmartPDFExtractorRuntimeOptions,
)

class SmartPDFContext(IngestContext):
    smart_pdf_options: SmartPDFExtractorRuntimeOptions

# Skip the assessment and use a specific delegate
context = SmartPDFContext(
    smart_pdf_options=SmartPDFExtractorRuntimeOptions(force_route=PdfRoute.OCR),
)
document = await extractor.extract(file, context=context)
```

`force_route` accepts `PdfRoute.PYMUPDF` ("pymupdf"), `PdfRoute.OCR` ("ocr"), or `None` to assess the document.

> **Warning:**
>
> `SmartPDFExtractor` measures how much text a PDF yields, not whether that text is legible. A PDF whose text layer is CID-encoded with no `ToUnicode` map, or is positioned glyph by glyph with no space characters, passes any character-count threshold and is indexed as unreadable text. The extractor doesn't detect this case.

### Smart PowerPoint extractor

`SmartPowerPointExtractor` routes each PowerPoint between local extraction and OCR, like the [Smart PDF extractor](#smart-pdf-extractor) does for PDFs. A `.pptx` goes through `PptxXmlExtractor`, which parses the slide XML locally with no API call. If the mean extractable characters per slide falls below `min_chars_per_page`, or local extraction fails, the file goes to the OCR delegate.

`.pptx` and `.ppt` only: any other input is rejected.

**Installation**: Core library (no extra required). Handling `.ppt` locally needs the PyMuPDF extra and a PyMuPDF Pro license.

#### Example

```python
import os

from mistralai.client import Mistral
from mistralai.search.toolkit.ingestion.extractors import (
    MistralOCRExtractor,
    SmartPowerPointExtractor,
)

extractor = SmartPowerPointExtractor(
    ocr_extractor=MistralOCRExtractor(
        client=Mistral(api_key=os.environ["MISTRAL_API_KEY"]),
    ),
    min_chars_per_page=200.0,  # Default; below this, route to OCR
)
document = await extractor.extract(file)
```

#### Parameters (keyword-only)

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `ocr_extractor` | `DocumentExtractor` | *(required)* | OCR delegate, used when local extraction fails, the text layer is too thin, or local bytes are unavailable. Any `DocumentExtractor` is accepted. |
| `xml_extractor` | `PptxXmlExtractor \| None` | `None` | Local `.pptx` extractor. When `None`, one is built from the two `include_image_*` flags. |
| `include_image_annotation` | `bool` | `False` | Passed to the built-in `PptxXmlExtractor`. Ignored when you pass `xml_extractor`, and doesn't affect the OCR delegate. |
| `include_image_base64` | `bool` | `False` | Passed to the built-in `PptxXmlExtractor`. Ignored when you pass `xml_extractor`, and doesn't affect the OCR delegate. |
| `min_chars_per_page` | `float` | `200.0` | Mean characters per slide at or above which the local result is accepted. |
| `pymupdf_extractor` | `DocumentExtractor \| None` | `None` | Local extractor for legacy `.ppt`, for example `PyMuPDFExtractor` with a PyMuPDF Pro license key. |
| `bytes_loader` | `Callable[[File], bytes \| Awaitable[bytes]] \| None` | `None` | Resolves the file's bytes when `file.raw` is empty. Without it, such files route to OCR. |

#### Routing

- `.pptx`: local XML extraction, falling back to OCR when it fails or the text layer is below `min_chars_per_page`.
- `.ppt`: `pymupdf_extractor` when provided (with the same text-layer check), otherwise OCR. The Mistral OCR API doesn't accept binary `.ppt`, so with `MistralOCRExtractor` as the only route the extractor raises `UnsupportedContentError`. Provide `pymupdf_extractor`, or an OCR delegate that supports the format.

**Forcing a route**: Subclass `IngestContext` and add a `smart_powerpoint_options` field:

```python
from mistralai.search.toolkit.context import IngestContext
from mistralai.search.toolkit.ingestion.extractors.smart_powerpoint import (
    PowerPointRoute,
    SmartPowerPointExtractorRuntimeOptions,
)

class SmartPowerPointContext(IngestContext):
    smart_powerpoint_options: SmartPowerPointExtractorRuntimeOptions

context = SmartPowerPointContext(
    smart_powerpoint_options=SmartPowerPointExtractorRuntimeOptions(force_route=PowerPointRoute.XML),
)
document = await extractor.extract(file, context=context)
```

`force_route` accepts `PowerPointRoute.XML` ("xml"), `PowerPointRoute.PYMUPDF` ("pymupdf"), `PowerPointRoute.OCR` ("ocr"), or `None` to assess the document. A forced `xml` or `pymupdf` route raises instead of falling back to OCR.

Both routes produce markdown with a `#` heading per slide, so pair the extractor with the [Markdown text splitter](/studio/search/search-toolkit/ingestion/splitters#markdown-text-splitter).

### PPTX XML extractor

`PptxXmlExtractor` parses a `.pptx` file's XML directly, with no API call. It produces one chunk per slide: the slide title as a `#` heading, then the body text and tables. Images are referenced as `![image-id](image-id)`.

**Installation**: Core library (no extra required)

#### Example

```python
from mistralai.search.toolkit.ingestion.extractors import PptxXmlExtractor

extractor = PptxXmlExtractor(min_body_chars=20)  # Drop near-empty slides
document = await extractor.extract(file)
```

#### Parameters (keyword-only)

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `include_image_annotation` | `bool` | `False` | Emit an `IMAGE_ANNOTATION` chunk for each image. Its content is the image filename: no description is generated. |
| `include_image_base64` | `bool` | `False` | Store the base64 image bytes in the annotation chunk's `image_base64` metadata. Requires `include_image_annotation`. |
| `min_body_chars` | `int` | `0` | Drop slides whose body has fewer non-placeholder characters than this. `0` keeps every slide. |
| `placeholder_texts` | `frozenset[str] \| None` | `None` | Template phrases excluded from the body character count. `None` uses a built-in list of common template placeholders. |

### Mistral audio transcription extractor

`MistralAudioTranscriptionExtractor` uses the Mistral audio transcription API to transcribe audio files into text. It supports speaker diarization and timestamp granularities.

**Requirements**:

- A Mistral API key

**Installation**: Core library (no extra required)

**Example**:

```python
import os

from mistralai.client import Mistral
from mistralai.search.toolkit.ingestion.extractors import MistralAudioTranscriptionExtractor

extractor = MistralAudioTranscriptionExtractor(
    client=Mistral(api_key=os.environ.get("MISTRAL_API_KEY", "your-api-key")),
    model_name="voxtral-mini-latest",  # Default model
    language="en",          # Optional language hint
    diarize=True,           # Enable speaker diarization
    timeout_seconds=900,    # Transcription timeout (default)
)
document = await extractor.extract(file)
```

**Parameters**:

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `client` | `Mistral \| None` | `None` | Mistral client. When `None`, the extractor builds one from `MISTRAL_SA_TOKEN_PATH` (a service-account token file, read again for every request) or else `MISTRAL_API_KEY`, and the optional `MISTRAL_API_URL` |
| `model_name` | `str` | `"voxtral-mini-latest"` | Transcription model name |
| `language` | `str \| None` | `None` | Target language hint for transcription |
| `diarize` | `bool` | `False` | Enable speaker diarization |
| `timestamp_granularities` | `list[str] \| None` | `None` | Timestamp granularities (for example, `["word", "segment"]`) |
| `timeout_seconds` | `int` | `900` | Request timeout in seconds |
| `populate_content` | `bool` | `True` | Populate the document `content` field |
| `http_headers` | `Mapping[str, str] \| None` | `None` | Custom HTTP headers forwarded to the transcription API |

**Features**:

- Audio transcription with speaker diarization support
- Timestamp granularities for word and segment-level precision
- Language hint support for improved accuracy
- Support for raw file uploads and remote URL sources
- Customizable timeout for long audio files

### Plain text extractor

`PlainTextExtractor` reads plain-text documents, such as TXT, MD, CSV, and source code files.

**Installation**: Core library (no extra required)

**Example**:

```python
from mistralai.search.toolkit.ingestion.extractors import PlainTextExtractor

extractor = PlainTextExtractor(
    page_size=2000,    # Characters per page (default)
    encoding="utf-8",  # Default encoding
)
document = await extractor.extract(file)
```

**Configuration options**:

| Option | Type | Default | Purpose |
|--------|------|---------|---------|
| `page_size` | int | 2000 | Characters per page (splits large files into logical pages) |
| `encoding` | str | "utf-8" | Character encoding for file reading |
| `decode_errors` | str | "strict" | Decode error handling (`"strict"`, `"ignore"`, `"replace"`) |
| `strip_chars` | list[str] \| None | None | Characters removed from the decoded text |
| `rtf_encoding` | str | "latin-1" | Encoding used for RTF files |
| `page_splitter` | TextSplitter \| None | None | Splitter that defines pages; overrides `page_size` |
| `tile_pages` | bool | False | With `page_splitter`, cut pages at the splitter boundaries so that pages cover the whole text with no gap or overlap |

**Behavior**:
- Files larger than `page_size` are split into multiple pages
- Each page becomes a document page with `page_number` metadata
- The entire file content is preserved in `document.content`
- Text is decoded with `encoding`, without auto-detection. Use `decode_errors="replace"` to tolerate invalid bytes. RTF files are converted to plain text.

### HTML extractor

`HTMLExtractor` parses HTML and HTM files, converting them to clean markdown for downstream chunking and retrieval. It strips boilerplate elements (navigation, footers, scripts) by default.

**Installation**:

For default markdown conversion:

```bash
uv add "mistralai-search-toolkit[html-converter-markdownify]"
```

Or use core library only if providing a custom converter.

**Example**:

```python
from mistralai.search.toolkit.ingestion.extractors import HTMLExtractor

extractor = HTMLExtractor()
document = await extractor.extract(file)
```

The default converter is `MarkdownifyConverter`, backed by the [markdownify](https://pypi.org/project/markdownify/) library (MIT). It is tuned to produce clean markdown with ATX headings, consistent bullet styles, code fence language detection, and full subtree stripping for boilerplate tags.

**Configuring the default converter**:

`MarkdownifyConverter` accepts several options to customize its behavior:

```python
from mistralai.search.toolkit.ingestion.extractors import HTMLExtractor, MarkdownifyConverter

# Use default settings
converter = MarkdownifyConverter()

# Or customize: only strip <script> and <style>, disable id/class filtering
converter = MarkdownifyConverter(
    ignore_tags=["script", "style"],
    ignore_ids=[],
    ignore_classes=[],
)

extractor = HTMLExtractor(converter=converter)
document = await extractor.extract(file)
```

**MarkdownifyConverter options**:

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `ignore_tags` | `list[str] \| None` | `DEFAULT_IGNORE_TAGS` | HTML tags to strip entirely, including all their children. When `None`, uses the default list. |
| `ignore_ids` | `list[str] \| None` | `DEFAULT_IGNORE_IDS` | Element `id` attribute values to strip (literal match). The entire subtree is removed. When `None`, uses the default list. |
| `ignore_classes` | `list[str] \| None` | `DEFAULT_IGNORE_CLASSES` | Regex patterns matched against each CSS class on an element. When any class matches, the entire subtree is removed. When `None`, uses the default list. |
| `escape_misc` | `bool` | `True` | Escape miscellaneous markdown characters (for example, `\|` in table cells). |

**Default ignored tags**: `head`, `header`, `script`, `style`, `title`, `footer`, `form`, `button`, `nav`, `iframe`.

**Default ignored IDs**: `footer`, `sidebar`, `cookie`, `metadata`.

**Default ignored class patterns**: `footer`, `^ad-`, `^ad_`, `^menu$`, `^newsletter$`, `^metadata$`, `^muted$`, `vot(e|ing)`.

**Custom converter**:

You can inject any object that implements the `HtmlToMarkdownConverter` protocol:

```python
from mistralai.search.toolkit.ingestion.extractors import HTMLExtractor, HtmlToMarkdownConverter

class MyConverter(HtmlToMarkdownConverter):
    def convert(self, html: str) -> str:
        return html  # your conversion logic

extractor = HTMLExtractor(converter=MyConverter())
document = await extractor.extract(file)
```

**Parameters**:

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `encoding` | `str` | `"utf-8"` | HTML file encoding |
| `decode_errors` | `str` | `"strict"` | Error handling for decoding (`"strict"`, `"ignore"`, `"replace"`) |
| `converter` | `HtmlToMarkdownConverter \| None` | `None` | Custom converter instance; when `None`, the default `MarkdownifyConverter` is used |

**Features**:

- Converts HTML to clean markdown with customizable stripping
- Preserves structure (headings, lists, tables)
- Boilerplate removal (navigation, footers, and ads)
- Custom converter support for alternative HTML-to-markdown implementations

### Spreadsheet extractor

`SpreadsheetExtractor` reads spreadsheet documents (XLSX, XLS, ODS) and yields one CSV block for each sheet.

**Installation**:

```bash
uv add "mistralai-search-toolkit[extractor-spreadsheet]"
```

**Example**:

```python
from mistralai.search.toolkit.ingestion.extractors import SpreadsheetExtractor

extractor = SpreadsheetExtractor(
    include_sheet_name=True,  # Include sheet name in output
    row_limit=None,           # Optional row limit per sheet
    col_limit=None,           # Optional column limit per sheet
)
document = await extractor.extract(file)
```

**Configuration options**:

| Option | Type | Default | Purpose |
|--------|------|---------|---------|
| `include_sheet_name` | bool | True | Prepend sheet name to each block of CSV |
| `row_limit` | int \| None | None | Maximum rows per sheet (None = no limit) |
| `col_limit` | int \| None | None | Maximum columns per sheet (None = no limit) |
| `populate_content` | bool | True | Populate the document `content` field |

**Behavior**:
- Each sheet becomes a separate CSV block in the document
- Merged cells keep the value in the first cell only; empty cells are rendered as `nan`
- Formula cells yield their cached values
- Headers are inferred from first row

### Structured spreadsheet extractor

`StructuredSpreadsheetExtractor` reads spreadsheet documents (XLSX, XLSM, XLTX, XLS, XLSB, ODS) and yields one Markdown table chunk for each non-empty sheet, plus a workbook outline chunk. Unlike `SpreadsheetExtractor`, which writes one CSV block per sheet, it keeps the structure of each sheet. The chunk content holds the rendered cell values only. Formulas, cross-sheet references, emphasis, merged ranges, and column types are in the chunk metadata.

#### Installation

```bash
uv add "mistralai-search-toolkit[extractor-spreadsheet]"
```

Without this extra, the constructor raises `ImportError`.

#### Example

```python
from mistralai.search.toolkit.ingestion.extractors import StructuredSpreadsheetExtractor

extractor = StructuredSpreadsheetExtractor(
    row_limit=1000,            # Max data rows per sheet (default: None)
    col_limit=50,              # Max columns per sheet (default: None)
    include_sheet_name=True,   # Prepend a "## Sheet: <name>" heading (default)
    first_row_is_header=True,  # Use the first row as the table header (default)
    include_outline=True,      # Prepend a workbook outline chunk (default)
)
document = await extractor.extract(file)
```

Each non-empty sheet becomes one chunk whose content is a Markdown table:

```markdown
## Sheet: Budget

| Quarter | Revenue | Notes |
| --- | --- | --- |
| Q1 | 1200 | on track |
| Q2 | 1350 |  |
```

#### Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `row_limit` | `int \| None` | `None` | Maximum data rows to extract per sheet, not counting the header row |
| `col_limit` | `int \| None` | `None` | Maximum columns to extract per sheet |
| `include_sheet_name` | `bool` | `True` | Prepend a `## Sheet: <name>` heading to each table |
| `first_row_is_header` | `bool` | `True` | Use the first row as the table header. When `False`, columns are named `A`, `B`, `C`, and so on |
| `include_outline` | `bool` | `True` | Prepend a workbook outline chunk that describes every sheet |
| `max_cells` | `int` | `1000000` | Maximum cells stored per sheet. Rows past this budget aren't stored, and the outline marks the sheet as capped. Must be at least `1` |
| `populate_content` | `bool` | `True` | Populate the document `content` field |

#### Workbook outline

With `include_outline`, the first chunk is a `ChunkType.SUMMARY` chunk with one line per sheet: name, visibility, columns, data row count, formula count, and the other sheets its formulas reference. The outline describes each full sheet, regardless of `row_limit` and `col_limit`.

```markdown
## Workbook outline

- Budget (visible): columns [Quarter, Revenue, Notes]; rows 2; formulas 1; references [Rates]
- Rates (visible): columns [Region, Rate]; rows 3; formulas 0
```

#### Sheet chunk metadata

Each sheet chunk carries a `StructuredSpreadsheetChunkMetadata` with:

| Field | Type | Description |
|-------|------|-------------|
| `sheet_name` | `str` | Name of the sheet |
| `visible` | `bool` | Whether the sheet is visible in the workbook |
| `columns` | `list[str]` | Header names of the extracted table |
| `column_types` | `list[str]` | Inferred type of each column: `boolean`, `integer`, `number`, `string`, `datetime`, `date`, `duration`, `mixed`, or `empty` |
| `row_count` | `int` | Number of data rows in the extracted table, not counting the header row |
| `formulas` | `dict[str, str]` | Raw formula of each cell, keyed by cell reference (for example, `B2`), including the leading `=` (or `of:=` for ODS) |
| `references` | `list[str]` | Sorted cells and ranges that the sheet's formulas use, qualified with their sheet (for example, `Rates!B2`) |
| `emphasis` | `dict` | Emphasized cells: `fill` maps a fill color to its cells, and `bold` and `bordered` list cells |
| `merged_ranges` | `list[str]` | Merged cell ranges of the sheet (for example, `A1:B2`) |
| `formulas_available` | `bool` | Whether the format carries formulas (`False` for XLS and XLSB) |
| `styles_available` | `bool` | Whether the format carries cell styles (`False` for XLSB) |

The document metadata carries `sheet_names`, which lists every sheet including empty ones, and `sheet_dependencies`, which maps each sheet to the other sheets its formulas reference.

#### Formats

The extractor picks the reader from the file's MIME type, then its extension, then its content:

| Format | Extensions | Formulas | Styles |
|--------|-----------|----------|--------|
| XLSX, XLSM, XLTX | `.xlsx`, `.xlsm`, `.xltx` | Yes | Yes |
| ODS | `.ods` | Yes | Yes |
| XLS | `.xls` | No | Yes |
| XLSB | `.xlsb` | No | No |

To turn the extracted metadata into natural-language summaries, add the [Spreadsheet summary enricher](/studio/search/search-toolkit/ingestion/enrichers#spreadsheet-summary-enricher) to the pipeline.

### Email extractor

Extract email files (`.eml` and `.msg`) into a single markdown-backed document with subject, sender, recipients, date, and body. HTML bodies are converted to markdown when available.

**Installation**:

```bash
uv add "mistralai-search-toolkit[extractor-email]"
```

This extra adds `eml-parser`, `extract-msg`, and `markdownify` (for HTML bodies).

**Example**:

```python
from mistralai.search.toolkit.ingestion.extractors import EmailExtractor

extractor = EmailExtractor()
document = await extractor.extract(file)
```

**Features**:

- Parses EML (RFC 822) and Outlook MSG formats
- Outputs structured markdown (subject, from, to, CC, date, body)
- Prefers plain-text body; falls back to HTML converted to markdown

**Attachments**: Use `extract_email_attachments` (or `extract_eml_attachments` / `extract_msg_attachments`) to process attachments from the same email file. They return a list of `EmailAttachment` (filename, content_type, data, extension) that you can pass to other extractors:

```python
from mistralai.search.toolkit.ingestion.extractors import (
    EmailExtractor,
    EmailAttachment,
    extract_email_attachments,
)

document = await EmailExtractor().extract(file)
attachments = extract_email_attachments(file.raw, extension="eml")
for att in attachments:
    # Build a File from att.data and run through the right extractor
    ...
```

### Email with attachments extractor

`EmailWithAttachmentsExtractor` wraps an `EmailExtractor` and appends the text of each attachment to the email document, under an `## Attachments` heading. Each attachment is routed by file type to the `Pipeline` you map to its protocol, and only that pipeline's extractor runs. The result is an `EmailDocument` with a single chunk.

#### Installation

```bash
uv add "mistralai-search-toolkit[extractor-email]"
```

#### Example

```python
from mistralai.search.toolkit.ingestion.extractors import (
    EmailExtractor,
    EmailWithAttachmentsExtractor,
)

extractor = EmailWithAttachmentsExtractor(
    base_email_extractor=EmailExtractor(),
    attachment_pipelines={
        "ocr": ocr_pipeline,
        "plain_text": text_pipeline,
    },
)
document = await extractor.extract(file)
```

The protocol keys are the ones `RoutedPipeline` uses (see [Ingestion](/studio/search/search-toolkit/ingestion)).

**Parameters** (keyword-only):

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `base_email_extractor` | `EmailExtractor` | *(required)* | Extracts the email itself |
| `attachment_pipelines` | `Mapping[str, Pipeline]` | *(required)* | Protocol name to the pipeline whose extractor handles attachments of that type |
| `mime_registry` | `MimeRegistry` | `DEFAULT_MIME_REGISTRY` | Maps attachment MIME types to protocols |
| `max_attachment_bytes` | `int` | `20_000_000` | Attachments larger than this are skipped |
| `max_recursion_depth` | `int` | `2` | How deep attached `.eml` and `.msg` files are expanded |
| `max_attachment_count` | `int` | `100` | Total attachments rendered, shared across all nesting levels |

An attachment that can't be processed never fails the email. One with no pipeline for its type gets a "Skipped unsupported attachment type" note, a failed extraction gets a "Failed to extract attachment" note, and attachments over the count cap are summarized in one note.

### Numbers extractor

`NumbersExtractor` reads Apple Numbers documents (`.numbers`) and yields one CSV block for each table or sheet.

**Installation**:

```bash
uv add "mistralai-search-toolkit[extractor-spreadsheet]"
```

**Example**:

```python
from mistralai.search.toolkit.ingestion.extractors import NumbersExtractor, NumbersOptions

extractor = NumbersExtractor(
    row_limit=1000,           # Cap rows per table
    col_limit=50,             # Cap columns per table
    include_sheet_name=True,  # Prefix each block with sheet/table name
)
document = await extractor.extract(file)
```

To iterate over CSV strings without building a full `Document`, use `extractor.iter_csv_pages(blob, options=NumbersOptions(...))`.

### Legacy Office extractor

Extract legacy Office formats (`.doc`, `.ppt`, `.hwp`, `.hwpx`) by converting them to PDF with PyMuPDF Pro, then running Mistral OCR. This extractor doesn't handle `.xls`. Use `SpreadsheetExtractor` for that.

**Installation**:

```bash
uv add "mistralai-search-toolkit[extractor-pymupdf]"
```

This extractor requires a PyMuPDF Pro license key, passed as `pymupdf_license_key` or set in `PYMUPDF_PRO_LICENSE_KEY`. Without it, the constructor raises an error.

**Example**:

```python
from mistralai.client import Mistral
from mistralai.search.toolkit.ingestion.extractors import LegacyOfficeExtractor, MistralOCRExtractor

ocr_extractor = MistralOCRExtractor(
    client=Mistral(api_key="your-api-key"),
    include_image_base64=True,
    include_image_annotation=True,
)
extractor = LegacyOfficeExtractor(
    ocr_extractor,
    pymupdf_license_key="your-license-key",  # Required unless PYMUPDF_PRO_LICENSE_KEY is set
)
document = await extractor.extract(file)
```

**Features**:

- Converts legacy document to PDF in memory, then delegates to `MistralOCRExtractor`
- OCR options (for example, `http_headers` and `image_limit`) are set on the OCR extractor you pass in. Any `DocumentExtractor` works as the delegate.

### Creating custom extractors

Implement the `DocumentExtractor` protocol:

```python
import base64
from mistralai.search.toolkit.context import IngestContext
from mistralai.search.toolkit.ingestion.extractors import DocumentExtractor
from mistralai.search.toolkit.document import (
    Document,
    DocumentChunk,
    DocumentFileMetadata,
    compute_char_locator,
    compute_id,
)
from mistralai.search.toolkit.ingestion import File

class Base64FileExtractor(DocumentExtractor):
    """Extract content from base64-encoded text files."""

    async def extract(self, file: File, context: IngestContext = IngestContext()) -> Document:
        decoded_content = base64.b64decode(file.raw).decode("utf-8")
        source_id = file.path or file.name

        return Document(
            source_id=source_id,
            content=decoded_content,
            chunks=[
                DocumentChunk(
                    source_id=source_id,
                    locator=compute_char_locator(0, len(decoded_content)),
                    start_offset=0,
                    end_offset=len(decoded_content),
                    parent_ref=compute_id(source_id),
                    content=decoded_content,
                )
            ],
            # File-backed documents use DocumentFileMetadata; extra keys (such as "encoding") are allowed.
            metadata=DocumentFileMetadata(
                extractor_type="text",
                filename=file.name,
                filepath=file.path,
                encoding="base64",
            ),
        )

extractor = Base64FileExtractor()
document = await extractor.extract(b64_file)
```
