# Audio Speech

Source: /api/endpoint/audio/speech

> API for speech generation.

## Audio Speech Endpoints

API for speech generation.

### <b>POST</b> /v1/audio/speech \{#operation-speech_v1_audio_speech_post\}

_Speech_

Speech

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.audio.speech.complete({
    input: "<value>",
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

    res = mistral.audio.speech.complete(input="<value>", stream=False, additional_properties={

    })

    with res as event_stream:
        for event in event_stream:
            # handle event
            print(event, flush=True)

```

cURL

```curl
curl https://api.mistral.ai/v1/audio/speech \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "input": "ipsum eiusmod"
}'
```

#### Request Example \{#operation-speech_v1_audio_speech_post_request-examples\}

```json
{
  "input": "ipsum eiusmod"
}
```

#### Request Body \{#operation-speech_v1_audio_speech_post_request\}

###### AdditionalProperties \{#operation-speech_v1_audio_speech_post_request_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### conversation_history \{#operation-speech_v1_audio_speech_post_request_conversation_history\}

Deprecated: contextual TTS is no longer supported.

##### SpeechUserTurn \{#operation-speech_v1_audio_speech_post_request_conversation_history_speechuserturn\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### audio \{#operation-speech_v1_audio_speech_post_request_conversation_history_speechuserturn_audio\}

##### RawAudio \{#operation-speech_v1_audio_speech_post_request_conversation_history_speechuserturn_audio_rawaudio\}

###### data \{#operation-speech_v1_audio_speech_post_request_conversation_history_speechuserturn_audio_rawaudio_data\}

###### role \{#operation-speech_v1_audio_speech_post_request_conversation_history_speechuserturn_role\}

##### SpeechAssistantTurn \{#operation-speech_v1_audio_speech_post_request_conversation_history_speechassistantturn\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### audio \{#operation-speech_v1_audio_speech_post_request_conversation_history_speechassistantturn_audio\}

##### RawAudio \{#operation-speech_v1_audio_speech_post_request_conversation_history_speechassistantturn_audio_rawaudio\}

###### data \{#operation-speech_v1_audio_speech_post_request_conversation_history_speechassistantturn_audio_rawaudio_data\}

###### role \{#operation-speech_v1_audio_speech_post_request_conversation_history_speechassistantturn_role\}

###### text \{#operation-speech_v1_audio_speech_post_request_conversation_history_speechassistantturn_text\}

Text the assistant spoke on this turn.

###### expressiveness \{#operation-speech_v1_audio_speech_post_request_expressiveness\}

Speaker flow-matching classifier-free guidance scale. Must be finite and at least 1.0.

###### input \{#operation-speech_v1_audio_speech_post_request_input\}

Text to generate a speech from

###### language \{#operation-speech_v1_audio_speech_post_request_language\}

Base language code to force the spoken language (for example 'en', 'hi', 'fr', 'zh', 'yue'). Must be supported by the target model.

###### metadata \{#operation-speech_v1_audio_speech_post_request_metadata\}

###### model \{#operation-speech_v1_audio_speech_post_request_model\}

###### phoneme_hints \{#operation-speech_v1_audio_speech_post_request_phoneme_hints\}

Optional pronunciation hints mapping a (case-sensitive) word to its ordered list of IPA phones.

###### prompt_cache_key \{#operation-speech_v1_audio_speech_post_request_prompt_cache_key\}

###### ref_audio \{#operation-speech_v1_audio_speech_post_request_ref_audio\}

The audio reference for generating the speech.

###### response_format \{#operation-speech_v1_audio_speech_post_request_response_format\}

###### stream \{#operation-speech_v1_audio_speech_post_request_stream\}

_Default Value:_ `false`

###### voice_id \{#operation-speech_v1_audio_speech_post_request_voice_id\}

The preset or custom voice to use for generating the speech.

###### voice_locale \{#operation-speech_v1_audio_speech_post_request_voice_locale\}

Speak a custom professional voice localized to this language or accent, e.g. 'fr', 'en_gb'. Falls back to the voice's own profile when it has not been localized to it.

###### watermarking \{#operation-speech_v1_audio_speech_post_request_watermarking\}

Set to true to mark this output: an audio watermark, plus C2PA content credentials on non-streamed WAV, MP3 and FLAC.

#### Responses Examples \{#operation-speech_v1_audio_speech_post_responses-examples\}

200 (application/json)

```json
{
  "audio_data": "ipsum eiusmod"
}
```

200 (text/event-stream)

```json
null
```

#### Responses \{#operation-speech_v1_audio_speech_post_responses\}

200 (application/json)

Speech audio data.

###### audio_data \{#operation-speech_v1_audio_speech_post_responses_200_application-json_audio_data\}

Base64 encoded audio data

200 (text/event-stream)

<FrontMatterDisplayType
/>

Speech audio data.

##### SpeechStreamEvents \{#operation-speech_v1_audio_speech_post_responses_200_text-event-stream_speechstreamevents\}

Speech audio data.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-speech_v1_audio_speech_post_responses_200_text-event-stream_speechstreamevents_data\}

##### SpeechStreamAudioDelta \{#operation-speech_v1_audio_speech_post_responses_200_text-event-stream_speechstreamevents_data_speechstreamaudiodelta\}

###### audio_data \{#operation-speech_v1_audio_speech_post_responses_200_text-event-stream_speechstreamevents_data_speechstreamaudiodelta_audio_data\}

###### type \{#operation-speech_v1_audio_speech_post_responses_200_text-event-stream_speechstreamevents_data_speechstreamaudiodelta_type\}

_Default Value:_ `"speech.audio.delta"`

##### SpeechStreamDone \{#operation-speech_v1_audio_speech_post_responses_200_text-event-stream_speechstreamevents_data_speechstreamdone\}

###### type \{#operation-speech_v1_audio_speech_post_responses_200_text-event-stream_speechstreamevents_data_speechstreamdone_type\}

_Default Value:_ `"speech.audio.done"`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### usage \{#operation-speech_v1_audio_speech_post_responses_200_text-event-stream_speechstreamevents_data_speechstreamdone_usage\}

##### UsageInfo \{#operation-speech_v1_audio_speech_post_responses_200_text-event-stream_speechstreamevents_data_speechstreamdone_usage_usageinfo\}

###### completion_tokens \{#operation-speech_v1_audio_speech_post_responses_200_text-event-stream_speechstreamevents_data_speechstreamdone_usage_usageinfo_completion_tokens\}

_Default Value:_ `0`

###### prompt_audio_seconds \{#operation-speech_v1_audio_speech_post_responses_200_text-event-stream_speechstreamevents_data_speechstreamdone_usage_usageinfo_prompt_audio_seconds\}

###### prompt_tokens \{#operation-speech_v1_audio_speech_post_responses_200_text-event-stream_speechstreamevents_data_speechstreamdone_usage_usageinfo_prompt_tokens\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_tokens_details \{#operation-speech_v1_audio_speech_post_responses_200_text-event-stream_speechstreamevents_data_speechstreamdone_usage_usageinfo_prompt_tokens_details\}

Token usage details for the prompt.

##### PromptTokensDetails \{#operation-speech_v1_audio_speech_post_responses_200_text-event-stream_speechstreamevents_data_speechstreamdone_usage_usageinfo_prompt_tokens_details_prompttokensdetails\}

Token usage details for the prompt.

###### audio_tokens \{#operation-speech_v1_audio_speech_post_responses_200_text-event-stream_speechstreamevents_data_speechstreamdone_usage_usageinfo_prompt_tokens_details_prompttokensdetails_audio_tokens\}

_Default Value:_ `0`

###### cached_tokens \{#operation-speech_v1_audio_speech_post_responses_200_text-event-stream_speechstreamevents_data_speechstreamdone_usage_usageinfo_prompt_tokens_details_prompttokensdetails_cached_tokens\}

_Default Value:_ `0`

###### service_tier \{#operation-speech_v1_audio_speech_post_responses_200_text-event-stream_speechstreamevents_data_speechstreamdone_usage_usageinfo_service_tier\}

The service tier at which the request was processed: standard or priority.

###### total_tokens \{#operation-speech_v1_audio_speech_post_responses_200_text-event-stream_speechstreamevents_data_speechstreamdone_usage_usageinfo_total_tokens\}

_Default Value:_ `0`

###### event \{#operation-speech_v1_audio_speech_post_responses_200_text-event-stream_speechstreamevents_event\}
