# Mark outputs and check content

Source: /inference/watermarking

> Turn on output marking for chat completions, responses, and speech requests, and check whether text or a file carries Mistral output marks.

Mistral can mark the text and speech that its models generate so that people and machines can tell they were created with AI. This page shows how to turn on marking for a request, how to check text and files with the detection API, and how to read the results.

Learn more about what Mistral marks, why, and how it supports applicable AI regulations, including Article 50(2) of the EU AI Act, by reading [Output marking and detection](/resources/ai-act-output-marking).

> **Info:**
>
> Output marking is available from 2 December 2026 on Serverless deployments (hosted by Mistral). For self-hosted deployments, see the on-premises administrator guide.

### How marking works in the API

Marking is off by default. To mark an output, set `watermarking` to `true` on the request. The API is stateless, so this property must be set on every request that you want marked.

Output marking uses two independent layers. Both are machine-readable.

- **Watermark:** an imperceptible change to the generated text or audio itself. People can't see or hear it. Mistral's detection API can find it.
- **Content Credentials:** signed metadata attached to a file, following the [C2PA](https://c2pa.org/about/) standard. The metadata state that the content was created with AI, who signed it, and when. Any tool that supports C2PA can read them.

| Endpoint               | SDK method                     | What's marked                                                           |
| ---------------------- | ------------------------------ | ----------------------------------------------------------------------- |
| `/v1/chat/completions` | `chat.complete`, `chat.stream` | Text: watermark                                                         |
| `/v1/responses`        | `responses.create`             | Text: watermark                                                         |
| `/v1/audio/speech`     | `audio.speech.complete`        | Speech: watermark, plus Content Credentials in WAV, MP3, and FLAC files |

Output marking works with all models except OCR and speech-to-text models.

The `watermarking` parameter and the `watermarking` methods require version 3.11.0 or later of the Python SDK (`mistralai`) and version 4.1.0 or later of the TypeScript SDK (`@mistralai/mistralai`).

### Mark text

#### Chat completions

**curl**

```bash
curl https://api.mistral.ai/v1/chat/completions \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "mistral-large-4",
    "messages": [
      {"role": "user", "content": "Write a 500-word story about a lighthouse."}
    ],
    "max_tokens": 10000,
    "watermarking": true
  }'
```

**python**

```python
import os
from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

response = client.chat.complete(
    model="mistral-large-4",
    messages=[{"role": "user", "content": "Write a 500-word story about a lighthouse."}],
    watermarking=True,
)

# mistral-large-4 is a reasoning model: keep only the text chunks of the answer
content = response.choices[0].message.content
story = content if isinstance(content, str) else "".join(
    chunk.text for chunk in content if chunk.type == "text"
)
print(story)
```

**typescript**

```typescript
import { Mistral } from '@mistralai/mistralai'

const client = new Mistral({ apiKey: process.env['MISTRAL_API_KEY'] ?? '' })

const response = await client.chat.complete({
  model: 'mistral-large-4',
  messages: [{ role: 'user', content: 'Write a 500-word story about a lighthouse.' }],
  watermarking: true,
})

// mistral-large-4 is a reasoning model: keep only the text chunks of the answer
const content = response.choices[0]?.message?.content
const story = typeof content === 'string' ? content : (content ?? []).flatMap((chunk) => (chunk.type === 'text' ? [chunk.text] : [])).join('')
console.log(story)
```

`chat.stream` accepts the same `watermarking` option.

#### Responses

**curl**

```bash
curl https://api.mistral.ai/v1/responses \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "mistral-large-4",
    "input": "Write a 500-word story about a lighthouse.",
    "watermarking": true
  }'
```

**python**

```python
import os
from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

# responses.create has no watermarking argument: pass it in additional_properties
response = client.responses.create(
    model="mistral-large-4",
    input="Write a 500-word story about a lighthouse.",
    additional_properties={"watermarking": True},
)

story = "".join(
    part.text
    for item in response.output if item.type == "message"
    for part in item.content if part.type == "output_text"
)
print(story)
```

**typescript**

```typescript
import { Mistral } from '@mistralai/mistralai'

const client = new Mistral({ apiKey: process.env['MISTRAL_API_KEY'] ?? '' })

const response = await client.responses.create({
  model: 'mistral-large-4',
  input: 'Write a 500-word story about a lighthouse.',
  watermarking: true,
})

const story = response.output
  .flatMap((item) => (item.type === 'message' ? item.content : []))
  .flatMap((part) => (part.type === 'output_text' ? [part.text] : []))
  .join('')
console.log(story)
```

`/v1/responses` accepts `watermarking` in the same way as `/v1/chat/completions`. The text in the response carries a watermark. Answers under about 200 tokens carry too little signal to detect. See [Limits](#limits).

### Mark speech

**curl**

```bash
curl -s https://api.mistral.ai/v1/audio/speech \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "voxtral-mini-tts-3",
    "input": "Hello from Mistral.",
    "voice_id": "<voice-id>",
    "response_format": "wav",
    "watermarking": true
  }' | jq -r '.audio_data' | base64 --decode > speech.wav
```

**python**

```python
import base64

speech = client.audio.speech.complete(
    model="voxtral-mini-tts-3",
    input="Hello from Mistral.",
    voice_id="<voice-id>",
    response_format="wav",
    watermarking=True,
)

with open("speech.wav", "wb") as f:
    f.write(base64.b64decode(speech.audio_data))
```

**typescript**

```typescript
import { writeFileSync } from 'node:fs'

const speech = await client.audio.speech.complete({
  model: 'voxtral-mini-tts-3',
  input: 'Hello from Mistral.',
  voiceId: '<voice-id>',
  responseFormat: 'wav',
  watermarking: true,
})

writeFileSync('speech.wav', Buffer.from(speech.audioData, 'base64'))
```

`voxtral-mini-tts-3-0` is an alias of `voxtral-mini-tts-3`.

The audio carries a watermark in every format. Whether it carries Content Credentials depends on the format:

| Format          | Watermark | Content Credentials |
| --------------- | --------- | ------------------- |
| WAV, MP3, FLAC  | Yes       | Yes                 |
| Opus, PCM       | Yes       | No                  |
| Streamed speech | Yes       | No                  |

### Check content

The detection API checks both layers. Pass text, or upload a file such as audio, an image, or a document with Content Credentials.

The endpoint is `POST /v1/watermarking/detect`. Send text as JSON, or send a file as multipart form data. Detection requires an [API key](/getting-started/quickstarts/studio/activate-and-generate-api-key) and isn't billed.

The detection API checks content generated on Mistral's Serverless and Private Cloud deployments. It can't check content signed with your own keys on a self-hosted deployment.

You can also check a file on Mistral's [public detection page](https://mistral.ai/verify/). It doesn't require an API key. It checks the file for Mistral's watermark and Content Credentials. For text, it detects a watermark only in a PDF. To check plain text, use the detection API.

#### Check text

**curl**

```bash
curl https://api.mistral.ai/v1/watermarking/detect \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"text": "..."}'
```

**python**

```python
result = client.watermarking.detect(text=story)

print(result.watermarked)         # "true", "false" or None
print(result.watermarked_reason)
```

**typescript**

```typescript
const result = await client.watermarking.detect({ text: story })

console.log(result.watermarked) // "true", "false" or null
console.log(result.watermarkedReason)
```

#### Check a file

**curl**

```bash
curl https://api.mistral.ai/v1/watermarking/detect \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -F file=@speech.wav
```

**python**

```python
with open("speech.wav", "rb") as f:
    result = client.watermarking.detect_multipart(
        file={"file_name": "speech.wav", "content": f},
    )

print(result.watermarked)       # "true": the audio carries a Mistral watermark
print(result.metadata_valid)    # "true": the file carries valid Mistral Content Credentials
print(result.metadata_reason)   # "Signed by Mistral AI and declared as AI-generated"
```

**typescript**

```typescript
import { openAsBlob } from 'node:fs'

const result = await client.watermarking.detectMultipart({
  file: { fileName: 'speech.wav', content: await openAsBlob('speech.wav') },
})

console.log(result.watermarked) // "true": the audio carries a Mistral watermark
console.log(result.metadataValid) // "true": the file carries valid Mistral Content Credentials
console.log(result.metadataReason) // "Signed by Mistral AI and declared as AI-generated"
```

A multipart request takes exactly one `file` field and no other fields. Otherwise, the API returns a `400` error. The detection API chooses the watermark detector from the file extension.

For a PDF, the detection API also reads the text of the document and checks it for a watermark. If it can't read the text, `watermarked` is empty with the reason "Text content could not be read to detect watermarking".

Python methods also have async versions: `complete_async`, `stream_async`, `detect_async`, and `detect_multipart_async`. TypeScript methods are already async.

### Read the result

The result has two separate verdicts, one for each layer of marking:

| API and Python                      | TypeScript                         | Meaning                                                    |
| ----------------------------------- | ---------------------------------- | ---------------------------------------------------------- |
| `watermarked`, `watermarked_reason` | `watermarked`, `watermarkedReason` | Whether the content carries a Mistral watermark            |
| `metadata_valid`, `metadata_reason` | `metadataValid`, `metadataReason`  | Whether the file carries valid Mistral Content Credentials |

Each verdict is `"true"`, `"false"`, or empty (`None` in Python, `null` in TypeScript). A verdict is empty when it doesn't apply or can't be checked, and the reason explains the verdict.

For example, for a PDF exported from Vibe, `metadata_valid` is `"true"` and `watermarked` shows whether the text of the PDF carries a watermark.

For a file without Content Credentials, `metadata_valid` is empty with the reason "No metadata attached to file".

A generic C2PA tool may show Mistral Content Credentials as "untrusted". These tools check the signer against the C2PA trust list, a list of signers that the C2PA has reviewed and approved. When a signer isn't on that list, the tool shows its Content Credentials as "untrusted". This doesn't mean the Content Credentials are invalid: the tool can still confirm that the file hasn't changed since Mistral signed it. Mistral's detection API trusts Mistral signatures. See [Output marking and detection](/resources/ai-act-output-marking#inspect-content-credentials-using-third-party-detection-tools).

> **Warning:**
>
> A watermark is statistical. Detection can miss a marked output (a false negative), and, in other cases, flag text that Mistral didn't generate (a false positive). A result without a watermark or Content Credentials isn't proof that a person created the content.

### Limits

- **Short text may not be reliably detected.** Short text may be watermarked, but text under about 200 tokens (about 100 to 200 words) carries too little signal. Longer text is easier to detect.
- **Sampling settings weaken the watermark.** Lowering `temperature`, `top_p`, or `top_k`, setting `min_p`, or adding presence, frequency, or repetition penalties leaves fewer tokens that can carry the watermark. See [Sampling](/inference/sampling).
- **Constrained and repetitive output carries less signal.** Structured outputs (JSON mode or `response_format`), code, math, and tightly constrained prompts leave fewer possible continuations. Repeated passages are discarded during detection.
- **Edits dilute the watermark.** Text that mixes generated and human-written content carries a weaker signal. A positive watermark detection depends on the amount of change. Copying, pasting, printing, or taking a screenshot of text retains the generated words, so it doesn't remove the watermark.
- **Content Credentials need a file format that supports them.** Plain text, Opus, PCM, and streamed speech carry only the watermark. Editing, converting, or saving a file again in another application can remove its Content Credentials.
- **Some outputs are never marked.** Speech-to-text transcriptions, OCR results and annotations, and source code aren't marked. See [What is marked](/resources/ai-act-output-marking#what-is-marked).

### Marking and the Studio Organization setting

Studio has an Organization setting for content marking: **Mark generated content**. This setting is off by default and is enabled by an Organization admin using the Admin console. It applies to speech generated in the Studio text-to-speech playground.

The setting doesn't affect API and SDK requests. The response for a request is marked only when the request sets `watermarking` to `true`. This is true regardless of the Organization setting.

This also applies to API requests that you copy from Studio using **Export as code**. The exported request doesn't include `watermarking`, so the speech it generates through the API isn't marked. To mark the output, add `"watermarking": true` to the request.

For more about the setting, see [Content marking in Studio](/studio/governance/content-marking) and [Content marking for admins](/admin/monitor-comply/content-marking).

### Related pages

- [Output marking and detection](/resources/ai-act-output-marking)
- [Sampling](/inference/sampling)
- [SDKs](/resources/sdks)
