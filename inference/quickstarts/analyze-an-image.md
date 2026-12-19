# Quickstart: analyze an image

In this quickstart, you send an image and a question in the same message, and the model answers about the image. It takes about 5 minutes. For image formats, sizes, and base64 input, see [Vision](/inference/conversations/vision).

## Before you begin

- A Mistral API key. To create one, see [Create your first API key](/getting-started/quickstarts/studio/activate-and-generate-api-key).
- Python 3.10 or later and [uv](https://docs.astral.sh/uv/getting-started/installation/).

## Set up your environment

Create a project, install the Mistral SDK, and export your API key:

```bash
uv init analyze-image --python 3.12 && cd analyze-image
uv add mistralai
export MISTRAL_API_KEY="your-api-key"
```

## 1. Write the script

Create `image.py`. The message has two parts: the question as text, and the image as a URL:

```python
import os

from mistralai.client import Mistral

client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])

response = client.chat.complete(
    model="mistral-small-latest",
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What is in this image? Answer in one sentence."},
                {"type": "image_url", "image_url": "https://docs.mistral.ai/img/eiffel-tower-paris.jpg"},
            ],
        }
    ],
)

print(response.choices[0].message.content)
```

To use one of your own images, replace the URL with a public image URL. For local files, see [Vision](/inference/conversations/vision).

## 2. Run it

```bash
uv run image.py
```

## You should see

One sentence that describes the photo. The wording varies between runs:

```text
The image shows the Eiffel Tower, a famous landmark in Paris, France.
```

If you get an error about the image, check that the URL opens in a browser without signing in.

## Going further

<UsefullLinkContainer>
  <LinkCard href="/inference/conversations/vision" title="Vision" />
  <LinkCard href="/studio/document-processing/overview" title="Process documents with OCR" />
  <LinkCard href="/inference/quickstarts/get-structured-output" title="Quickstart: get structured output" />
</UsefullLinkContainer>
