# Files

Source: /api/endpoint/files

> Files API

## Files Endpoints

Files API

### <b>GET</b> /v1/files \{#operation-files_api_routes_list_files\}

_List Files_

Returns a list of files that belong to the user's organization.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.files.list({});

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

    res = mistral.files.list(page=0, page_size=100, include_total=True)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/files \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-files_api_routes_list_files_parameters\}

###### page \{#operation-files_api_routes_list_files_parameters_page\}

###### page_size \{#operation-files_api_routes_list_files_parameters_page_size\}

###### include_total \{#operation-files_api_routes_list_files_parameters_include_total\}

###### sample_type \{#operation-files_api_routes_list_files_parameters_sample_type\}

###### source \{#operation-files_api_routes_list_files_parameters_source\}

###### search \{#operation-files_api_routes_list_files_parameters_search\}

###### purpose \{#operation-files_api_routes_list_files_parameters_purpose\}

###### mimetypes \{#operation-files_api_routes_list_files_parameters_mimetypes\}

#### Responses Examples \{#operation-files_api_routes_list_files_responses-examples\}

200

```json
{
  "data": [
    {
      "id": "<your_file_id>",
      "object": "file",
      "bytes": null,
      "created_at": 1759491994,
      "filename": "<your_file_name>",
      "purpose": "batch",
      "sample_type": "batch_result",
      "source": "mistral",
      "num_lines": 2,
      "mimetype": "application/jsonl",
      "signature": null
    },
    {
      "id": "<your_file_id>",
      "object": "file",
      "bytes": null,
      "created_at": 1759491994,
      "filename": "<your_file_name>",
      "purpose": "batch",
      "sample_type": "batch_result",
      "source": "mistral",
      "num_lines": 2,
      "mimetype": "application/jsonl",
      "signature": null
    }
  ],
  "object": "list",
  "total": 2
}
```

#### Responses \{#operation-files_api_routes_list_files_responses\}

200

OK

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-files_api_routes_list_files_responses_200_application-json_data\}

##### FileSchema \{#operation-files_api_routes_list_files_responses_200_application-json_data_fileschema\}

###### bytes \{#operation-files_api_routes_list_files_responses_200_application-json_data_fileschema_bytes\}

The size of the file, in bytes.

_Example:_

```
13000
```

###### created_at \{#operation-files_api_routes_list_files_responses_200_application-json_data_fileschema_created_at\}

The UNIX timestamp (in seconds) of the event.

_Example:_

```
1716963433
```

###### expires_at \{#operation-files_api_routes_list_files_responses_200_application-json_data_fileschema_expires_at\}

###### filename \{#operation-files_api_routes_list_files_responses_200_application-json_data_fileschema_filename\}

The name of the uploaded file.

_Example:_

```
files_upload.jsonl
```

###### id \{#operation-files_api_routes_list_files_responses_200_application-json_data_fileschema_id\}

The unique identifier of the file.

_Example:_

```
497f6eca-6276-4993-bfeb-53cbbbba6f09
```

###### mimetype \{#operation-files_api_routes_list_files_responses_200_application-json_data_fileschema_mimetype\}

###### num_lines \{#operation-files_api_routes_list_files_responses_200_application-json_data_fileschema_num_lines\}

###### object \{#operation-files_api_routes_list_files_responses_200_application-json_data_fileschema_object\}

The object type, which is always "file".

_Example:_

```
file
```

###### purpose \{#operation-files_api_routes_list_files_responses_200_application-json_data_fileschema_purpose\}

###### sample_type \{#operation-files_api_routes_list_files_responses_200_application-json_data_fileschema_sample_type\}

###### signature \{#operation-files_api_routes_list_files_responses_200_application-json_data_fileschema_signature\}

###### source \{#operation-files_api_routes_list_files_responses_200_application-json_data_fileschema_source\}

###### visibility \{#operation-files_api_routes_list_files_responses_200_application-json_data_fileschema_visibility\}

###### object \{#operation-files_api_routes_list_files_responses_200_application-json_object\}

###### total \{#operation-files_api_routes_list_files_responses_200_application-json_total\}

### <b>POST</b> /v1/files \{#operation-files_api_routes_upload_file\}

_Upload File_

Upload a file that can be used across various endpoints.

The size of individual files can be a maximum of 512 MB.

Please contact us if you need to increase these storage limits.

TypeScript

```typescript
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

```

Python

```python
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

```

cURL

```curl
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
```

#### Request Example \{#operation-files_api_routes_upload_file_request-examples\}

```json
{
  "purpose": "batch",
  "file": "example.file"
}
```

#### Request Body \{#operation-files_api_routes_upload_file_request\}

###### expiry \{#operation-files_api_routes_upload_file_request_expiry\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### file \{#operation-files_api_routes_upload_file_request_file\}

The File object (not file name) to be uploaded.
To upload a file and specify a custom file name you should format your request as such:
```bash
file=@path/to/your/file.jsonl;filename=custom_name.jsonl
```
Otherwise, you can just keep the original file name:
```bash
file=@path/to/your/file.jsonl
```

##### File \{#operation-files_api_routes_upload_file_request_file_file\}

The File object (not file name) to be uploaded.
To upload a file and specify a custom file name you should format your request as such:
```bash
file=@path/to/your/file.jsonl;filename=custom_name.jsonl
```
Otherwise, you can just keep the original file name:
```bash
file=@path/to/your/file.jsonl
```

###### content \{#operation-files_api_routes_upload_file_request_file_file_content\}

###### fileName \{#operation-files_api_routes_upload_file_request_file_file_filename\}

###### purpose \{#operation-files_api_routes_upload_file_request_purpose\}

###### visibility \{#operation-files_api_routes_upload_file_request_visibility\}

_Default Value:_ `"workspace"`

#### Responses Examples \{#operation-files_api_routes_upload_file_responses-examples\}

200

```json
{
  "id": "e85980c9-409e-4a46-9304-36588f6292b0",
  "object": "file",
  "bytes": null,
  "created_at": 1759500189,
  "filename": "example.file.jsonl",
  "purpose": "batch",
  "sample_type": "batch_request",
  "source": "upload",
  "num_lines": 2,
  "mimetype": "application/jsonl",
  "signature": "d4821d2de1917341"
}
```

#### Responses \{#operation-files_api_routes_upload_file_responses\}

200

OK

###### bytes \{#operation-files_api_routes_upload_file_responses_200_application-json_bytes\}

The size of the file, in bytes.

_Example:_

```
13000
```

###### created_at \{#operation-files_api_routes_upload_file_responses_200_application-json_created_at\}

The UNIX timestamp (in seconds) of the event.

_Example:_

```
1716963433
```

###### expires_at \{#operation-files_api_routes_upload_file_responses_200_application-json_expires_at\}

###### filename \{#operation-files_api_routes_upload_file_responses_200_application-json_filename\}

The name of the uploaded file.

_Example:_

```
files_upload.jsonl
```

###### id \{#operation-files_api_routes_upload_file_responses_200_application-json_id\}

The unique identifier of the file.

_Example:_

```
497f6eca-6276-4993-bfeb-53cbbbba6f09
```

###### mimetype \{#operation-files_api_routes_upload_file_responses_200_application-json_mimetype\}

###### num_lines \{#operation-files_api_routes_upload_file_responses_200_application-json_num_lines\}

###### object \{#operation-files_api_routes_upload_file_responses_200_application-json_object\}

The object type, which is always "file".

_Example:_

```
file
```

###### purpose \{#operation-files_api_routes_upload_file_responses_200_application-json_purpose\}

###### sample_type \{#operation-files_api_routes_upload_file_responses_200_application-json_sample_type\}

###### signature \{#operation-files_api_routes_upload_file_responses_200_application-json_signature\}

###### source \{#operation-files_api_routes_upload_file_responses_200_application-json_source\}

###### visibility \{#operation-files_api_routes_upload_file_responses_200_application-json_visibility\}

### <b>GET</b> /v1/files/\{file\_id\} \{#operation-files_api_routes_retrieve_file\}

_Retrieve File_

Returns information about a specific file.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.files.retrieve(file_id="f2a27685-ca4e-4dc2-9f2b-88c422c3e0f6")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/files/{file_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-files_api_routes_retrieve_file_parameters\}

###### file_id \{#operation-files_api_routes_retrieve_file_parameters_file_id\}

#### Responses Examples \{#operation-files_api_routes_retrieve_file_responses-examples\}

200

```json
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
```

#### Responses \{#operation-files_api_routes_retrieve_file_responses\}

200

OK

###### bytes \{#operation-files_api_routes_retrieve_file_responses_200_application-json_bytes\}

The size of the file, in bytes.

_Example:_

```
13000
```

###### created_at \{#operation-files_api_routes_retrieve_file_responses_200_application-json_created_at\}

The UNIX timestamp (in seconds) of the event.

_Example:_

```
1716963433
```

###### deleted \{#operation-files_api_routes_retrieve_file_responses_200_application-json_deleted\}

###### expires_at \{#operation-files_api_routes_retrieve_file_responses_200_application-json_expires_at\}

###### filename \{#operation-files_api_routes_retrieve_file_responses_200_application-json_filename\}

The name of the uploaded file.

_Example:_

```
files_upload.jsonl
```

###### id \{#operation-files_api_routes_retrieve_file_responses_200_application-json_id\}

The unique identifier of the file.

_Example:_

```
497f6eca-6276-4993-bfeb-53cbbbba6f09
```

###### mimetype \{#operation-files_api_routes_retrieve_file_responses_200_application-json_mimetype\}

###### num_lines \{#operation-files_api_routes_retrieve_file_responses_200_application-json_num_lines\}

###### object \{#operation-files_api_routes_retrieve_file_responses_200_application-json_object\}

The object type, which is always "file".

_Example:_

```
file
```

###### purpose \{#operation-files_api_routes_retrieve_file_responses_200_application-json_purpose\}

###### sample_type \{#operation-files_api_routes_retrieve_file_responses_200_application-json_sample_type\}

###### signature \{#operation-files_api_routes_retrieve_file_responses_200_application-json_signature\}

###### source \{#operation-files_api_routes_retrieve_file_responses_200_application-json_source\}

###### visibility \{#operation-files_api_routes_retrieve_file_responses_200_application-json_visibility\}

### <b>DELETE</b> /v1/files/\{file\_id\} \{#operation-files_api_routes_delete_file\}

_Delete File_

Delete a file.

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.files.delete(file_id="3b6d45eb-e30b-416f-8019-f47e2e93d930")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/files/{file_id} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-files_api_routes_delete_file_parameters\}

###### file_id \{#operation-files_api_routes_delete_file_parameters_file_id\}

#### Responses Examples \{#operation-files_api_routes_delete_file_responses-examples\}

200

```json
{
  "id": "e85980c9-409e-4a46-9304-36588f6292b0",
  "object": "file",
  "deleted": true
}
```

#### Responses \{#operation-files_api_routes_delete_file_responses\}

200

OK

###### deleted \{#operation-files_api_routes_delete_file_responses_200_application-json_deleted\}

The deletion status.

_Example:_

```
true
```

###### id \{#operation-files_api_routes_delete_file_responses_200_application-json_id\}

The ID of the deleted file.

_Example:_

```
497f6eca-6276-4993-bfeb-53cbbbba6f09
```

###### object \{#operation-files_api_routes_delete_file_responses_200_application-json_object\}

The object type that was deleted

_Example:_

```
file
```

### <b>GET</b> /v1/files/\{file\_id\}/content \{#operation-files_api_routes_download_file\}

_Download File_

Download a file

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.files.download(file_id="f8919994-a4a1-46b2-8b5b-06335a4300ce")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/files/{file_id}/content \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-files_api_routes_download_file_parameters\}

###### file_id \{#operation-files_api_routes_download_file_parameters_file_id\}

#### Responses Examples \{#operation-files_api_routes_download_file_responses-examples\}

200

```json
"ipsum eiusmod"
```

#### Responses \{#operation-files_api_routes_download_file_responses\}

200

OK

### <b>GET</b> /v1/files/\{file\_id\}/url \{#operation-files_api_routes_get_signed_url\}

_Get Signed Url_

Get Signed Url

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.files.get_signed_url(file_id="06a020ab-355c-49a6-b19d-304b7c01699f", expiry=24)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/files/{file_id}/url \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-files_api_routes_get_signed_url_parameters\}

###### file_id \{#operation-files_api_routes_get_signed_url_parameters_file_id\}

###### expiry \{#operation-files_api_routes_get_signed_url_parameters_expiry\}

Number of hours before the URL becomes invalid. Defaults to 24h. Must be between 1h and 168h.

#### Responses Examples \{#operation-files_api_routes_get_signed_url_responses-examples\}

200

```json
{
  "url": "https://mistralaifilesapiprodswe.blob.core.windows.net/fine-tune/.../.../e85980c9409e4a46930436588f6292b0.jsonl?se=2025-10-04T14%3A16%3A17Z&sp=r&sv=2025-01-05&sr=b&sig=..."
}
```

#### Responses \{#operation-files_api_routes_get_signed_url_responses\}

200

OK

###### url \{#operation-files_api_routes_get_signed_url_responses_200_application-json_url\}
