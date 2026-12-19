# Embeddings

Source: /api/endpoint/embeddings

> Embeddings API.

## Embeddings Endpoints

Embeddings API.

### <b>POST</b> /v1/embeddings \{#operation-embeddings_v1_embeddings_post\}

_Embeddings_

Embeddings

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.embeddings.create({
    model: "mistral-embed",
    inputs: [
      "Embed this sentence.",
      "As well as this one.",
    ],
  });

  console.log(result);
}

run();

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.embeddings.create(model="mistral-embed", inputs=[
        "Embed this sentence.",
        "As well as this one.",
    ])

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/embeddings \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "input": "ipsum eiusmod",
  "model": "mistral-embed"
}'
```

#### Request Example \{#operation-embeddings_v1_embeddings_post_request-examples\}

```json
{
  "input": "ipsum eiusmod",
  "model": "mistral-embed"
}
```

#### Request Body \{#operation-embeddings_v1_embeddings_post_request\}

###### encoding_format \{#operation-embeddings_v1_embeddings_post_request_encoding_format\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### input \{#operation-embeddings_v1_embeddings_post_request_input\}

Text to embed.

##### ImageURLChunk \{#operation-embeddings_v1_embeddings_post_request_input_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-embeddings_v1_embeddings_post_request_input_imageurlchunk_image_url\}

##### ImageURL \{#operation-embeddings_v1_embeddings_post_request_input_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-embeddings_v1_embeddings_post_request_input_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-embeddings_v1_embeddings_post_request_input_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-embeddings_v1_embeddings_post_request_input_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### AudioChunk \{#operation-embeddings_v1_embeddings_post_request_input_audiochunk\}

###### input_audio \{#operation-embeddings_v1_embeddings_post_request_input_audiochunk_input_audio\}

###### type \{#operation-embeddings_v1_embeddings_post_request_input_audiochunk_type\}

_Default Value:_ `"input_audio"`

###### metadata \{#operation-embeddings_v1_embeddings_post_request_metadata\}

###### model \{#operation-embeddings_v1_embeddings_post_request_model\}

ID of the model to use.

_Example:_

```
mistral-embed
```

###### output_dimension \{#operation-embeddings_v1_embeddings_post_request_output_dimension\}

The dimension of the output embeddings when feature available. If not provided, a default output dimension will be used.

###### output_dtype \{#operation-embeddings_v1_embeddings_post_request_output_dtype\}

#### Responses Examples \{#operation-embeddings_v1_embeddings_post_responses-examples\}

200

```json
{
  "data": [
    {
      "embedding": [
        -0.016632080078125,
        0.0701904296875,
        0.03143310546875,
        0.01309967041015625,
        0.0202789306640625
      ],
      "index": 0,
      "object": "embedding"
    },
    {
      "embedding": [
        -0.0230560302734375,
        0.039337158203125,
        0.0521240234375,
        -0.0184783935546875,
        0.034271240234375
      ],
      "index": 1,
      "object": "embedding"
    }
  ],
  "model": "mistral-embed",
  "object": "list",
  "usage": {
    "prompt_tokens": 15,
    "completion_tokens": 0,
    "total_tokens": 15,
    "prompt_audio_seconds": null
  }
}
```

#### Responses \{#operation-embeddings_v1_embeddings_post_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-embeddings_v1_embeddings_post_responses_200_application-json_data\}

##### EmbeddingResponseData \{#operation-embeddings_v1_embeddings_post_responses_200_application-json_data_embeddingresponsedata\}

###### embedding \{#operation-embeddings_v1_embeddings_post_responses_200_application-json_data_embeddingresponsedata_embedding\}

###### index \{#operation-embeddings_v1_embeddings_post_responses_200_application-json_data_embeddingresponsedata_index\}

_Example:_

```
0
```

###### object \{#operation-embeddings_v1_embeddings_post_responses_200_application-json_data_embeddingresponsedata_object\}

_Example:_

```
embedding
```

###### id \{#operation-embeddings_v1_embeddings_post_responses_200_application-json_id\}

_Example:_

```
cmpl-e5cc70bb28c444948073e77776eb30ef
```

###### model \{#operation-embeddings_v1_embeddings_post_responses_200_application-json_model\}

_Example:_

```
mistral-small-latest
```

###### object \{#operation-embeddings_v1_embeddings_post_responses_200_application-json_object\}

_Example:_

```
chat.completion
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### usage \{#operation-embeddings_v1_embeddings_post_responses_200_application-json_usage\}

##### UsageInfo \{#operation-embeddings_v1_embeddings_post_responses_200_application-json_usage_usageinfo\}

###### completion_tokens \{#operation-embeddings_v1_embeddings_post_responses_200_application-json_usage_usageinfo_completion_tokens\}

_Default Value:_ `0`

###### prompt_audio_seconds \{#operation-embeddings_v1_embeddings_post_responses_200_application-json_usage_usageinfo_prompt_audio_seconds\}

###### prompt_tokens \{#operation-embeddings_v1_embeddings_post_responses_200_application-json_usage_usageinfo_prompt_tokens\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_tokens_details \{#operation-embeddings_v1_embeddings_post_responses_200_application-json_usage_usageinfo_prompt_tokens_details\}

Token usage details for the prompt.

##### PromptTokensDetails \{#operation-embeddings_v1_embeddings_post_responses_200_application-json_usage_usageinfo_prompt_tokens_details_prompttokensdetails\}

Token usage details for the prompt.

###### audio_tokens \{#operation-embeddings_v1_embeddings_post_responses_200_application-json_usage_usageinfo_prompt_tokens_details_prompttokensdetails_audio_tokens\}

_Default Value:_ `0`

###### cached_tokens \{#operation-embeddings_v1_embeddings_post_responses_200_application-json_usage_usageinfo_prompt_tokens_details_prompttokensdetails_cached_tokens\}

_Default Value:_ `0`

###### service_tier \{#operation-embeddings_v1_embeddings_post_responses_200_application-json_usage_usageinfo_service_tier\}

The service tier at which the request was processed: standard or priority.

###### total_tokens \{#operation-embeddings_v1_embeddings_post_responses_200_application-json_usage_usageinfo_total_tokens\}

_Default Value:_ `0`
