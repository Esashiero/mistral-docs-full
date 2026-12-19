# Mistral OCR Overview

Source: /studio/document-processing

> Mistral OCR extracts the text, tables, images, and layout of PDFs, images, and other documents, and returns each page as Markdown in a JSON response, with optional bounding boxes, confidence scores, and fields you define.

Mistral OCR uses optical character recognition (OCR) to extract the text and structure of PDFs, scanned documents, and images. It returns each page as Markdown in a JSON response. Optional outputs add content blocks, bounding boxes, confidence scores, tables, images, and fields that you define in a JSON schema.

Call Mistral OCR through the OCR endpoint, `POST /v1/ocr`, or with `client.ocr.process` in the Python and TypeScript SDKs. For every request and response field, refer to the [OCR API reference](/api/endpoint/ocr).

Mistral OCR has two models: OCR 4.1 (`mistral-ocr-4-1`) and OCR 3 (`mistral-ocr-2512`). `mistral-ocr-latest` points to OCR 4.1. The `mistral-ocr-4` alias works on the global and EU endpoints but not on `api.us.mistral.ai`, so use the full model ID or `mistral-ocr-latest` there.

### Ways to use Mistral OCR

Use Mistral OCR in four ways, depending on how you work, your volume, and where your documents must stay:

| Deployment option | Use it to                                                                                                   | Learn more                                                                                                       |
| ----------------- | ----------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| API               | Add OCR to your application with the OCR endpoint.                                                          | [Process a PDF from a public URL](/studio/document-processing/process-documents#process-a-pdf-from-a-public-url) |
| Playground        | Try Mistral OCR on your documents in Studio, without writing code.                                          | [Try Mistral OCR in the Playground](#try-mistral-ocr-in-the-playground)                                          |
| Batch API         | Process many documents asynchronously, at a lower cost than synchronous requests.                           | [Batch processing](/inference/batch-processing)                                                                  |
| Self-hosted       | Run Mistral OCR on your own infrastructure, so documents never leave it. Available to enterprise customers. | Contact your Mistral account team                                                                              |

To extract fields that you define in a JSON schema, refer to [Extract structured data with Mistral OCR annotations](/studio/document-processing/annotations). To ask questions about a document, refer to [Ask questions about a document with Document QnA](/studio/document-processing/document-qna). For Mistral OCR prices, refer to [Pricing](/inference/pricing).

### What Mistral OCR returns

Every response contains the text of each page as Markdown. The other outputs depend on the request parameters. The following table lists each output.

| Output                            | What you get                                                                                                                                                                                                                                                   | Learn more                                                                                                                                       |
| --------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| Text                              | Each page as Markdown in `pages[].markdown`, including handwritten text.                                                                                                                                                                                       | [Process a PDF from a public URL](/studio/document-processing/process-documents#process-a-pdf-from-a-public-url)                                 |
| Content blocks and bounding boxes | Typed blocks, such as text, tables, and signatures, in reading order, each with pixel coordinates. `include_blocks` defaults to `true`: set it to `false` to leave out blocks. Requires OCR 4.1 (`mistral-ocr-4-1`).                                           | [Locate content with blocks and bounding boxes](/studio/document-processing/process-documents#locate-content-with-blocks-and-bounding-boxes)     |
| Confidence scores                 | Scores from 0 to 1 for each page, block, or word. Off by default: set `confidence_scores_granularity` to `page`, `block`, or `word`.                                                                                                                           | [Review uncertain results with confidence scores](/studio/document-processing/process-documents#review-uncertain-results-with-confidence-scores) |
| Tables                            | Inline in the Markdown by default. Set `table_format` to `markdown` or `html` to return tables separately in `pages[].tables`. HTML tables keep merged cells with `rowspan` and `colspan`. Requires OCR 3 (`mistral-ocr-2512`) or OCR 4.1 (`mistral-ocr-4-1`). | [Return tables separately](/studio/document-processing/process-documents#return-tables-separately)                                               |
| Images                            | Images embedded in each page, listed in `pages[].images` with an ID and coordinates. Set `include_image_base64` to `true` to get the image data.                                                                                                               | [Extract embedded images](/studio/document-processing/process-documents#extract-embedded-images)                                                 |
| Headers and footers               | Page headers and footers in the `header` and `footer` fields, instead of in the Markdown. Off by default: set `extract_header` or `extract_footer` to `true`. Requires OCR 3 (`mistral-ocr-2512`) or OCR 4.1 (`mistral-ocr-4-1`).                              | [Separate headers and footers](/studio/document-processing/process-documents#separate-headers-and-footers)                                       |
| Hyperlinks                        | The URLs of the links in each page, in `pages[].hyperlinks`.                                                                                                                                                                                                   | [OCR API reference](/api/endpoint/ocr)                                                                                                           |
| Equations                         | Mathematical notation as LaTeX, for inline and display equations.                                                                                                                                                                                              | [OCR API reference](/api/endpoint/ocr)                                                                                                           |
| Signatures                        | Blocks with the type `signature`, each with its own bounding box.                                                                                                                                                                                              | [Check a signature block's confidence score](/studio/document-processing/process-documents#check-a-signature-block-s-confidence-score)           |
| Annotations                       | Fields that you define in a JSON schema, extracted from the whole document with `document_annotation_format`, or from each image with `bbox_annotation_format`.                                                                                                | [Extract structured data with Mistral OCR annotations](/studio/document-processing/annotations)                                                  |

### Hidden text in Mistral OCR output

Mistral OCR returns all the text in a document, and doesn't filter or sanitize it. The output can contain text that is hidden when the document is displayed or printed, such as text in the same color as the background, very small fonts, hidden layers, and text behind images.

To find unexpected content, check the blocks and the confidence scores of each page. For how to read them, refer to [Locate content with blocks and bounding boxes](/studio/document-processing/process-documents#locate-content-with-blocks-and-bounding-boxes) and [Review uncertain results with confidence scores](/studio/document-processing/process-documents#review-uncertain-results-with-confidence-scores). Before you pass the output to a model or an application, check it the same way as any other untrusted input.

### Supported documents and inputs

Mistral OCR accepts PDFs, images, and other documents, such as DOCX, PPTX, and XLSX files, emails, and text files. Send them as a public URL, a Base64 data URI, or a file uploaded to the Files API. For the request format of each input, refer to [Send a document to Mistral OCR](/studio/document-processing/process-documents#send-a-document-to-mistral-ocr). For supported formats, size limits, and languages, refer to [Known limitations](/resources/known-limitations#mistral-ocr).

### Try Mistral OCR in the Playground

The Playground in Studio runs Mistral OCR on your own documents, without code. Use it to check the output on your documents before you write code.

1. In [Studio](https://console.mistral.ai/build/document-ai/ocr-playground), select **Document AI** in the sidebar.
2. Select **Upload files**, and choose a PDF or an image. You can also drag and drop files, or select **Add a URL**.

   ![The Document AI page in Studio, with the Upload files button for adding documents.](/images/ocr_playground_upload.png)

3. Optional: To extract fields that you define, such as a name or an ID number, set **Response Format** to a JSON schema in the **Configure** step.
4. Select **Run**. The response panel shows the result.
5. Select **Download** to save the result.

For the limits that apply to Playground uploads, refer to [Known limitations](/resources/known-limitations#mistral-ocr).

### Data handling in Mistral OCR

Mistral OCR processes a document sent by public URL or as Base64 in a single stateless request. Mistral OCR doesn't keep the document in a persistent document store.

A file uploaded with the Files API stays in your Workspace's file storage. [Zero data retention](/admin/monitor-comply/zero-data-retention) (ZDR) doesn't cover uploaded files. For the retention period of uploaded files, refer to [File uploads](/resources/known-limitations#file-uploads) in Known limitations.

ZDR and regional endpoints control what is stored and where inference runs. For the list of subprocessors, refer to the [Trust Center subprocessors page](https://trust.mistral.ai/subprocessors).

#### Zero data retention for Mistral OCR

ZDR covers the OCR endpoint. When ZDR is on for your Organization, the inputs and outputs of `/v1/ocr` aren't stored. ZDR doesn't cover Labs and Public Preview models, or stateful services such as file storage. For eligibility and how to request it, refer to [Zero data retention](/admin/monitor-comply/zero-data-retention).

#### Regional inference for Mistral OCR

To keep inference in one region, send requests to `api.eu.mistral.ai` for the EU or `api.us.mistral.ai` for the US. A regional endpoint serves only the models hosted in its region. For configuration, refer to [Regional inference](/inference/regional-inference).

`api.eu.mistral.ai` serves every Mistral OCR model. `api.us.mistral.ai` serves `mistral-ocr-4-1`, `mistral-ocr-2512`, and `mistral-ocr-latest`.

### Limitations

Mistral OCR isn't a general-purpose computer vision API, and it isn't an end-to-end intelligent document processing platform. For the formats, sizes, and rate limits that apply to Mistral OCR, refer to [Known limitations](/resources/known-limitations#mistral-ocr).

### Related pages

- [Process PDFs and images with Mistral OCR](/studio/document-processing/process-documents): send a document and choose what the response contains.
- [Extract structured data with Mistral OCR annotations](/studio/document-processing/annotations): extract fields that you define in a JSON schema.
- [Ask questions about a document with Document QnA](/studio/document-processing/document-qna): send a document and a question to a chat model.
- [OCR API reference](/api/endpoint/ocr): find the meaning of every request and response field.
