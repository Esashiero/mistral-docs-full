# Audio Transcriptions

Source: /api/endpoint/audio/transcriptions

> API for audio transcription.

## Audio Transcriptions Endpoints

API for audio transcription.

### <b>POST</b> /v1/audio/transcriptions \{#operation-audio_api_v1_transcriptions_post\}

_Create Transcription_

Create Transcription

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.audio.transcriptions.complete({
    model: "voxtral-mini-latest",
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

    res = mistral.audio.transcriptions.complete(model="voxtral-mini-latest", diarize=False)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/audio/transcriptions \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "model": "voxtral-mini-latest"
}'
```

#### Request Example \{#operation-audio_api_v1_transcriptions_post_request-examples\}

```json
{
  "model": "voxtral-mini-latest"
}
```

#### Request Body \{#operation-audio_api_v1_transcriptions_post_request\}

###### context_bias \{#operation-audio_api_v1_transcriptions_post_request_context_bias\}

###### diarize \{#operation-audio_api_v1_transcriptions_post_request_diarize\}

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### file \{#operation-audio_api_v1_transcriptions_post_request_file\}

The File object (not file name) to be uploaded.
To upload a file and specify a custom file name you should format your request as such:
```bash
file=@path/to/your/file.jsonl;filename=custom_name.jsonl
```
Otherwise, you can just keep the original file name:
```bash
file=@path/to/your/file.jsonl
```

##### File \{#operation-audio_api_v1_transcriptions_post_request_file_file\}

The File object (not file name) to be uploaded.
To upload a file and specify a custom file name you should format your request as such:
```bash
file=@path/to/your/file.jsonl;filename=custom_name.jsonl
```
Otherwise, you can just keep the original file name:
```bash
file=@path/to/your/file.jsonl
```

###### content \{#operation-audio_api_v1_transcriptions_post_request_file_file_content\}

###### fileName \{#operation-audio_api_v1_transcriptions_post_request_file_file_filename\}

###### file_id \{#operation-audio_api_v1_transcriptions_post_request_file_id\}

ID of a file uploaded to /v1/files

###### file_url \{#operation-audio_api_v1_transcriptions_post_request_file_url\}

Url of a file to be transcribed

###### language \{#operation-audio_api_v1_transcriptions_post_request_language\}

Language of the audio, e.g. 'en'. Providing the language can boost accuracy.

###### model \{#operation-audio_api_v1_transcriptions_post_request_model\}

ID of the model to be used.

_Examples:_

```
voxtral-mini-latest
```

```
voxtral-mini-2507
```

###### speaker_references \{#operation-audio_api_v1_transcriptions_post_request_speaker_references\}

Dictionary of speaker names and reference audios for speakers who are known to appear in the audio. When enabled, diarize must be true. Predicted speakers will be matched against reference speakers from this dictionary.

###### stream \{#operation-audio_api_v1_transcriptions_post_request_stream\}

_Default Value:_ `false`

###### temperature \{#operation-audio_api_v1_transcriptions_post_request_temperature\}

###### timestamp_granularities \{#operation-audio_api_v1_transcriptions_post_request_timestamp_granularities\}

Granularities of timestamps to include in the response.

#### Responses Examples \{#operation-audio_api_v1_transcriptions_post_responses-examples\}

200

```json
{
  "model": "voxtral-mini-2507",
  "text": "This week, I traveled to Chicago to deliver my final farewell address to the nation, following in the tradition of presidents before me. It was an opportunity to say thank you. Whether we've seen eye to eye or rarely agreed at all, my conversations with you, the American people, in living rooms, in schools, at farms and on factory floors, at diners and on distant military outposts, All these conversations are what have kept me honest, kept me inspired, and kept me going. Every day, I learned from you. You made me a better President, and you made me a better man.\nOver the course of these eight years, I've seen the goodness, the resilience, and the hope of the American people. I've seen neighbors looking out for each other as we rescued our economy from the worst crisis of our lifetimes. I've hugged cancer survivors who finally know the security of affordable health care. I've seen communities like Joplin rebuild from disaster, and cities like Boston show the world that no terrorist will ever break the American spirit. I've seen the hopeful faces of young graduates and our newest military officers. I've mourned with grieving families searching for answers. And I found grace in a Charleston church. I've seen our scientists help a paralyzed man regain his sense of touch, and our wounded warriors walk again. I've seen our doctors and volunteers rebuild after earthquakes and stop pandemics in their tracks. I've learned from students who are building robots and curing diseases, and who will change the world in ways we can't even imagine. I've seen the youngest of children remind us of our obligations to care for our refugees, to work in peace, and above all, to look out for each other.\nThat's what's possible when we come together in the slow, hard, sometimes frustrating, but always vital work of self-government. But we can't take our democracy for granted. All of us, regardless of party, should throw ourselves into the work of citizenship. Not just when there is an election. Not just when our own narrow interest is at stake. But over the full span of a lifetime. If you're tired of arguing with strangers on the Internet, try to talk with one in real life. If something needs fixing, lace up your shoes and do some organizing. If you're disappointed by your elected officials, then grab a clipboard, get some signatures, and run for office yourself.\nOur success depends on our participation, regardless of which way the pendulum of power swings. It falls on each of us to be guardians of our democracy, to embrace the joyous task we've been given to continually try to improve this great nation of ours. Because for all our outward differences, we all share the same proud title – citizen.\nIt has been the honor of my life to serve you as President. Eight years later, I am even more optimistic about our country's promise. And I look forward to working along your side as a citizen for all my days that remain.\nThanks, everybody. God bless you. And God bless the United States of America.\n",
  "language": "en",
  "segments": [],
  "usage": {
    "prompt_audio_seconds": 203,
    "prompt_tokens": 4,
    "total_tokens": 3264,
    "completion_tokens": 635
  }
}
```

#### Responses \{#operation-audio_api_v1_transcriptions_post_responses\}

200

Successful Response

###### language \{#operation-audio_api_v1_transcriptions_post_responses_200_application-json_language\}

###### model \{#operation-audio_api_v1_transcriptions_post_responses_200_application-json_model\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### segments \{#operation-audio_api_v1_transcriptions_post_responses_200_application-json_segments\}

##### TranscriptionSegmentChunk \{#operation-audio_api_v1_transcriptions_post_responses_200_application-json_segments_transcriptionsegmentchunk\}

###### end \{#operation-audio_api_v1_transcriptions_post_responses_200_application-json_segments_transcriptionsegmentchunk_end\}

###### score \{#operation-audio_api_v1_transcriptions_post_responses_200_application-json_segments_transcriptionsegmentchunk_score\}

###### speaker_id \{#operation-audio_api_v1_transcriptions_post_responses_200_application-json_segments_transcriptionsegmentchunk_speaker_id\}

###### start \{#operation-audio_api_v1_transcriptions_post_responses_200_application-json_segments_transcriptionsegmentchunk_start\}

###### text \{#operation-audio_api_v1_transcriptions_post_responses_200_application-json_segments_transcriptionsegmentchunk_text\}

###### type \{#operation-audio_api_v1_transcriptions_post_responses_200_application-json_segments_transcriptionsegmentchunk_type\}

_Default Value:_ `"transcription_segment"`

###### text \{#operation-audio_api_v1_transcriptions_post_responses_200_application-json_text\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### usage \{#operation-audio_api_v1_transcriptions_post_responses_200_application-json_usage\}

##### UsageInfo \{#operation-audio_api_v1_transcriptions_post_responses_200_application-json_usage_usageinfo\}

###### completion_tokens \{#operation-audio_api_v1_transcriptions_post_responses_200_application-json_usage_usageinfo_completion_tokens\}

_Default Value:_ `0`

###### prompt_audio_seconds \{#operation-audio_api_v1_transcriptions_post_responses_200_application-json_usage_usageinfo_prompt_audio_seconds\}

###### prompt_tokens \{#operation-audio_api_v1_transcriptions_post_responses_200_application-json_usage_usageinfo_prompt_tokens\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_tokens_details \{#operation-audio_api_v1_transcriptions_post_responses_200_application-json_usage_usageinfo_prompt_tokens_details\}

Token usage details for the prompt.

##### PromptTokensDetails \{#operation-audio_api_v1_transcriptions_post_responses_200_application-json_usage_usageinfo_prompt_tokens_details_prompttokensdetails\}

Token usage details for the prompt.

###### audio_tokens \{#operation-audio_api_v1_transcriptions_post_responses_200_application-json_usage_usageinfo_prompt_tokens_details_prompttokensdetails_audio_tokens\}

_Default Value:_ `0`

###### cached_tokens \{#operation-audio_api_v1_transcriptions_post_responses_200_application-json_usage_usageinfo_prompt_tokens_details_prompttokensdetails_cached_tokens\}

_Default Value:_ `0`

###### service_tier \{#operation-audio_api_v1_transcriptions_post_responses_200_application-json_usage_usageinfo_service_tier\}

The service tier at which the request was processed: standard or priority.

###### total_tokens \{#operation-audio_api_v1_transcriptions_post_responses_200_application-json_usage_usageinfo_total_tokens\}

_Default Value:_ `0`

### <b>POST</b> /v1/audio/transcriptions\#stream \{#operation-audio_api_v1_transcriptions_post_stream\}

_Create Streaming Transcription (SSE)_

Create Streaming Transcription (SSE)

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.audio.transcriptions.stream({
    model: "Camry",
  });

  for await (const event of result) {
    console.log(event);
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

    res = mistral.audio.transcriptions.stream(model="Camry", diarize=False)

    with res as event_stream:
        for event in event_stream:
            # handle event
            print(event, flush=True)

```

cURL

```curl
curl https://api.mistral.ai/v1/audio/transcriptions#stream \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "model": "ipsum eiusmod"
}'
```

#### Request Example \{#operation-audio_api_v1_transcriptions_post_stream_request-examples\}

```json
{
  "model": "ipsum eiusmod"
}
```

#### Request Body \{#operation-audio_api_v1_transcriptions_post_stream_request\}

###### context_bias \{#operation-audio_api_v1_transcriptions_post_stream_request_context_bias\}

###### diarize \{#operation-audio_api_v1_transcriptions_post_stream_request_diarize\}

_Default Value:_ `false`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### file \{#operation-audio_api_v1_transcriptions_post_stream_request_file\}

The File object (not file name) to be uploaded.
To upload a file and specify a custom file name you should format your request as such:
```bash
file=@path/to/your/file.jsonl;filename=custom_name.jsonl
```
Otherwise, you can just keep the original file name:
```bash
file=@path/to/your/file.jsonl
```

##### File \{#operation-audio_api_v1_transcriptions_post_stream_request_file_file\}

The File object (not file name) to be uploaded.
To upload a file and specify a custom file name you should format your request as such:
```bash
file=@path/to/your/file.jsonl;filename=custom_name.jsonl
```
Otherwise, you can just keep the original file name:
```bash
file=@path/to/your/file.jsonl
```

###### content \{#operation-audio_api_v1_transcriptions_post_stream_request_file_file_content\}

###### fileName \{#operation-audio_api_v1_transcriptions_post_stream_request_file_file_filename\}

###### file_id \{#operation-audio_api_v1_transcriptions_post_stream_request_file_id\}

ID of a file uploaded to /v1/files

###### file_url \{#operation-audio_api_v1_transcriptions_post_stream_request_file_url\}

Url of a file to be transcribed

###### language \{#operation-audio_api_v1_transcriptions_post_stream_request_language\}

Language of the audio, e.g. 'en'. Providing the language can boost accuracy.

###### model \{#operation-audio_api_v1_transcriptions_post_stream_request_model\}

###### speaker_references \{#operation-audio_api_v1_transcriptions_post_stream_request_speaker_references\}

Dictionary of speaker names and reference audios for speakers who are known to appear in the audio. When enabled, diarize must be true. Predicted speakers will be matched against reference speakers from this dictionary.

###### stream \{#operation-audio_api_v1_transcriptions_post_stream_request_stream\}

_Default Value:_ `true`

###### temperature \{#operation-audio_api_v1_transcriptions_post_stream_request_temperature\}

###### timestamp_granularities \{#operation-audio_api_v1_transcriptions_post_stream_request_timestamp_granularities\}

Granularities of timestamps to include in the response.

#### Responses Examples \{#operation-audio_api_v1_transcriptions_post_stream_responses-examples\}

200

```json
null
```

#### Server-Side Events \{#operation-audio_api_v1_transcriptions_post_stream_responses\}

200

<FrontMatterDisplayType
/>

Stream of transcription events

##### TranscriptionStreamEvents \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data\}

##### TranscriptionStreamTextDelta \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamtextdelta\}

###### text \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamtextdelta_text\}

###### type \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamtextdelta_type\}

_Default Value:_ `"transcription.text.delta"`

##### TranscriptionStreamLanguage \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamlanguage\}

###### audio_language \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamlanguage_audio_language\}

###### type \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamlanguage_type\}

_Default Value:_ `"transcription.language"`

##### TranscriptionStreamSegmentDelta \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamsegmentdelta\}

###### end \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamsegmentdelta_end\}

###### speaker_id \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamsegmentdelta_speaker_id\}

###### start \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamsegmentdelta_start\}

###### text \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamsegmentdelta_text\}

###### type \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamsegmentdelta_type\}

_Default Value:_ `"transcription.segment"`

##### TranscriptionStreamDone \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone\}

###### language \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone_language\}

###### model \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone_model\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### segments \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone_segments\}

##### TranscriptionSegmentChunk \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone_segments_transcriptionsegmentchunk\}

###### end \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone_segments_transcriptionsegmentchunk_end\}

###### score \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone_segments_transcriptionsegmentchunk_score\}

###### speaker_id \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone_segments_transcriptionsegmentchunk_speaker_id\}

###### start \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone_segments_transcriptionsegmentchunk_start\}

###### text \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone_segments_transcriptionsegmentchunk_text\}

###### type \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone_segments_transcriptionsegmentchunk_type\}

_Default Value:_ `"transcription_segment"`

###### text \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone_text\}

###### type \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone_type\}

_Default Value:_ `"transcription.done"`

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### usage \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone_usage\}

##### UsageInfo \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone_usage_usageinfo\}

###### completion_tokens \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone_usage_usageinfo_completion_tokens\}

_Default Value:_ `0`

###### prompt_audio_seconds \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone_usage_usageinfo_prompt_audio_seconds\}

###### prompt_tokens \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone_usage_usageinfo_prompt_tokens\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_tokens_details \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone_usage_usageinfo_prompt_tokens_details\}

Token usage details for the prompt.

##### PromptTokensDetails \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone_usage_usageinfo_prompt_tokens_details_prompttokensdetails\}

Token usage details for the prompt.

###### audio_tokens \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone_usage_usageinfo_prompt_tokens_details_prompttokensdetails_audio_tokens\}

_Default Value:_ `0`

###### cached_tokens \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone_usage_usageinfo_prompt_tokens_details_prompttokensdetails_cached_tokens\}

_Default Value:_ `0`

###### service_tier \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone_usage_usageinfo_service_tier\}

The service tier at which the request was processed: standard or priority.

###### total_tokens \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamdone_usage_usageinfo_total_tokens\}

_Default Value:_ `0`

##### TranscriptionStreamFlushDone \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamflushdone\}

Every word spoken before the client's `input_audio.flush_now` has been sent.

###### type \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_transcriptionstreamflushdone_type\}

_Default Value:_ `"transcription.flush_done"`

##### TurnDetectionStartEvent \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_turndetectionstartevent\}

###### time_s \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_turndetectionstartevent_time_s\}

###### type \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_turndetectionstartevent_type\}

_Default Value:_ `"turn.start"`

##### TurnDetectionEagerEndEvent \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_turndetectioneagerendevent\}

###### time_s \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_turndetectioneagerendevent_time_s\}

###### type \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_turndetectioneagerendevent_type\}

_Default Value:_ `"turn.eager_end"`

##### TurnDetectionResumeEvent \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_turndetectionresumeevent\}

###### time_s \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_turndetectionresumeevent_time_s\}

###### type \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_turndetectionresumeevent_type\}

_Default Value:_ `"turn.resume"`

##### TurnDetectionEndEvent \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_turndetectionendevent\}

###### end_reason \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_turndetectionendevent_end_reason\}

###### time_s \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_turndetectionendevent_time_s\}

###### type \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_data_turndetectionendevent_type\}

_Default Value:_ `"turn.end"`

###### event \{#operation-audio_api_v1_transcriptions_post_stream_responses_200_text-event-stream_transcriptionstreamevents_event\}
