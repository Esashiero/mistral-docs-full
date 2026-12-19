# Realtime Sessions Endpoints

Realtime - Sessions API.

### Examples

Real world code examples

_Create Client Session_

**POST** /v1/client/sessions

---

Create a client session. Requires the `create_client_session` permission.

### Request Body

application/json

[CreateRealtimeSessionRequest](https://docs.mistral.ai/api/endpoint/realtime/sessions#operation-create_client_session_v1_client_sessions_post_createrealtimesessionrequest)

#### CreateRealtimeSessionRequest

{object}

201

Successful Response

##### client\_secret

\*[ClientSecret](https://docs.mistral.ai/api/endpoint/realtime/sessions#operation-create_client_session_v1_client_sessions_post_responses_201_application-json_client_secret_clientsecret)

##### expires\_at

\*date-time

##### object

string

_Default Value:_ `"client.session"`

##### purpose

\*"realtime"

Supported purposes for client sessions.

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
      const result = await mistral.realtime.sessions.create({
        purpose: "realtime",
        model: "Ranchero",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.realtime.sessions.create({
        purpose: "realtime",
        model: "Ranchero",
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

        res = mistral.realtime.sessions.create(request={
            "purpose": "realtime",
            "model": "Ranchero",
        })

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.realtime.sessions.create(request={
            "purpose": "realtime",
            "model": "Ranchero",
        })

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/client/sessions \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "model": "mistral-small-latest"
    }'

    curl https://api.mistral.ai/v1/client/sessions \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "model": "mistral-small-latest"
    }'

201

    {
      "client_secret": {
        "expires_at": "2025-12-17T10:25:07.818693Z",
        "value": "approved"
      },
      "expires_at": "2025-12-17T10:25:07.818693Z",
      "purpose": "realtime"
    }

    {
      "client_secret": {
        "expires_at": "2025-12-17T10:25:07.818693Z",
        "value": "approved"
      },
      "expires_at": "2025-12-17T10:25:07.818693Z",
      "purpose": "realtime"
    }
