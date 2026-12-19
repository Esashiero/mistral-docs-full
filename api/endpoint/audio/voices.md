# Audio Voices Endpoints

API for voice management.

### Examples

Real world code examples

_List all voices_

**GET** /v1/audio/voices

---

Offset pagination will not be supported anymore. Use GET /v2/audio/voices instead.

### Parameters

application/json

##### limit

integer

Maximum number of voices to return

##### offset

integer

Offset for pagination

##### type

"all"|"custom"|"preset"

Filter the voices between customs and presets

200

Successful Response

##### items

\*[array](https://docs.mistral.ai/api/endpoint/audio/voices#operation-list_voices_v1_audio_voices_get_responses_200_application-json_items_voiceresponse)
<[VoiceResponse](https://docs.mistral.ai/api/endpoint/audio/voices#operation-list_voices_v1_audio_voices_get_responses_200_application-json_items_voiceresponse)
\>

##### page

\*integer

##### page\_size

\*integer

##### total

\*integer

##### total\_pages

\*integer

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
      const result = await mistral.audio.voices.list({});

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.audio.voices.list({});

      console.log(result);
    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.audio.voices.list(limit=10, offset=0, type_="all")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.audio.voices.list(limit=10, offset=0, type_="all")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/audio/voices \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/audio/voices \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "items": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "name": "My resource",\
          "type": "preset",\
          "user_id": null\
        }\
      ],
      "page": "1",
      "page_size": "1000",
      "total": 56,
      "total_pages": "1"
    }

    {
      "items": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "name": "My resource",\
          "type": "preset",\
          "user_id": null\
        }\
      ],
      "page": "1",
      "page_size": "1000",
      "total": 56,
      "total_pages": "1"
    }

_Create a new voice_

**POST** /v1/audio/voices

---

Create a new voice with a base64-encoded audio sample

### Request Body

application/json

Request model for creating a new voice with base64 audio.

##### age

integer|null

##### color

string|null

##### description

string|null

##### gender

string|null

##### languages

array<string\>

##### name

\*string

##### retention\_notice

integer

_Default Value:_ `30`

##### sample\_audio

string|null

Base64-encoded audio file

##### sample\_filename

string|null

Original filename for extension detection

##### slug

string|null

##### tags

array<string\>|null

200

Successful Response

##### age

integer|null

##### color

string|null

##### created\_at

\*date-time

##### description

string|null

##### gender

string|null

##### id

\*string

##### kind

"ivc"|"pvc"

##### languages

array<string\>

##### name

\*string

##### retention\_notice

integer

_Default Value:_ `30`

##### slug

string|null

##### tags

array<string\>|null

##### trimmed\_seconds

number|null

##### type

\*"preset"|"custom"

##### user\_id

\*string|null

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
      const result = await mistral.audio.voices.create({
        name: "<value>",
        sampleAudio: "<value>",
      });

      console.log(result);
    }

    run();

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.audio.voices.create(name="<value>", retention_notice=30)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.audio.voices.create(name="<value>", retention_notice=30)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/audio/voices \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "name": "My voice"
    }'

    curl https://api.mistral.ai/v1/audio/voices \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "name": "My voice"
    }'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "type": "preset",
      "user_id": null
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "type": "preset",
      "user_id": null
    }

_Get voice details_

**GET** /v1/audio/voices/{voice\_id}

---

Get voice details (excluding sample)

### Parameters

application/json

##### voice\_id

\*string

200

Successful Response

##### age

integer|null

##### color

string|null

##### created\_at

\*date-time

##### description

string|null

##### gender

string|null

##### id

\*string

##### kind

"ivc"|"pvc"

##### languages

array<string\>

##### name

\*string

##### retention\_notice

integer

_Default Value:_ `30`

##### slug

string|null

##### tags

array<string\>|null

##### trimmed\_seconds

number|null

##### type

\*"preset"|"custom"

##### user\_id

\*string|null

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
      const result = await mistral.audio.voices.get({
        voiceId: "<id>",
      });

      console.log(result);
    }

    run();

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.audio.voices.get(voice_id="<id>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.audio.voices.get(voice_id="<id>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/audio/voices/{voice_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/audio/voices/{voice_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "type": "preset",
      "user_id": null
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "type": "preset",
      "user_id": null
    }

_Delete a custom voice_

**DELETE** /v1/audio/voices/{voice\_id}

---

Delete a custom voice

### Parameters

application/json

##### voice\_id

\*string

200

Successful Response

##### age

integer|null

##### color

string|null

##### created\_at

\*date-time

##### description

string|null

##### gender

string|null

##### id

\*string

##### kind

"ivc"|"pvc"

##### languages

array<string\>

##### name

\*string

##### retention\_notice

integer

_Default Value:_ `30`

##### slug

string|null

##### tags

array<string\>|null

##### trimmed\_seconds

number|null

##### type

\*"preset"|"custom"

##### user\_id

\*string|null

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
      const result = await mistral.audio.voices.delete({
        voiceId: "f42bf0d7-8a10-4b98-bbfa-589a232209d2",
      });

      console.log(result);
    }

    run();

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.audio.voices.delete(voice_id="f42bf0d7-8a10-4b98-bbfa-589a232209d2")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.audio.voices.delete(voice_id="f42bf0d7-8a10-4b98-bbfa-589a232209d2")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/audio/voices/{voice_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/audio/voices/{voice_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "type": "preset",
      "user_id": null
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "type": "preset",
      "user_id": null
    }

_Update voice metadata_

**PATCH** /v1/audio/voices/{voice\_id}

---

Update voice metadata (name, gender, languages, age, tags, retention notice).

### Parameters

application/json

##### voice\_id

\*string

### Request Body

application/json

Request model for partially updating voice metadata.

##### age

integer|null

##### description

string|null

##### gender

string|null

##### languages

array<string\>|null

##### name

string|null

##### retention\_notice

integer|null

##### tags

array<string\>|null

200

Successful Response

##### age

integer|null

##### color

string|null

##### created\_at

\*date-time

##### description

string|null

##### gender

string|null

##### id

\*string

##### kind

"ivc"|"pvc"

##### languages

array<string\>

##### name

\*string

##### retention\_notice

integer

_Default Value:_ `30`

##### slug

string|null

##### tags

array<string\>|null

##### trimmed\_seconds

number|null

##### type

\*"preset"|"custom"

##### user\_id

\*string|null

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
      const result = await mistral.audio.voices.update({
        voiceId: "030a6b20-e287-414d-9a77-6b76a4a56c9d",
        voiceUpdateRequest: {},
      });

      console.log(result);
    }

    run();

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.audio.voices.update(voice_id="030a6b20-e287-414d-9a77-6b76a4a56c9d")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.audio.voices.update(voice_id="030a6b20-e287-414d-9a77-6b76a4a56c9d")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/audio/voices/{voice_id} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/audio/voices/{voice_id} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "type": "preset",
      "user_id": null
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "name": "My resource",
      "type": "preset",
      "user_id": null
    }

_Get voice sample audio_

**GET** /v1/audio/voices/{voice\_id}/sample

---

Get the audio sample for a voice

### Parameters

application/json

##### voice\_id

\*string

200

Response Type

binary

Successful Response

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
      const result = await mistral.audio.voices.getSampleAudio({
        voiceId: "<id>",
      });

      console.log(result);
    }

    run();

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.audio.voices.get_sample_audio(voice_id="<id>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.audio.voices.get_sample_audio(voice_id="<id>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/audio/voices/{voice_id}/sample \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/audio/voices/{voice_id}/sample \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    "base64-encoded-data"

    "base64-encoded-data"

_List voices, cursor-paginated_

**GET** /v2/audio/voices

---

List voices, cursor-paginated

### Parameters

application/json

##### page\_size

integer

Maximum number of voices to return

##### page\_token

string|null

Cursor returned as next\_page\_token by the previous page

##### type

"all"|"custom"|"preset"

Filter the voices between customs and presets

##### gender

array<"female"|"male"|"neutral"\>|null

Keep voices matching any of these genders

##### language

array<string\>|null

Keep voices supporting any of these languages

##### query

string|null

Case-insensitive match on voice name

200

Successful Response

##### data

\*[array](https://docs.mistral.ai/api/endpoint/audio/voices#operation-audio_v2_voices_list_responses_200_application-json_data_voiceresponse)
<[VoiceResponse](https://docs.mistral.ai/api/endpoint/audio/voices#operation-audio_v2_voices_list_responses_200_application-json_data_voiceresponse)
\>

##### next\_page\_token

string|null

Cursor for the next page, null on the last page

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
      const result = await mistral.audio.voices.search({});

      for await (const page of result) {
        console.log(page);
      }
    }

    run();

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

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.audio.voices.search(page_size=10, type_="all")

        while res is not None:
            # Handle items

            res = res.next()

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.audio.voices.search(page_size=10, type_="all")

        while res is not None:
            # Handle items

            res = res.next()

    curl https://api.mistral.ai/v2/audio/voices \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v2/audio/voices \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "data": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "name": "My resource",\
          "type": "preset",\
          "user_id": null\
        }\
      ]
    }

    {
      "data": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "name": "My resource",\
          "type": "preset",\
          "user_id": null\
        }\
      ]
    }
