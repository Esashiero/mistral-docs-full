# Known limitations

Source: /resources/known-limitations

> Current limits of the Mistral platform: model context windows, rate limits, file uploads, batch processing, streaming, function calling, JSON mode, vision, audio transcription, Mistral OCR file formats and document limits, output marking, and regional availability.

This page documents current limitations of the Mistral platform. We actively work to address these. Check the [release notes](/resources/release-notes) for updates.

### Context window

| Model                       | Max context length |
| --------------------------- | ------------------ |
| Mistral Large 3             | 256k tokens        |
| Mistral Medium 3.5          | 256k tokens        |
| Mistral Medium 3.1          | 128k tokens        |
| Mistral Small 4             | 256k tokens        |
| Codestral                   | 128k tokens        |
| Devstral 2                  | 256k tokens        |
| Magistral Medium 1.2        | 128k tokens        |
| Ministral 3 (3B / 8B / 14B) | 256k tokens        |
| Mistral Nemo 12B            | 128k tokens        |

For the full and up-to-date list, see the [model cards](/models).

- Requests exceeding the model's context window return a `400 Bad Request` error.
- Token counts include both input and output tokens. Plan your `max_tokens` accordingly.

### Rate limits

Rate limits vary by subscription tier and model. When exceeded, the API returns `429 Too Many Requests`.

- **Requests per second** and **tokens per minute** are enforced independently.
- Limits apply per organization.
- You can check your current rate limits in the [limits page](https://admin.mistral.ai/plateforme/limits).
- [Batch processing](/inference/batch-processing) doesn't count against real-time rate limits.

> **Tip:**
>
> Check the `x-ratelimit-remaining-*` response headers to monitor your usage before you reach a limit.

### File uploads

- Maximum file size: **512 MB**
- The Files API keeps an uploaded file until you delete it, unless you set `expiry` (1 to 336 hours) when you upload it.
- By default, an uploaded file is visible to your whole Workspace. To limit it to yourself, set `visibility` to `user`.

For the file formats and document limits of Mistral OCR, refer to the [Mistral OCR section](#mistral-ocr) of this page.

### Batch processing

- Maximum batch file size: **512 MB**.
- Maximum pending requests per Workspace: **1,000,000**.
- Inline batch requests (sent in the job creation body): fewer than **10,000** requests and at most **2.5 MiB** (2,621,440 bytes) of request body. A larger body returns HTTP 400 with an HTML page: use a batch file instead.
- Batch jobs are processed asynchronously; completion time depends on queue depth and request complexity.

### Streaming

- Streaming connections time out after **10 minutes** of inactivity.
- `stream_options.include_usage` must be explicitly set to receive token usage in stream events.
- Some client HTTP libraries may buffer streamed responses; ensure chunked transfer encoding is handled correctly.

### Function calling

- Maximum number of tools per request: **128**.
- Tool descriptions are included in the token count. Long descriptions reduce available context for messages.
- Parallel function calls are supported but may return calls in any order.
- `tool_choice: "any"` forces a tool call but doesn't guarantee which tool is selected.

### JSON mode

- When `response_format: {"type": "json_object"}` is set, the model always returns valid JSON.
- You must include "JSON" in the system or user prompt. Otherwise the model may produce an infinite whitespace stream.
- JSON mode doesn't guarantee adherence to a specific schema. Use function calling for structured outputs.

### Vision

- Maximum image size: **20 MB** per image.
- Supported formats: PNG, JPG, JPEG, GIF, WEBP.
- Maximum images per request depends on the model and total token budget.
- Images are resized internally; very small images may lose detail.

### Audio transcription

- Supported formats: WAV, MP3, FLAC, OGG, WEBM.
- Maximum audio duration: **60 minutes**.
- Maximum file size: **500 MB**.
- Transcription is optimized for clear speech; heavy background noise reduces accuracy.

### Mistral OCR

Mistral OCR extracts the text of PDFs, images, and other documents with optical character recognition (OCR). Each [Mistral OCR](/studio/document-processing) request processes one document, within the file formats, size and page limits, and rate limits in the following sections.

#### Mistral OCR file formats

Mistral OCR accepts the following file formats. It detects the format from the file content, not from the file extension:

| File type | Formats                                                                                                                                                                                                                                   |
| --------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Images    | JPEG (`.jpg`, `.jpeg`), PNG (`.png`), AVIF (`.avif`), TIFF (`.tiff`), GIF (`.gif`, not animated), HEIF (`.heif`), HEIC (`.heic`), BMP (`.bmp`), and WebP (`.webp`)                                                                        |
| Documents | PDF (`.pdf`), DOCX (`.docx`), DOC (`.doc`), ODT (`.odt`), PPTX (`.pptx`), PPT (`.ppt`), XLSX (`.xlsx`), CSV (`.csv`), and EPUB (`.epub`)                                                                                                  |
| Email     | EML (`.eml`)                                                                                                                                                                                                                              |
| Text      | Plain text (`.txt`) and other text files, such as Markdown, JSON, YAML, HTML, and source code. Mistral OCR returns their content as plain text, without converting the markup.                                                            |

`image_url` accepts images only. The Files API doesn't accept EPUB, DOC, or EML uploads: send these formats as a public URL or a Base64 data URI in `document_url`.

To send each type of file in a request, refer to [Send a document to Mistral OCR](/studio/document-processing/process-documents#send-a-document-to-mistral-ocr).

#### Mistral OCR document size and page limits

Each document that you send to Mistral OCR must be 50 MB or less. A PDF can have up to 1,000 pages, even when `pages` selects fewer, and an XLSX file can have up to 100 worksheets. DOC and PPT files are converted to PDF first, so the page limit applies to them too. The same limits apply when you [ask questions about a document](/studio/document-processing/document-qna) or [extract structured data with Mistral OCR annotations](/studio/document-processing/annotations). A document with too many pages returns a `400` error with the code `3730`.

#### Uploaded files for Mistral OCR

Files that you upload to the Files API with `purpose` set to `ocr` follow the [file upload limits](#file-uploads), including how long the Files API keeps them. The Files API accepts larger files than Mistral OCR processes: an uploaded file must also be within the [Mistral OCR document size and page limits](#mistral-ocr-document-size-and-page-limits).

#### Mistral OCR Playground limits

The Playground in Studio holds up to 10 documents at a time, each 50 MB or less. The limit of 1,000 pages for each document also applies. To process other documents, select **Start over**. To use the Playground, refer to [Try Mistral OCR in the Playground](/studio/document-processing#try-mistral-ocr-in-the-playground).

#### Mistral OCR rate limits

Mistral OCR has two rate limits that apply together: pages per minute and requests per minute. A request fails with HTTP 429 when it exceeds either one. To check your current limits, refer to [Rate limits](#rate-limits). Each request uses pages from this budget. The following table shows how Mistral OCR counts the pages of each file type:

| File type                                         | Pages counted                                                                  |
| ------------------------------------------------- | ------------------------------------------------------------------------------ |
| PDF                                               | One page for each processed page. With `pages`, only the selected pages count. |
| DOC and PPT                                       | One page for each page of the document after conversion to PDF                 |
| Image                                             | One page                                                                       |
| PPTX                                              | One page for each slide                                                        |
| XLSX                                              | One page for each worksheet                                                    |
| DOCX, EPUB, CSV, and every other supported format | One page for each document, whatever its length                                |

`usage_info.pages_processed` in the response gives the number of pages counted. Billing and rate limits use the same number.

OCR responses can include the following headers, which report your page budget. Batch requests don't return them.

| Header                                   | Value                                                 |
| ---------------------------------------- | ----------------------------------------------------- |
| `x-ratelimit-limit-ocr-pages-minute`     | Number of pages allowed per minute                    |
| `x-ratelimit-remaining-ocr-pages-minute` | Number of pages left in the current one-minute window |
| `x-ratelimit-ocr-pages-query-cost`       | Number of pages that the request used                 |

For the causes and fixes of `429 Too Many Requests` errors, refer to the [429 error in the error glossary](/resources/error-glossary#n429-too-many-requests). Requests sent through [Batch processing](/inference/batch-processing) don't count against these limits.

#### Mistral OCR languages

Mistral OCR recognizes the languages listed in the [OCR section of Supported languages](/resources/languages#ocr). Mistral OCR has no request parameter for the document language.

#### Minimum Mistral OCR model versions

Some output options need a minimum Mistral OCR model:

| Output option                           | Parameter                          | Models                                                       |
| --------------------------------------- | ---------------------------------- | ------------------------------------------------------------ |
| Tables returned separately              | `table_format`                     | OCR 3 (`mistral-ocr-2512`) or OCR 4.1 (`mistral-ocr-4-1`)    |
| Headers and footers returned separately | `extract_header`, `extract_footer` | OCR 3 (`mistral-ocr-2512`) or OCR 4.1 (`mistral-ocr-4-1`)    |
| Content blocks with bounding boxes      | `include_blocks`                   | OCR 4.1 (`mistral-ocr-4-1`)                                  |

OCR 3 accepts `include_blocks` and returns an empty `blocks` list. `mistral-ocr-latest` points to OCR 4.1 (`mistral-ocr-4-1`) on every endpoint. The `mistral-ocr-4` alias works on the global and EU endpoints but not on `api.us.mistral.ai`. To use each option, refer to [Get tables, images, and page structure](/studio/document-processing/process-documents#get-tables-images-and-page-structure).

### Output marking

These limits apply to watermarks and Content Credentials. See [Output marking and detection](/resources/ai-act-output-marking).

- Text under about 200 tokens (about 100 to 200 words) is watermarked, but it's too short to detect reliably. Longer text is easier to detect. Repeated passages carry less signal.
- Sampling settings affect detection. Lowering `temperature`, `top_p`, or `top_k`, setting `min_p`, or adding presence, frequency, or repetition penalties leaves less room for the watermark.
- Constrained output carries less signal. Structured outputs (JSON mode or `response_format`), grammars, and low-entropy tasks such as code, math, or tightly constrained prompts leave fewer possible continuations for the watermark.
- Edits can remove marking. Editing, converting, or saving a file again in another application can remove its Content Credentials. Heavily editing, paraphrasing, or translating text weakens the watermark. Copying, pasting, or taking a screenshot of text doesn't remove it.
- Speech-to-text transcriptions, OCR results including annotations, and source code aren't marked.
- A generic C2PA tool may show Mistral Content Credentials as "untrusted". These tools check the signer against the C2PA trust list, a list of signers that the C2PA has reviewed and approved. When a signer isn't on that list, the tool shows its Content Credentials as "untrusted". This doesn't mean the Content Credentials are invalid: the tool can still confirm that the file hasn't changed since Mistral signed it. Mistral's detection API trusts Mistral signatures.
- Tools that support C2PA read Content Credentials only. They can't detect a watermark.

### Regional availability

- The global Mistral API endpoint doesn't commit to a specific inference location. To process inference within a chosen geography, use a regional endpoint (`api.eu.mistral.ai` or `api.us.mistral.ai`); see [Regional inference](/inference/regional-inference).
- Some models may not be available in all regions. Check the [models page](/models) for details.
