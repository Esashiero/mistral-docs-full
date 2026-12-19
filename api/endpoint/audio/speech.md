# Audio Speech Endpoints

API for speech generation.

### Examples

Real world code examples

_Speech_

**POST** /v1/audio/speech

---

Speech

### Request Body

application/json

##### AdditionalProperties

map<any\>

##### input

\*string

Text to generate a speech from

##### metadata

map<any\>|null

##### model

string|null

##### phoneme\_hints

map<array<"a"|"aɪ"|"aʊ"|"b"|"d"|"dʒ"|"e"|"eɪ"|"f"|"g"|"h"|"i"|"j"|"k"|"l"|"m"|"n"|"o"|"oʊ"|"p"|"s"|"t"|"tʃ"|"u"|"v"|"w"|"z"|"æ"|"ð"|"ŋ"|"ɑ"|"ɔ"|"ɔɪ"|"ɖ"|"ə"|"ɚ"|"ɛ"|"ɜ"|"ɪ"|"ɱ"|"ɹ"|"ɾ"|"ʃ"|"ʈ"|"ʊ"|"ʋ"|"ʌ"|"ʒ"|"ʔ"|"θ"\>\>|null

Optional pronunciation hints mapping a (case-sensitive) word to its ordered list of IPA phones.

##### prompt\_cache\_key

string|null

##### ref\_audio

string|null

The audio reference for generating the speech.

##### response\_format

"pcm"|"wav"|"mp3"|"flac"|"opus"

##### stream

boolean

_Default Value:_ `false`

##### voice\_id

string|null

The preset or custom voice to use for generating the speech.

200 (application/json)

200 (text/event-stream)

Speech audio data.

##### audio\_data

\*string

Base64 encoded audio data

Response Type

[event-stream](https://docs.mistral.ai/api/endpoint/audio/speech#operation-speech_v1_audio_speech_post_responses_speechstreamevents)
<[SpeechStreamEvents](https://docs.mistral.ai/api/endpoint/audio/speech#operation-speech_v1_audio_speech_post_responses_speechstreamevents)
\>

Speech audio data.

#### SpeechStreamEvents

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
      const result = await mistral.audio.speech.complete({
        input: "<value>",
      });

      console.log(result);
    }

    run();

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

V2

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

    curl https://api.mistral.ai/v1/audio/speech \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "input": "Example input."
    }'

    curl https://api.mistral.ai/v1/audio/speech \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "input": "Example input."
    }'

200 (application/json)

200 (text/event-stream)

    {
      "audio_data": "base64-encoded-audio-data"
    }

    {
      "audio_data": "base64-encoded-audio-data"
    }

    null

    null
