# Mistral OCR 4 released with block extraction and flexible page ranges

Source: /resources/release-notes/2026-06-23-ocr-4-and-block-extraction-api

> 2026-06-23 · What's new · Models, API

We released **Mistral OCR 4** (`mistral-ocr-4-0`), powering our Document AI stack with native paragraph-level bounding boxes and structural block labels. `mistral-ocr-latest` now points to `mistral-ocr-4-0`. Read the [OCR 4 announcement](https://mistral.ai/news/ocr-4/) for details.

## OCR API additions

- `include_blocks`: when set to `true`, each page returns a `blocks` array containing paragraph-level bounding boxes and a structural label (`text`, `title`, `list`, `table`, `image`, `equation`, `caption`, `code`, `references`, `aside_text`, `header`, `footer`, `signature`) in reading order. Learn more in the [OCR block extraction docs](/studio/document-processing/basic-ocr#block-extraction).
- Flexible `pages` parameter: now accepts a comma-separated string of page digits and ranges (e.g. `"0,1,2"`, `"0-5"`, or `"0,2-4"`) in addition to a list of integers.
