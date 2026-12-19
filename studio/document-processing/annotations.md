# Extract Structured Data with Mistral OCR Annotations

Source: /studio/document-processing/annotations

> Extract the fields that you define in a JSON schema from a whole document with document_annotation_format, or from each extracted image with bbox_annotation_format, in the same Mistral OCR request.

Mistral OCR annotations extract the fields that you define in a JSON schema from a document. Annotations run in the same `POST /v1/ocr` request that extracts the document's text with optical character recognition (OCR). Set `document_annotation_format` to get one set of fields for the whole document, such as the number, date, and total of an invoice. Set `bbox_annotation_format` to get one set of fields for each image that Mistral OCR extracts, such as a chart or a photo. Mistral OCR returns each annotation as a JSON string, which you parse in your code.

### How annotations work

Annotations run inside a Mistral OCR request: a vision-capable model fills JSON schemas that you define, and the response returns the results next to the Markdown of each page.

#### Annotation types

Mistral OCR has two annotation types. Each one has its own request field and its own place in the response:

| Annotation type                | Request field                | Result in the response                                                 | Use it for                                                                                        |
| ------------------------------ | ---------------------------- | ---------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| Document annotation            | `document_annotation_format` | One JSON string in `document_annotation`                               | Fields that describe the whole document, such as invoice totals, ID card fields, or shipment data |
| Bounding box (bbox) annotation | `bbox_annotation_format`     | One JSON string for each image, in `pages[].images[].image_annotation` | Fields that describe each image, such as charts, logos, stamps, signatures, or photos             |

To get both annotation types, set `document_annotation_format` and `bbox_annotation_format` in the same request. The response still contains the Markdown of each page, and the other outputs that the request asks for.

![One OCR request with annotations returns Markdown, extracted images, a document annotation, and one annotation per image.](/images/ocr_annotations_explanation.png)

#### Annotation workflow

Annotations run after OCR, inside the same request. Mistral OCR extracts the text and the images of the document, then a vision-capable model fills your schema:

- For bbox annotation, the model reads each extracted image separately, with the `bbox_annotation_format` schema.
- For document annotation, the model reads the Markdown of the document and some of its extracted images, with the `document_annotation_format` schema and the optional `document_annotation_prompt`.

Document annotation reads only the first eight extracted images. For the size and page limits of a document, refer to [Known limitations](/resources/known-limitations#mistral-ocr).

### Prerequisites

To run the examples on this page, you need:

- The [prerequisites for Mistral OCR](/studio/document-processing/process-documents#prerequisites): an API key, and the SDK or curl
- For Python: Pydantic, `pip install pydantic`
- For TypeScript: Zod, `npm install zod`

### Define the fields to extract

An annotation format is a JSON schema wrapped in a response format object. Annotation formats accept only the `json_schema` type, not a bare JSON schema. The response format object has the following fields:

| Field                     | Type    | Required | Description                                                                                                                                    |
| ------------------------- | ------- | -------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| `type`                    | String  | Yes      | Set to `json_schema`.                                                                                                                          |
| `json_schema.name`        | String  | Yes      | The name of the schema.                                                                                                                        |
| `json_schema.schema`      | Object  | Yes      | The JSON schema of the fields to extract. In the Python SDK, the field is `schema_definition`. In the TypeScript SDK, it's `schemaDefinition`. |
| `json_schema.description` | String  | No       | A description of the schema.                                                                                                                   |
| `json_schema.strict`      | Boolean | No       | Default: `false`. The SDK helpers set it to `true`.                                                                                            |

The SDKs build this object from a Pydantic model or a Zod object, so you don't write the JSON schema by hand:

- Python: `response_format_from_pydantic_model` from `mistralai.extra` takes a Pydantic model class. It sets `strict` to `true` and adds `additionalProperties: false` to each object of the schema.
- TypeScript: `responseFormatFromZodObject` from `@mistralai/mistralai/extra/structChat` takes a Zod object. It sets `strict` to `true` and adds `additionalProperties: false`.

> **Info:**
>
> `responseFormatFromZodObject` turns optional fields into required fields that can be `null`. A field that the document doesn't have comes back as `null`, not missing. Check for `null` before you use a value.

The model uses the description of each field as an instruction during annotation. Write descriptions that say what the field contains and in which format. For example: "Total as a plain decimal with a dot separator, no thousands separator." JSON schemas accept nested objects, arrays, and enums.

### Annotate documents and images

A request can annotate the whole document, each image that Mistral OCR extracts from it, or both. Each annotation type takes its own JSON schema, written as in [Define the fields to extract](#define-the-fields-to-extract).

#### Annotate a whole document

Set `document_annotation_format` to the schema of the fields to extract. The following example extracts the language, the chapter titles, and the URLs from the first eight pages of an arXiv paper. Mistral OCR returns `document_annotation` as a JSON string, so the example parses it and validates it against the schema:

**python**

```python
import os

from mistralai.client import Mistral
from mistralai.extra import response_format_from_pydantic_model
from pydantic import BaseModel, Field

class Document(BaseModel):
    language: str = Field(..., description="The language of the document.")
    chapter_titles: list[str] = Field(..., description="List of chapter titles found in the document.")
    urls: list[str] = Field(..., description="List of URLs found in the document.")

document_annotation_prompt = """
Extract the following from the provided PDF document:
- Language (e.g., "English")
- All chapter/section titles (e.g., ["Abstract", "1 Introduction"])
- All URLs (e.g., ["https://example.com"])
Be precise and include only exact matches.
"""

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

ocr_response = client.ocr.process(
    model="mistral-ocr-latest",
    document={
        "type": "document_url",
        "document_url": "https://arxiv.org/pdf/2410.07073",
    },
    pages=list(range(8)),
    document_annotation_format=response_format_from_pydantic_model(Document),
    document_annotation_prompt=document_annotation_prompt,
)

# document_annotation is a JSON string: parse it and validate it against the schema.
if ocr_response.document_annotation:
    annotation = Document.model_validate_json(ocr_response.document_annotation)
    print(annotation.model_dump_json(indent=2))
```

**typescript**

```typescript
import { Mistral } from '@mistralai/mistralai'
import { responseFormatFromZodObject } from '@mistralai/mistralai/extra/structChat'
import { z } from 'zod'

const DocumentSchema = z.object({
  language: z.string().describe('The language of the document.'),
  chapter_titles: z.array(z.string()).describe('List of chapter titles found in the document.'),
  urls: z.array(z.string()).describe('List of URLs found in the document.'),
})

const documentAnnotationPrompt = `
Extract the following from the provided PDF document:
- Language (e.g., "English")
- All chapter/section titles (e.g., ["Abstract", "1 Introduction"])
- All URLs (e.g., ["https://example.com"])
Be precise and include only exact matches.
`

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY })

const ocrResponse = await client.ocr.process({
  model: 'mistral-ocr-latest',
  document: {
    type: 'document_url',
    documentUrl: 'https://arxiv.org/pdf/2410.07073',
  },
  pages: Array.from({ length: 8 }, (_, i) => i),
  documentAnnotationFormat: responseFormatFromZodObject(DocumentSchema),
  documentAnnotationPrompt,
})

// documentAnnotation is a JSON string: parse it and validate it against the schema.
if (ocrResponse.documentAnnotation) {
  const annotation = DocumentSchema.parse(JSON.parse(ocrResponse.documentAnnotation))
  console.log(JSON.stringify(annotation, null, 2))
}
```

**curl**

```bash
curl https://api.mistral.ai/v1/ocr \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -d '{
    "model": "mistral-ocr-latest",
    "document": {
      "type": "document_url",
      "document_url": "https://arxiv.org/pdf/2410.07073"
    },
    "pages": [0, 1, 2, 3, 4, 5, 6, 7],
    "document_annotation_format": {
      "type": "json_schema",
      "json_schema": {
        "name": "document_annotation",
        "strict": true,
        "schema": {
          "title": "DocumentAnnotation",
          "type": "object",
          "properties": {
            "language": {
              "title": "Language",
              "description": "The language of the document.",
              "type": "string"
            },
            "chapter_titles": {
              "title": "Chapter_Titles",
              "description": "List of chapter titles found in the document.",
              "type": "array",
              "items": { "type": "string" }
            },
            "urls": {
              "title": "urls",
              "description": "List of URLs found in the document.",
              "type": "array",
              "items": { "type": "string" }
            }
          },
          "required": ["language", "chapter_titles", "urls"],
          "additionalProperties": false
        }
      }
    },
    "document_annotation_prompt": "Extract the following from the provided PDF document:\n- Language (e.g., \"English\")\n- All chapter/section titles (e.g., [\"Abstract\", \"1 Introduction\"])\n- All URLs (e.g., [\"https://example.com\"])\nBe precise and include only exact matches."
  }' \
  -o ocr_annotation_response.json

# document_annotation is a JSON string: parse it with fromjson.
jq '.document_annotation | fromjson' ocr_annotation_response.json
```

The output is the annotation, parsed from the JSON string:

```json
{
  "language": "English",
  "chapter_titles": [
    "Abstract",
    "1 Introduction",
    "2 Architectural details",
    "2.1 Multimodal Decoder",
    …
  ],
  "urls": [
    "https://mistral.ai/news/pixtral-12b/",
    "https://github.com/mistralai/mistral-inference/",
    …
  ]
}
```

The rest of the response is a regular OCR response, with the Markdown of each page in `pages`. In the TypeScript SDK, the field is `documentAnnotation`. For every field of the response, refer to the [OCR API reference](/api/endpoint/ocr).

#### Guide document annotation with a prompt

`document_annotation_prompt` adds instructions for document annotation, such as the context of your use case or how to handle a value that the document doesn't contain. It's optional, it requires `document_annotation_format`, and it applies to the whole document. When the output doesn't match what you expect, add context about your use case to the prompt, and make its instructions more precise.

#### Annotate each extracted image

Set `bbox_annotation_format` to get one annotation for each image that Mistral OCR extracts from the document. Mistral OCR returns each annotation as a JSON string in the `image_annotation` field of the image, in the page's `images` list. The following example describes each image in the first eight pages of an arXiv paper, then parses each annotation:

**python**

```python
import os

from mistralai.client import Mistral
from mistralai.extra import response_format_from_pydantic_model
from pydantic import BaseModel, Field

class Image(BaseModel):
    image_type: str = Field(..., description="The type of the image.")
    short_description: str = Field(..., description="A description in English describing the image.")
    summary: str = Field(..., description="Summarize the image.")

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

ocr_response = client.ocr.process(
    model="mistral-ocr-latest",
    document={
        "type": "document_url",
        "document_url": "https://arxiv.org/pdf/2410.07073",
    },
    pages=list(range(8)),
    bbox_annotation_format=response_format_from_pydantic_model(Image),
)

# Each image_annotation is a JSON string: parse it and validate it against the schema.
for page in ocr_response.pages:
    for image in page.images:
        if image.image_annotation:
            annotation = Image.model_validate_json(image.image_annotation)
            print(f"Page {page.index}, {image.id}:")
            print(annotation.model_dump_json(indent=2))
```

**typescript**

```typescript
import { Mistral } from '@mistralai/mistralai'
import { responseFormatFromZodObject } from '@mistralai/mistralai/extra/structChat'
import { z } from 'zod'

const ImageSchema = z.object({
  image_type: z.string().describe('The type of the image.'),
  short_description: z.string().describe('A description in English describing the image.'),
  summary: z.string().describe('Summarize the image.'),
})

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY })

const ocrResponse = await client.ocr.process({
  model: 'mistral-ocr-latest',
  document: {
    type: 'document_url',
    documentUrl: 'https://arxiv.org/pdf/2410.07073',
  },
  pages: Array.from({ length: 8 }, (_, i) => i),
  bboxAnnotationFormat: responseFormatFromZodObject(ImageSchema),
})

// Each imageAnnotation is a JSON string: parse it and validate it against the schema.
for (const page of ocrResponse.pages) {
  for (const image of page.images) {
    if (!image.imageAnnotation) continue
    const annotation = ImageSchema.parse(JSON.parse(image.imageAnnotation))
    console.log(`Page ${page.index}, ${image.id}:`)
    console.log(JSON.stringify(annotation, null, 2))
  }
}
```

**curl**

```bash
curl https://api.mistral.ai/v1/ocr \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -d '{
    "model": "mistral-ocr-latest",
    "document": {
      "type": "document_url",
      "document_url": "https://arxiv.org/pdf/2410.07073"
    },
    "pages": [0, 1, 2, 3, 4, 5, 6, 7],
    "bbox_annotation_format": {
      "type": "json_schema",
      "json_schema": {
        "name": "bbox_annotation",
        "strict": true,
        "schema": {
          "title": "BBOXAnnotation",
          "type": "object",
          "properties": {
            "image_type": {
              "title": "Image_Type",
              "description": "The type of the image.",
              "type": "string"
            },
            "short_description": {
              "title": "Short_Description",
              "description": "A description in English describing the image.",
              "type": "string"
            },
            "summary": {
              "title": "Summary",
              "description": "Summarize the image.",
              "type": "string"
            }
          },
          "required": ["image_type", "short_description", "summary"],
          "additionalProperties": false
        }
      }
    }
  }' \
  -o ocr_bbox_response.json

# Each image_annotation is a JSON string: parse it with fromjson.
jq '.pages[] | .index as $page | .images[] | select(.image_annotation != null)
    | {page: $page, id, annotation: (.image_annotation | fromjson)}' ocr_bbox_response.json
```

The output of the Python and TypeScript examples starts with the following lines. The curl example prints the same annotations as JSON objects:

```text
Page 0, img-0.jpeg:
{
  "image_type": "logo",
  "short_description": "The word 'MistralAI' in bold orange and yellow gradient letters…",
  "summary": "…"
}
…
```

Bbox annotation doesn't need `include_image_base64`. Set it to `true` only when you also need the image data.

In the TypeScript SDK, the field is `imageAnnotation`. Each extracted image gets its own annotation, so the number of annotations matches the number of extracted images. To skip small images, such as logos and icons, set `image_min_size`. For the image parameters and the other fields of each image, refer to [Extract embedded images](/studio/document-processing/process-documents#extract-embedded-images).

### Validate annotation values

Annotation values come from a model, so a value can be missing, in an unexpected format, or wrong. Mistral OCR doesn't normalize values such as dates, amounts, or international bank account numbers (IBANs). Before your application uses the fields, check them in code:

1. Parse the JSON string in `document_annotation` or `image_annotation`.
2. Validate the parsed object against your schema, with Pydantic `model_validate_json` or Zod `parse`, as the examples on this page do.
3. Check each value that your application depends on: parse dates and amounts with your own code, and verify the checksum of identifiers such as IBANs.

Design the schema so these checks are possible:

- Ask for a value twice: once exactly as printed, and once in your target format. Compare both readings in code, and send a document to review when they don't match.
- Type identifiers, such as invoice numbers and customer IDs, as strings. An integer doesn't keep leading zeros: `00123` becomes `123`.
- Allow `null` for a field that a document can leave out, and say in the field description to return `null` when the value is absent. Without `null` in its type, a required field that the document doesn't contain gets an invented or placeholder value, such as `N/A`.

Annotations don't return where a value is on the page. To find it, search for the value as printed in the `content` of the page's blocks, then read the block's bounding box. For more information, refer to [Locate content with blocks and bounding boxes](/studio/document-processing/process-documents#locate-content-with-blocks-and-bounding-boxes).

### Annotate many documents

To annotate many documents at a lower cost, send OCR requests with their annotation formats through the Batch API. For the batch file format, the limits, and the pricing, refer to [Batch processing](/inference/batch-processing).

### Try annotations in the Playground

The Playground in Studio runs annotations on your own documents, without code. To extract fields from the whole document, set **Response Format** to a JSON schema in the **Configure** step. To annotate the images in the document, turn on **Annotate Images** and define its JSON schema. Then select **Run**. For the steps, refer to [Try Mistral OCR in the Playground](/studio/document-processing#try-mistral-ocr-in-the-playground).

### Limitations

Annotations have the following limitations:

- Annotation formats accept only the `json_schema` type. The `text` and `json_object` types aren't accepted.
- Annotations don't return the position of an extracted value on the page.
- Document annotation reads only the first eight extracted images.
- Document size and page limits apply to every Mistral OCR request, with or without annotations.

For the values of these limits, refer to [Known limitations](/resources/known-limitations#mistral-ocr).

Both annotation types work with OCR 3 (`mistral-ocr-2512`) and OCR 4.1 (`mistral-ocr-4-1`).

### Related pages

- [Process PDFs and images with Mistral OCR](/studio/document-processing/process-documents): send a document and choose what the response contains.
- [Ask questions about a document with Document QnA](/studio/document-processing/document-qna): send a document and a question to a chat model.
- [Extract data from documents with annotations](/resources/cookbooks/mistral-ocr-data_extraction): follow a cookbook that extracts structured data from documents.
- [OCR API reference](/api/endpoint/ocr): find the meaning of every request and response field.
