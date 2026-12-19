# Mistral OCR 3 and new OCR API formatting options

Source: /resources/release-notes/2025-12-18-ocr-3-and-ocr-api-enhancements

> 2025-12-18 · What's new · Models, API

We released **Mistral OCR 3** (`mistral-ocr-2512`), our next-generation document extraction model, together with new layout and table controls in the OCR API. Read the [Mistral OCR 3 blog post](https://mistral.ai/news/mistral-ocr-3) for benchmarks.

## OCR API updates

- `table_format`: choose between `markdown` and `html` output formats when extracting tables from documents.
- `extract_header` and `extract_footer`: opt into extracting page headers and footers separately from body content.
- `hyperlinks` output: automatically preserve and surface embedded document hyperlinks in the OCR response.
