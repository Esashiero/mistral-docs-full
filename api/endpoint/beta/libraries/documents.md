# Beta Libraries Documents

Source: /api/endpoint/beta/libraries/documents

> (beta) Libraries API - manage documents in a library.

## Beta Libraries Documents Endpoints

(beta) Libraries API - manage documents in a library.

### <b>GET</b> /v1/libraries/\{library\_id\}/documents \{#operation-libraries_documents_list_v1\}

_List documents in a given library._

Given a library, lists the document that have been uploaded to that library.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.libraries.documents.list({
    libraryId: "5c3ca4cd-62bc-4c71-ad8a-1531ae80d078",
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

    res = mistral.beta.libraries.documents.list(library_id="5c3ca4cd-62bc-4c71-ad8a-1531ae80d078", page_size=100, page=0, sort_by="created_at", sort_order="desc")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/libraries/{library_id}/documents \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-libraries_documents_list_v1_parameters\}

###### library_id \{#operation-libraries_documents_list_v1_parameters_library_id\}

###### search \{#operation-libraries_documents_list_v1_parameters_search\}

###### page_size \{#operation-libraries_documents_list_v1_parameters_page_size\}

###### page \{#operation-libraries_documents_list_v1_parameters_page\}

###### filters_attributes \{#operation-libraries_documents_list_v1_parameters_filters_attributes\}

Deprecated: this parameter will be removed in a future version.

###### sort_by \{#operation-libraries_documents_list_v1_parameters_sort_by\}

###### sort_order \{#operation-libraries_documents_list_v1_parameters_sort_order\}

#### Responses Examples \{#operation-libraries_documents_list_v1_responses-examples\}

200

```json
{
  "data": [
    {
      "created_at": "2025-10-07T20:56:01.974Z",
      "extension": null,
      "hash": null,
      "id": "ipsum eiusmod",
      "library_id": "consequat do",
      "mime_type": null,
      "name": "reprehenderit ut dolore",
      "process_status": "self_managed",
      "processing_status": "occaecat dolor sit",
      "size": null,
      "tokens_processing_total": 87,
      "uploaded_by_id": null,
      "uploaded_by_type": "nostrud"
    }
  ],
  "pagination": null
}
```

#### Responses \{#operation-libraries_documents_list_v1_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-libraries_documents_list_v1_responses_200_application-json_data\}

##### Document \{#operation-libraries_documents_list_v1_responses_200_application-json_data_document\}

###### attributes \{#operation-libraries_documents_list_v1_responses_200_application-json_data_document_attributes\}

###### created_at \{#operation-libraries_documents_list_v1_responses_200_application-json_data_document_created_at\}

###### expires_at \{#operation-libraries_documents_list_v1_responses_200_application-json_data_document_expires_at\}

If set, the document will be automatically deleted after this date.

###### extension \{#operation-libraries_documents_list_v1_responses_200_application-json_data_document_extension\}

###### hash \{#operation-libraries_documents_list_v1_responses_200_application-json_data_document_hash\}

###### id \{#operation-libraries_documents_list_v1_responses_200_application-json_data_document_id\}

###### last_processed_at \{#operation-libraries_documents_list_v1_responses_200_application-json_data_document_last_processed_at\}

###### library_id \{#operation-libraries_documents_list_v1_responses_200_application-json_data_document_library_id\}

###### mime_type \{#operation-libraries_documents_list_v1_responses_200_application-json_data_document_mime_type\}

###### name \{#operation-libraries_documents_list_v1_responses_200_application-json_data_document_name\}

###### number_of_pages \{#operation-libraries_documents_list_v1_responses_200_application-json_data_document_number_of_pages\}

###### process_status \{#operation-libraries_documents_list_v1_responses_200_application-json_data_document_process_status\}

###### processing_status \{#operation-libraries_documents_list_v1_responses_200_application-json_data_document_processing_status\}

###### size \{#operation-libraries_documents_list_v1_responses_200_application-json_data_document_size\}

###### summary \{#operation-libraries_documents_list_v1_responses_200_application-json_data_document_summary\}

###### tokens_processing_main_content \{#operation-libraries_documents_list_v1_responses_200_application-json_data_document_tokens_processing_main_content\}

###### tokens_processing_summary \{#operation-libraries_documents_list_v1_responses_200_application-json_data_document_tokens_processing_summary\}

###### tokens_processing_total \{#operation-libraries_documents_list_v1_responses_200_application-json_data_document_tokens_processing_total\}

###### uploaded_by_id \{#operation-libraries_documents_list_v1_responses_200_application-json_data_document_uploaded_by_id\}

###### uploaded_by_type \{#operation-libraries_documents_list_v1_responses_200_application-json_data_document_uploaded_by_type\}

###### url \{#operation-libraries_documents_list_v1_responses_200_application-json_data_document_url\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### pagination \{#operation-libraries_documents_list_v1_responses_200_application-json_pagination\}

Deprecated: offset pagination metadata. Only returned for requests using the deprecated `page` parameter; omitted when `page_token` is used. Use `next_page_token` instead — this field will be removed once offset paging is retired.

##### PaginationInfo \{#operation-libraries_documents_list_v1_responses_200_application-json_pagination_paginationinfo\}

Deprecated: offset pagination metadata. Only returned for requests using the deprecated `page` parameter; omitted when `page_token` is used. Use `next_page_token` instead — this field will be removed once offset paging is retired.

###### current_page \{#operation-libraries_documents_list_v1_responses_200_application-json_pagination_paginationinfo_current_page\}

###### has_more \{#operation-libraries_documents_list_v1_responses_200_application-json_pagination_paginationinfo_has_more\}

###### page_size \{#operation-libraries_documents_list_v1_responses_200_application-json_pagination_paginationinfo_page_size\}

###### total_items \{#operation-libraries_documents_list_v1_responses_200_application-json_pagination_paginationinfo_total_items\}

###### total_pages \{#operation-libraries_documents_list_v1_responses_200_application-json_pagination_paginationinfo_total_pages\}

### <b>POST</b> /v1/libraries/\{library\_id\}/documents \{#operation-libraries_documents_upload_v1\}

_Upload a new document._

Given a library, upload a new document to that library. It is queued for processing, it status will change it has been processed. The processing has to be completed in order be discoverable for the library search

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";
import { openAsBlob } from "node:fs";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.libraries.documents.upload({
    libraryId: "a02150d9-5ee0-4877-b62c-28b1fcdf3b76",
    requestBody: {
      file: await openAsBlob("example.file"),
    },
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

    res = mistral.beta.libraries.documents.upload(library_id="a02150d9-5ee0-4877-b62c-28b1fcdf3b76", file={
        "file_name": "example.file",
        "content": open("example.file", "rb"),
    })

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/libraries/{library_id}/documents \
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

#### Parameters \{#operation-libraries_documents_upload_v1_parameters\}

###### library_id \{#operation-libraries_documents_upload_v1_parameters_library_id\}

#### Request Example \{#operation-libraries_documents_upload_v1_request-examples\}

```json
{
  "file": {
    "content": "ipsum eiusmod",
    "fileName": "consequat do"
  }
}
```

#### Request Body \{#operation-libraries_documents_upload_v1_request\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### file \{#operation-libraries_documents_upload_v1_request_file\}

The File object (not file name) to be uploaded.
To upload a file and specify a custom file name you should format your request as such:
```bash
file=@path/to/your/file.jsonl;filename=custom_name.jsonl
```
Otherwise, you can just keep the original file name:
```bash
file=@path/to/your/file.jsonl
```

##### File \{#operation-libraries_documents_upload_v1_request_file_file\}

The File object (not file name) to be uploaded.
To upload a file and specify a custom file name you should format your request as such:
```bash
file=@path/to/your/file.jsonl;filename=custom_name.jsonl
```
Otherwise, you can just keep the original file name:
```bash
file=@path/to/your/file.jsonl
```

###### content \{#operation-libraries_documents_upload_v1_request_file_file_content\}

###### fileName \{#operation-libraries_documents_upload_v1_request_file_file_filename\}

#### Responses Examples \{#operation-libraries_documents_upload_v1_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "extension": null,
  "hash": null,
  "id": "ipsum eiusmod",
  "library_id": "consequat do",
  "mime_type": null,
  "name": "reprehenderit ut dolore",
  "process_status": "self_managed",
  "processing_status": "occaecat dolor sit",
  "size": null,
  "tokens_processing_total": 87,
  "uploaded_by_id": null,
  "uploaded_by_type": "nostrud"
}
```

#### Responses \{#operation-libraries_documents_upload_v1_responses\}

200

A document with the same hash was found in this library. Returns the existing document.

###### attributes \{#operation-libraries_documents_upload_v1_responses_200_application-json_attributes\}

###### created_at \{#operation-libraries_documents_upload_v1_responses_200_application-json_created_at\}

###### expires_at \{#operation-libraries_documents_upload_v1_responses_200_application-json_expires_at\}

If set, the document will be automatically deleted after this date.

###### extension \{#operation-libraries_documents_upload_v1_responses_200_application-json_extension\}

###### hash \{#operation-libraries_documents_upload_v1_responses_200_application-json_hash\}

###### id \{#operation-libraries_documents_upload_v1_responses_200_application-json_id\}

###### last_processed_at \{#operation-libraries_documents_upload_v1_responses_200_application-json_last_processed_at\}

###### library_id \{#operation-libraries_documents_upload_v1_responses_200_application-json_library_id\}

###### mime_type \{#operation-libraries_documents_upload_v1_responses_200_application-json_mime_type\}

###### name \{#operation-libraries_documents_upload_v1_responses_200_application-json_name\}

###### number_of_pages \{#operation-libraries_documents_upload_v1_responses_200_application-json_number_of_pages\}

###### process_status \{#operation-libraries_documents_upload_v1_responses_200_application-json_process_status\}

###### processing_status \{#operation-libraries_documents_upload_v1_responses_200_application-json_processing_status\}

###### size \{#operation-libraries_documents_upload_v1_responses_200_application-json_size\}

###### summary \{#operation-libraries_documents_upload_v1_responses_200_application-json_summary\}

###### tokens_processing_main_content \{#operation-libraries_documents_upload_v1_responses_200_application-json_tokens_processing_main_content\}

###### tokens_processing_summary \{#operation-libraries_documents_upload_v1_responses_200_application-json_tokens_processing_summary\}

###### tokens_processing_total \{#operation-libraries_documents_upload_v1_responses_200_application-json_tokens_processing_total\}

###### uploaded_by_id \{#operation-libraries_documents_upload_v1_responses_200_application-json_uploaded_by_id\}

###### uploaded_by_type \{#operation-libraries_documents_upload_v1_responses_200_application-json_uploaded_by_type\}

###### url \{#operation-libraries_documents_upload_v1_responses_200_application-json_url\}

### <b>GET</b> /v1/libraries/\{library\_id\}/documents/\{document\_id\} \{#operation-libraries_documents_get_v1\}

_Retrieve the metadata of a specific document._

Given a library and a document in this library, you can retrieve the metadata of that document.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.libraries.documents.get({
    libraryId: "03d908c8-90a1-44fd-bf3a-8490fb7c9a03",
    documentId: "90973aec-0508-4375-8b00-91d732414745",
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

    res = mistral.beta.libraries.documents.get(library_id="03d908c8-90a1-44fd-bf3a-8490fb7c9a03", document_id="90973aec-0508-4375-8b00-91d732414745")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/libraries/{library_id}/documents/{document_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-libraries_documents_get_v1_parameters\}

###### library_id \{#operation-libraries_documents_get_v1_parameters_library_id\}

###### document_id \{#operation-libraries_documents_get_v1_parameters_document_id\}

#### Responses Examples \{#operation-libraries_documents_get_v1_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "extension": null,
  "hash": null,
  "id": "ipsum eiusmod",
  "library_id": "consequat do",
  "mime_type": null,
  "name": "reprehenderit ut dolore",
  "process_status": "self_managed",
  "processing_status": "occaecat dolor sit",
  "size": null,
  "tokens_processing_total": 87,
  "uploaded_by_id": null,
  "uploaded_by_type": "nostrud"
}
```

#### Responses \{#operation-libraries_documents_get_v1_responses\}

200

Successful Response

###### attributes \{#operation-libraries_documents_get_v1_responses_200_application-json_attributes\}

###### created_at \{#operation-libraries_documents_get_v1_responses_200_application-json_created_at\}

###### expires_at \{#operation-libraries_documents_get_v1_responses_200_application-json_expires_at\}

If set, the document will be automatically deleted after this date.

###### extension \{#operation-libraries_documents_get_v1_responses_200_application-json_extension\}

###### hash \{#operation-libraries_documents_get_v1_responses_200_application-json_hash\}

###### id \{#operation-libraries_documents_get_v1_responses_200_application-json_id\}

###### last_processed_at \{#operation-libraries_documents_get_v1_responses_200_application-json_last_processed_at\}

###### library_id \{#operation-libraries_documents_get_v1_responses_200_application-json_library_id\}

###### mime_type \{#operation-libraries_documents_get_v1_responses_200_application-json_mime_type\}

###### name \{#operation-libraries_documents_get_v1_responses_200_application-json_name\}

###### number_of_pages \{#operation-libraries_documents_get_v1_responses_200_application-json_number_of_pages\}

###### process_status \{#operation-libraries_documents_get_v1_responses_200_application-json_process_status\}

###### processing_status \{#operation-libraries_documents_get_v1_responses_200_application-json_processing_status\}

###### size \{#operation-libraries_documents_get_v1_responses_200_application-json_size\}

###### summary \{#operation-libraries_documents_get_v1_responses_200_application-json_summary\}

###### tokens_processing_main_content \{#operation-libraries_documents_get_v1_responses_200_application-json_tokens_processing_main_content\}

###### tokens_processing_summary \{#operation-libraries_documents_get_v1_responses_200_application-json_tokens_processing_summary\}

###### tokens_processing_total \{#operation-libraries_documents_get_v1_responses_200_application-json_tokens_processing_total\}

###### uploaded_by_id \{#operation-libraries_documents_get_v1_responses_200_application-json_uploaded_by_id\}

###### uploaded_by_type \{#operation-libraries_documents_get_v1_responses_200_application-json_uploaded_by_type\}

###### url \{#operation-libraries_documents_get_v1_responses_200_application-json_url\}

### <b>PUT</b> /v1/libraries/\{library\_id\}/documents/\{document\_id\} \{#operation-libraries_documents_update_v1\}

_Update the metadata of a specific document._

Given a library and a document in that library, update the name of that document.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.libraries.documents.librariesDocumentsUpdateV1({
    libraryId: "3ddd8d93-dca5-4a6d-980d-173226c35742",
    documentId: "2a25e44c-b160-40ca-b5c2-b65fb2fcae34",
    updateDocumentRequest: {},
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

    res = mistral.beta.libraries.documents.libraries_documents_update_v1(library_id="3ddd8d93-dca5-4a6d-980d-173226c35742", document_id="2a25e44c-b160-40ca-b5c2-b65fb2fcae34")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/libraries/{library_id}/documents/{document_id} \
 -X PUT \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-libraries_documents_update_v1_parameters\}

###### library_id \{#operation-libraries_documents_update_v1_parameters_library_id\}

###### document_id \{#operation-libraries_documents_update_v1_parameters_document_id\}

#### Request Example \{#operation-libraries_documents_update_v1_request-examples\}

```json
{}
```

#### Request Body \{#operation-libraries_documents_update_v1_request\}

###### attributes \{#operation-libraries_documents_update_v1_request_attributes\}

###### expires_at \{#operation-libraries_documents_update_v1_request_expires_at\}

If set, the document will be automatically deleted after this date.

###### name \{#operation-libraries_documents_update_v1_request_name\}

#### Responses Examples \{#operation-libraries_documents_update_v1_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "extension": null,
  "hash": null,
  "id": "ipsum eiusmod",
  "library_id": "consequat do",
  "mime_type": null,
  "name": "reprehenderit ut dolore",
  "process_status": "self_managed",
  "processing_status": "occaecat dolor sit",
  "size": null,
  "tokens_processing_total": 87,
  "uploaded_by_id": null,
  "uploaded_by_type": "nostrud"
}
```

#### Responses \{#operation-libraries_documents_update_v1_responses\}

200

Successful Response

###### attributes \{#operation-libraries_documents_update_v1_responses_200_application-json_attributes\}

###### created_at \{#operation-libraries_documents_update_v1_responses_200_application-json_created_at\}

###### expires_at \{#operation-libraries_documents_update_v1_responses_200_application-json_expires_at\}

If set, the document will be automatically deleted after this date.

###### extension \{#operation-libraries_documents_update_v1_responses_200_application-json_extension\}

###### hash \{#operation-libraries_documents_update_v1_responses_200_application-json_hash\}

###### id \{#operation-libraries_documents_update_v1_responses_200_application-json_id\}

###### last_processed_at \{#operation-libraries_documents_update_v1_responses_200_application-json_last_processed_at\}

###### library_id \{#operation-libraries_documents_update_v1_responses_200_application-json_library_id\}

###### mime_type \{#operation-libraries_documents_update_v1_responses_200_application-json_mime_type\}

###### name \{#operation-libraries_documents_update_v1_responses_200_application-json_name\}

###### number_of_pages \{#operation-libraries_documents_update_v1_responses_200_application-json_number_of_pages\}

###### process_status \{#operation-libraries_documents_update_v1_responses_200_application-json_process_status\}

###### processing_status \{#operation-libraries_documents_update_v1_responses_200_application-json_processing_status\}

###### size \{#operation-libraries_documents_update_v1_responses_200_application-json_size\}

###### summary \{#operation-libraries_documents_update_v1_responses_200_application-json_summary\}

###### tokens_processing_main_content \{#operation-libraries_documents_update_v1_responses_200_application-json_tokens_processing_main_content\}

###### tokens_processing_summary \{#operation-libraries_documents_update_v1_responses_200_application-json_tokens_processing_summary\}

###### tokens_processing_total \{#operation-libraries_documents_update_v1_responses_200_application-json_tokens_processing_total\}

###### uploaded_by_id \{#operation-libraries_documents_update_v1_responses_200_application-json_uploaded_by_id\}

###### uploaded_by_type \{#operation-libraries_documents_update_v1_responses_200_application-json_uploaded_by_type\}

###### url \{#operation-libraries_documents_update_v1_responses_200_application-json_url\}

### <b>DELETE</b> /v1/libraries/\{library\_id\}/documents/\{document\_id\} \{#operation-libraries_documents_delete_v1\}

_Delete a document._

Given a library and a document in that library, delete that document. The document will be deleted from the library and the search index.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  await mistral.beta.libraries.documents.delete({
    libraryId: "005daae9-d42e-407d-82d7-2261c6a1496c",
    documentId: "edc236b0-baff-49a9-884b-4ca36a258da4",
  });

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

    mistral.beta.libraries.documents.delete(library_id="005daae9-d42e-407d-82d7-2261c6a1496c", document_id="edc236b0-baff-49a9-884b-4ca36a258da4")

    # Use the SDK ...

```

cURL

```curl
curl https://api.mistral.ai/v1/libraries/{library_id}/documents/{document_id} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-libraries_documents_delete_v1_parameters\}

###### library_id \{#operation-libraries_documents_delete_v1_parameters_library_id\}

###### document_id \{#operation-libraries_documents_delete_v1_parameters_document_id\}

### <b>PATCH</b> /v1/libraries/\{library\_id\}/documents/\{document\_id\} \{#operation-libraries_documents_patch_v1\}

_Update the metadata of a specific document._

Given a library and a document in that library, update the name and/or attributes of that document.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.libraries.documents.update({
    libraryId: "2a41249e-52ca-4436-b755-25ce3a9bfb53",
    documentId: "bc26fa54-e5d9-4269-bedf-86bed5471c7d",
    updateDocumentRequest: {},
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

    res = mistral.beta.libraries.documents.update(library_id="2a41249e-52ca-4436-b755-25ce3a9bfb53", document_id="bc26fa54-e5d9-4269-bedf-86bed5471c7d")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/libraries/{library_id}/documents/{document_id} \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-libraries_documents_patch_v1_parameters\}

###### library_id \{#operation-libraries_documents_patch_v1_parameters_library_id\}

###### document_id \{#operation-libraries_documents_patch_v1_parameters_document_id\}

#### Request Example \{#operation-libraries_documents_patch_v1_request-examples\}

```json
{}
```

#### Request Body \{#operation-libraries_documents_patch_v1_request\}

###### attributes \{#operation-libraries_documents_patch_v1_request_attributes\}

###### expires_at \{#operation-libraries_documents_patch_v1_request_expires_at\}

If set, the document will be automatically deleted after this date.

###### name \{#operation-libraries_documents_patch_v1_request_name\}

#### Responses Examples \{#operation-libraries_documents_patch_v1_responses-examples\}

200

```json
{
  "created_at": "2025-10-07T20:56:01.974Z",
  "extension": null,
  "hash": null,
  "id": "ipsum eiusmod",
  "library_id": "consequat do",
  "mime_type": null,
  "name": "reprehenderit ut dolore",
  "process_status": "self_managed",
  "processing_status": "occaecat dolor sit",
  "size": null,
  "tokens_processing_total": 87,
  "uploaded_by_id": null,
  "uploaded_by_type": "nostrud"
}
```

#### Responses \{#operation-libraries_documents_patch_v1_responses\}

200

Successful Response

###### attributes \{#operation-libraries_documents_patch_v1_responses_200_application-json_attributes\}

###### created_at \{#operation-libraries_documents_patch_v1_responses_200_application-json_created_at\}

###### expires_at \{#operation-libraries_documents_patch_v1_responses_200_application-json_expires_at\}

If set, the document will be automatically deleted after this date.

###### extension \{#operation-libraries_documents_patch_v1_responses_200_application-json_extension\}

###### hash \{#operation-libraries_documents_patch_v1_responses_200_application-json_hash\}

###### id \{#operation-libraries_documents_patch_v1_responses_200_application-json_id\}

###### last_processed_at \{#operation-libraries_documents_patch_v1_responses_200_application-json_last_processed_at\}

###### library_id \{#operation-libraries_documents_patch_v1_responses_200_application-json_library_id\}

###### mime_type \{#operation-libraries_documents_patch_v1_responses_200_application-json_mime_type\}

###### name \{#operation-libraries_documents_patch_v1_responses_200_application-json_name\}

###### number_of_pages \{#operation-libraries_documents_patch_v1_responses_200_application-json_number_of_pages\}

###### process_status \{#operation-libraries_documents_patch_v1_responses_200_application-json_process_status\}

###### processing_status \{#operation-libraries_documents_patch_v1_responses_200_application-json_processing_status\}

###### size \{#operation-libraries_documents_patch_v1_responses_200_application-json_size\}

###### summary \{#operation-libraries_documents_patch_v1_responses_200_application-json_summary\}

###### tokens_processing_main_content \{#operation-libraries_documents_patch_v1_responses_200_application-json_tokens_processing_main_content\}

###### tokens_processing_summary \{#operation-libraries_documents_patch_v1_responses_200_application-json_tokens_processing_summary\}

###### tokens_processing_total \{#operation-libraries_documents_patch_v1_responses_200_application-json_tokens_processing_total\}

###### uploaded_by_id \{#operation-libraries_documents_patch_v1_responses_200_application-json_uploaded_by_id\}

###### uploaded_by_type \{#operation-libraries_documents_patch_v1_responses_200_application-json_uploaded_by_type\}

###### url \{#operation-libraries_documents_patch_v1_responses_200_application-json_url\}

### <b>GET</b> /v1/libraries/\{library\_id\}/documents/\{document\_id\}/text\_content \{#operation-libraries_documents_get_text_content_v1\}

_Retrieve the text content of a specific document._

Given a library and a document in that library, you can retrieve the text content of that document if it exists. For documents like pdf, docx and pptx the text content results from our processing using Mistral OCR.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.libraries.documents.textContent({
    libraryId: "1d177215-3b6b-45ba-9fa9-baf773223bec",
    documentId: "60214c91-2aba-4692-a4e6-a53365de8caf",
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

    res = mistral.beta.libraries.documents.text_content(library_id="1d177215-3b6b-45ba-9fa9-baf773223bec", document_id="60214c91-2aba-4692-a4e6-a53365de8caf")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/libraries/{library_id}/documents/{document_id}/text_content \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-libraries_documents_get_text_content_v1_parameters\}

###### library_id \{#operation-libraries_documents_get_text_content_v1_parameters_library_id\}

###### document_id \{#operation-libraries_documents_get_text_content_v1_parameters_document_id\}

###### page_start \{#operation-libraries_documents_get_text_content_v1_parameters_page_start\}

###### page_end \{#operation-libraries_documents_get_text_content_v1_parameters_page_end\}

#### Responses Examples \{#operation-libraries_documents_get_text_content_v1_responses-examples\}

200

```json
{
  "text": "ipsum eiusmod"
}
```

#### Responses \{#operation-libraries_documents_get_text_content_v1_responses\}

200

Successful Response

###### text \{#operation-libraries_documents_get_text_content_v1_responses_200_application-json_text\}

### <b>GET</b> /v1/libraries/\{library\_id\}/documents/\{document\_id\}/status \{#operation-libraries_documents_get_status_v1\}

_Retrieve the processing status of a specific document._

Given a library and a document in that library, retrieve the processing status of that document.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.libraries.documents.status({
    libraryId: "e6906f70-368f-4155-80da-c1718f01bc43",
    documentId: "2c904915-d831-4e9d-a345-8ce405bcef66",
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

    res = mistral.beta.libraries.documents.status(library_id="e6906f70-368f-4155-80da-c1718f01bc43", document_id="2c904915-d831-4e9d-a345-8ce405bcef66")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/libraries/{library_id}/documents/{document_id}/status \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-libraries_documents_get_status_v1_parameters\}

###### library_id \{#operation-libraries_documents_get_status_v1_parameters_library_id\}

###### document_id \{#operation-libraries_documents_get_status_v1_parameters_document_id\}

#### Responses Examples \{#operation-libraries_documents_get_status_v1_responses-examples\}

200

```json
{
  "document_id": "ipsum eiusmod",
  "process_status": "self_managed",
  "processing_status": "consequat do"
}
```

#### Responses \{#operation-libraries_documents_get_status_v1_responses\}

200

Successful Response

###### document_id \{#operation-libraries_documents_get_status_v1_responses_200_application-json_document_id\}

###### process_status \{#operation-libraries_documents_get_status_v1_responses_200_application-json_process_status\}

###### processing_status \{#operation-libraries_documents_get_status_v1_responses_200_application-json_processing_status\}

### <b>GET</b> /v1/libraries/\{library\_id\}/documents/\{document\_id\}/signed-url \{#operation-libraries_documents_get_signed_url_v1\}

_Retrieve the signed URL of a specific document._

Given a library and a document in that library, retrieve the signed URL of a specific document.The url will expire after 30 minutes and can be accessed by anyone with the link.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.libraries.documents.getSignedUrl({
    libraryId: "23cf6904-a602-4ee8-9f5b-8efc557c336d",
    documentId: "48598486-df71-4994-acbb-1133c72efa8c",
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

    res = mistral.beta.libraries.documents.get_signed_url(library_id="23cf6904-a602-4ee8-9f5b-8efc557c336d", document_id="48598486-df71-4994-acbb-1133c72efa8c")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/libraries/{library_id}/documents/{document_id}/signed-url \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-libraries_documents_get_signed_url_v1_parameters\}

###### library_id \{#operation-libraries_documents_get_signed_url_v1_parameters_library_id\}

###### document_id \{#operation-libraries_documents_get_signed_url_v1_parameters_document_id\}

#### Responses Examples \{#operation-libraries_documents_get_signed_url_v1_responses-examples\}

200

```json
"ipsum eiusmod"
```

#### Responses \{#operation-libraries_documents_get_signed_url_v1_responses\}

200

Successful Response

### <b>GET</b> /v1/libraries/\{library\_id\}/documents/\{document\_id\}/extracted-text-signed-url \{#operation-libraries_documents_get_extracted_text_signed_url_v1\}

_Retrieve the signed URL of text extracted from a given document._

Given a library and a document in that library, retrieve the signed URL of text extracted. For documents that are sent to the OCR this returns the result of the OCR queries.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.libraries.documents.extractedTextSignedUrl({
    libraryId: "a6f15de3-1e82-4f95-af82-851499042ef8",
    documentId: "9749d4f9-24e5-4ca2-99a3-a406863f805d",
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

    res = mistral.beta.libraries.documents.extracted_text_signed_url(library_id="a6f15de3-1e82-4f95-af82-851499042ef8", document_id="9749d4f9-24e5-4ca2-99a3-a406863f805d")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/libraries/{library_id}/documents/{document_id}/extracted-text-signed-url \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-libraries_documents_get_extracted_text_signed_url_v1_parameters\}

###### library_id \{#operation-libraries_documents_get_extracted_text_signed_url_v1_parameters_library_id\}

###### document_id \{#operation-libraries_documents_get_extracted_text_signed_url_v1_parameters_document_id\}

#### Responses Examples \{#operation-libraries_documents_get_extracted_text_signed_url_v1_responses-examples\}

200

```json
"ipsum eiusmod"
```

#### Responses \{#operation-libraries_documents_get_extracted_text_signed_url_v1_responses\}

200

Successful Response

### <b>POST</b> /v1/libraries/\{library\_id\}/documents/\{document\_id\}/reprocess \{#operation-libraries_documents_reprocess_v1\}

_Reprocess a document._

Given a library and a document in that library, reprocess that document, it will be billed again.

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  await mistral.beta.libraries.documents.reprocess({
    libraryId: "51b29371-de8f-4ba4-932b-a0bafb3a7f64",
    documentId: "3052422c-49ca-45ac-a918-cadb35d61fd8",
  });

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

    mistral.beta.libraries.documents.reprocess(library_id="51b29371-de8f-4ba4-932b-a0bafb3a7f64", document_id="3052422c-49ca-45ac-a918-cadb35d61fd8")

    # Use the SDK ...

```

cURL

```curl
curl https://api.mistral.ai/v1/libraries/{library_id}/documents/{document_id}/reprocess \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-libraries_documents_reprocess_v1_parameters\}

###### library_id \{#operation-libraries_documents_reprocess_v1_parameters_library_id\}

###### document_id \{#operation-libraries_documents_reprocess_v1_parameters_document_id\}
