# Audio Voices

Source: /api/endpoint/audio/voices

> API for voice management.

## Audio Voices Endpoints

API for voice management.

### <b>GET</b> /v1/audio/voices \{#operation-list_voices_v1_audio_voices_get\}

_List all voices_

Offset pagination will not be supported anymore. Use GET /v2/audio/voices instead.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.audio.voices.list({});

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

    res = mistral.audio.voices.list(limit=10, offset=0, type_="all")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/audio/voices \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-list_voices_v1_audio_voices_get_parameters\}

###### limit \{#operation-list_voices_v1_audio_voices_get_parameters_limit\}

Maximum number of voices to return

###### offset \{#operation-list_voices_v1_audio_voices_get_parameters_offset\}

Offset for pagination

###### type \{#operation-list_voices_v1_audio_voices_get_parameters_type\}

Filter the voices between customs and presets

#### Responses Examples \{#operation-list_voices_v1_audio_voices_get_responses-examples\}

200

```json
{
  "items": [
    {
      "created_at": "2025-10-07T20:56:01.974Z",
      "id": "ipsum eiusmod",
      "name": "consequat do",
      "type": "preset",
      "user_id": null
    }
  ],
  "page": 87,
  "page_size": 14,
  "total": 56,
  "total_pages": 91
}
```

#### Responses \{#operation-list_voices_v1_audio_voices_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### items \{#operation-list_voices_v1_audio_voices_get_responses_200_application-json_items\}

##### VoiceResponse \{#operation-list_voices_v1_audio_voices_get_responses_200_application-json_items_voiceresponse\}

Schema for voice response

###### age \{#operation-list_voices_v1_audio_voices_get_responses_200_application-json_items_voiceresponse_age\}

###### color \{#operation-list_voices_v1_audio_voices_get_responses_200_application-json_items_voiceresponse_color\}

###### created_at \{#operation-list_voices_v1_audio_voices_get_responses_200_application-json_items_voiceresponse_created_at\}

###### description \{#operation-list_voices_v1_audio_voices_get_responses_200_application-json_items_voiceresponse_description\}

###### gender \{#operation-list_voices_v1_audio_voices_get_responses_200_application-json_items_voiceresponse_gender\}

###### id \{#operation-list_voices_v1_audio_voices_get_responses_200_application-json_items_voiceresponse_id\}

###### kind \{#operation-list_voices_v1_audio_voices_get_responses_200_application-json_items_voiceresponse_kind\}

###### languages \{#operation-list_voices_v1_audio_voices_get_responses_200_application-json_items_voiceresponse_languages\}

###### name \{#operation-list_voices_v1_audio_voices_get_responses_200_application-json_items_voiceresponse_name\}

###### retention_notice \{#operation-list_voices_v1_audio_voices_get_responses_200_application-json_items_voiceresponse_retention_notice\}

_Default Value:_ `30`

###### slug \{#operation-list_voices_v1_audio_voices_get_responses_200_application-json_items_voiceresponse_slug\}

###### tags \{#operation-list_voices_v1_audio_voices_get_responses_200_application-json_items_voiceresponse_tags\}

###### trimmed_seconds \{#operation-list_voices_v1_audio_voices_get_responses_200_application-json_items_voiceresponse_trimmed_seconds\}

###### type \{#operation-list_voices_v1_audio_voices_get_responses_200_application-json_items_voiceresponse_type\}

###### user_id \{#operation-list_voices_v1_audio_voices_get_responses_200_application-json_items_voiceresponse_user_id\}

###### page \{#operation-list_voices_v1_audio_voices_get_responses_200_application-json_page\}

###### page_size \{#operation-list_voices_v1_audio_voices_get_responses_200_application-json_page_size\}

###### total \{#operation-list_voices_v1_audio_voices_get_responses_200_application-json_total\}

###### total_pages \{#operation-list_voices_v1_audio_voices_get_responses_200_application-json_total_pages\}

### <b>POST</b> /v1/audio/voices \{#operation-create_voice_v1_audio_voices_post\}

_Create a new voice_

Create a new voice with a base64-encoded audio sample

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.audio.voices.create({
    name: "<value>",
    sampleAudio: "<value>",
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

    res = mistral.audio.voices.create(name="<value>", retention_notice=30)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/audio/voices \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "name": "ipsum eiusmod"
}'
```

#### Request Example \{#operation-create_voice_v1_audio_voices_post_request-examples\}

```json
{
  "name": "ipsum eiusmod"
}
```

#### Request Body \{#operation-create_voice_v1_audio_voices_post_request\}

Request model for creating a new voice with base64 audio.

###### age \{#operation-create_voice_v1_audio_voices_post_request_age\}

###### color \{#operation-create_voice_v1_audio_voices_post_request_color\}

###### description \{#operation-create_voice_v1_audio_voices_post_request_description\}

###### gender \{#operation-create_voice_v1_audio_voices_post_request_gender\}

###### languages \{#operation-create_voice_v1_audio_voices_post_request_languages\}

###### name \{#operation-create_voice_v1_audio_voices_post_request_name\}

###### retention_notice \{#operation-create_voice_v1_audio_voices_post_request_retention_notice\}

_Default Value:_ `30`

###### sample_audio \{#operation-create_voice_v1_audio_voices_post_request_sample_audio\}

Base64-encoded audio file

###### sample_filename \{#operation-create_voice_v1_audio_voices_post_request_sample_filename\}

Original filename for extension detection

###### tags \{#operation-create_voice_v1_audio_voices_post_request_tags\}

#### Responses Examples \{#operation-create_voice_v1_audio_voices_post_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "id": "ipsum eiusmod",
  "name": "consequat do",
  "type": "preset",
  "user_id": null
}
```

#### Responses \{#operation-create_voice_v1_audio_voices_post_responses\}

200

Successful Response

###### age \{#operation-create_voice_v1_audio_voices_post_responses_200_application-json_age\}

###### color \{#operation-create_voice_v1_audio_voices_post_responses_200_application-json_color\}

###### created_at \{#operation-create_voice_v1_audio_voices_post_responses_200_application-json_created_at\}

###### description \{#operation-create_voice_v1_audio_voices_post_responses_200_application-json_description\}

###### gender \{#operation-create_voice_v1_audio_voices_post_responses_200_application-json_gender\}

###### id \{#operation-create_voice_v1_audio_voices_post_responses_200_application-json_id\}

###### kind \{#operation-create_voice_v1_audio_voices_post_responses_200_application-json_kind\}

###### languages \{#operation-create_voice_v1_audio_voices_post_responses_200_application-json_languages\}

###### name \{#operation-create_voice_v1_audio_voices_post_responses_200_application-json_name\}

###### retention_notice \{#operation-create_voice_v1_audio_voices_post_responses_200_application-json_retention_notice\}

_Default Value:_ `30`

###### slug \{#operation-create_voice_v1_audio_voices_post_responses_200_application-json_slug\}

###### tags \{#operation-create_voice_v1_audio_voices_post_responses_200_application-json_tags\}

###### trimmed_seconds \{#operation-create_voice_v1_audio_voices_post_responses_200_application-json_trimmed_seconds\}

###### type \{#operation-create_voice_v1_audio_voices_post_responses_200_application-json_type\}

###### user_id \{#operation-create_voice_v1_audio_voices_post_responses_200_application-json_user_id\}

### <b>GET</b> /v1/audio/voices/\{voice\_id\} \{#operation-get_voice_v1_audio_voices_voice_id_get\}

_Get voice details_

Get voice details (excluding sample)

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.audio.voices.get({
    voiceId: "<id>",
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

    res = mistral.audio.voices.get(voice_id="<id>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/audio/voices/{voice_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_voice_v1_audio_voices_voice_id_get_parameters\}

###### voice_id \{#operation-get_voice_v1_audio_voices_voice_id_get_parameters_voice_id\}

#### Responses Examples \{#operation-get_voice_v1_audio_voices_voice_id_get_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "id": "ipsum eiusmod",
  "name": "consequat do",
  "type": "preset",
  "user_id": null
}
```

#### Responses \{#operation-get_voice_v1_audio_voices_voice_id_get_responses\}

200

Successful Response

###### age \{#operation-get_voice_v1_audio_voices_voice_id_get_responses_200_application-json_age\}

###### color \{#operation-get_voice_v1_audio_voices_voice_id_get_responses_200_application-json_color\}

###### created_at \{#operation-get_voice_v1_audio_voices_voice_id_get_responses_200_application-json_created_at\}

###### description \{#operation-get_voice_v1_audio_voices_voice_id_get_responses_200_application-json_description\}

###### gender \{#operation-get_voice_v1_audio_voices_voice_id_get_responses_200_application-json_gender\}

###### id \{#operation-get_voice_v1_audio_voices_voice_id_get_responses_200_application-json_id\}

###### kind \{#operation-get_voice_v1_audio_voices_voice_id_get_responses_200_application-json_kind\}

###### languages \{#operation-get_voice_v1_audio_voices_voice_id_get_responses_200_application-json_languages\}

###### name \{#operation-get_voice_v1_audio_voices_voice_id_get_responses_200_application-json_name\}

###### retention_notice \{#operation-get_voice_v1_audio_voices_voice_id_get_responses_200_application-json_retention_notice\}

_Default Value:_ `30`

###### slug \{#operation-get_voice_v1_audio_voices_voice_id_get_responses_200_application-json_slug\}

###### tags \{#operation-get_voice_v1_audio_voices_voice_id_get_responses_200_application-json_tags\}

###### trimmed_seconds \{#operation-get_voice_v1_audio_voices_voice_id_get_responses_200_application-json_trimmed_seconds\}

###### type \{#operation-get_voice_v1_audio_voices_voice_id_get_responses_200_application-json_type\}

###### user_id \{#operation-get_voice_v1_audio_voices_voice_id_get_responses_200_application-json_user_id\}

### <b>DELETE</b> /v1/audio/voices/\{voice\_id\} \{#operation-delete_voice_v1_audio_voices_voice_id_delete\}

_Delete a custom voice_

Delete a custom voice

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.audio.voices.delete({
    voiceId: "f42bf0d7-8a10-4b98-bbfa-589a232209d2",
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

    res = mistral.audio.voices.delete(voice_id="f42bf0d7-8a10-4b98-bbfa-589a232209d2")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/audio/voices/{voice_id} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-delete_voice_v1_audio_voices_voice_id_delete_parameters\}

###### voice_id \{#operation-delete_voice_v1_audio_voices_voice_id_delete_parameters_voice_id\}

#### Responses Examples \{#operation-delete_voice_v1_audio_voices_voice_id_delete_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "id": "ipsum eiusmod",
  "name": "consequat do",
  "type": "preset",
  "user_id": null
}
```

#### Responses \{#operation-delete_voice_v1_audio_voices_voice_id_delete_responses\}

200

Successful Response

###### age \{#operation-delete_voice_v1_audio_voices_voice_id_delete_responses_200_application-json_age\}

###### color \{#operation-delete_voice_v1_audio_voices_voice_id_delete_responses_200_application-json_color\}

###### created_at \{#operation-delete_voice_v1_audio_voices_voice_id_delete_responses_200_application-json_created_at\}

###### description \{#operation-delete_voice_v1_audio_voices_voice_id_delete_responses_200_application-json_description\}

###### gender \{#operation-delete_voice_v1_audio_voices_voice_id_delete_responses_200_application-json_gender\}

###### id \{#operation-delete_voice_v1_audio_voices_voice_id_delete_responses_200_application-json_id\}

###### kind \{#operation-delete_voice_v1_audio_voices_voice_id_delete_responses_200_application-json_kind\}

###### languages \{#operation-delete_voice_v1_audio_voices_voice_id_delete_responses_200_application-json_languages\}

###### name \{#operation-delete_voice_v1_audio_voices_voice_id_delete_responses_200_application-json_name\}

###### retention_notice \{#operation-delete_voice_v1_audio_voices_voice_id_delete_responses_200_application-json_retention_notice\}

_Default Value:_ `30`

###### slug \{#operation-delete_voice_v1_audio_voices_voice_id_delete_responses_200_application-json_slug\}

###### tags \{#operation-delete_voice_v1_audio_voices_voice_id_delete_responses_200_application-json_tags\}

###### trimmed_seconds \{#operation-delete_voice_v1_audio_voices_voice_id_delete_responses_200_application-json_trimmed_seconds\}

###### type \{#operation-delete_voice_v1_audio_voices_voice_id_delete_responses_200_application-json_type\}

###### user_id \{#operation-delete_voice_v1_audio_voices_voice_id_delete_responses_200_application-json_user_id\}

### <b>PATCH</b> /v1/audio/voices/\{voice\_id\} \{#operation-update_voice_v1_audio_voices_voice_id_patch\}

_Update voice metadata_

Update voice metadata (name, gender, languages, age, tags, retention notice).

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.audio.voices.update({
    voiceId: "030a6b20-e287-414d-9a77-6b76a4a56c9d",
    voiceUpdateRequest: {},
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

    res = mistral.audio.voices.update(voice_id="030a6b20-e287-414d-9a77-6b76a4a56c9d")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/audio/voices/{voice_id} \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-update_voice_v1_audio_voices_voice_id_patch_parameters\}

###### voice_id \{#operation-update_voice_v1_audio_voices_voice_id_patch_parameters_voice_id\}

#### Request Example \{#operation-update_voice_v1_audio_voices_voice_id_patch_request-examples\}

```json
{}
```

#### Request Body \{#operation-update_voice_v1_audio_voices_voice_id_patch_request\}

Request model for partially updating voice metadata.

###### age \{#operation-update_voice_v1_audio_voices_voice_id_patch_request_age\}

###### description \{#operation-update_voice_v1_audio_voices_voice_id_patch_request_description\}

###### gender \{#operation-update_voice_v1_audio_voices_voice_id_patch_request_gender\}

###### languages \{#operation-update_voice_v1_audio_voices_voice_id_patch_request_languages\}

###### name \{#operation-update_voice_v1_audio_voices_voice_id_patch_request_name\}

###### retention_notice \{#operation-update_voice_v1_audio_voices_voice_id_patch_request_retention_notice\}

###### tags \{#operation-update_voice_v1_audio_voices_voice_id_patch_request_tags\}

#### Responses Examples \{#operation-update_voice_v1_audio_voices_voice_id_patch_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "id": "ipsum eiusmod",
  "name": "consequat do",
  "type": "preset",
  "user_id": null
}
```

#### Responses \{#operation-update_voice_v1_audio_voices_voice_id_patch_responses\}

200

Successful Response

###### age \{#operation-update_voice_v1_audio_voices_voice_id_patch_responses_200_application-json_age\}

###### color \{#operation-update_voice_v1_audio_voices_voice_id_patch_responses_200_application-json_color\}

###### created_at \{#operation-update_voice_v1_audio_voices_voice_id_patch_responses_200_application-json_created_at\}

###### description \{#operation-update_voice_v1_audio_voices_voice_id_patch_responses_200_application-json_description\}

###### gender \{#operation-update_voice_v1_audio_voices_voice_id_patch_responses_200_application-json_gender\}

###### id \{#operation-update_voice_v1_audio_voices_voice_id_patch_responses_200_application-json_id\}

###### kind \{#operation-update_voice_v1_audio_voices_voice_id_patch_responses_200_application-json_kind\}

###### languages \{#operation-update_voice_v1_audio_voices_voice_id_patch_responses_200_application-json_languages\}

###### name \{#operation-update_voice_v1_audio_voices_voice_id_patch_responses_200_application-json_name\}

###### retention_notice \{#operation-update_voice_v1_audio_voices_voice_id_patch_responses_200_application-json_retention_notice\}

_Default Value:_ `30`

###### slug \{#operation-update_voice_v1_audio_voices_voice_id_patch_responses_200_application-json_slug\}

###### tags \{#operation-update_voice_v1_audio_voices_voice_id_patch_responses_200_application-json_tags\}

###### trimmed_seconds \{#operation-update_voice_v1_audio_voices_voice_id_patch_responses_200_application-json_trimmed_seconds\}

###### type \{#operation-update_voice_v1_audio_voices_voice_id_patch_responses_200_application-json_type\}

###### user_id \{#operation-update_voice_v1_audio_voices_voice_id_patch_responses_200_application-json_user_id\}

### <b>GET</b> /v1/audio/voices/\{voice\_id\}/sample \{#operation-get_voice_sample_audio_v1_audio_voices_voice_id_sample_get\}

_Get voice sample audio_

Get the audio sample for a voice

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.audio.voices.getSampleAudio({
    voiceId: "<id>",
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

    res = mistral.audio.voices.get_sample_audio(voice_id="<id>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/audio/voices/{voice_id}/sample \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_voice_sample_audio_v1_audio_voices_voice_id_sample_get_parameters\}

###### voice_id \{#operation-get_voice_sample_audio_v1_audio_voices_voice_id_sample_get_parameters_voice_id\}

#### Responses Examples \{#operation-get_voice_sample_audio_v1_audio_voices_voice_id_sample_get_responses-examples\}

200

```json
"ipsum eiusmod"
```

#### Responses \{#operation-get_voice_sample_audio_v1_audio_voices_voice_id_sample_get_responses\}

200

Successful Response

### <b>GET</b> /v2/audio/voices \{#operation-audio_v2_voices_list\}

_List voices, cursor-paginated_

List voices, cursor-paginated

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.audio.voices.search({});

  for await (const page of result) {
    console.log(page);
  }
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

    res = mistral.audio.voices.search(page_size=10, type_="all")

    while res is not None:
        # Handle items

        res = res.next()

```

cURL

```curl
curl https://api.mistral.ai/v2/audio/voices \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-audio_v2_voices_list_parameters\}

###### page_size \{#operation-audio_v2_voices_list_parameters_page_size\}

Maximum number of voices to return

###### page_token \{#operation-audio_v2_voices_list_parameters_page_token\}

Cursor returned as next_page_token by the previous page

###### type \{#operation-audio_v2_voices_list_parameters_type\}

Filter the voices between customs and presets

###### gender \{#operation-audio_v2_voices_list_parameters_gender\}

Keep voices matching any of these genders

###### language \{#operation-audio_v2_voices_list_parameters_language\}

Keep voices supporting any of these languages

###### query \{#operation-audio_v2_voices_list_parameters_query\}

Case-insensitive match on voice name

###### kind \{#operation-audio_v2_voices_list_parameters_kind\}

Keep voices cloned with this technology

#### Responses Examples \{#operation-audio_v2_voices_list_responses-examples\}

200

```json
{
  "data": [
    {
      "created_at": "2025-10-07T20:56:01.974Z",
      "id": "ipsum eiusmod",
      "name": "consequat do",
      "type": "preset",
      "user_id": null
    }
  ]
}
```

#### Responses \{#operation-audio_v2_voices_list_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-audio_v2_voices_list_responses_200_application-json_data\}

##### VoiceResponse \{#operation-audio_v2_voices_list_responses_200_application-json_data_voiceresponse\}

Schema for voice response

###### age \{#operation-audio_v2_voices_list_responses_200_application-json_data_voiceresponse_age\}

###### color \{#operation-audio_v2_voices_list_responses_200_application-json_data_voiceresponse_color\}

###### created_at \{#operation-audio_v2_voices_list_responses_200_application-json_data_voiceresponse_created_at\}

###### description \{#operation-audio_v2_voices_list_responses_200_application-json_data_voiceresponse_description\}

###### gender \{#operation-audio_v2_voices_list_responses_200_application-json_data_voiceresponse_gender\}

###### id \{#operation-audio_v2_voices_list_responses_200_application-json_data_voiceresponse_id\}

###### kind \{#operation-audio_v2_voices_list_responses_200_application-json_data_voiceresponse_kind\}

###### languages \{#operation-audio_v2_voices_list_responses_200_application-json_data_voiceresponse_languages\}

###### name \{#operation-audio_v2_voices_list_responses_200_application-json_data_voiceresponse_name\}

###### retention_notice \{#operation-audio_v2_voices_list_responses_200_application-json_data_voiceresponse_retention_notice\}

_Default Value:_ `30`

###### slug \{#operation-audio_v2_voices_list_responses_200_application-json_data_voiceresponse_slug\}

###### tags \{#operation-audio_v2_voices_list_responses_200_application-json_data_voiceresponse_tags\}

###### trimmed_seconds \{#operation-audio_v2_voices_list_responses_200_application-json_data_voiceresponse_trimmed_seconds\}

###### type \{#operation-audio_v2_voices_list_responses_200_application-json_data_voiceresponse_type\}

###### user_id \{#operation-audio_v2_voices_list_responses_200_application-json_data_voiceresponse_user_id\}

###### next_page_token \{#operation-audio_v2_voices_list_responses_200_application-json_next_page_token\}

Cursor for the next page, null on the last page
