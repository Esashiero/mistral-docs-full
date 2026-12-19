# Audio Transcriptions Endpoints

API for audio transcription.

### Examples

Real world code examples

_Create Transcription_

**POST** /v1/audio/transcriptions

---

Create Transcription

### Request Body

application/json

##### context\_bias

array<string\>

##### diarize

boolean

_Default Value:_ `false`

##### file

[File](https://docs.mistral.ai/api/endpoint/audio/transcriptions#operation-audio_api_v1_transcriptions_post_request_file_file)

The File object (not file name) to be uploaded. To upload a file and specify a custom file name you should format your request as such:

    file=@path/to/your/file.jsonl;filename=custom_name.jsonl

    file=@path/to/your/file.jsonl;filename=custom_name.jsonl

Otherwise, you can just keep the original file name:

    file=@path/to/your/file.jsonl

    file=@path/to/your/file.jsonl

##### file\_id

string|null

ID of a file uploaded to /v1/files

##### file\_url

string|null

Url of a file to be transcribed

##### language

string|null

Language of the audio, e.g. 'en'. Providing the language can boost accuracy.

##### model

\*string

ID of the model to be used.

##### stream

boolean

_Default Value:_ `false`

##### temperature

number|null

##### timestamp\_granularities

array<"segment"|"word"\>

Granularities of timestamps to include in the response.

200

Successful Response

##### language

\*string|null

##### model

\*string

##### segments

[array](https://docs.mistral.ai/api/endpoint/audio/transcriptions#operation-audio_api_v1_transcriptions_post_responses_200_application-json_segments_transcriptionsegmentchunk)
<[TranscriptionSegmentChunk](https://docs.mistral.ai/api/endpoint/audio/transcriptions#operation-audio_api_v1_transcriptions_post_responses_200_application-json_segments_transcriptionsegmentchunk)
\>

##### text

\*string

##### usage

\*[UsageInfo](https://docs.mistral.ai/api/endpoint/audio/transcriptions#operation-audio_api_v1_transcriptions_post_responses_200_application-json_usage_usageinfo)

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2V1

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.audio.transcriptions.complete(model="voxtral-mini-latest", diarize=False)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.audio.transcriptions.complete(model="voxtral-mini-latest", diarize=False)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/audio/transcriptions \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "model": "voxtral-mini-latest"
    }'

    curl https://api.mistral.ai/v1/audio/transcriptions \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "model": "voxtral-mini-latest"
    }'

200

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

_Create Streaming Transcription (SSE)_

**POST** /v1/audio/transcriptions#stream

---

Create Streaming Transcription (SSE)

### Request Body

application/json

##### context\_bias

array<string\>

##### diarize

boolean

_Default Value:_ `false`

##### file

[File](https://docs.mistral.ai/api/endpoint/audio/transcriptions#operation-audio_api_v1_transcriptions_post_stream_request_file_file)

The File object (not file name) to be uploaded. To upload a file and specify a custom file name you should format your request as such:

    file=@path/to/your/file.jsonl;filename=custom_name.jsonl

    file=@path/to/your/file.jsonl;filename=custom_name.jsonl

Otherwise, you can just keep the original file name:

    file=@path/to/your/file.jsonl

    file=@path/to/your/file.jsonl

##### file\_id

string|null

ID of a file uploaded to /v1/files

##### file\_url

string|null

Url of a file to be transcribed

##### language

string|null

Language of the audio, e.g. 'en'. Providing the language can boost accuracy.

##### model

\*string

##### stream

boolean

_Default Value:_ `true`

##### temperature

number|null

##### timestamp\_granularities

array<"segment"|"word"\>

Granularities of timestamps to include in the response.

200

Response Type

[event-stream](https://docs.mistral.ai/api/endpoint/audio/transcriptions#operation-audio_api_v1_transcriptions_post_stream_responses_transcriptionstreamevents)
<[TranscriptionStreamEvents](https://docs.mistral.ai/api/endpoint/audio/transcriptions#operation-audio_api_v1_transcriptions_post_stream_responses_transcriptionstreamevents)
\>

Stream of transcription events

#### TranscriptionStreamEvents

{object}

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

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

V2V1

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

    curl https://api.mistral.ai/v1/audio/transcriptions#stream \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "model": "voxtral-mini-latest"
    }'

    curl https://api.mistral.ai/v1/audio/transcriptions#stream \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "model": "voxtral-mini-latest"
    }'

200

    null

    null
