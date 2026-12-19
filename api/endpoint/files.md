# Files Endpoints

Files API

### Examples

Real world code examples

_List Files_

**GET** /v1/files

---

Returns a list of files that belong to the user's organization.

### Parameters

application/json

##### page

integer

##### page\_size

integer

##### include\_total

boolean

##### sample\_type

array<"pretrain"|"instruct"|"batch\_request"|"batch\_result"|"batch\_error"\>|null

##### source

array<"upload"|"repository"|"mistral"\>|null

##### search

string|null

##### purpose

"fine-tune"|"batch"|"ocr"|"agentic\_safety"

##### mimetypes

array<string\>|null

200

OK

##### data

\*[array](https://docs.mistral.ai/api/endpoint/files#operation-files_api_routes_list_files_responses_200_application-json_data_fileschema)
<[FileSchema](https://docs.mistral.ai/api/endpoint/files#operation-files_api_routes_list_files_responses_200_application-json_data_fileschema)
\>

##### object

\*string

##### total

integer|null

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
      const result = await mistral.files.list({});

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.files.list({});

      console.log(result);
    }

    run();

V2V1

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.files.list(page=0, page_size=100, include_total=True)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.files.list(page=0, page_size=100, include_total=True)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/files \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/files \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "data": [\
        {\
          "id": "497f6eca-6276-4993-bfeb-53cbbbba6f09",\
          "object": "file",\
          "bytes": 13000,\
          "created_at": 1716963433,\
          "filename": "files_upload.jsonl",\
          "purpose": "batch",\
          "sample_type": "batch_result",\
          "source": "mistral",\
          "num_lines": 2,\
          "mimetype": "application/jsonl",\
          "signature": null\
        },\
        {\
          "id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",\
          "object": "file",\
          "bytes": 9000,\
          "created_at": 1716963500,\
          "filename": "fine_tune.jsonl",\
          "purpose": "fine-tune",\
          "sample_type": "pretrain",\
          "source": "upload",\
          "num_lines": 10,\
          "mimetype": "application/jsonl",\
          "signature": null\
        }\
      ],
      "total": 2
    }

    {
      "data": [\
        {\
          "id": "497f6eca-6276-4993-bfeb-53cbbbba6f09",\
          "object": "file",\
          "bytes": 13000,\
          "created_at": 1716963433,\
          "filename": "files_upload.jsonl",\
          "purpose": "batch",\
          "sample_type": "batch_result",\
          "source": "mistral",\
          "num_lines": 2,\
          "mimetype": "application/jsonl",\
          "signature": null\
        },\
        {\
          "id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",\
          "object": "file",\
          "bytes": 9000,\
          "created_at": 1716963500,\
          "filename": "fine_tune.jsonl",\
          "purpose": "fine-tune",\
          "sample_type": "pretrain",\
          "source": "upload",\
          "num_lines": 10,\
          "mimetype": "application/jsonl",\
          "signature": null\
        }\
      ],
      "total": 2
    }

_Upload File_

**POST** /v1/files

---

Upload a file that can be used across various endpoints.

The size of individual files can be a maximum of 512 MB. The Fine-tuning API only supports .jsonl files.

Please contact us if you need to increase these storage limits.

### Request Body

application/json

##### expiry

integer|null

##### file

\*[File](https://docs.mistral.ai/api/endpoint/files#operation-files_api_routes_upload_file_request_file_file)

The File object (not file name) to be uploaded. To upload a file and specify a custom file name you should format your request as such:

    file=@path/to/your/file.jsonl;filename=custom_name.jsonl

    file=@path/to/your/file.jsonl;filename=custom_name.jsonl

Otherwise, you can just keep the original file name:

    file=@path/to/your/file.jsonl

    file=@path/to/your/file.jsonl

##### purpose

"fine-tune"|"batch"|"ocr"|"agentic\_safety"

##### visibility

"workspace"|"user"

_Default Value:_ `"workspace"`

200

OK

##### bytes

\*integer

The size of the file, in bytes.

##### created\_at

\*integer

The UNIX timestamp (in seconds) of the event.

##### expires\_at

integer|null

##### filename

\*string

The name of the uploaded file.

##### id

\*string

The unique identifier of the file.

##### mimetype

string|null

##### num\_lines

integer|null

##### object

\*string

The object type, which is always "file".

##### purpose

\*"fine-tune"|"batch"|"ocr"|"agentic\_safety"

##### sample\_type

\*"pretrain"|"instruct"|"batch\_request"|"batch\_result"|"batch\_error"

##### signature

string|null

##### source

\*"upload"|"repository"|"mistral"

##### visibility

"workspace"|"user"

#### Playground

Test the endpoints **live**

TypeScript

Python

cURL

    import { Mistral } from "@mistralai/mistralai";
    import { openAsBlob } from "node:fs";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.files.upload({
        file: await openAsBlob("example.file"),
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";
    import { openAsBlob } from "node:fs";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.files.upload({
        file: await openAsBlob("example.file"),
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

        res = mistral.files.upload(file={
            "file_name": "example.file",
            "content": open("example.file", "rb"),
        }, visibility="workspace")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.files.upload(file={
            "file_name": "example.file",
            "content": open("example.file", "rb"),
        }, visibility="workspace")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/files \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "file": {
        "content": "ipsum eiusmod",
        "fileName": "consequat do"
      }
    }'

    curl https://api.mistral.ai/v1/files \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "file": {
        "content": "ipsum eiusmod",
        "fileName": "consequat do"
      }
    }'

200

    {
      "id": "e85980c9-409e-4a46-9304-36588f6292b0",
      "object": "file",
      "bytes": null,
      "created_at": 1759500189,
      "filename": "example.file.jsonl",
      "purpose": "fine-tune",
      "sample_type": "instruct",
      "source": "upload",
      "num_lines": 2,
      "mimetype": "application/jsonl",
      "signature": "d4821d2de1917341"
    }

    {
      "id": "e85980c9-409e-4a46-9304-36588f6292b0",
      "object": "file",
      "bytes": null,
      "created_at": 1759500189,
      "filename": "example.file.jsonl",
      "purpose": "fine-tune",
      "sample_type": "instruct",
      "source": "upload",
      "num_lines": 2,
      "mimetype": "application/jsonl",
      "signature": "d4821d2de1917341"
    }

_Retrieve File_

**GET** /v1/files/{file\_id}

---

Returns information about a specific file.

### Parameters

application/json

##### file\_id

\*string

200

OK

##### bytes

\*integer

The size of the file, in bytes.

##### created\_at

\*integer

The UNIX timestamp (in seconds) of the event.

##### deleted

\*boolean

##### expires\_at

integer|null

##### filename

\*string

The name of the uploaded file.

##### id

\*string

The unique identifier of the file.

##### mimetype

string|null

##### num\_lines

integer|null

##### object

\*string

The object type, which is always "file".

##### purpose

\*"fine-tune"|"batch"|"ocr"|"agentic\_safety"

##### sample\_type

\*"pretrain"|"instruct"|"batch\_request"|"batch\_result"|"batch\_error"

##### signature

string|null

##### source

\*"upload"|"repository"|"mistral"

##### visibility

"workspace"|"user"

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
      const result = await mistral.files.retrieve({
        fileId: "f2a27685-ca4e-4dc2-9f2b-88c422c3e0f6",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.files.retrieve({
        fileId: "f2a27685-ca4e-4dc2-9f2b-88c422c3e0f6",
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

        res = mistral.files.retrieve(file_id="f2a27685-ca4e-4dc2-9f2b-88c422c3e0f6")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.files.retrieve(file_id="f2a27685-ca4e-4dc2-9f2b-88c422c3e0f6")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/files/{file_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/files/{file_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "id": "e85980c9-409e-4a46-9304-36588f6292b0",
      "object": "file",
      "bytes": null,
      "created_at": 1759500189,
      "filename": "example.file.jsonl",
      "purpose": "fine-tune",
      "sample_type": "instruct",
      "source": "upload",
      "deleted": false,
      "num_lines": 2,
      "mimetype": "application/jsonl",
      "signature": "d4821d2de1917341"
    }

    {
      "id": "e85980c9-409e-4a46-9304-36588f6292b0",
      "object": "file",
      "bytes": null,
      "created_at": 1759500189,
      "filename": "example.file.jsonl",
      "purpose": "fine-tune",
      "sample_type": "instruct",
      "source": "upload",
      "deleted": false,
      "num_lines": 2,
      "mimetype": "application/jsonl",
      "signature": "d4821d2de1917341"
    }

_Delete File_

**DELETE** /v1/files/{file\_id}

---

Delete a file.

### Parameters

application/json

##### file\_id

\*string

200

OK

##### deleted

\*boolean

The deletion status.

##### id

\*string

The ID of the deleted file.

##### object

\*string

The object type that was deleted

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
      const result = await mistral.files.delete({
        fileId: "3b6d45eb-e30b-416f-8019-f47e2e93d930",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.files.delete({
        fileId: "3b6d45eb-e30b-416f-8019-f47e2e93d930",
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

        res = mistral.files.delete(file_id="3b6d45eb-e30b-416f-8019-f47e2e93d930")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.files.delete(file_id="3b6d45eb-e30b-416f-8019-f47e2e93d930")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/files/{file_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/files/{file_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {
      "id": "e85980c9-409e-4a46-9304-36588f6292b0",
      "object": "file",
      "deleted": true
    }

    {
      "id": "e85980c9-409e-4a46-9304-36588f6292b0",
      "object": "file",
      "deleted": true
    }

_Download File_

**GET** /v1/files/{file\_id}/content

---

Download a file

### Parameters

application/json

##### file\_id

\*string

200

Response Type

binary

OK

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
      const result = await mistral.files.download({
        fileId: "f8919994-a4a1-46b2-8b5b-06335a4300ce",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.files.download({
        fileId: "f8919994-a4a1-46b2-8b5b-06335a4300ce",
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

        res = mistral.files.download(file_id="f8919994-a4a1-46b2-8b5b-06335a4300ce")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.files.download(file_id="f8919994-a4a1-46b2-8b5b-06335a4300ce")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/files/{file_id}/content \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/files/{file_id}/content \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    "base64-encoded-data"

    "base64-encoded-data"

_Get Signed Url_

**GET** /v1/files/{file\_id}/url

---

Get Signed Url

### Parameters

application/json

##### file\_id

\*string

##### expiry

integer

Number of hours before the URL becomes invalid. Defaults to 24h. Must be between 1h and 168h.

200

OK

##### url

\*string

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
      const result = await mistral.files.getSignedUrl({
        fileId: "06a020ab-355c-49a6-b19d-304b7c01699f",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.files.getSignedUrl({
        fileId: "06a020ab-355c-49a6-b19d-304b7c01699f",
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

        res = mistral.files.get_signed_url(file_id="06a020ab-355c-49a6-b19d-304b7c01699f", expiry=24)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.files.get_signed_url(file_id="06a020ab-355c-49a6-b19d-304b7c01699f", expiry=24)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/files/{file_id}/url \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/files/{file_id}/url \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "url": "https://mistralaifilesapiprodswe.blob.core.windows.net/fine-tune/.../.../e85980c9409e4a46930436588f6292b0.jsonl?se=2025-10-04T14%3A16%3A17Z&sp=r&sv=2025-01-05&sr=b&sig=..."
    }

    {
      "url": "https://mistralaifilesapiprodswe.blob.core.windows.net/fine-tune/.../.../e85980c9409e4a46930436588f6292b0.jsonl?se=2025-10-04T14%3A16%3A17Z&sp=r&sv=2025-01-05&sr=b&sig=..."
    }
