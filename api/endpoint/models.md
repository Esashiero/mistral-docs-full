# Models

Source: /api/endpoint/models

> Model Management API

## Models Endpoints

Model Management API

### <b>GET</b> /v1/models \{#operation-list_models_v1_models_get\}

_List Models_

List all models available to the user.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.models.list();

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

    res = mistral.models.list()

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/models \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-list_models_v1_models_get_parameters\}

###### provider \{#operation-list_models_v1_models_get_parameters_provider\}

###### model \{#operation-list_models_v1_models_get_parameters_model\}

#### Responses Examples \{#operation-list_models_v1_models_get_responses-examples\}

200

```json
[
  {
    "id": "<model_id>",
    "capabilities": {
      "completion_chat": true,
      "completion_fim": false,
      "function_calling": false,
      "fine_tuning": false,
      "vision": false,
      "classification": false
    },
    "job": "<job_id>",
    "root": "open-mistral-7b",
    "object": "model",
    "created": 1756746619,
    "owned_by": "<owner_id>",
    "max_context_length": 32768,
    "aliases": [],
    "TYPE": "fine-tuned",
    "archived": false
  }
]
```

#### Responses \{#operation-list_models_v1_models_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-list_models_v1_models_get_responses_200_application-json_data\}

##### BaseModelCard \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard\}

###### aliases \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_aliases\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### audio_speech_capabilities \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_audio_speech_capabilities\}

##### AudioSpeechCapabilities \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_audio_speech_capabilities_audiospeechcapabilities\}

###### expressiveness \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_audio_speech_capabilities_audiospeechcapabilities_expressiveness\}

Accepts `expressiveness` in the speech request.

_Default Value:_ `false`

###### instruction \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_audio_speech_capabilities_audiospeechcapabilities_instruction\}

_Default Value:_ `false`

###### modes \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_audio_speech_capabilities_audiospeechcapabilities_modes\}

Supported modes: `offline` and/or `realtime`.

###### phoneme_hints \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_audio_speech_capabilities_audiospeechcapabilities_phoneme_hints\}

Accepts `phoneme_hints` in the speech request.

_Default Value:_ `false`

###### response_formats \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_audio_speech_capabilities_audiospeechcapabilities_response_formats\}

Accepted `response_format` values.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### audio_transcription_capabilities \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_audio_transcription_capabilities\}

##### AudioTranscriptionCapabilities \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities\}

###### context_bias \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities_context_bias\}

_Default Value:_ `false`

###### diarization \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities_diarization\}

_Default Value:_ `false`

###### languages \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities_languages\}

ISO 639-1 codes accepted by `language`. Empty if it cannot be set.

###### modes \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities_modes\}

Supported modes: `offline` and/or `realtime`.

###### multi_language \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities_multi_language\}

Accepts several candidate languages in the request's `languages` parameter.

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### streaming_delays_ms \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities_streaming_delays_ms\}

Realtime only: inclusive ranges of accepted target streaming delays.

##### StreamingDelayRange \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities_streaming_delays_ms_streamingdelayrange\}

###### max \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities_streaming_delays_ms_streamingdelayrange_max\}

###### min \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities_streaming_delays_ms_streamingdelayrange_min\}

###### timestamp_granularities \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities_timestamp_granularities\}

Offline only: `segment` and/or `word`.

###### turn_detection \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities_turn_detection\}

Realtime only.

_Default Value:_ `false`

###### billing_model_name \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_billing_model_name\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### capabilities \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_capabilities\}

This is populated by Harmattan, but some fields have a name
that we don't want to expose in the API.

##### ModelCapabilities \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_capabilities_modelcapabilities\}

This is populated by Harmattan, but some fields have a name
that we don't want to expose in the API.

###### audio \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_capabilities_modelcapabilities_audio\}

_Default Value:_ `false`

###### audio_speech \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_capabilities_modelcapabilities_audio_speech\}

_Default Value:_ `false`

###### audio_transcription \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_capabilities_modelcapabilities_audio_transcription\}

_Default Value:_ `false`

###### audio_transcription_realtime \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_capabilities_modelcapabilities_audio_transcription_realtime\}

_Default Value:_ `false`

###### classification \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_capabilities_modelcapabilities_classification\}

_Default Value:_ `false`

###### completion_chat \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_capabilities_modelcapabilities_completion_chat\}

_Default Value:_ `false`

###### completion_fim \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_capabilities_modelcapabilities_completion_fim\}

_Default Value:_ `false`

###### embedding \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_capabilities_modelcapabilities_embedding\}

_Default Value:_ `false`

###### fine_tuning \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_capabilities_modelcapabilities_fine_tuning\}

_Default Value:_ `false`

###### function_calling \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_capabilities_modelcapabilities_function_calling\}

_Default Value:_ `false`

###### moderation \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_capabilities_modelcapabilities_moderation\}

_Default Value:_ `false`

###### ocr \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_capabilities_modelcapabilities_ocr\}

_Default Value:_ `false`

###### reasoning \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_capabilities_modelcapabilities_reasoning\}

_Default Value:_ `false`

###### unified_resources \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_capabilities_modelcapabilities_unified_resources\}

_Default Value:_ `false`

###### vision \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_capabilities_modelcapabilities_vision\}

_Default Value:_ `false`

###### created \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_created\}

###### default_model_temperature \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_default_model_temperature\}

###### deprecation \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_deprecation\}

###### deprecation_replacement_model \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_deprecation_replacement_model\}

###### description \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_description\}

###### id \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_id\}

###### internal \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_internal\}

_Default Value:_ `false`

###### max_context_length \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_max_context_length\}

_Default Value:_ `32768`

###### name \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_name\}

###### object \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_object\}

_Default Value:_ `"model"`

###### owned_by \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_owned_by\}

_Default Value:_ `"mistralai"`

###### released_at \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_released_at\}

###### type \{#operation-list_models_v1_models_get_responses_200_application-json_data_basemodelcard_type\}

_Default Value:_ `"base"`

##### FTModelCard \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard\}

Extra fields for fine-tuned models.

###### aliases \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_aliases\}

###### archived \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_archived\}

_Default Value:_ `false`

###### billing_model_name \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_billing_model_name\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### capabilities \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_capabilities\}

This is populated by Harmattan, but some fields have a name
that we don't want to expose in the API.

##### ModelCapabilities \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_capabilities_modelcapabilities\}

This is populated by Harmattan, but some fields have a name
that we don't want to expose in the API.

###### audio \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_capabilities_modelcapabilities_audio\}

_Default Value:_ `false`

###### audio_speech \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_capabilities_modelcapabilities_audio_speech\}

_Default Value:_ `false`

###### audio_transcription \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_capabilities_modelcapabilities_audio_transcription\}

_Default Value:_ `false`

###### audio_transcription_realtime \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_capabilities_modelcapabilities_audio_transcription_realtime\}

_Default Value:_ `false`

###### classification \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_capabilities_modelcapabilities_classification\}

_Default Value:_ `false`

###### completion_chat \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_capabilities_modelcapabilities_completion_chat\}

_Default Value:_ `false`

###### completion_fim \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_capabilities_modelcapabilities_completion_fim\}

_Default Value:_ `false`

###### embedding \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_capabilities_modelcapabilities_embedding\}

_Default Value:_ `false`

###### fine_tuning \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_capabilities_modelcapabilities_fine_tuning\}

_Default Value:_ `false`

###### function_calling \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_capabilities_modelcapabilities_function_calling\}

_Default Value:_ `false`

###### moderation \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_capabilities_modelcapabilities_moderation\}

_Default Value:_ `false`

###### ocr \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_capabilities_modelcapabilities_ocr\}

_Default Value:_ `false`

###### reasoning \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_capabilities_modelcapabilities_reasoning\}

_Default Value:_ `false`

###### unified_resources \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_capabilities_modelcapabilities_unified_resources\}

_Default Value:_ `false`

###### vision \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_capabilities_modelcapabilities_vision\}

_Default Value:_ `false`

###### created \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_created\}

###### default_model_temperature \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_default_model_temperature\}

###### deprecation \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_deprecation\}

###### deprecation_replacement_model \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_deprecation_replacement_model\}

###### description \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_description\}

###### id \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_id\}

###### internal \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_internal\}

_Default Value:_ `false`

###### job \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_job\}

###### max_context_length \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_max_context_length\}

_Default Value:_ `32768`

###### name \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_name\}

###### object \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_object\}

_Default Value:_ `"model"`

###### owned_by \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_owned_by\}

_Default Value:_ `"mistralai"`

###### root \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_root\}

###### type \{#operation-list_models_v1_models_get_responses_200_application-json_data_ftmodelcard_type\}

_Default Value:_ `"fine-tuned"`

###### object \{#operation-list_models_v1_models_get_responses_200_application-json_object\}

_Default Value:_ `"list"`

### <b>GET</b> /v1/models/\{model\_id\} \{#operation-retrieve_model_v1_models_model_id_get\}

_Retrieve Model_

Retrieve information about a model.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.models.retrieve({
    modelId: "ft:open-mistral-7b:587a6b29:20240514:7e773925",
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

    res = mistral.models.retrieve(model_id="ft:open-mistral-7b:587a6b29:20240514:7e773925")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/models/{model_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-retrieve_model_v1_models_model_id_get_parameters\}

###### model_id \{#operation-retrieve_model_v1_models_model_id_get_parameters_model_id\}

The ID of the model to retrieve.

#### Responses Examples \{#operation-retrieve_model_v1_models_model_id_get_responses-examples\}

200

```json
{
  "id": "<your_model_id>",
  "capabilities": {
    "completion_chat": true,
    "completion_fim": false,
    "function_calling": false,
    "fine_tuning": false,
    "vision": false,
    "classification": false
  },
  "job": "<job_id>",
  "root": "open-mistral-7b",
  "object": "model",
  "created": 1756746619,
  "owned_by": "<owner_id>",
  "max_context_length": 32768,
  "aliases": [],
  "TYPE": "fine-tuned",
  "archived": false
}
```

#### Responses \{#operation-retrieve_model_v1_models_model_id_get_responses\}

200

<FrontMatterDisplayType
/>

Successful Response

##### BaseModelCard \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard\}

###### aliases \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_aliases\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### audio_speech_capabilities \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_audio_speech_capabilities\}

##### AudioSpeechCapabilities \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_audio_speech_capabilities_audiospeechcapabilities\}

###### expressiveness \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_audio_speech_capabilities_audiospeechcapabilities_expressiveness\}

Accepts `expressiveness` in the speech request.

_Default Value:_ `false`

###### instruction \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_audio_speech_capabilities_audiospeechcapabilities_instruction\}

_Default Value:_ `false`

###### modes \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_audio_speech_capabilities_audiospeechcapabilities_modes\}

Supported modes: `offline` and/or `realtime`.

###### phoneme_hints \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_audio_speech_capabilities_audiospeechcapabilities_phoneme_hints\}

Accepts `phoneme_hints` in the speech request.

_Default Value:_ `false`

###### response_formats \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_audio_speech_capabilities_audiospeechcapabilities_response_formats\}

Accepted `response_format` values.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### audio_transcription_capabilities \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_audio_transcription_capabilities\}

##### AudioTranscriptionCapabilities \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities\}

###### context_bias \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities_context_bias\}

_Default Value:_ `false`

###### diarization \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities_diarization\}

_Default Value:_ `false`

###### languages \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities_languages\}

ISO 639-1 codes accepted by `language`. Empty if it cannot be set.

###### modes \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities_modes\}

Supported modes: `offline` and/or `realtime`.

###### multi_language \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities_multi_language\}

Accepts several candidate languages in the request's `languages` parameter.

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### streaming_delays_ms \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities_streaming_delays_ms\}

Realtime only: inclusive ranges of accepted target streaming delays.

##### StreamingDelayRange \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities_streaming_delays_ms_streamingdelayrange\}

###### max \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities_streaming_delays_ms_streamingdelayrange_max\}

###### min \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities_streaming_delays_ms_streamingdelayrange_min\}

###### timestamp_granularities \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities_timestamp_granularities\}

Offline only: `segment` and/or `word`.

###### turn_detection \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_audio_transcription_capabilities_audiotranscriptioncapabilities_turn_detection\}

Realtime only.

_Default Value:_ `false`

###### billing_model_name \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_billing_model_name\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### capabilities \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_capabilities\}

This is populated by Harmattan, but some fields have a name
that we don't want to expose in the API.

##### ModelCapabilities \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_capabilities_modelcapabilities\}

This is populated by Harmattan, but some fields have a name
that we don't want to expose in the API.

###### audio \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_capabilities_modelcapabilities_audio\}

_Default Value:_ `false`

###### audio_speech \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_capabilities_modelcapabilities_audio_speech\}

_Default Value:_ `false`

###### audio_transcription \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_capabilities_modelcapabilities_audio_transcription\}

_Default Value:_ `false`

###### audio_transcription_realtime \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_capabilities_modelcapabilities_audio_transcription_realtime\}

_Default Value:_ `false`

###### classification \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_capabilities_modelcapabilities_classification\}

_Default Value:_ `false`

###### completion_chat \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_capabilities_modelcapabilities_completion_chat\}

_Default Value:_ `false`

###### completion_fim \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_capabilities_modelcapabilities_completion_fim\}

_Default Value:_ `false`

###### embedding \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_capabilities_modelcapabilities_embedding\}

_Default Value:_ `false`

###### fine_tuning \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_capabilities_modelcapabilities_fine_tuning\}

_Default Value:_ `false`

###### function_calling \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_capabilities_modelcapabilities_function_calling\}

_Default Value:_ `false`

###### moderation \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_capabilities_modelcapabilities_moderation\}

_Default Value:_ `false`

###### ocr \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_capabilities_modelcapabilities_ocr\}

_Default Value:_ `false`

###### reasoning \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_capabilities_modelcapabilities_reasoning\}

_Default Value:_ `false`

###### unified_resources \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_capabilities_modelcapabilities_unified_resources\}

_Default Value:_ `false`

###### vision \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_capabilities_modelcapabilities_vision\}

_Default Value:_ `false`

###### created \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_created\}

###### default_model_temperature \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_default_model_temperature\}

###### deprecation \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_deprecation\}

###### deprecation_replacement_model \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_deprecation_replacement_model\}

###### description \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_description\}

###### id \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_id\}

###### internal \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_internal\}

_Default Value:_ `false`

###### max_context_length \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_max_context_length\}

_Default Value:_ `32768`

###### name \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_name\}

###### object \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_object\}

_Default Value:_ `"model"`

###### owned_by \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_owned_by\}

_Default Value:_ `"mistralai"`

###### released_at \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_released_at\}

###### type \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_basemodelcard_type\}

_Default Value:_ `"base"`

##### FTModelCard \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard\}

Extra fields for fine-tuned models.

###### aliases \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_aliases\}

###### archived \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_archived\}

_Default Value:_ `false`

###### billing_model_name \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_billing_model_name\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### capabilities \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_capabilities\}

This is populated by Harmattan, but some fields have a name
that we don't want to expose in the API.

##### ModelCapabilities \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_capabilities_modelcapabilities\}

This is populated by Harmattan, but some fields have a name
that we don't want to expose in the API.

###### audio \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_capabilities_modelcapabilities_audio\}

_Default Value:_ `false`

###### audio_speech \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_capabilities_modelcapabilities_audio_speech\}

_Default Value:_ `false`

###### audio_transcription \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_capabilities_modelcapabilities_audio_transcription\}

_Default Value:_ `false`

###### audio_transcription_realtime \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_capabilities_modelcapabilities_audio_transcription_realtime\}

_Default Value:_ `false`

###### classification \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_capabilities_modelcapabilities_classification\}

_Default Value:_ `false`

###### completion_chat \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_capabilities_modelcapabilities_completion_chat\}

_Default Value:_ `false`

###### completion_fim \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_capabilities_modelcapabilities_completion_fim\}

_Default Value:_ `false`

###### embedding \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_capabilities_modelcapabilities_embedding\}

_Default Value:_ `false`

###### fine_tuning \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_capabilities_modelcapabilities_fine_tuning\}

_Default Value:_ `false`

###### function_calling \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_capabilities_modelcapabilities_function_calling\}

_Default Value:_ `false`

###### moderation \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_capabilities_modelcapabilities_moderation\}

_Default Value:_ `false`

###### ocr \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_capabilities_modelcapabilities_ocr\}

_Default Value:_ `false`

###### reasoning \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_capabilities_modelcapabilities_reasoning\}

_Default Value:_ `false`

###### unified_resources \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_capabilities_modelcapabilities_unified_resources\}

_Default Value:_ `false`

###### vision \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_capabilities_modelcapabilities_vision\}

_Default Value:_ `false`

###### created \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_created\}

###### default_model_temperature \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_default_model_temperature\}

###### deprecation \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_deprecation\}

###### deprecation_replacement_model \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_deprecation_replacement_model\}

###### description \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_description\}

###### id \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_id\}

###### internal \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_internal\}

_Default Value:_ `false`

###### job \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_job\}

###### max_context_length \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_max_context_length\}

_Default Value:_ `32768`

###### name \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_name\}

###### object \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_object\}

_Default Value:_ `"model"`

###### owned_by \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_owned_by\}

_Default Value:_ `"mistralai"`

###### root \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_root\}

###### type \{#operation-retrieve_model_v1_models_model_id_get_responses_200_application-json_ftmodelcard_type\}

_Default Value:_ `"fine-tuned"`

### <b>DELETE</b> /v1/models/\{model\_id\} \{#operation-delete_model_v1_models_model_id_delete\}

_Delete Model_

Delete a fine-tuned model.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.models.delete({
    modelId: "ft:open-mistral-7b:587a6b29:20240514:7e773925",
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

    res = mistral.models.delete(model_id="ft:open-mistral-7b:587a6b29:20240514:7e773925")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/models/{model_id} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-delete_model_v1_models_model_id_delete_parameters\}

###### model_id \{#operation-delete_model_v1_models_model_id_delete_parameters_model_id\}

The ID of the model to delete.

#### Responses Examples \{#operation-delete_model_v1_models_model_id_delete_responses-examples\}

200

```json
{
  "id": "ft:open-mistral-7b:587a6b29:20240514:7e773925",
  "object": "model",
  "deleted": true
}
```

#### Responses \{#operation-delete_model_v1_models_model_id_delete_responses\}

200

Successful Response

###### deleted \{#operation-delete_model_v1_models_model_id_delete_responses_200_application-json_deleted\}

The deletion status.

_Example:_

```
true
```

_Default Value:_ `true`

###### id \{#operation-delete_model_v1_models_model_id_delete_responses_200_application-json_id\}

The ID of the deleted model.

_Example:_

```
ft:open-mistral-7b:587a6b29:20240514:7e773925
```

###### object \{#operation-delete_model_v1_models_model_id_delete_responses_200_application-json_object\}

The object type that was deleted.

_Default Value:_ `"model"`

### <b>PATCH</b> /v1/fine\_tuning/models/\{model\_id\} \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model\}

_Update Fine Tuned Model_

Update a model name or description.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.models.update({
    modelId: "ft:open-mistral-7b:587a6b29:20240514:7e773925",
    updateModelRequest: {},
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

    res = mistral.models.update(model_id="ft:open-mistral-7b:587a6b29:20240514:7e773925")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/fine_tuning/models/{model_id} \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_parameters\}

###### model_id \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_parameters_model_id\}

The ID of the model to update.

#### Request Example \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_request-examples\}

```json
{}
```

#### Request Body \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_request\}

###### description \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_request_description\}

###### name \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_request_name\}

#### Responses Examples \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses-examples\}

200

```json
{
  "archived": false,
  "capabilities": {},
  "created": 87,
  "id": "ipsum eiusmod",
  "owned_by": "consequat do",
  "root": "reprehenderit ut dolore",
  "root_version": "occaecat dolor sit",
  "workspace_id": "nostrud"
}
```

#### Responses \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses\}

200

<FrontMatterDisplayType
/>

OK

##### CompletionFineTunedModel \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_completionfinetunedmodel\}

###### aliases \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_completionfinetunedmodel_aliases\}

###### archived \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_completionfinetunedmodel_archived\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### capabilities \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_completionfinetunedmodel_capabilities\}

##### FineTunedModelCapabilities \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_completionfinetunedmodel_capabilities_finetunedmodelcapabilities\}

###### classification \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_completionfinetunedmodel_capabilities_finetunedmodelcapabilities_classification\}

_Default Value:_ `false`

###### completion_chat \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_completionfinetunedmodel_capabilities_finetunedmodelcapabilities_completion_chat\}

_Default Value:_ `true`

###### completion_fim \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_completionfinetunedmodel_capabilities_finetunedmodelcapabilities_completion_fim\}

_Default Value:_ `false`

###### fine_tuning \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_completionfinetunedmodel_capabilities_finetunedmodelcapabilities_fine_tuning\}

_Default Value:_ `false`

###### function_calling \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_completionfinetunedmodel_capabilities_finetunedmodelcapabilities_function_calling\}

_Default Value:_ `false`

###### created \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_completionfinetunedmodel_created\}

###### description \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_completionfinetunedmodel_description\}

###### id \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_completionfinetunedmodel_id\}

###### job \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_completionfinetunedmodel_job\}

###### max_context_length \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_completionfinetunedmodel_max_context_length\}

_Default Value:_ `32768`

###### model_type \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_completionfinetunedmodel_model_type\}

_Default Value:_ `"completion"`

###### name \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_completionfinetunedmodel_name\}

###### object \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_completionfinetunedmodel_object\}

_Default Value:_ `"model"`

###### owned_by \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_completionfinetunedmodel_owned_by\}

###### root \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_completionfinetunedmodel_root\}

###### root_version \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_completionfinetunedmodel_root_version\}

###### workspace_id \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_completionfinetunedmodel_workspace_id\}

##### ClassifierFineTunedModel \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel\}

###### aliases \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_aliases\}

###### archived \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_archived\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### capabilities \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_capabilities\}

##### FineTunedModelCapabilities \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_capabilities_finetunedmodelcapabilities\}

###### classification \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_capabilities_finetunedmodelcapabilities_classification\}

_Default Value:_ `false`

###### completion_chat \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_capabilities_finetunedmodelcapabilities_completion_chat\}

_Default Value:_ `true`

###### completion_fim \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_capabilities_finetunedmodelcapabilities_completion_fim\}

_Default Value:_ `false`

###### fine_tuning \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_capabilities_finetunedmodelcapabilities_fine_tuning\}

_Default Value:_ `false`

###### function_calling \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_capabilities_finetunedmodelcapabilities_function_calling\}

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### classifier_targets \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_classifier_targets\}

##### ClassifierTargetResult \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_classifier_targets_classifiertargetresult\}

###### labels \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_classifier_targets_classifiertargetresult_labels\}

###### loss_function \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_classifier_targets_classifiertargetresult_loss_function\}

###### name \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_classifier_targets_classifiertargetresult_name\}

###### weight \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_classifier_targets_classifiertargetresult_weight\}

###### created \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_created\}

###### description \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_description\}

###### id \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_id\}

###### job \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_job\}

###### max_context_length \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_max_context_length\}

_Default Value:_ `32768`

###### model_type \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_model_type\}

_Default Value:_ `"classifier"`

###### name \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_name\}

###### object \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_object\}

_Default Value:_ `"model"`

###### owned_by \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_owned_by\}

###### root \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_root\}

###### root_version \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_root_version\}

###### workspace_id \{#operation-jobs_api_routes_fine_tuning_update_fine_tuned_model_responses_200_application-json_classifierfinetunedmodel_workspace_id\}

### <b>POST</b> /v1/fine\_tuning/models/\{model\_id\}/archive \{#operation-jobs_api_routes_fine_tuning_archive_fine_tuned_model\}

_Archive Fine Tuned Model_

Archive a fine-tuned model.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.models.archive({
    modelId: "ft:open-mistral-7b:587a6b29:20240514:7e773925",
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

    res = mistral.models.archive(model_id="ft:open-mistral-7b:587a6b29:20240514:7e773925")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/fine_tuning/models/{model_id}/archive \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-jobs_api_routes_fine_tuning_archive_fine_tuned_model_parameters\}

###### model_id \{#operation-jobs_api_routes_fine_tuning_archive_fine_tuned_model_parameters_model_id\}

The ID of the model to archive.

#### Responses Examples \{#operation-jobs_api_routes_fine_tuning_archive_fine_tuned_model_responses-examples\}

200

```json
{
  "id": "ipsum eiusmod"
}
```

#### Responses \{#operation-jobs_api_routes_fine_tuning_archive_fine_tuned_model_responses\}

200

OK

###### archived \{#operation-jobs_api_routes_fine_tuning_archive_fine_tuned_model_responses_200_application-json_archived\}

_Default Value:_ `true`

###### id \{#operation-jobs_api_routes_fine_tuning_archive_fine_tuned_model_responses_200_application-json_id\}

###### object \{#operation-jobs_api_routes_fine_tuning_archive_fine_tuned_model_responses_200_application-json_object\}

_Default Value:_ `"model"`

### <b>DELETE</b> /v1/fine\_tuning/models/\{model\_id\}/archive \{#operation-jobs_api_routes_fine_tuning_unarchive_fine_tuned_model\}

_Unarchive Fine Tuned Model_

Un-archive a fine-tuned model.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.models.unarchive({
    modelId: "ft:open-mistral-7b:587a6b29:20240514:7e773925",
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

    res = mistral.models.unarchive(model_id="ft:open-mistral-7b:587a6b29:20240514:7e773925")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/fine_tuning/models/{model_id}/archive \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-jobs_api_routes_fine_tuning_unarchive_fine_tuned_model_parameters\}

###### model_id \{#operation-jobs_api_routes_fine_tuning_unarchive_fine_tuned_model_parameters_model_id\}

The ID of the model to unarchive.

#### Responses Examples \{#operation-jobs_api_routes_fine_tuning_unarchive_fine_tuned_model_responses-examples\}

200

```json
{
  "id": "ipsum eiusmod"
}
```

#### Responses \{#operation-jobs_api_routes_fine_tuning_unarchive_fine_tuned_model_responses\}

200

OK

###### archived \{#operation-jobs_api_routes_fine_tuning_unarchive_fine_tuned_model_responses_200_application-json_archived\}

_Default Value:_ `false`

###### id \{#operation-jobs_api_routes_fine_tuning_unarchive_fine_tuned_model_responses_200_application-json_id\}

###### object \{#operation-jobs_api_routes_fine_tuning_unarchive_fine_tuned_model_responses_200_application-json_object\}

_Default Value:_ `"model"`
