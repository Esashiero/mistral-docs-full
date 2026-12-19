# Ask Questions about a Document with Document QnA

Source: /studio/document-processing/document-qna

> Ask natural-language questions about a PDF with Document QnA: send the question and the document, as a public URL, a Base64 data URI, or the signed URL of an uploaded file, in one chat completions request.

Document QnA answers natural-language questions about a document. Send the question and the document together in a chat completions request, `POST /v1/chat/completions`. Mistral OCR extracts the text of the document with optical character recognition (OCR), and the chat model answers from that text. Document QnA has no endpoint of its own.

In the request, the `user` message has two content chunks: a `text` chunk with the question, and a `document_url` chunk with the document. The `document_url` value depends on where the document is:

| Input               | `document_url` value                                    | Use it when                                 |
| ------------------- | ------------------------------------------------------- | ------------------------------------------- |
| PDF at a public URL | The URL, such as `https://arxiv.org/pdf/1805.04770`     | The PDF is at a URL that the API can reach. |
| Local PDF           | A Base64 data URI: `data:application/pdf;base64,<data>` | The PDF is on your machine or your server.  |
| Uploaded PDF        | The signed URL of a file uploaded to the Files API      | You reuse the PDF in more than one request. |

In the TypeScript SDK, the field is `documentUrl`. For the document size and page limits, refer to [Known limitations](/resources/known-limitations#mistral-ocr). For how chat completions requests work, refer to [Chat completions](/inference/conversations/chat-completion).

`document_url` accepts the same file formats as Mistral OCR, such as PDF, DOCX, PPTX, and images. For the full list, refer to [Mistral OCR file formats](/resources/known-limitations#mistral-ocr-file-formats). A Base64 data URI must have an `application/` or `text/` media type, so pass an image as a public URL. If Mistral OCR can't read the document, the request still succeeds, but the model answers without the document's content.

Any Mistral chat model, such as `mistral-small-latest`, `mistral-medium-latest`, or `codestral-latest`, accepts a `document_url` chunk.

### Prerequisites

To run the examples on this page, you need:

- A Mistral API key, stored in the `MISTRAL_API_KEY` environment variable
- The Python SDK, the TypeScript SDK, or `curl` and `jq`

To create an API key, refer to [Activate and generate an API key](/getting-started/quickstarts/studio/activate-and-generate-api-key). For the SDK versions and the TypeScript setup, refer to the [prerequisites for Mistral OCR](/studio/document-processing/process-documents#prerequisites).

### Ask a question about a PDF

Send the PDF in the same `user` message as the question: as a public URL, as a Base64 data URI, or as a file uploaded to the Files API.

#### Ask a question about a PDF at a public URL

Pass the URL of the PDF in `document_url`. The URL must be public and point to the PDF itself, not to a web page that links to it. Bot protection on the host of the document can block the API from fetching it. In that case, send the PDF as Base64 or upload it to the Files API. For the steps, refer to [Ask a question about a local PDF](#ask-a-question-about-a-local-pdf) and [Ask a question about an uploaded PDF](#ask-a-question-about-an-uploaded-pdf).

The following request asks a question about an arXiv paper and prints the answer:

**python**

```python
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

chat_response = client.chat.complete(
    model="mistral-small-latest",
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "Which dataset does the paper evaluate on, and what is the best reported score?",
                },
                {
                    "type": "document_url",
                    "document_url": "https://arxiv.org/pdf/1805.04770",
                },
            ],
        }
    ],
)

# The content is a string or a list of chunks.
answer = chat_response.choices[0].message.content or ""
if not isinstance(answer, str):
    answer = "".join(chunk.text for chunk in answer if hasattr(chunk, "text"))
print(answer)
```

**typescript**

```typescript
import { Mistral } from '@mistralai/mistralai'

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY })

const chatResponse = await client.chat.complete({
  model: 'mistral-small-latest',
  messages: [
    {
      role: 'user',
      content: [
        {
          type: 'text',
          text: 'Which dataset does the paper evaluate on, and what is the best reported score?',
        },
        {
          type: 'document_url',
          documentUrl: 'https://arxiv.org/pdf/1805.04770',
        },
      ],
    },
  ],
})

// The content is a string or an array of chunks.
const content = chatResponse.choices[0]?.message?.content
const answer = typeof content === 'string' ? content : (content ?? []).map((chunk) => (chunk.type === 'text' ? chunk.text : '')).join('')
console.log(answer)
```

**curl**

```bash
curl -sS https://api.mistral.ai/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -d '{
    "model": "mistral-small-latest",
    "messages": [
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "Which dataset does the paper evaluate on, and what is the best reported score?"
          },
          {
            "type": "document_url",
            "document_url": "https://arxiv.org/pdf/1805.04770"
          }
        ]
      }
    ]
  }' \
  | jq -r '.choices[0].message.content
      | if type == "array" then map(select(.type == "text") | .text) | join("")
        else . // "" end'
```

A run of this example returned the following answer. The wording changes between runs.

```markdown
The paper "Born-Again Neural Networks" evaluates on several datasets, including:

- **CIFAR-10**: The best reported validation error is **3.5%**.
- **CIFAR-100**: The best reported validation error is **15.5%**.

…
```

The answer is in `choices[0].message.content`. The content is a string, a list of content chunks, or `null`. When the model reasons before it answers, the list has a `thinking` chunk followed by a `text` chunk. The examples handle each form. For the other response fields, refer to the [chat completions API reference](/api/endpoint/chat).

#### Ask a question about a local PDF

Encode the PDF in Base64 and pass it as a data URI in `document_url`. The data URI starts with `data:application/pdf;base64,`. The examples read an arXiv paper from `2201.04234v3.pdf` in the current folder. To download it, run:

```bash
curl -fL -o 2201.04234v3.pdf https://arxiv.org/pdf/2201.04234v3
```

The command saves the paper as `2201.04234v3.pdf` in the current folder.

Then ask a question about the paper:

**python**

```python
import base64
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

with open("2201.04234v3.pdf", "rb") as f:
    base64_pdf = base64.b64encode(f.read()).decode("utf-8")

chat_response = client.chat.complete(
    model="mistral-small-latest",
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "According to this paper, what does ATC stand for? Answer in one sentence.",
                },
                {
                    "type": "document_url",
                    "document_url": f"data:application/pdf;base64,{base64_pdf}",
                },
            ],
        }
    ],
)

# The content is a string or a list of chunks.
answer = chat_response.choices[0].message.content or ""
if not isinstance(answer, str):
    answer = "".join(chunk.text for chunk in answer if hasattr(chunk, "text"))
print(answer)
```

**typescript**

```typescript
import { readFile } from 'node:fs/promises'

import { Mistral } from '@mistralai/mistralai'

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY })

const base64Pdf = (await readFile('2201.04234v3.pdf')).toString('base64')

const chatResponse = await client.chat.complete({
  model: 'mistral-small-latest',
  messages: [
    {
      role: 'user',
      content: [
        {
          type: 'text',
          text: 'According to this paper, what does ATC stand for? Answer in one sentence.',
        },
        {
          type: 'document_url',
          documentUrl: `data:application/pdf;base64,${base64Pdf}`,
        },
      ],
    },
  ],
})

// The content is a string or an array of chunks.
const content = chatResponse.choices[0]?.message?.content
const answer = typeof content === 'string' ? content : (content ?? []).map((chunk) => (chunk.type === 'text' ? chunk.text : '')).join('')
console.log(answer)
```

**curl**

```bash
# A Base64 PDF is too large for a command-line argument: build the request body in a file.
base64 < 2201.04234v3.pdf | tr -d '\n' | jq -R '{
  model: "mistral-small-latest",
  messages: [{
    role: "user",
    content: [
      {type: "text", text: "According to this paper, what does ATC stand for? Answer in one sentence."},
      {type: "document_url", document_url: ("data:application/pdf;base64," + .)}
    ]
  }]
}' > request.json

curl -sS https://api.mistral.ai/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  --data @request.json \
  | jq -r '.choices[0].message.content
      | if type == "array" then map(select(.type == "text") | .text) | join("")
        else . // "" end'
```

A run of this example returned the following answer. The wording changes between runs.

```markdown
ATC stands for Average Thresholded Confidence.
```

> **Info:**
>
> If your code reads the answer, state the format you want in the question. In tests, the same question returned "ATC stands for…" in one run and "According to the paper, ATC stands for…" in another.

#### Ask a question about an uploaded PDF

Upload the PDF to the Files API with `purpose` set to `ocr`, get a signed URL for the file, and pass the signed URL in `document_url`. The examples use the `2201.04234v3.pdf` file downloaded in [Ask a question about a local PDF](#ask-a-question-about-a-local-pdf):

**python**

```python
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

# Upload the PDF to the Files API.
uploaded_pdf = client.files.upload(
    file={
        "file_name": "2201.04234v3.pdf",
        "content": open("2201.04234v3.pdf", "rb"),
    },
    purpose="ocr",
)

# Get a signed URL that expires after one hour.
signed_url = client.files.get_signed_url(file_id=uploaded_pdf.id, expiry=1)

chat_response = client.chat.complete(
    model="mistral-small-latest",
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "According to this paper, what does ATC stand for? Answer in one sentence.",
                },
                {
                    "type": "document_url",
                    "document_url": signed_url.url,
                },
            ],
        }
    ],
)

# The content is a string or a list of chunks.
answer = chat_response.choices[0].message.content or ""
if not isinstance(answer, str):
    answer = "".join(chunk.text for chunk in answer if hasattr(chunk, "text"))
print(answer)
```

**typescript**

```typescript
import { readFile } from 'node:fs/promises'

import { Mistral } from '@mistralai/mistralai'

const client = new Mistral({ apiKey: process.env.MISTRAL_API_KEY })

// Upload the PDF to the Files API.
const uploadedPdf = await client.files.upload({
  file: {
    fileName: '2201.04234v3.pdf',
    content: await readFile('2201.04234v3.pdf'),
  },
  purpose: 'ocr',
})

// Get a signed URL that expires after one hour.
const signedUrl = await client.files.getSignedUrl({ fileId: uploadedPdf.id, expiry: 1 })

const chatResponse = await client.chat.complete({
  model: 'mistral-small-latest',
  messages: [
    {
      role: 'user',
      content: [
        {
          type: 'text',
          text: 'According to this paper, what does ATC stand for? Answer in one sentence.',
        },
        {
          type: 'document_url',
          documentUrl: signedUrl.url,
        },
      ],
    },
  ],
})

// The content is a string or an array of chunks.
const content = chatResponse.choices[0]?.message?.content
const answer = typeof content === 'string' ? content : (content ?? []).map((chunk) => (chunk.type === 'text' ? chunk.text : '')).join('')
console.log(answer)
```

**curl**

```bash
# Upload the PDF to the Files API.
id=$(curl -sS https://api.mistral.ai/v1/files \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -F purpose="ocr" \
  -F file="@2201.04234v3.pdf" | jq -r '.id')

# Get a signed URL that expires after one hour.
signed_url=$(curl -sS "https://api.mistral.ai/v1/files/$id/url?expiry=1" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" | jq -r '.url')

jq -n --arg url "$signed_url" '{
  model: "mistral-small-latest",
  messages: [{
    role: "user",
    content: [
      {type: "text", text: "According to this paper, what does ATC stand for? Answer in one sentence."},
      {type: "document_url", document_url: $url}
    ]
  }]
}' > request.json

curl -sS https://api.mistral.ai/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  --data @request.json \
  | jq -r '.choices[0].message.content
      | if type == "array" then map(select(.type == "text") | .text) | join("")
        else . // "" end'
```

A run of this example returned the following answer. The wording changes between runs.

```markdown
ATC stands for Average Thresholded Confidence.
```

The signed URL in the examples expires after 1 hour. Anyone who has the URL can download the file until it expires. For the range and default of `expiry`, refer to the [Files API reference](/api/endpoint/files).

By default, an uploaded file is visible to your whole Workspace. To delete the file when you no longer need it, refer to [Delete an uploaded file](/studio/document-processing/process-documents#delete-an-uploaded-file).

### Get reliable answers from Document QnA

A low temperature and explicit instructions in the question make answers more consistent and easier to check. The model answers from the text that Mistral OCR extracts, and it can still misread a passage. To get more reliable answers:

- Set `temperature` to a low value, from 0 to 0.2, so the answer stays close to the document. The `temperature` parameter accepts values from 0 to 1.5, and its default depends on the model. Even at 0, answers can differ between runs.
- Start the question with a reference to the document, such as "According to this paper," followed by the question.
- Ask the model to answer "Not found in the document" when the document doesn't contain the answer. With unreadable text, models tend to give a plausible answer instead of saying that the text is unreadable.
- Ask for a quote or a page number with each answer, so you can check the answer against the document.
- Run scans and handwritten documents through Mistral OCR first, and check the confidence scores. A poor scan can produce garbled text without any error, and the model then answers from that text. To get the scores, refer to [Review uncertain results with confidence scores](/studio/document-processing/process-documents#review-uncertain-results-with-confidence-scores).

### Limitations

Document QnA sends the extracted text of the whole document to the chat model with every request, which has the following consequences:

- The extracted text of every page counts toward the model's context window, together with the question and the answer. For long documents, the context window is usually the limit you reach before the page limit of Mistral OCR. For context window sizes, refer to [Context window](/resources/known-limitations#context-window).
- Chat completions requests are stateless. Each request that includes the document processes it again, including each turn of a multi-turn conversation.
- The response contains only the answer. It doesn't include the extracted text, bounding boxes, or references to the source passages.
- If the extracted text, the question, and the answer don't fit in the model's context window, the request fails with HTTP 400 and the code `3059` (`invalid_request_prompt_too_long`). Use a model with a larger context window, or send fewer pages.
- A model with vision also receives the images that Mistral OCR extracts from the document. A text-only model receives only the extracted text, so information that exists only in an image, such as a chart or a stamp, can be lost.

### Alternatives to Document QnA

Use Document QnA to ask a few questions about a single document. For other goals, use the following features:

| Goal                                                   | Feature                                                        | Difference from Document QnA                                                          |
| ------------------------------------------------------ | -------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| Extract the same fields from every document            | [Annotations](/studio/document-processing/annotations)         | Returns JSON that follows a schema you define, instead of free-form text.             |
| Get the extracted text or the position of content      | [Mistral OCR](/studio/document-processing/process-documents)   | Returns the Markdown of each page, and content blocks with bounding boxes.            |
| Search many documents, or ask many questions over time | [Libraries](/studio/search/libraries)                          | Stores and indexes documents once, and sends only the relevant passages to the model. |
| Get answers with source references                     | [Citations and references](/inference/conversations/citations) | Returns references from a tool call, which the model cites in its answer.             |

Libraries use retrieval-augmented generation (RAG): at question time, a search finds the passages that match the question, and only those passages go to the model.

### Data handling in Document QnA

Document QnA requests go through the chat completions endpoint, so the data handling of `/v1/chat/completions` applies. Zero data retention (ZDR) covers `/v1/chat/completions`, but not files uploaded to the Files API. For eligibility, refer to [Zero data retention](/admin/monitor-comply/zero-data-retention). For how Mistral OCR handles documents sent by URL, Base64, or upload, refer to [Data handling in Mistral OCR](/studio/document-processing#data-handling-in-mistral-ocr).

### Related pages

- [Process PDFs and images with Mistral OCR](/studio/document-processing/process-documents): get the text of each page as Markdown, with tables, images, and content positions.
- [Extract structured data with Mistral OCR annotations](/studio/document-processing/annotations): extract fields that you define in a JSON schema.
- [Chat completions](/inference/conversations/chat-completion): send messages to a chat model and hold multi-turn conversations.
- [Libraries](/studio/search/libraries): store documents and search them with built-in retrieval.
- [Document QnA cookbook](/resources/cookbooks/mistral-ocr-document_understanding): run Document QnA step by step in a notebook.
