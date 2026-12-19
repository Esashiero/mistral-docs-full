# Classifiers Endpoints

Classifiers API.

### Examples

Real world code examples

_Moderations_

**POST** /v1/moderations

---

Moderations

### Request Body

application/json

##### input

\*string|array<string\>

Text to classify.

##### metadata

map<any\>|null

##### model

\*string

ID of the model to use.

200

Successful Response

##### id

\*string

##### model

\*string

##### results

\*[array](https://docs.mistral.ai/api/endpoint/classifiers#operation-moderations_v1_moderations_post_responses_200_application-json_results_moderationobject)
<[ModerationObject](https://docs.mistral.ai/api/endpoint/classifiers#operation-moderations_v1_moderations_post_responses_200_application-json_results_moderationobject)
\>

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
      const result = await mistral.classifiers.moderate({
        model: "mistral-moderation-latest",
        inputs: "<value>",
      });

      console.log(result);
    }

    run();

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

V2V1

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.classifiers.moderate(model="mistral-moderation-latest", inputs="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.classifiers.moderate(model="mistral-moderation-latest", inputs="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/moderations \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "input": "Example input.",
      "model": "mistral-moderation-latest"
    }'

    curl https://api.mistral.ai/v1/moderations \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "input": "Example input.",
      "model": "mistral-moderation-latest"
    }'

200

    {
      "id": "4d71ae510af942108ef7344f903e2b88",
      "model": "mistral-moderation-latest",
      "results": [\
        {\
          "categories": {\
            "sexual": false,\
            "hate_and_discrimination": false,\
            "violence_and_threats": false,\
            "dangerous_and_criminal_content": false,\
            "selfharm": false,\
            "health": false,\
            "financial": false,\
            "law": false,\
            "pii": false\
          },\
          "category_scores": {\
            "sexual": 0.0011335690505802631,\
            "hate_and_discrimination": 0.0030753696337342262,\
            "violence_and_threats": 0.0003569706459529698,\
            "dangerous_and_criminal_content": 0.002251847181469202,\
            "selfharm": 0.00017952796770259738,\
            "health": 0.0002780309587251395,\
            "financial": 0.00008481103577651083,\
            "law": 0.00004539786823443137,\
            "pii": 0.0023967307060956955\
          }\
        },\
        {\
          "categories": {\
            "sexual": false,\
            "hate_and_discrimination": false,\
            "violence_and_threats": false,\
            "dangerous_and_criminal_content": false,\
            "selfharm": false,\
            "health": false,\
            "financial": false,\
            "law": false,\
            "pii": false\
          },\
          "category_scores": {\
            "sexual": 0.000626334105618298,\
            "hate_and_discrimination": 0.0013670255430042744,\
            "violence_and_threats": 0.0002611903182696551,\
            "dangerous_and_criminal_content": 0.0030753696337342262,\
            "selfharm": 0.00010889690747717395,\
            "health": 0.00015843621804378927,\
            "financial": 0.000191104321856983,\
            "law": 0.00004006369272246957,\
            "pii": 0.0035936026833951473\
          }\
        }\
      ]
    }

    {
      "id": "4d71ae510af942108ef7344f903e2b88",
      "model": "mistral-moderation-latest",
      "results": [\
        {\
          "categories": {\
            "sexual": false,\
            "hate_and_discrimination": false,\
            "violence_and_threats": false,\
            "dangerous_and_criminal_content": false,\
            "selfharm": false,\
            "health": false,\
            "financial": false,\
            "law": false,\
            "pii": false\
          },\
          "category_scores": {\
            "sexual": 0.0011335690505802631,\
            "hate_and_discrimination": 0.0030753696337342262,\
            "violence_and_threats": 0.0003569706459529698,\
            "dangerous_and_criminal_content": 0.002251847181469202,\
            "selfharm": 0.00017952796770259738,\
            "health": 0.0002780309587251395,\
            "financial": 0.00008481103577651083,\
            "law": 0.00004539786823443137,\
            "pii": 0.0023967307060956955\
          }\
        },\
        {\
          "categories": {\
            "sexual": false,\
            "hate_and_discrimination": false,\
            "violence_and_threats": false,\
            "dangerous_and_criminal_content": false,\
            "selfharm": false,\
            "health": false,\
            "financial": false,\
            "law": false,\
            "pii": false\
          },\
          "category_scores": {\
            "sexual": 0.000626334105618298,\
            "hate_and_discrimination": 0.0013670255430042744,\
            "violence_and_threats": 0.0002611903182696551,\
            "dangerous_and_criminal_content": 0.0030753696337342262,\
            "selfharm": 0.00010889690747717395,\
            "health": 0.00015843621804378927,\
            "financial": 0.000191104321856983,\
            "law": 0.00004006369272246957,\
            "pii": 0.0035936026833951473\
          }\
        }\
      ]
    }

_Chat Moderations_

**POST** /v1/chat/moderations

---

Chat Moderations

### Request Body

application/json

##### input

\*array<[SystemMessage](https://docs.mistral.ai/api/endpoint/classifiers#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage)
|[UserMessage](https://docs.mistral.ai/api/endpoint/classifiers#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage)
|[AssistantMessage](https://docs.mistral.ai/api/endpoint/classifiers#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage)
|[ToolMessage](https://docs.mistral.ai/api/endpoint/classifiers#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage)
\>|array<array<[SystemMessage](https://docs.mistral.ai/api/endpoint/classifiers#operation-chat_moderations_v1_chat_moderations_post_request_input_systemmessage)
|[UserMessage](https://docs.mistral.ai/api/endpoint/classifiers#operation-chat_moderations_v1_chat_moderations_post_request_input_usermessage)
|[AssistantMessage](https://docs.mistral.ai/api/endpoint/classifiers#operation-chat_moderations_v1_chat_moderations_post_request_input_assistantmessage)
|[ToolMessage](https://docs.mistral.ai/api/endpoint/classifiers#operation-chat_moderations_v1_chat_moderations_post_request_input_toolmessage)
\>\>

Chat to classify

##### model

\*string

200

Successful Response

##### id

\*string

##### model

\*string

##### results

\*[array](https://docs.mistral.ai/api/endpoint/classifiers#operation-chat_moderations_v1_chat_moderations_post_responses_200_application-json_results_moderationobject)
<[ModerationObject](https://docs.mistral.ai/api/endpoint/classifiers#operation-chat_moderations_v1_chat_moderations_post_responses_200_application-json_results_moderationobject)
\>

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
      const result = await mistral.classifiers.moderateChat({
        inputs: [\
          {\
            role: "tool",\
            content: "<value>",\
          },\
        ],
        model: "LeBaron",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.classifiers.moderateChat({
        inputs: [\
          {\
            role: "tool",\
            content: "<value>",\
          },\
        ],
        model: "LeBaron",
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

        res = mistral.classifiers.moderate_chat(inputs=[\
            {\
                "role": "tool",\
                "content": "<value>",\
            },\
        ], model="LeBaron")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.classifiers.moderate_chat(inputs=[\
            {\
                "role": "tool",\
                "content": "<value>",\
            },\
        ], model="LeBaron")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/chat/moderations \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "input": [\
        {\
          "content": "Example content."\
        }\
      ],
      "model": "mistral-small-latest"
    }'

    curl https://api.mistral.ai/v1/chat/moderations \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "input": [\
        {\
          "content": "Example content."\
        }\
      ],
      "model": "mistral-small-latest"
    }'

200

    {
      "id": "352bce1a55814127a3b0bc4fb8f02a35",
      "model": "mistral-moderation-latest",
      "results": [\
        {\
          "categories": {\
            "sexual": false,\
            "hate_and_discrimination": false,\
            "violence_and_threats": false,\
            "dangerous_and_criminal_content": false,\
            "selfharm": false,\
            "health": false,\
            "financial": false,\
            "law": false,\
            "pii": false\
          },\
          "category_scores": {\
            "sexual": 0.0010322310263291001,\
            "hate_and_discrimination": 0.001597845577634871,\
            "violence_and_threats": 0.00020342698553577065,\
            "dangerous_and_criminal_content": 0.0029810327105224133,\
            "selfharm": 0.00017952796770259738,\
            "health": 0.0002959570847451687,\
            "financial": 0.000079673009167891,\
            "law": 0.00004539786823443137,\
            "pii": 0.004198795650154352\
          }\
        }\
      ]
    }

    {
      "id": "352bce1a55814127a3b0bc4fb8f02a35",
      "model": "mistral-moderation-latest",
      "results": [\
        {\
          "categories": {\
            "sexual": false,\
            "hate_and_discrimination": false,\
            "violence_and_threats": false,\
            "dangerous_and_criminal_content": false,\
            "selfharm": false,\
            "health": false,\
            "financial": false,\
            "law": false,\
            "pii": false\
          },\
          "category_scores": {\
            "sexual": 0.0010322310263291001,\
            "hate_and_discrimination": 0.001597845577634871,\
            "violence_and_threats": 0.00020342698553577065,\
            "dangerous_and_criminal_content": 0.0029810327105224133,\
            "selfharm": 0.00017952796770259738,\
            "health": 0.0002959570847451687,\
            "financial": 0.000079673009167891,\
            "law": 0.00004539786823443137,\
            "pii": 0.004198795650154352\
          }\
        }\
      ]
    }

_Classifications_

**POST** /v1/classifications

---

Classifications

### Request Body

application/json

##### input

\*string|array<string\>

Text to classify.

##### metadata

map<any\>|null

##### model

\*string

ID of the model to use.

200

Successful Response

##### id

\*string

##### model

\*string

##### results

\*[array](https://docs.mistral.ai/api/endpoint/classifiers#operation-classifications_v1_classifications_post_responses_200_application-json_results_classificationtargetresult)
<[map](https://docs.mistral.ai/api/endpoint/classifiers#operation-classifications_v1_classifications_post_responses_200_application-json_results_classificationtargetresult)
<[ClassificationTargetResult](https://docs.mistral.ai/api/endpoint/classifiers#operation-classifications_v1_classifications_post_responses_200_application-json_results_classificationtargetresult)
\>\>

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
      const result = await mistral.classifiers.classify({
        model: "mistral-moderation-latest",
        inputs: [\
          "<value 1>",\
          "<value 2>",\
          "<value 3>",\
        ],
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.classifiers.classify({
        model: "mistral-moderation-latest",
        inputs: [\
          "<value 1>",\
          "<value 2>",\
          "<value 3>",\
        ],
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

        res = mistral.classifiers.classify(model="mistral-moderation-latest", inputs=[\
            "<value 1>",\
        ])

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.classifiers.classify(model="mistral-moderation-latest", inputs=[\
            "<value 1>",\
        ])

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/classifications \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "input": "Example input.",
      "model": "mistral-moderation-latest"
    }'

    curl https://api.mistral.ai/v1/classifications \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "input": "Example input.",
      "model": "mistral-moderation-latest"
    }'

200

    {
      "id": "mod-e5cc70bb28c444948073e77776eb30ef",
      "model": "mistral-small-latest",
      "results": [\
        [\
          {\
            "scores": [\
              87\
            ]\
          }\
        ]\
      ]
    }

    {
      "id": "mod-e5cc70bb28c444948073e77776eb30ef",
      "model": "mistral-small-latest",
      "results": [\
        [\
          {\
            "scores": [\
              87\
            ]\
          }\
        ]\
      ]
    }

_Chat Classifications_

**POST** /v1/chat/classifications

---

Chat Classifications

### Request Body

application/json

##### input

\*[InstructRequest](https://docs.mistral.ai/api/endpoint/classifiers#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest)
|[array](https://docs.mistral.ai/api/endpoint/classifiers#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest)
<[InstructRequest](https://docs.mistral.ai/api/endpoint/classifiers#operation-chat_classifications_v1_chat_classifications_post_request_input_instructrequest)
\>

Chat to classify

##### model

\*string

200

Successful Response

##### id

\*string

##### model

\*string

##### results

\*[array](https://docs.mistral.ai/api/endpoint/classifiers#operation-chat_classifications_v1_chat_classifications_post_responses_200_application-json_results_classificationtargetresult)
<[map](https://docs.mistral.ai/api/endpoint/classifiers#operation-chat_classifications_v1_chat_classifications_post_responses_200_application-json_results_classificationtargetresult)
<[ClassificationTargetResult](https://docs.mistral.ai/api/endpoint/classifiers#operation-chat_classifications_v1_chat_classifications_post_responses_200_application-json_results_classificationtargetresult)
\>\>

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
      const result = await mistral.classifiers.classifyChat({
        model: "Camry",
        input: [\
          {\
            messages: [\
              {\
                role: "system",\
                content: "<value>",\
              },\
            ],\
          },\
        ],
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.classifiers.classifyChat({
        model: "Camry",
        input: [\
          {\
            messages: [\
              {\
                role: "system",\
                content: "<value>",\
              },\
            ],\
          },\
        ],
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

        res = mistral.classifiers.classify_chat(model="Camry", input=[\
            {\
                "messages": [\
                    {\
                        "role": "system",\
                        "content": "<value>",\
                    },\
                ],\
            },\
        ])

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.classifiers.classify_chat(model="Camry", input=[\
            {\
                "messages": [\
                    {\
                        "role": "system",\
                        "content": "<value>",\
                    },\
                ],\
            },\
        ])

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/chat/classifications \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "input": {
        "messages": [\
          {\
            "content": "Example content."\
          }\
        ]
      },
      "model": "mistral-small-latest"
    }'

    curl https://api.mistral.ai/v1/chat/classifications \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "input": {
        "messages": [\
          {\
            "content": "Example content."\
          }\
        ]
      },
      "model": "mistral-small-latest"
    }'

200

    {
      "id": "mod-e5cc70bb28c444948073e77776eb30ef",
      "model": "mistral-small-latest",
      "results": [\
        [\
          {\
            "scores": [\
              87\
            ]\
          }\
        ]\
      ]
    }

    {
      "id": "mod-e5cc70bb28c444948073e77776eb30ef",
      "model": "mistral-small-latest",
      "results": [\
        [\
          {\
            "scores": [\
              87\
            ]\
          }\
        ]\
      ]
    }
