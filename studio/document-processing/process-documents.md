# Process PDFs and Images with Mistral OCR

Source: /studio/document-processing/process-documents

> Send a PDF or an image to Mistral OCR as a public URL, a Base64 data URI, or an uploaded file, get each page as Markdown, and choose which tables, images, blocks, and confidence scores the response includes.

Mistral OCR reads PDFs, images, and other documents with optical character recognition (OCR). It returns the text of each page as Markdown in a JSON response. Send the document to `POST /v1/ocr` as a public URL, a Base64 data URI, or a file uploaded to the Files API. Request parameters add tables, embedded images, content blocks with their positions, and confidence scores to the response.

### Prerequisites

To run the examples on this page, you need:

- A Mistral API key, stored in the `MISTRAL_API_KEY` environment variable
- For Python: Python 3.10 or later, and the SDK: `pip install mistralai`
- For TypeScript:
  - Node.js 22 or later
  - The SDK: `npm install @mistralai/mistralai`
  - `tsx`: `npm install -D tsx`
  - `"type": "module"` in your `package.json`
- For curl: `curl` and [`jq`](https://jqlang.org/download/)

To create an API key, refer to [Activate and generate an API key](/getting-started/quickstarts/studio/activate-and-generate-api-key). Run each TypeScript example with `npx tsx <file>.ts`.

### Send a document to Mistral OCR

Mistral OCR processes one document per request. Send it in the `document` field, with the type that matches the input:

| Input                 | `type`         | Field and value                                      | Use it when                                                                                                  |
| --------------------- | -------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| PDF at a public URL   | `document_url` | `document_url`: `<url>`                              | The PDF is at a URL that the API can reach.                                                                  |
| Local PDF             | `document_url` | `document_url`: `data:application/pdf;base64,<data>` | The PDF is on your machine or your server.                                                                   |
| Image at a public URL | `image_url`    | `image_url`: `<url>`                                 | The image is at a URL that the API can reach.                                                                |
| Local image           | `image_url`    | `image_url`: `data:image/png;base64,<data>`          | The image is on your machine or your server.                                                                 |
| Uploaded file         | `file`         | `file_id`: the ID of the uploaded file               | You uploaded the file to the Files API with `purpose` set to `ocr`, for example to process it several times. |

For example, the following `document` object sends a PDF at a public URL:

```json
{
  "document": {
    "type": "document_url",
    "document_url": "https://arxiv.org/pdf/2611.14242v1"
  }
}
```

For supported formats, size limits, and rate limits, refer to [Known limitations](/resources/known-limitations#mistral-ocr).

### Process a PDF

Send a PDF in `document_url`, as a public URL or as a Base64 data URI. To process a PDF that you uploaded to the Files API, refer to [Process an uploaded file](#process-an-uploaded-file).

#### Process a PDF from a public URL

Pass the URL in `document_url`. The following request processes the first two pages of an arXiv paper, returns tables as HTML, and saves the full response to `ocr_full_response.json`:

**python**

```python
import json
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

ocr_response = client.ocr.process(
    model="mistral-ocr-latest",
    document={
        "type": "document_url",
        "document_url": "https://arxiv.org/pdf/2611.14242v1",
    },
    pages=[0, 1],
    table_format="html",
)

with open("ocr_full_response.json", "w", encoding="utf-8") as f:
    json.dump(ocr_response.model_dump(), f, indent=2, ensure_ascii=False)
```

**typescript**

```typescript
import { writeFile } from 'node:fs/promises'

import { Mistral } from '@mistralai/mistralai'

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY })

const ocrResponse = await client.ocr.process({
  model: 'mistral-ocr-latest',
  document: {
    type: 'document_url',
    documentUrl: 'https://arxiv.org/pdf/2611.14242v1',
  },
  pages: [0, 1],
  tableFormat: 'html',
})

await writeFile('ocr_full_response.json', JSON.stringify(ocrResponse, null, 2), 'utf-8')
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
      "document_url": "https://arxiv.org/pdf/2611.14242v1"
    },
    "pages": [0, 1],
    "table_format": "html"
  }' \
  -o ocr_full_response.json
```

The saved response has one entry in `pages` for each processed page. The following excerpt shows the first page, with long values and lists shortened:

```json
{
  "pages": [
    {
      "index": 0,
      "markdown": "arXiv:2611.14242v1 [cs.MA] 10 Nov 2026\n\n# PARLEY: Evaluating LLM Collaboration Through Cooperative Asymmetric Puzzles\n\n…",
      "images": [
        {
          "id": "img-0.jpeg",
          "top_left_x": 66,
          "top_left_y": 253,
          "bottom_right_x": 723,
          "bottom_right_y": 438,
          "image_base64": null,
          "image_annotation": null
        }
      ],
      "dimensions": { "dpi": 93, "height": 1023, "width": 791 },
      "tables": [],
      "hyperlinks": ["https://arxiv.org/abs/2611.14242v1"],
      "header": null,
      "footer": null,
      "confidence_scores": null,
      "blocks": [
        {
          "top_left_x": 26,
          "top_left_y": 276,
          "bottom_right_x": 55,
          "bottom_right_y": 742,
          "content": "arXiv:2611.14242v1 [cs.MA] 10 Nov 2026",
          "confidence_scores": null,
          "type": "aside_text"
        }
      ]
    }
  ],
  "model": "mistral-ocr-latest",
  "usage_info": {
    "pages_processed": 2,
    "doc_size_bytes": 2695793
  },
  "document_annotation": null
}
```

For the meaning of each field, refer to the [OCR API reference](/api/endpoint/ocr).

#### Process a local PDF as Base64

Encode the PDF in Base64 and pass it as a data URI in `document_url`. The examples read an eight-page brochure from `LOCAL_PDF/brochure.pdf`. To download it, run:

```bash
mkdir -p LOCAL_PDF
curl -fL -o LOCAL_PDF/brochure.pdf "https://archive.org/download/synthmanual-arp-2500-brochure/arp2500brochure.pdf"
```

The command saves the brochure as `LOCAL_PDF/brochure.pdf`.

Then run OCR on the file and print the Markdown of each page:

**python**

```python
import base64
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

with open("LOCAL_PDF/brochure.pdf", "rb") as f:
    base64_pdf = base64.b64encode(f.read()).decode("utf-8")

ocr_response = client.ocr.process(
    model="mistral-ocr-latest",
    document={
        "type": "document_url",
        "document_url": f"data:application/pdf;base64,{base64_pdf}",
    },
)

for page in ocr_response.pages:
    print(page.markdown)
```

**typescript**

```typescript
import { readFile } from 'node:fs/promises'

import { Mistral } from '@mistralai/mistralai'

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY })

const base64Pdf = (await readFile('LOCAL_PDF/brochure.pdf')).toString('base64')

const ocrResponse = await client.ocr.process({
  model: 'mistral-ocr-latest',
  document: {
    type: 'document_url',
    documentUrl: `data:application/pdf;base64,${base64Pdf}`,
  },
})

for (const page of ocrResponse.pages) {
  console.log(page.markdown)
}
```

**curl**

```bash
# A Base64 PDF is too large for a command-line argument: build the request body in a file.
{
  printf '{"model":"mistral-ocr-latest","document":{"type":"document_url","document_url":"data:application/pdf;base64,'
  base64 < LOCAL_PDF/brochure.pdf | tr -d '\n'
  printf '"}}'
} > request.json

curl -sS https://api.mistral.ai/v1/ocr \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  --data @request.json | jq -r '.pages[].markdown'
```

The output starts with the Markdown of the first page:

```markdown
# THE ARP 2500

# ELECTRONIC MUSIC

# SYNTHESIZER

![img-0.jpeg](img-0.jpeg)

![img-1.jpeg](img-1.jpeg)

![img-2.jpeg](img-2.jpeg)

ARP INSTRUMENTS, INC., 320 Needham Street, Newton, Massachusetts 02164
```

Each image line, such as `![img-0.jpeg](img-0.jpeg)`, is a placeholder for an image on the page. The page's `images` list has an entry with the same `id` and the image's coordinates. To get the image data and save the images, refer to [Extract embedded images](#extract-embedded-images).

### Process an image

Send an image in `image_url`, as a public URL or as a Base64 data URI. Mistral OCR processes an image as a single page.

#### Process an image from a public URL

Pass the URL in `image_url`. The following request processes a photo of a parking receipt and prints the Markdown of the page:

**python**

```python
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

ocr_response = client.ocr.process(
    model="mistral-ocr-latest",
    document={
        "type": "image_url",
        "image_url": "https://raw.githubusercontent.com/mistralai/cookbook/refs/heads/main/mistral/ocr/receipt.png",
    },
)

print(ocr_response.pages[0].markdown)
```

**typescript**

```typescript
import { Mistral } from '@mistralai/mistralai'

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY })

const ocrResponse = await client.ocr.process({
  model: 'mistral-ocr-latest',
  document: {
    type: 'image_url',
    imageUrl: 'https://raw.githubusercontent.com/mistralai/cookbook/refs/heads/main/mistral/ocr/receipt.png',
  },
})

console.log(ocrResponse.pages[0].markdown)
```

**curl**

```bash
curl -sS https://api.mistral.ai/v1/ocr \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -d '{
    "model": "mistral-ocr-latest",
    "document": {
      "type": "image_url",
      "image_url": "https://raw.githubusercontent.com/mistralai/cookbook/refs/heads/main/mistral/ocr/receipt.png"
    }
  }' | jq -r '.pages[0].markdown'
```

The output starts with the following lines:

```markdown
# PLACE FACE UP ON DASH

CITY OF PALO ALTO

NOT VALID FOR
ONSTREET PARKING

Expiration Date/Time

# 11:59 PM

AUG 19, 2024

Purchase Date/Time: 01:34pm Aug 19, 2024

Total Due: $15.00
```

An image is one page: the response has one entry in `pages`, with `index` set to `0`. Its `dimensions` field gives the size of the image in pixels. The coordinates of blocks and images are relative to that size. For the meaning of each field, refer to the [OCR API reference](/api/endpoint/ocr).

#### Process a local image as Base64

To process an image that's on your machine or your server, encode it in Base64 and pass it as a data URI in `image_url`. The data URI starts with the media type of the image, such as `data:image/png;base64,` for a PNG file or `data:image/jpeg;base64,` for a JPEG file. The examples read the parking receipt from the previous section, saved as `LOCAL_IMAGE/receipt.png`. To download it, run:

```bash
mkdir -p LOCAL_IMAGE
curl -fL -o LOCAL_IMAGE/receipt.png "https://raw.githubusercontent.com/mistralai/cookbook/refs/heads/main/mistral/ocr/receipt.png"
```

Then run OCR on the image and print its Markdown:

**python**

```python
import base64
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

with open("LOCAL_IMAGE/receipt.png", "rb") as f:
    base64_image = base64.b64encode(f.read()).decode("utf-8")

ocr_response = client.ocr.process(
    model="mistral-ocr-latest",
    document={
        "type": "image_url",
        "image_url": f"data:image/png;base64,{base64_image}",
    },
)

print(ocr_response.pages[0].markdown)
```

**typescript**

```typescript
import { readFile } from 'node:fs/promises'

import { Mistral } from '@mistralai/mistralai'

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY })

const base64Image = (await readFile('LOCAL_IMAGE/receipt.png')).toString('base64')

const ocrResponse = await client.ocr.process({
  model: 'mistral-ocr-latest',
  document: {
    type: 'image_url',
    imageUrl: `data:image/png;base64,${base64Image}`,
  },
})

console.log(ocrResponse.pages[0].markdown)
```

**curl**

```bash
# A Base64 image is too large for a command-line argument: build the request body in a file.
{
  printf '{"model":"mistral-ocr-latest","document":{"type":"image_url","image_url":"data:image/png;base64,'
  base64 < LOCAL_IMAGE/receipt.png | tr -d '\n'
  printf '"}}'
} > request.json

curl -sS https://api.mistral.ai/v1/ocr \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  --data @request.json | jq -r '.pages[0].markdown'
```

The output starts with the Markdown of the receipt:

```markdown
# PLACE FACE UP ON DASH

CITY OF PALO ALTO

NOT VALID FOR
ONSTREET PARKING

…
```

### Process an uploaded file

Upload the file once with `purpose` set to `ocr`, then pass its ID to the OCR endpoint. Use an uploaded file when you process the same file several times. The examples upload a PDF. The same steps work for images and the other supported formats. The steps are:

1. Upload the file and note the file ID it returns.
2. Run OCR on the uploaded file.
3. Optional: get a signed URL for the file.
4. Delete the file when you no longer need it.

The examples use an arXiv paper. To download it, run:

```bash
curl -fL -o 2201.04234v3.pdf https://arxiv.org/pdf/2201.04234v3
```

The command saves the paper as `2201.04234v3.pdf` in the current folder.

#### Upload a file to the Files API

Upload the PDF to the Files API with `purpose` set to `ocr`. The response contains the file ID that the OCR request uses.

By default, an uploaded file is visible to your whole Workspace. [Zero data retention](/admin/monitor-comply/zero-data-retention) doesn't cover uploaded files. For more information, refer to [Data handling in Mistral OCR](/studio/document-processing#data-handling-in-mistral-ocr).

The Files API keeps an uploaded file until you delete it, unless you set `expiry` when you upload it. For details, refer to [File uploads](/resources/known-limitations#file-uploads).

**python**

```python
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

uploaded_pdf = client.files.upload(
    file={
        "file_name": "2201.04234v3.pdf",
        "content": open("2201.04234v3.pdf", "rb"),
    },
    purpose="ocr",
)
print(f"Uploaded file ID: {uploaded_pdf.id}")
```

**typescript**

```typescript
import { readFileSync } from 'node:fs'

import { Mistral } from '@mistralai/mistralai'

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY })

const uploadedPdf = await client.files.upload({
  file: {
    fileName: '2201.04234v3.pdf',
    content: readFileSync('2201.04234v3.pdf'),
  },
  purpose: 'ocr',
})
console.log(`Uploaded file ID: ${uploadedPdf.id}`)
```

**curl**

```bash
id=$(curl -sS https://api.mistral.ai/v1/files \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -F purpose="ocr" \
  -F file="@2201.04234v3.pdf" | jq -r '.id')
echo "Uploaded file ID: $id"
```

The output shows the ID of the uploaded file:

```text
Uploaded file ID: 123e4567-e89b-12d3-a456-426614174000
```

#### Run OCR on an uploaded file

Pass the file ID in a `document` of type `file`. The following code uses the `client` and file ID from [Upload a file to the Files API](#upload-a-file-to-the-files-api) and prints the Markdown of the first two pages:

**python**

```python
ocr_response = client.ocr.process(
    model="mistral-ocr-latest",
    document={
        "type": "file",
        "file_id": uploaded_pdf.id,
    },
    pages=[0, 1],
)

for page in ocr_response.pages:
    print(page.markdown)
```

**typescript**

```typescript
const ocrResponse = await client.ocr.process({
  model: 'mistral-ocr-latest',
  document: {
    type: 'file',
    fileId: uploadedPdf.id,
  },
  pages: [0, 1],
})

for (const page of ocrResponse.pages) {
  console.log(page.markdown)
}
```

**curl**

```bash
curl -sS https://api.mistral.ai/v1/ocr \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -d "{
    \"model\": \"mistral-ocr-latest\",
    \"document\": {\"type\": \"file\", \"file_id\": \"$id\"},
    \"pages\": [0, 1]
  }" | jq -r '.pages[].markdown'
```

The output starts with the Markdown of the first page:

```markdown
arXiv:2201.04234v3 [cs.LG] 15 Oct 2022

Published as a conference paper at ICLR 2022

# LEVERAGING UNLABELED DATA TO PREDICT OUT-OF-DISTRIBUTION PERFORMANCE
```

#### Get a signed URL for an uploaded file

A signed URL lets another service, or a `document_url` request, read the uploaded file without your API key. Anyone who has the URL can download the file until it expires. Set `expiry` to the number of hours the URL stays valid. For the allowed range and the default, refer to the [Files API reference](/api/endpoint/files). The examples use the `client` and file ID from [Upload a file to the Files API](#upload-a-file-to-the-files-api):

**python**

```python
signed_url = client.files.get_signed_url(file_id=uploaded_pdf.id, expiry=1)
print(signed_url.url)
```

**typescript**

```typescript
const signedUrl = await client.files.getSignedUrl({ fileId: uploadedPdf.id, expiry: 1 })
console.log(signedUrl.url)
```

**curl**

```bash
curl -sS "https://api.mistral.ai/v1/files/$id/url?expiry=1" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" | jq -r '.url'
```

The output is a temporary `https://` URL that expires after the number of hours set in `expiry`.

#### Delete an uploaded file

Delete an uploaded file when you no longer need it. The examples use the `client` and file ID from [Upload a file to the Files API](#upload-a-file-to-the-files-api):

**python**

```python
print(client.files.delete(file_id=uploaded_pdf.id))
```

**typescript**

```typescript
console.log(await client.files.delete({ fileId: uploadedPdf.id }))
```

**curl**

```bash
curl -sS -X DELETE "https://api.mistral.ai/v1/files/$id" \
  -H "Authorization: Bearer $MISTRAL_API_KEY"
```

The output confirms the deletion:

```json
{ "id": "123e4567-e89b-12d3-a456-426614174000", "object": "file", "deleted": true }
```

### Get tables, images, and page structure

Request parameters control what each page of the response contains, besides its Markdown. All of them are optional. Python uses the names in the table. TypeScript uses camelCase, such as `tableFormat`.

| Parameter                          | Type                        | Default   | Description                                                                                                                                                                                                                     |
| ---------------------------------- | --------------------------- | --------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `pages`                            | List of integers, or string | All pages | Selects the pages to process, numbered from 0. Accepts a list such as `[0, 1]`, or a string of numbers and ranges such as `"0,2-4"`.                                                                                            |
| `table_format`                     | `markdown` or `html`        | Not set   | Returns tables separately in `pages[].tables`, in the chosen format. When not set, tables stay inline in the Markdown.                                                                                                          |
| `include_image_base64`             | Boolean                     | Not set   | Returns the data of each extracted image in `images[].image_base64` when set to `true`. When not set, `image_base64` is `null`.                                                                                                 |
| `image_limit`                      | Integer                     | Not set   | Sets the maximum number of images to extract from the whole document, across all pages.                                                                                                                                         |
| `image_min_size`                   | Integer                     | Not set   | Sets the minimum height and width, in pixels, of an image to extract. Use it to skip small images, such as logos and icons.                                                                                                     |
| `include_blocks`                   | Boolean                     | `true`    | Returns typed content blocks with bounding boxes in `pages[].blocks`.                                                                                                                                                           |
| `extract_header`, `extract_footer` | Boolean                     | `false`   | Moves page headers or footers out of the Markdown into the `header` or `footer` field.                                                                                                                                          |
| `confidence_scores_granularity`    | `page`, `block`, or `word`  | Not set   | Returns confidence scores at the chosen level. When not set, `confidence_scores` is `null`. For more information, refer to [Review uncertain results with confidence scores](#review-uncertain-results-with-confidence-scores). |

#### Return tables separately

By default, tables stay inline in each page's Markdown. Set `table_format` to `html` or `markdown` to return them separately in the page's `tables` list. Each entry has an `id`, such as `tbl-0.html`, the table `content`, and its `format`. The page's Markdown keeps a placeholder where the table was, in the form `[tbl-0.html](tbl-0.html)`.

Choose the format that fits the tables in your documents:

| Format     | Output                                                                           | Use it when                                                        |
| ---------- | -------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| `html`     | An HTML `<table>`, with merged cells kept as `rowspan` and `colspan` attributes. | Tables have merged cells or headers on several rows.               |
| `markdown` | A Markdown table. Merged cells become empty cells in a rectangular grid.         | Tables are simple grids, and you want the output to stay Markdown. |

Returning tables separately requires OCR 3 (`mistral-ocr-2512`) or OCR 4.1 (`mistral-ocr-4-1`).

To get the full text of a page with its tables in place, replace each placeholder with the matching table content. The following code requests two pages of an arXiv paper with tables returned as HTML, then puts each table back in its page:

**python**

```python
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

ocr_response = client.ocr.process(
    model="mistral-ocr-latest",
    document={"type": "document_url", "document_url": "https://arxiv.org/pdf/2201.04234v3"},
    pages=[27, 28],
    table_format="html",
)

for page in ocr_response.pages:
    text = page.markdown
    for table in page.tables or []:
        text = text.replace(f"[{table.id}]({table.id})", table.content)
    print(text)
```

**typescript**

```typescript
import { Mistral } from '@mistralai/mistralai'

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY })

const ocrResponse = await client.ocr.process({
  model: 'mistral-ocr-latest',
  document: { type: 'document_url', documentUrl: 'https://arxiv.org/pdf/2201.04234v3' },
  pages: [27, 28],
  tableFormat: 'html',
})

for (const page of ocrResponse.pages) {
  let text = page.markdown
  for (const table of page.tables ?? []) {
    text = text.replaceAll(`[${table.id}](${table.id})`, table.content)
  }
  console.log(text)
}
```

**curl**

```bash
curl -sS https://api.mistral.ai/v1/ocr \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -d '{"model": "mistral-ocr-latest", "document": {"type": "document_url", "document_url": "https://arxiv.org/pdf/2201.04234v3"}, "pages": [27, 28], "table_format": "html"}' \
  -o ocr_full_response.json

jq -r '.pages[]
  | reduce (.tables // [])[] as $t (.markdown; split("[\($t.id)](\($t.id))") | join($t.content))' \
  ocr_full_response.json
```

The output starts with the following lines:

```text
Published as a conference paper at ICLR 2022

<table><tr><td rowspan="2">Dataset</td><td rowspan="2">Shift</td><td colspan="2">IM</td><td colspan="2">AC</td>…
```

Table IDs are numbered across the whole request, not per page.

#### Extract embedded images

Mistral OCR finds the images embedded in each page of a document, such as figures and photos in a PDF. Each extracted image appears in two places. In the page's `markdown`, a placeholder such as `![img-0.jpeg](img-0.jpeg)` marks where the image is. In the page's `images` list, an entry with the same `id` gives its position on the page. To get the image data, set `include_image_base64` to `true`.

The following code processes four pages of an arXiv paper, decodes each extracted image, and saves it in the `extracted_images` folder. The file extension comes from the media type of the image:

**python**

```python
import base64
import os
from pathlib import Path

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

ocr_response = client.ocr.process(
    model="mistral-ocr-latest",
    document={
        "type": "document_url",
        "document_url": "https://arxiv.org/pdf/2611.14242v1",
    },
    pages=[0, 1, 5, 6],
    include_image_base64=True,
)

output_dir = Path("extracted_images")
output_dir.mkdir(exist_ok=True)

for page in ocr_response.pages:
    for image in page.images:
        if not image.image_base64:
            continue
        # The value is a data URI, such as "data:image/jpeg;base64,<data>".
        header, data = image.image_base64.split(",", 1)
        extension = header.split(";")[0].split("/")[1]
        path = output_dir / f"page{page.index}_{Path(image.id).stem}.{extension}"
        path.write_bytes(base64.b64decode(data))
        print(f"Saved {path}")
```

**typescript**

```typescript
import { mkdir, writeFile } from 'node:fs/promises'
import path from 'node:path'

import { Mistral } from '@mistralai/mistralai'

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY })

const ocrResponse = await client.ocr.process({
  model: 'mistral-ocr-latest',
  document: {
    type: 'document_url',
    documentUrl: 'https://arxiv.org/pdf/2611.14242v1',
  },
  pages: [0, 1, 5, 6],
  includeImageBase64: true,
})

const outputDir = 'extracted_images'
await mkdir(outputDir, { recursive: true })

for (const page of ocrResponse.pages) {
  for (const image of page.images) {
    if (!image.imageBase64) continue
    // The value is a data URI, such as "data:image/jpeg;base64,<data>".
    const match = image.imageBase64.match(/^data:image\/([\w.+-]+);base64,(.*)$/s)
    if (!match) continue
    const [, extension, data] = match
    const filePath = path.join(outputDir, `page${page.index}_${path.parse(image.id).name}.${extension}`)
    await writeFile(filePath, Buffer.from(data, 'base64'))
    console.log(`Saved ${filePath}`)
  }
}
```

**curl**

```bash
mkdir -p extracted_images

curl -sS https://api.mistral.ai/v1/ocr \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -d '{
    "model": "mistral-ocr-latest",
    "document": {
      "type": "document_url",
      "document_url": "https://arxiv.org/pdf/2611.14242v1"
    },
    "pages": [0, 1, 5, 6],
    "include_image_base64": true
  }' -o ocr_response.json

# Decode each image. The value is a data URI, such as "data:image/jpeg;base64,<data>".
jq -r '.pages[] | .index as $p | .images[] | select(.image_base64 != null)
       | [$p, .id, .image_base64] | @tsv' ocr_response.json |
while IFS=$'\t' read -r page id uri; do
  header="${uri%%,*}"
  extension="${header#data:image/}"; extension="${extension%%;*}"
  file="extracted_images/page${page}_${id%.*}.${extension}"
  printf '%s' "${uri#*,}" | base64 -d > "$file"
  echo "Saved $file"
done
```

The output lists each saved file:

```text
Saved extracted_images/page0_img-0.jpeg
Saved extracted_images/page1_img-1.jpeg
Saved extracted_images/page5_img-2.jpeg
…
```

Each entry in a page's `images` list has the following fields:

| Field                                                          | Type              | Description                                                                                                                                                                                                                                                                                    |
| -------------------------------------------------------------- | ----------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `id`                                                           | String            | The image identifier, such as `img-0.jpeg`. It matches the placeholder in the page's `markdown`.                                                                                                                                                                                               |
| `top_left_x`, `top_left_y`, `bottom_right_x`, `bottom_right_y` | Integer or `null` | The position of the image on the page, in pixels, relative to the page's `dimensions`.                                                                                                                                                                                                         |
| `image_base64`                                                 | String or `null`  | The image as a data URI, such as `data:image/jpeg;base64,<data>`, when `include_image_base64` is `true`. Otherwise `null`.                                                                                                                                                                     |
| `image_annotation`                                             | String or `null`  | A JSON string with the fields extracted from the image, when the request sets `bbox_annotation_format`. Otherwise `null`. Parse the string to read the fields. For more information, refer to [Extract structured data with Mistral OCR annotations](/studio/document-processing/annotations). |

#### Locate content with blocks and bounding boxes

Each page has a `blocks` list, in reading order, unless `include_blocks` is `false`. A block is a region of the page, such as a paragraph, a title, a table, or a signature. Each block has a `type`, a `content`, and a bounding box: `top_left_x`, `top_left_y`, `bottom_right_x`, and `bottom_right_y`. Use blocks to find where a value comes from on the page, to crop a region, or to split a document into chunks for retrieval.

A block's type is one of the following values:

- `text`
- `title`
- `list`
- `image`
- `table`
- `equation`
- `caption`
- `code`
- `references`
- `aside_text`
- `header`
- `footer`
- `signature`

An `image` block has an `image_id` that matches an entry in `images`. A `table` block has a `table_id` that matches an entry in `tables` when `table_format` is set.

![Mistral OCR blocks outlined on a specimen French ID card, each labeled with its type: title, text, image, or signature.](/images/ocr_blocks_id_card_example.png)

The following code processes the first page of an arXiv paper, then prints the size of the page and the type and bounding box of each block:

**python**

```python
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

ocr_response = client.ocr.process(
    model="mistral-ocr-latest",
    document={
        "type": "document_url",
        "document_url": "https://arxiv.org/pdf/2611.14242v1",
    },
    pages=[0],
)

page = ocr_response.pages[0]
print(f"Page size: {page.dimensions.width} x {page.dimensions.height} pixels")
for block in page.blocks:
    print(f"{block.type}: ({block.top_left_x}, {block.top_left_y}) to ({block.bottom_right_x}, {block.bottom_right_y})")
```

**typescript**

```typescript
import { Mistral } from '@mistralai/mistralai'

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY })

const ocrResponse = await client.ocr.process({
  model: 'mistral-ocr-latest',
  document: {
    type: 'document_url',
    documentUrl: 'https://arxiv.org/pdf/2611.14242v1',
  },
  pages: [0],
})

const page = ocrResponse.pages[0]
console.log(`Page size: ${page.dimensions?.width} x ${page.dimensions?.height} pixels`)
for (const block of page.blocks ?? []) {
  if (block.type === 'UNKNOWN') continue
  console.log(`${block.type}: (${block.topLeftX}, ${block.topLeftY}) to (${block.bottomRightX}, ${block.bottomRightY})`)
}
```

**curl**

```bash
curl -sS https://api.mistral.ai/v1/ocr \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -d '{
    "model": "mistral-ocr-latest",
    "document": {
      "type": "document_url",
      "document_url": "https://arxiv.org/pdf/2611.14242v1"
    },
    "pages": [0]
  }' | jq -r '.pages[0]
    | "Page size: \(.dimensions.width) x \(.dimensions.height) pixels",
      (.blocks[] | "\(.type): (\(.top_left_x), \(.top_left_y)) to (\(.bottom_right_x), \(.bottom_right_y))")'
```

The output starts with the following lines. The coordinates can differ by a pixel from one request to another:

```text
Page size: 791 x 1023 pixels
aside_text: (25, 276) to (55, 742)
title: (179, 104) to (610, 156)
text: (177, 166) to (293, 182)
…
```

Coordinates are in pixels, with the origin at the top-left corner of the page, and are relative to the page's `dimensions`. Mistral OCR renders each PDF page with its long side at about 1,024 pixels, and keeps an image at its own size. To draw a block on a page rendered at another size, scale the coordinates:

- x values: multiply by the rendered width divided by `dimensions.width`
- y values: multiply by the rendered height divided by `dimensions.height`

Block extraction requires OCR 4.1 (`mistral-ocr-4-1`). OCR 3 accepts `include_blocks` and returns an empty `blocks` list.

> **Info:**
>
> When you only need the Markdown, set `include_blocks` to `false` to get a smaller response.

#### Separate headers and footers

Set `extract_header` or `extract_footer` to `true` to move the page header or footer out of the Markdown, into the page's `header` or `footer` field. Use these parameters to keep running headers, such as a document title or page numbers, out of the text you index or chunk.

The following code extracts the header and footer of the second page of an arXiv paper:

**python**

```python
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

ocr_response = client.ocr.process(
    model="mistral-ocr-latest",
    document={
        "type": "document_url",
        "document_url": "https://arxiv.org/pdf/2201.04234v3",
    },
    pages=[1],
    extract_header=True,
    extract_footer=True,
)

page = ocr_response.pages[0]
print(f"Header: {page.header}")
print(f"Footer: {page.footer}")
```

**typescript**

```typescript
import { Mistral } from '@mistralai/mistralai'

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY })

const ocrResponse = await client.ocr.process({
  model: 'mistral-ocr-latest',
  document: {
    type: 'document_url',
    documentUrl: 'https://arxiv.org/pdf/2201.04234v3',
  },
  pages: [1],
  extractHeader: true,
  extractFooter: true,
})

const page = ocrResponse.pages[0]
console.log(`Header: ${page.header}`)
console.log(`Footer: ${page.footer}`)
```

**curl**

```bash
curl -sS https://api.mistral.ai/v1/ocr \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -d '{
    "model": "mistral-ocr-latest",
    "document": {
      "type": "document_url",
      "document_url": "https://arxiv.org/pdf/2201.04234v3"
    },
    "pages": [1],
    "extract_header": true,
    "extract_footer": true
  }' | jq -r '.pages[0] | "Header: \(.header)", "Footer: \(.footer)"'
```

The output is:

```text
Header: Published as a conference paper at ICLR 2022
Footer: 2
```

Header and footer extraction requires OCR 3 (`mistral-ocr-2512`) or OCR 4.1 (`mistral-ocr-4-1`).

### Review uncertain results with confidence scores

Mistral OCR can return a confidence score with its results, from 0 to 1, where 1 is the highest confidence. Use the scores to accept reliable results automatically and send uncertain ones to a person for review. Set `confidence_scores_granularity` to choose the level of detail:

| Level   | What the response contains                                                                                                                                                        |
| ------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `page`  | `average_page_confidence_score` and `minimum_page_confidence_score` in each page's `confidence_scores`.                                                                           |
| `block` | The page scores, plus a `confidence_scores` object on each block, with `average_content_confidence_score`, `minimum_content_confidence_score`, and `block_type_confidence_score`. |
| `word`  | The page scores, plus `word_confidence_scores` on each page and each table: one entry per word, with its `text`, `confidence`, and `start_index` in the page's Markdown.          |

A block's two content scores are `null` when the block has no text, such as an image. The `block_type_confidence_score` measures how sure the model is of the block's type, such as `signature`.

#### Interpret confidence scores

Use these ranges as a guideline for average scores, then calibrate your thresholds on your own documents:

- High: 0.95 to 1.0
- Moderate: 0.80 to less than 0.95
- Low: 0.60 to less than 0.80
- Very low: less than 0.60

Keep these points in mind:

- A high score doesn't guarantee that the text is correct. The model can be wrong with high confidence.
- Scores can vary slightly between requests for the same document. A block that scores close to your threshold can fall on either side of it.
- When a new OCR model is released, check your thresholds again.

#### Check confidence scores in the Playground

To check the scores before you write code, select a confidence level in the Playground, then run OCR on a document. The Playground highlights each word or block by its score, and shows the average page score as a percentage. In the following example, the words "Orders", "exact", and "Pay-rolls" have lower scores than the rest of the letter.

![Text of a 1785 letter in the Playground, each word highlighted by confidence score, with a 94% page score badge.](/images/ocr_playground_confidence_highlights.png)

The Playground highlights a word with a score of 0.9 or higher in green, from 0.7 to less than 0.9 in orange, and below 0.7 in red.

#### Send low-confidence blocks to review

The following code requests block scores and lists the blocks whose minimum content score is below 0.8. The code skips blocks without text, such as images. The threshold of 0.8 is an example: tune it on a sample of your own documents. A higher threshold sends more blocks to review. These examples use the SDKs.

**python**

```python
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

ocr_response = client.ocr.process(
    model="mistral-ocr-latest",
    document={
        "type": "document_url",
        "document_url": "https://arxiv.org/pdf/2611.14242v1",
    },
    pages=[0],
    confidence_scores_granularity="block",
)

THRESHOLD = 0.8

for page in ocr_response.pages:
    for block in page.blocks or []:
        scores = block.confidence_scores
        score = scores.minimum_content_confidence_score if scores else None
        if score is not None and score < THRESHOLD:
            print(f"Page {page.index}, {block.type}, score {score:.3f}: {block.content[:60]}")
```

**typescript**

```typescript
import { Mistral } from '@mistralai/mistralai'

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY })

const ocrResponse = await client.ocr.process({
  model: 'mistral-ocr-latest',
  document: {
    type: 'document_url',
    documentUrl: 'https://arxiv.org/pdf/2611.14242v1',
  },
  pages: [0],
  confidenceScoresGranularity: 'block',
})

const THRESHOLD = 0.8

for (const page of ocrResponse.pages) {
  for (const block of page.blocks ?? []) {
    if (block.type === 'UNKNOWN') continue
    const score = block.confidenceScores?.minimumContentConfidenceScore
    if (score != null && score < THRESHOLD) {
      console.log(`Page ${page.index}, ${block.type}, score ${score.toFixed(3)}: ${(block.content ?? '').slice(0, 60)}`)
    }
  }
}
```

The output lists the blocks below the threshold. Your scores can differ slightly:

```text
Page 0, title, score 0.798: ## CCS Concepts
Page 0, text, score 0.651: Current evaluations offer limited answers. For instance, str
```

![Mistral OCR block scores send blocks below 0.8 to human review and accept the rest automatically.](/images/ocr_human_review_flow.svg)

#### Check a signature block's confidence score

A signature is a block with the type `signature`. Its `content` holds the transcribed name when it's legible, and is otherwise empty. Check the block's `block_type_confidence_score` to decide whether the document needs review. This score exists even when the content scores are `null`.

The following code processes a specimen French ID card with block scores, then checks the confidence score of its signature block:

**python**

```python
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

ocr_response = client.ocr.process(
    model="mistral-ocr-latest",
    document={
        "type": "image_url",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/2/23/French_Identity_card_1988_-_1994.jpg",
    },
    confidence_scores_granularity="block",
)

CONFIDENCE_THRESHOLD = 0.9

page = ocr_response.pages[0]
signature_block = next(
    (block for block in (page.blocks or []) if block.type == "signature"), None
)

if signature_block is None:
    print("No signature block found. Route the document to human review.")
else:
    scores = signature_block.confidence_scores
    score = scores.block_type_confidence_score if scores else None

    if score is None:
        print("No confidence score available. Route the document to human review.")
    elif score < CONFIDENCE_THRESHOLD:
        print(f"Low confidence ({score:.2f}). Route the document to human review.")
    else:
        print(f"Signature confidence: {score:.2f}. No review needed.")
```

**typescript**

```typescript
import { Mistral } from '@mistralai/mistralai'

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY })

const ocrResponse = await client.ocr.process({
  model: 'mistral-ocr-latest',
  document: {
    type: 'image_url',
    imageUrl: 'https://upload.wikimedia.org/wikipedia/commons/2/23/French_Identity_card_1988_-_1994.jpg',
  },
  confidenceScoresGranularity: 'block',
})

const CONFIDENCE_THRESHOLD = 0.9

const page = ocrResponse.pages[0]
const signatureBlock = (page.blocks ?? []).find((block) => block.type === 'signature')

if (!signatureBlock) {
  console.log('No signature block found. Route the document to human review.')
} else {
  const score = signatureBlock.confidenceScores?.blockTypeConfidenceScore

  if (score == null) {
    console.log('No confidence score available. Route the document to human review.')
  } else if (score < CONFIDENCE_THRESHOLD) {
    console.log(`Low confidence (${score.toFixed(2)}). Route the document to human review.`)
  } else {
    console.log(`Signature confidence: ${score.toFixed(2)}. No review needed.`)
  }
}
```

The output is:

```text
Signature confidence: 0.96. No review needed.
```

The threshold of 0.9 is an example. To review the signature, crop the page to the block's bounding box.

![The handwritten signature from a specimen French ID card, cropped to its signature block.](/images/ocr_signature_crop_example.png)

### Improve results on difficult documents

Blank pages, complex tables, handwriting, and sideways scans can give incomplete or incorrect Mistral OCR results. Use the request parameters and the preparation steps in this section to improve the results for each kind of document.

#### Skip blank pages

Mistral OCR can return text for a page that is blank or nearly blank, although the document has no such text. To find these pages, check each page's blocks, not its confidence scores. A page with an empty `blocks` list has no content to extract, and its page confidence score can still be high.

To keep invented text out of your results:

1. Remove blank pages from the document before you send it, or skip them with the `pages` parameter.
2. Set `model` to `mistral-ocr-latest`, which points to the latest OCR model.
3. Keep `include_blocks` at its default, `true`, so that each page returns its content blocks.
4. After extraction, drop the pages whose `blocks` list is empty before you index or process the text.

If every page has an empty `blocks` list, the model doesn't return blocks, and this check doesn't apply. For the models that return blocks, refer to [Locate content with blocks and bounding boxes](#locate-content-with-blocks-and-bounding-boxes). If the extra text is in the document but not visible, refer to [Hidden text in Mistral OCR output](/studio/document-processing#hidden-text-in-mistral-ocr-output).

#### Get complete tables

When table content is missing, merged into the surrounding text, or in the wrong rows and columns, return the tables separately in HTML. By default, tables stay inline in the page's Markdown, and a Markdown table can't hold merged cells or headers on several rows.

To return complete tables:

1. Set `table_format` to `html`. Each table then goes to the page's `tables` list, with merged cells kept as `rowspan` and `colspan` attributes. For the placeholders in the Markdown and the model requirement, refer to [Return tables separately](#return-tables-separately).
2. Find each table on the page with its `table` block. The block's `table_id` matches an entry in the page's `tables` list.
3. For values you must get right, such as totals or IDs, use a document annotation with a JSON schema instead of parsing them from the table. Refer to [Extract structured data with Mistral OCR annotations](/studio/document-processing/annotations).
4. Set `confidence_scores_granularity` to `word` to get a score for each word of each table, and send cells with low scores to review. Refer to [Review uncertain results with confidence scores](#review-uncertain-results-with-confidence-scores).

#### Improve handwriting results

Handwritten fields, signatures, and margin notes are harder for Mistral OCR to read than printed text, and their output can be garbled or empty. To get better results, improve the scan, define the fields you need, and send uncertain words to a person:

1. Set `model` to `mistral-ocr-latest`.
2. Scan handwritten documents at 150 to 200 dots per inch (DPI). A higher resolution makes the file larger without a better result, and a very large image can make the result worse.
3. Define the fields you need in a document annotation schema instead of parsing free-form text. Refer to [Extract structured data with Mistral OCR annotations](/studio/document-processing/annotations).
4. Set `confidence_scores_granularity` to `word`, and send words with low scores to human review instead of dropping them. Refer to [Review uncertain results with confidence scores](#review-uncertain-results-with-confidence-scores).

To check whether a document has a signature, refer to [Check a signature block's confidence score](#check-a-signature-block-s-confidence-score).

#### Straighten sideways or skewed scans

Content that is skewed or sideways on the page, as in a skewed or sideways scan, can lose its tables or return incomplete text. Mistral OCR reads landscape pages, and portrait pages with a rotation flag, correctly: don't rotate those pages before you send them, because rotation makes the result worse. Straighten only content that is skewed or sideways on the page.

To recover the tables and text:

1. Straighten (deskew) the scanned pages, so that text lines are horizontal and the content is upright.
2. Run OCR again only on the pages that lost content, with the `pages` parameter.
3. Check that each table you expect has a `table` block on its page.
4. If a landscape PDF with upright content still loses a table, [contact support](https://help.mistral.ai/en/articles/347458-how-do-i-contact-support) with the document.

### Handle Mistral OCR rate limit errors

An HTTP 429 response means that your requests exceeded a Mistral OCR rate limit, or that the model is out of capacity. The `type` field of the error says which: `rate_limited` for a rate limit, `backend_out_of_capacity` for capacity. Mistral OCR has two rate limits, pages per minute and requests per minute, and a long PDF uses more of the pages limit than a single image. For the rate limits that apply to Mistral OCR, refer to [Mistral OCR rate limits](/resources/known-limitations#mistral-ocr-rate-limits).

To handle an HTTP 429 error:

1. Retry with exponential backoff. If the response has a `Retry-After` header, wait at least that long. For an example, refer to [Recommended retry strategy](/resources/error-glossary#recommended-retry-strategy).
2. Monitor `x-ratelimit-remaining-ocr-pages-minute`, the number of pages left in the current minute, and slow down before it reaches `0`.
3. If `x-ratelimit-limit-ocr-pages-minute`, the number of pages allowed per minute, is `0`, retrying doesn't help. Check your limits on **API › Rate limits** in the [Admin Panel](https://admin.mistral.ai/plateforme/limits).

To get more throughput:

- Send high-volume workloads to the Batch API. Batch jobs don't count against these rate limits. Refer to [Process many documents with the Batch API](#process-many-documents-with-the-batch-api).
- Request higher rate limits. Refer to [Request higher limits](/admin/billing-usage/usage-limits#request-higher-limits).

> **Info:**
>
> In the [Admin Panel](https://admin.mistral.ai/plateforme/limits), **API › Limits** is the spending limits page. The OCR rate limits are on **API › Rate limits**.

### Process many documents with the Batch API

To process many documents at a lower cost, send them asynchronously with the Batch API. For the steps, limits, and pricing, refer to [Batch processing](/inference/batch-processing).

#### Send Base64 documents in a batch file

The request that creates a batch job has its own size limit, much smaller than the batch file limits. Inline requests that carry documents as Base64 data URIs often exceed it, because Base64 encoding makes a document about one third larger. A request over the limit fails with HTTP 400 and an HTML error page instead of a JSON body. For the size limit of the job creation request and the batch limits, refer to [Batch processing limits](/resources/known-limitations#batch-processing).

To create the batch job:

1. Check whether your inline requests carry documents as Base64 data URIs.
2. Move the requests to a JSON Lines (JSONL) batch file, upload it with `purpose` set to `batch`, and pass its ID in `input_files`. Refer to [File batching](/inference/batch-processing#file-batching).

As an alternative to a batch file, send each document as a public URL instead of Base64, so that the request carries only the URL. If a request without inline documents returns this error, [contact support](https://help.mistral.ai/en/articles/347458-how-do-i-contact-support) with the endpoint, the request size, and the file type.

### Related pages

- [Mistral OCR overview](/studio/document-processing): learn what Mistral OCR returns, where it runs, and how it handles your data.
- [Extract structured data with Mistral OCR annotations](/studio/document-processing/annotations): extract fields that you define in a JSON schema.
- [Ask questions about a document with Document QnA](/studio/document-processing/document-qna): send a document and a question to a chat model.
- [OCR API reference](/api/endpoint/ocr): find the meaning of every request and response field.
