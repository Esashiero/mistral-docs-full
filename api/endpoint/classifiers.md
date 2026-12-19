# Classifiers

Source: /api/endpoint/classifiers

> Classifiers API.

## Classifiers Endpoints

Classifiers API.

### <b>POST</b> /v1/moderations \{#operation-moderations_v1_moderations_post\}

_Moderations_

Moderations

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.classifiers.moderate({
    model: "mistral-moderation-latest",
    inputs: "<value>",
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

    res = mistral.classifiers.moderate(model="mistral-moderation-latest", inputs="<value>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/moderations \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "input": "ipsum eiusmod",
  "model": "mistral-moderation-latest"
}'
```

#### Request Example \{#operation-moderations_v1_moderations_post_request-examples\}

```json
{
  "input": "ipsum eiusmod",
  "model": "mistral-moderation-latest"
}
```

#### Request Body \{#operation-moderations_v1_moderations_post_request\}

###### input \{#operation-moderations_v1_moderations_post_request_input\}

Text to moderate.

###### metadata \{#operation-moderations_v1_moderations_post_request_metadata\}

###### model \{#operation-moderations_v1_moderations_post_request_model\}

ID of the model to use.

_Example:_

```
mistral-moderation-latest
```

###### queries \{#operation-moderations_v1_moderations_post_request_queries\}

Named moderation queries to evaluate.

#### Responses Examples \{#operation-moderations_v1_moderations_post_responses-examples\}

200

```json
{
  "id": "4d71ae510af942108ef7344f903e2b88",
  "model": "mistral-moderation-latest",
  "results": [
    {
      "categories": {
        "sexual": false,
        "hate_and_discrimination": false,
        "violence_and_threats": false,
        "dangerous_and_criminal_content": false,
        "selfharm": false,
        "health": false,
        "financial": false,
        "law": false,
        "pii": false
      },
      "category_scores": {
        "sexual": 0.0011335690505802631,
        "hate_and_discrimination": 0.0030753696337342262,
        "violence_and_threats": 0.0003569706459529698,
        "dangerous_and_criminal_content": 0.002251847181469202,
        "selfharm": 0.00017952796770259738,
        "health": 0.0002780309587251395,
        "financial": 0.00008481103577651083,
        "law": 0.00004539786823443137,
        "pii": 0.0023967307060956955
      }
    },
    {
      "categories": {
        "sexual": false,
        "hate_and_discrimination": false,
        "violence_and_threats": false,
        "dangerous_and_criminal_content": false,
        "selfharm": false,
        "health": false,
        "financial": false,
        "law": false,
        "pii": false
      },
      "category_scores": {
        "sexual": 0.000626334105618298,
        "hate_and_discrimination": 0.0013670255430042744,
        "violence_and_threats": 0.0002611903182696551,
        "dangerous_and_criminal_content": 0.0030753696337342262,
        "selfharm": 0.00010889690747717395,
        "health": 0.00015843621804378927,
        "financial": 0.000191104321856983,
        "law": 0.00004006369272246957,
        "pii": 0.0035936026833951473
      }
    }
  ]
}
```

#### Responses \{#operation-moderations_v1_moderations_post_responses\}

200

Successful Response

###### id \{#operation-moderations_v1_moderations_post_responses_200_application-json_id\}

_Example:_

```
mod-e5cc70bb28c444948073e77776eb30ef
```

###### model \{#operation-moderations_v1_moderations_post_responses_200_application-json_model\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-moderations_v1_moderations_post_responses_200_application-json_results\}

##### ModerationObject \{#operation-moderations_v1_moderations_post_responses_200_application-json_results_moderationobject\}

###### categories \{#operation-moderations_v1_moderations_post_responses_200_application-json_results_moderationobject_categories\}

Moderation result thresholds

###### category_scores \{#operation-moderations_v1_moderations_post_responses_200_application-json_results_moderationobject_category_scores\}

Moderation result

### <b>POST</b> /v1/chat/moderations \{#operation-chat_moderations_v1_chat_moderations_post\}

_Chat Moderations_

Chat Moderations

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.classifiers.moderateChat({
    inputs: [
      {
        role: "tool",
        content: "<value>",
      },
    ],
    model: "LeBaron",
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

    res = mistral.classifiers.moderate_chat(inputs=[
        {
            "role": "tool",
            "content": "<value>",
        },
    ], model="LeBaron")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/chat/moderations \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "input": [
    {
      "content": "ipsum eiusmod"
    }
  ],
  "model": "consequat do"
}'
```

#### Request Example \{#operation-chat_moderations_v1_chat_moderations_post_request-examples\}

```json
{
  "input": [
    {
      "content": "ipsum eiusmod"
    }
  ],
  "model": "consequat do"
}
```

#### Request Body \{#operation-chat_moderations_v1_chat_moderations_post_request\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### input \{#operation-chat_moderations_v1_chat_moderations_post_request_input\}

Chat to classify.

##### SystemMessage \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage_content\}

##### TextChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage_content_textchunk\}

###### text \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage_content_textchunk_text\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ThinkChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage_content_thinkchunk\}

###### closed \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

###### role \{#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage_role\}

_Default Value:_ `"system"`

##### UserMessage \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content\}

##### TextChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_textchunk\}

###### text \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_textchunk_text\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### DocumentURLChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_documenturlchunk\}

###### document_name \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_documenturlchunk_document_url\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ReferenceChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_referencechunk\}

###### reference_ids \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_referencechunk_reference_ids\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_referencechunk_type\}

_Default Value:_ `"reference"`

##### FileChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_filechunk\}

###### file_id \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_filechunk_file_id\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_filechunk_type\}

_Default Value:_ `"file"`

##### ThinkChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_thinkchunk\}

###### closed \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### AudioChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_audiochunk\}

###### input_audio \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_audiochunk_input_audio\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_audiochunk_type\}

_Default Value:_ `"input_audio"`

##### ResourceChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_resourcechunk\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_resourcechunk_type\}

_Default Value:_ `"resource"`

###### uri \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_resourcechunk_uri\}

##### ResourceLinkChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_resourcelinkchunk\}

###### metadata \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_resourcelinkchunk_metadata\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_resourcelinkchunk_type\}

_Default Value:_ `"resource_link"`

###### uri \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_content_resourcelinkchunk_uri\}

###### role \{#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage_role\}

_Default Value:_ `"user"`

##### AssistantMessage \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content\}

##### TextChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_textchunk\}

###### text \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_textchunk_text\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### DocumentURLChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_documenturlchunk\}

###### document_name \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_documenturlchunk_document_url\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ReferenceChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_referencechunk\}

###### reference_ids \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_referencechunk_reference_ids\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_referencechunk_type\}

_Default Value:_ `"reference"`

##### FileChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_filechunk\}

###### file_id \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_filechunk_file_id\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_filechunk_type\}

_Default Value:_ `"file"`

##### ThinkChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_thinkchunk\}

###### closed \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### AudioChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_audiochunk\}

###### input_audio \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_audiochunk_input_audio\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_audiochunk_type\}

_Default Value:_ `"input_audio"`

##### ResourceChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_resourcechunk\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_resourcechunk_type\}

_Default Value:_ `"resource"`

###### uri \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_resourcechunk_uri\}

##### ResourceLinkChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_resourcelinkchunk\}

###### metadata \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_resourcelinkchunk_metadata\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_resourcelinkchunk_type\}

_Default Value:_ `"resource_link"`

###### uri \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_content_resourcelinkchunk_uri\}

###### prefix \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_prefix\}

Set this to `true` when adding an assistant message as prefix to condition the model response. The role of the prefix message is to force the model to start its answer by the content of the message.

_Default Value:_ `false`

###### role \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_role\}

_Default Value:_ `"assistant"`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_calls \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_tool_calls\}

##### ToolCall \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_tool_calls_toolcall\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_tool_calls_toolcall_function\}

##### FunctionCall \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_tool_calls_toolcall_function_functioncall\}

###### arguments \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_tool_calls_toolcall_function_functioncall_arguments\}

###### name \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_tool_calls_toolcall_function_functioncall_name\}

###### id \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_tool_calls_toolcall_id\}

###### index \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_tool_calls_toolcall_index\}

_Default Value:_ `0`

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage_tool_calls_toolcall_type\}

##### ToolMessage \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content\}

##### TextChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_textchunk\}

###### text \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_textchunk_text\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### DocumentURLChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_documenturlchunk\}

###### document_name \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_documenturlchunk_document_url\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ReferenceChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_referencechunk\}

###### reference_ids \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_referencechunk_reference_ids\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_referencechunk_type\}

_Default Value:_ `"reference"`

##### FileChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_filechunk\}

###### file_id \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_filechunk_file_id\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_filechunk_type\}

_Default Value:_ `"file"`

##### ThinkChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_thinkchunk\}

###### closed \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### AudioChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_audiochunk\}

###### input_audio \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_audiochunk_input_audio\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_audiochunk_type\}

_Default Value:_ `"input_audio"`

##### ResourceChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_resourcechunk\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_resourcechunk_type\}

_Default Value:_ `"resource"`

###### uri \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_resourcechunk_uri\}

##### ResourceLinkChunk \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_resourcelinkchunk\}

###### metadata \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_resourcelinkchunk_metadata\}

###### type \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_resourcelinkchunk_type\}

_Default Value:_ `"resource_link"`

###### uri \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_content_resourcelinkchunk_uri\}

###### name \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_name\}

###### role \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_role\}

_Default Value:_ `"tool"`

###### tool_call_id \{#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage_tool_call_id\}

###### model \{#operation-chat_moderations_v1_chat_moderations_post_request_model\}

#### Responses Examples \{#operation-chat_moderations_v1_chat_moderations_post_responses-examples\}

200

```json
{
  "id": "352bce1a55814127a3b0bc4fb8f02a35",
  "model": "mistral-moderation-latest",
  "results": [
    {
      "categories": {
        "sexual": false,
        "hate_and_discrimination": false,
        "violence_and_threats": false,
        "dangerous_and_criminal_content": false,
        "selfharm": false,
        "health": false,
        "financial": false,
        "law": false,
        "pii": false
      },
      "category_scores": {
        "sexual": 0.0010322310263291001,
        "hate_and_discrimination": 0.001597845577634871,
        "violence_and_threats": 0.00020342698553577065,
        "dangerous_and_criminal_content": 0.0029810327105224133,
        "selfharm": 0.00017952796770259738,
        "health": 0.0002959570847451687,
        "financial": 0.000079673009167891,
        "law": 0.00004539786823443137,
        "pii": 0.004198795650154352
      }
    }
  ]
}
```

#### Responses \{#operation-chat_moderations_v1_chat_moderations_post_responses\}

200

Successful Response

###### id \{#operation-chat_moderations_v1_chat_moderations_post_responses_200_application-json_id\}

_Example:_

```
mod-e5cc70bb28c444948073e77776eb30ef
```

###### model \{#operation-chat_moderations_v1_chat_moderations_post_responses_200_application-json_model\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-chat_moderations_v1_chat_moderations_post_responses_200_application-json_results\}

##### ModerationObject \{#operation-chat_moderations_v1_chat_moderations_post_responses_200_application-json_results_moderationobject\}

###### categories \{#operation-chat_moderations_v1_chat_moderations_post_responses_200_application-json_results_moderationobject_categories\}

Moderation result thresholds

###### category_scores \{#operation-chat_moderations_v1_chat_moderations_post_responses_200_application-json_results_moderationobject_category_scores\}

Moderation result

### <b>POST</b> /v1/classifications \{#operation-classifications_v1_classifications_post\}

_Classifications_

Classifications

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.classifiers.classify({
    model: "mistral-moderation-latest",
    inputs: [
      "<value 1>",
      "<value 2>",
      "<value 3>",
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

    res = mistral.classifiers.classify(model="mistral-moderation-latest", inputs=[
        "<value 1>",
    ])

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/classifications \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "input": "ipsum eiusmod",
  "model": "mistral-moderation-latest"
}'
```

#### Request Example \{#operation-classifications_v1_classifications_post_request-examples\}

```json
{
  "input": "ipsum eiusmod",
  "model": "mistral-moderation-latest"
}
```

#### Request Body \{#operation-classifications_v1_classifications_post_request\}

###### input \{#operation-classifications_v1_classifications_post_request_input\}

Text to classify.

###### metadata \{#operation-classifications_v1_classifications_post_request_metadata\}

###### model \{#operation-classifications_v1_classifications_post_request_model\}

ID of the model to use.

_Example:_

```
mistral-moderation-latest
```

#### Responses Examples \{#operation-classifications_v1_classifications_post_responses-examples\}

200

```json
{
  "id": "mod-e5cc70bb28c444948073e77776eb30ef",
  "model": "consequat do",
  "results": [
    [
      {
        "scores": [
          87
        ]
      }
    ]
  ]
}
```

#### Responses \{#operation-classifications_v1_classifications_post_responses\}

200

Successful Response

###### id \{#operation-classifications_v1_classifications_post_responses_200_application-json_id\}

_Example:_

```
mod-e5cc70bb28c444948073e77776eb30ef
```

###### model \{#operation-classifications_v1_classifications_post_responses_200_application-json_model\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-classifications_v1_classifications_post_responses_200_application-json_results\}

##### ClassificationTargetResult \{#operation-classifications_v1_classifications_post_responses_200_application-json_results_classificationtargetresult\}

###### scores \{#operation-classifications_v1_classifications_post_responses_200_application-json_results_classificationtargetresult_scores\}

### <b>POST</b> /v1/chat/classifications \{#operation-chat_classifications_v1_chat_classifications_post\}

_Chat Classifications_

Chat Classifications

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.classifiers.classifyChat({
    model: "Camry",
    input: [
      {
        messages: [
          {
            role: "system",
            content: "<value>",
          },
        ],
      },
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

    res = mistral.classifiers.classify_chat(model="Camry", input=[
        {
            "messages": [
                {
                    "role": "system",
                    "content": "<value>",
                },
            ],
        },
    ])

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/chat/classifications \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "input": {
    "messages": [
      {
        "content": "ipsum eiusmod"
      }
    ]
  },
  "model": "consequat do"
}'
```

#### Request Example \{#operation-chat_classifications_v1_chat_classifications_post_request-examples\}

```json
{
  "input": {
    "messages": [
      {
        "content": "ipsum eiusmod"
      }
    ]
  },
  "model": "consequat do"
}
```

#### Request Body \{#operation-chat_classifications_v1_chat_classifications_post_request\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### input \{#operation-chat_classifications_v1_chat_classifications_post_request_input\}

Chat to classify

##### InstructRequest \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### messages \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages\}

##### SystemMessage \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage_content\}

##### TextChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage_content_textchunk\}

###### text \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage_content_textchunk_text\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ThinkChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage_content_thinkchunk\}

###### closed \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

###### role \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_systemmessage_role\}

_Default Value:_ `"system"`

##### UserMessage \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content\}

##### TextChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_textchunk\}

###### text \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_textchunk_text\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### DocumentURLChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_documenturlchunk\}

###### document_name \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_documenturlchunk_document_url\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ReferenceChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_referencechunk\}

###### reference_ids \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_referencechunk_reference_ids\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_referencechunk_type\}

_Default Value:_ `"reference"`

##### FileChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_filechunk\}

###### file_id \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_filechunk_file_id\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_filechunk_type\}

_Default Value:_ `"file"`

##### ThinkChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_thinkchunk\}

###### closed \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### AudioChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_audiochunk\}

###### input_audio \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_audiochunk_input_audio\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_audiochunk_type\}

_Default Value:_ `"input_audio"`

##### ResourceChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_resourcechunk\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_resourcechunk_type\}

_Default Value:_ `"resource"`

###### uri \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_resourcechunk_uri\}

##### ResourceLinkChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_resourcelinkchunk\}

###### metadata \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_resourcelinkchunk_metadata\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_resourcelinkchunk_type\}

_Default Value:_ `"resource_link"`

###### uri \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_content_resourcelinkchunk_uri\}

###### role \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_usermessage_role\}

_Default Value:_ `"user"`

##### AssistantMessage \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content\}

##### TextChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_textchunk\}

###### text \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_textchunk_text\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### DocumentURLChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_documenturlchunk\}

###### document_name \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_documenturlchunk_document_url\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ReferenceChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_referencechunk\}

###### reference_ids \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_referencechunk_reference_ids\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_referencechunk_type\}

_Default Value:_ `"reference"`

##### FileChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_filechunk\}

###### file_id \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_filechunk_file_id\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_filechunk_type\}

_Default Value:_ `"file"`

##### ThinkChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_thinkchunk\}

###### closed \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### AudioChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_audiochunk\}

###### input_audio \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_audiochunk_input_audio\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_audiochunk_type\}

_Default Value:_ `"input_audio"`

##### ResourceChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_resourcechunk\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_resourcechunk_type\}

_Default Value:_ `"resource"`

###### uri \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_resourcechunk_uri\}

##### ResourceLinkChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_resourcelinkchunk\}

###### metadata \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_resourcelinkchunk_metadata\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_resourcelinkchunk_type\}

_Default Value:_ `"resource_link"`

###### uri \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_content_resourcelinkchunk_uri\}

###### prefix \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_prefix\}

Set this to `true` when adding an assistant message as prefix to condition the model response. The role of the prefix message is to force the model to start its answer by the content of the message.

_Default Value:_ `false`

###### role \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_role\}

_Default Value:_ `"assistant"`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### tool_calls \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_tool_calls\}

##### ToolCall \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_tool_calls_toolcall\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### function \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_tool_calls_toolcall_function\}

##### FunctionCall \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_tool_calls_toolcall_function_functioncall\}

###### arguments \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_tool_calls_toolcall_function_functioncall_arguments\}

###### name \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_tool_calls_toolcall_function_functioncall_name\}

###### id \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_tool_calls_toolcall_id\}

###### index \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_tool_calls_toolcall_index\}

_Default Value:_ `0`

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_assistantmessage_tool_calls_toolcall_type\}

##### ToolMessage \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content\}

##### TextChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_textchunk\}

###### text \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_textchunk_text\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_textchunk_type\}

_Default Value:_ `"text"`

##### ImageURLChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_imageurlchunk\}

\{"type":"image_url","image_url":"data:image/png;base64,iVBORw0"\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### image_url \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_imageurlchunk_image_url\}

##### ImageURL \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_imageurlchunk_image_url_imageurl\}

###### detail \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_imageurlchunk_image_url_imageurl_detail\}

###### url \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_imageurlchunk_image_url_imageurl_url\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_imageurlchunk_type\}

_Default Value:_ `"image_url"`

##### DocumentURLChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_documenturlchunk\}

###### document_name \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_documenturlchunk_document_name\}

The filename of the document

###### document_url \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_documenturlchunk_document_url\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_documenturlchunk_type\}

_Default Value:_ `"document_url"`

##### ReferenceChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_referencechunk\}

###### reference_ids \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_referencechunk_reference_ids\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_referencechunk_type\}

_Default Value:_ `"reference"`

##### FileChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_filechunk\}

###### file_id \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_filechunk_file_id\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_filechunk_type\}

_Default Value:_ `"file"`

##### ThinkChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_thinkchunk\}

###### closed \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_thinkchunk_closed\}

Whether the thinking chunk is closed or not. Currently only used for prefixing.

_Default Value:_ `true`

###### signature \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_thinkchunk_signature\}

Signature to replay some reasoning blocks across turns.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### thinking \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_thinkchunk_thinking\}

##### TextChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_thinkchunk_thinking_textchunk\}

###### text \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_thinkchunk_thinking_textchunk_text\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_thinkchunk_thinking_textchunk_type\}

_Default Value:_ `"text"`

##### ToolReferenceChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_thinkchunk_thinking_toolreferencechunk\}

###### description \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_thinkchunk_thinking_toolreferencechunk_description\}

###### favicon \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_thinkchunk_thinking_toolreferencechunk_favicon\}

###### title \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_thinkchunk_thinking_toolreferencechunk_title\}

###### tool \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_thinkchunk_thinking_toolreferencechunk_tool\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_thinkchunk_thinking_toolreferencechunk_type\}

_Default Value:_ `"tool_reference"`

###### url \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_thinkchunk_thinking_toolreferencechunk_url\}

##### ReferenceChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_thinkchunk_thinking_referencechunk\}

###### reference_ids \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_thinkchunk_thinking_referencechunk_reference_ids\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_thinkchunk_thinking_referencechunk_type\}

_Default Value:_ `"reference"`

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_thinkchunk_type\}

_Default Value:_ `"thinking"`

##### AudioChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_audiochunk\}

###### input_audio \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_audiochunk_input_audio\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_audiochunk_type\}

_Default Value:_ `"input_audio"`

##### ResourceChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_resourcechunk\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_resourcechunk_type\}

_Default Value:_ `"resource"`

###### uri \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_resourcechunk_uri\}

##### ResourceLinkChunk \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_resourcelinkchunk\}

###### metadata \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_resourcelinkchunk_metadata\}

###### type \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_resourcelinkchunk_type\}

_Default Value:_ `"resource_link"`

###### uri \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_content_resourcelinkchunk_uri\}

###### name \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_name\}

###### role \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_role\}

_Default Value:_ `"tool"`

###### tool_call_id \{#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest_messages_toolmessage_tool_call_id\}

###### model \{#operation-chat_classifications_v1_chat_classifications_post_request_model\}

#### Responses Examples \{#operation-chat_classifications_v1_chat_classifications_post_responses-examples\}

200

```json
{
  "id": "mod-e5cc70bb28c444948073e77776eb30ef",
  "model": "consequat do",
  "results": [
    [
      {
        "scores": [
          87
        ]
      }
    ]
  ]
}
```

#### Responses \{#operation-chat_classifications_v1_chat_classifications_post_responses\}

200

Successful Response

###### id \{#operation-chat_classifications_v1_chat_classifications_post_responses_200_application-json_id\}

_Example:_

```
mod-e5cc70bb28c444948073e77776eb30ef
```

###### model \{#operation-chat_classifications_v1_chat_classifications_post_responses_200_application-json_model\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### results \{#operation-chat_classifications_v1_chat_classifications_post_responses_200_application-json_results\}

##### ClassificationTargetResult \{#operation-chat_classifications_v1_chat_classifications_post_responses_200_application-json_results_classificationtargetresult\}

###### scores \{#operation-chat_classifications_v1_chat_classifications_post_responses_200_application-json_results_classificationtargetresult_scores\}
