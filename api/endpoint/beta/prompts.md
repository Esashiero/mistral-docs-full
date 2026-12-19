# Beta Prompts

Source: /api/endpoint/beta/prompts

> (beta) Prompts API.

## Beta Prompts Endpoints

(beta) Prompts API.

### <b>GET</b> /v2/prompts \{#operation-prompts_list\}

_ListPrompts_

ListPrompts

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.prompts.list();

  for await (const page of result) {
    console.log(page);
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

    res = mistral.beta.prompts.list()

    while res is not None:
        # Handle items

        res = res.next()

```

cURL

```curl
curl https://api.mistral.ai/v2/prompts \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-prompts_list_parameters\}

###### pageSize \{#operation-prompts_list_parameters_pagesize\}

###### pageToken \{#operation-prompts_list_parameters_pagetoken\}

###### alias \{#operation-prompts_list_parameters_alias\}

###### fields \{#operation-prompts_list_parameters_fields\}

###### sort.field \{#operation-prompts_list_parameters_sort.field\}

Defaults to created_at when omitted.

###### sort.direction \{#operation-prompts_list_parameters_sort.direction\}

Defaults to descending for timestamp fields and ascending for text fields.

###### sort_by \{#operation-prompts_list_parameters_sort_by\}

REST-friendly alias for sort.field. Supported values: created_at, last_modified_at, name, title.

###### sort_direction \{#operation-prompts_list_parameters_sort_direction\}

REST-friendly alias for sort.direction. Supported values: asc, desc.

###### search \{#operation-prompts_list_parameters_search\}

Case-insensitive substring match against the prompt name, title, description and content. Blank values do not filter.

#### Responses Examples \{#operation-prompts_list_responses-examples\}

200

```json
{}
```

#### Responses \{#operation-prompts_list_responses\}

200

Success

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-prompts_list_responses_200_application-json_data\}

##### Prompt \{#operation-prompts_list_responses_200_application-json_data_prompt\}

###### aliases \{#operation-prompts_list_responses_200_application-json_data_prompt_aliases\}

Aliases pointing to this version.

###### createdAt \{#operation-prompts_list_responses_200_application-json_data_prompt_createdat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

###### createdBy \{#operation-prompts_list_responses_200_application-json_data_prompt_createdby\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### definition \{#operation-prompts_list_responses_200_application-json_data_prompt_definition\}

Versioned prompt content.

##### PromptDefinition \{#operation-prompts_list_responses_200_application-json_data_prompt_definition_promptdefinition\}

Versioned prompt content.

###### content \{#operation-prompts_list_responses_200_application-json_data_prompt_definition_promptdefinition_content\}

Prompt template content.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### variables \{#operation-prompts_list_responses_200_application-json_data_prompt_definition_promptdefinition_variables\}

Variables used by the prompt.

##### PromptVariable \{#operation-prompts_list_responses_200_application-json_data_prompt_definition_promptdefinition_variables_promptvariable\}

###### name \{#operation-prompts_list_responses_200_application-json_data_prompt_definition_promptdefinition_variables_promptvariable_name\}

Stable object name.

###### description \{#operation-prompts_list_responses_200_application-json_data_prompt_description\}

Display description.

###### id \{#operation-prompts_list_responses_200_application-json_data_prompt_id\}

###### latestVersion \{#operation-prompts_list_responses_200_application-json_data_prompt_latestversion\}

Latest version number.

_Example:_

```
1
```

###### name \{#operation-prompts_list_responses_200_application-json_data_prompt_name\}

Stable object name.

###### notes \{#operation-prompts_list_responses_200_application-json_data_prompt_notes\}

Notes for this version.

###### sharingScope \{#operation-prompts_list_responses_200_application-json_data_prompt_sharingscope\}

###### title \{#operation-prompts_list_responses_200_application-json_data_prompt_title\}

Display title.

###### updatedAt \{#operation-prompts_list_responses_200_application-json_data_prompt_updatedat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

###### version \{#operation-prompts_list_responses_200_application-json_data_prompt_version\}

_Example:_

```
1
```

###### versionCreatedAt \{#operation-prompts_list_responses_200_application-json_data_prompt_versioncreatedat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

###### nextPageToken \{#operation-prompts_list_responses_200_application-json_nextpagetoken\}

### <b>POST</b> /v2/prompts \{#operation-prompts_create\}

_CreatePrompt_

CreatePrompt

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.prompts.create({
    name: "<value>",
    definition: {
      content: "<value>",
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

    res = mistral.beta.prompts.create(name="<value>", definition={
        "content": "<value>",
    })

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v2/prompts \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "definition": {
    "content": "ipsum eiusmod"
  },
  "name": "consequat do"
}'
```

#### Request Example \{#operation-prompts_create_request-examples\}

```json
{
  "definition": {
    "content": "ipsum eiusmod"
  },
  "name": "consequat do"
}
```

#### Request Body \{#operation-prompts_create_request\}

###### aliases \{#operation-prompts_create_request_aliases\}

Aliases pointing to this version.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### definition \{#operation-prompts_create_request_definition\}

Versioned prompt content.

##### PromptDefinition \{#operation-prompts_create_request_definition_promptdefinition\}

Versioned prompt content.

###### content \{#operation-prompts_create_request_definition_promptdefinition_content\}

Prompt template content.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### variables \{#operation-prompts_create_request_definition_promptdefinition_variables\}

Variables used by the prompt.

##### PromptVariable \{#operation-prompts_create_request_definition_promptdefinition_variables_promptvariable\}

###### name \{#operation-prompts_create_request_definition_promptdefinition_variables_promptvariable_name\}

Stable object name.

###### description \{#operation-prompts_create_request_description\}

Display description.

###### name \{#operation-prompts_create_request_name\}

Stable object name.

###### notes \{#operation-prompts_create_request_notes\}

Notes for this version.

###### sharingScope \{#operation-prompts_create_request_sharingscope\}

###### title \{#operation-prompts_create_request_title\}

Display title.

###### workspaceRelation \{#operation-prompts_create_request_workspacerelation\}

Relation a subject holds on a shared registry object.

#### Responses Examples \{#operation-prompts_create_responses-examples\}

200

```json
{}
```

#### Responses \{#operation-prompts_create_responses\}

200

Success

###### aliases \{#operation-prompts_create_responses_200_application-json_aliases\}

Aliases pointing to this version.

###### createdAt \{#operation-prompts_create_responses_200_application-json_createdat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

###### createdBy \{#operation-prompts_create_responses_200_application-json_createdby\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### definition \{#operation-prompts_create_responses_200_application-json_definition\}

Versioned prompt content.

##### PromptDefinition \{#operation-prompts_create_responses_200_application-json_definition_promptdefinition\}

Versioned prompt content.

###### content \{#operation-prompts_create_responses_200_application-json_definition_promptdefinition_content\}

Prompt template content.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### variables \{#operation-prompts_create_responses_200_application-json_definition_promptdefinition_variables\}

Variables used by the prompt.

##### PromptVariable \{#operation-prompts_create_responses_200_application-json_definition_promptdefinition_variables_promptvariable\}

###### name \{#operation-prompts_create_responses_200_application-json_definition_promptdefinition_variables_promptvariable_name\}

Stable object name.

###### description \{#operation-prompts_create_responses_200_application-json_description\}

Display description.

###### id \{#operation-prompts_create_responses_200_application-json_id\}

###### latestVersion \{#operation-prompts_create_responses_200_application-json_latestversion\}

Latest version number.

_Example:_

```
1
```

###### name \{#operation-prompts_create_responses_200_application-json_name\}

Stable object name.

###### notes \{#operation-prompts_create_responses_200_application-json_notes\}

Notes for this version.

###### sharingScope \{#operation-prompts_create_responses_200_application-json_sharingscope\}

###### title \{#operation-prompts_create_responses_200_application-json_title\}

Display title.

###### updatedAt \{#operation-prompts_create_responses_200_application-json_updatedat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

###### version \{#operation-prompts_create_responses_200_application-json_version\}

_Example:_

```
1
```

###### versionCreatedAt \{#operation-prompts_create_responses_200_application-json_versioncreatedat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

### <b>GET</b> /v2/prompts/\{prompt\_id\} \{#operation-prompts_get\}

_GetPrompt_

GetPrompt

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.prompts.get({
    promptId: "<id>",
    version: 1,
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

    res = mistral.beta.prompts.get(prompt_id="<id>", version=1)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v2/prompts/{prompt_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-prompts_get_parameters\}

###### prompt_id \{#operation-prompts_get_parameters_prompt_id\}

###### version \{#operation-prompts_get_parameters_version\}

###### alias \{#operation-prompts_get_parameters_alias\}

###### fields \{#operation-prompts_get_parameters_fields\}

#### Responses Examples \{#operation-prompts_get_responses-examples\}

200

```json
{}
```

#### Responses \{#operation-prompts_get_responses\}

200

Success

###### aliases \{#operation-prompts_get_responses_200_application-json_aliases\}

Aliases pointing to this version.

###### createdAt \{#operation-prompts_get_responses_200_application-json_createdat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

###### createdBy \{#operation-prompts_get_responses_200_application-json_createdby\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### definition \{#operation-prompts_get_responses_200_application-json_definition\}

Versioned prompt content.

##### PromptDefinition \{#operation-prompts_get_responses_200_application-json_definition_promptdefinition\}

Versioned prompt content.

###### content \{#operation-prompts_get_responses_200_application-json_definition_promptdefinition_content\}

Prompt template content.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### variables \{#operation-prompts_get_responses_200_application-json_definition_promptdefinition_variables\}

Variables used by the prompt.

##### PromptVariable \{#operation-prompts_get_responses_200_application-json_definition_promptdefinition_variables_promptvariable\}

###### name \{#operation-prompts_get_responses_200_application-json_definition_promptdefinition_variables_promptvariable_name\}

Stable object name.

###### description \{#operation-prompts_get_responses_200_application-json_description\}

Display description.

###### id \{#operation-prompts_get_responses_200_application-json_id\}

###### latestVersion \{#operation-prompts_get_responses_200_application-json_latestversion\}

Latest version number.

_Example:_

```
1
```

###### name \{#operation-prompts_get_responses_200_application-json_name\}

Stable object name.

###### notes \{#operation-prompts_get_responses_200_application-json_notes\}

Notes for this version.

###### sharingScope \{#operation-prompts_get_responses_200_application-json_sharingscope\}

###### title \{#operation-prompts_get_responses_200_application-json_title\}

Display title.

###### updatedAt \{#operation-prompts_get_responses_200_application-json_updatedat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

###### version \{#operation-prompts_get_responses_200_application-json_version\}

_Example:_

```
1
```

###### versionCreatedAt \{#operation-prompts_get_responses_200_application-json_versioncreatedat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

### <b>DELETE</b> /v2/prompts/\{prompt\_id\} \{#operation-prompts_delete\}

_DeletePrompt_

DeletePrompt

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.prompts.delete({
    promptId: "<id>",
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

    res = mistral.beta.prompts.delete(prompt_id="<id>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v2/prompts/{prompt_id} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-prompts_delete_parameters\}

###### prompt_id \{#operation-prompts_delete_parameters_prompt_id\}

#### Responses Examples \{#operation-prompts_delete_responses-examples\}

200

```json
{}
```

#### Responses \{#operation-prompts_delete_responses\}

200

Success

### <b>PATCH</b> /v2/prompts/\{prompt\_id\} \{#operation-prompts_update\}

_UpdatePrompt_

UpdatePrompt

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.prompts.updateMetadata("<id>", {});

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

    res = mistral.beta.prompts.update_metadata(prompt_id="<id>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v2/prompts/{prompt_id} \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-prompts_update_parameters\}

###### prompt_id \{#operation-prompts_update_parameters_prompt_id\}

#### Request Example \{#operation-prompts_update_request-examples\}

```json
{}
```

#### Request Body \{#operation-prompts_update_request\}

###### description \{#operation-prompts_update_request_description\}

Display description.

###### sharingScope \{#operation-prompts_update_request_sharingscope\}

###### title \{#operation-prompts_update_request_title\}

Display title.

###### workspaceRelation \{#operation-prompts_update_request_workspacerelation\}

Relation a subject holds on a shared registry object.

#### Responses Examples \{#operation-prompts_update_responses-examples\}

200

```json
{}
```

#### Responses \{#operation-prompts_update_responses\}

200

Success

###### aliases \{#operation-prompts_update_responses_200_application-json_aliases\}

Aliases pointing to this version.

###### createdAt \{#operation-prompts_update_responses_200_application-json_createdat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

###### createdBy \{#operation-prompts_update_responses_200_application-json_createdby\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### definition \{#operation-prompts_update_responses_200_application-json_definition\}

Versioned prompt content.

##### PromptDefinition \{#operation-prompts_update_responses_200_application-json_definition_promptdefinition\}

Versioned prompt content.

###### content \{#operation-prompts_update_responses_200_application-json_definition_promptdefinition_content\}

Prompt template content.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### variables \{#operation-prompts_update_responses_200_application-json_definition_promptdefinition_variables\}

Variables used by the prompt.

##### PromptVariable \{#operation-prompts_update_responses_200_application-json_definition_promptdefinition_variables_promptvariable\}

###### name \{#operation-prompts_update_responses_200_application-json_definition_promptdefinition_variables_promptvariable_name\}

Stable object name.

###### description \{#operation-prompts_update_responses_200_application-json_description\}

Display description.

###### id \{#operation-prompts_update_responses_200_application-json_id\}

###### latestVersion \{#operation-prompts_update_responses_200_application-json_latestversion\}

Latest version number.

_Example:_

```
1
```

###### name \{#operation-prompts_update_responses_200_application-json_name\}

Stable object name.

###### notes \{#operation-prompts_update_responses_200_application-json_notes\}

Notes for this version.

###### sharingScope \{#operation-prompts_update_responses_200_application-json_sharingscope\}

###### title \{#operation-prompts_update_responses_200_application-json_title\}

Display title.

###### updatedAt \{#operation-prompts_update_responses_200_application-json_updatedat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

###### version \{#operation-prompts_update_responses_200_application-json_version\}

_Example:_

```
1
```

###### versionCreatedAt \{#operation-prompts_update_responses_200_application-json_versioncreatedat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

### <b>GET</b> /v2/prompts/\{prompt\_id\}/versions \{#operation-prompts_list_versions\}

_ListPromptVersions_

ListPromptVersions

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.prompts.listVersions({
    promptId: "<id>",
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

    res = mistral.beta.prompts.list_versions(prompt_id="<id>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v2/prompts/{prompt_id}/versions \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-prompts_list_versions_parameters\}

###### prompt_id \{#operation-prompts_list_versions_parameters_prompt_id\}

#### Responses Examples \{#operation-prompts_list_versions_responses-examples\}

200

```json
{}
```

#### Responses \{#operation-prompts_list_versions_responses\}

200

Success

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-prompts_list_versions_responses_200_application-json_data\}

##### PromptVersion \{#operation-prompts_list_versions_responses_200_application-json_data_promptversion\}

###### aliases \{#operation-prompts_list_versions_responses_200_application-json_data_promptversion_aliases\}

Aliases pointing to this version.

###### createdAt \{#operation-prompts_list_versions_responses_200_application-json_data_promptversion_createdat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### definition \{#operation-prompts_list_versions_responses_200_application-json_data_promptversion_definition\}

Versioned prompt content.

##### PromptDefinition \{#operation-prompts_list_versions_responses_200_application-json_data_promptversion_definition_promptdefinition\}

Versioned prompt content.

###### content \{#operation-prompts_list_versions_responses_200_application-json_data_promptversion_definition_promptdefinition_content\}

Prompt template content.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### variables \{#operation-prompts_list_versions_responses_200_application-json_data_promptversion_definition_promptdefinition_variables\}

Variables used by the prompt.

##### PromptVariable \{#operation-prompts_list_versions_responses_200_application-json_data_promptversion_definition_promptdefinition_variables_promptvariable\}

###### name \{#operation-prompts_list_versions_responses_200_application-json_data_promptversion_definition_promptdefinition_variables_promptvariable_name\}

Stable object name.

###### notes \{#operation-prompts_list_versions_responses_200_application-json_data_promptversion_notes\}

Notes for this version.

###### version \{#operation-prompts_list_versions_responses_200_application-json_data_promptversion_version\}

_Example:_

```
1
```

### <b>POST</b> /v2/prompts/\{prompt\_id\}/versions \{#operation-prompts_create_version\}

_CreatePromptVersion_

CreatePromptVersion

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.prompts.createVersion("<id>", {
    definition: {
      content: "<value>",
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

    res = mistral.beta.prompts.create_version(prompt_id="<id>", definition={
        "content": "<value>",
    })

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v2/prompts/{prompt_id}/versions \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "definition": {
    "content": "ipsum eiusmod"
  }
}'
```

#### Parameters \{#operation-prompts_create_version_parameters\}

###### prompt_id \{#operation-prompts_create_version_parameters_prompt_id\}

#### Request Example \{#operation-prompts_create_version_request-examples\}

```json
{
  "definition": {
    "content": "ipsum eiusmod"
  }
}
```

#### Request Body \{#operation-prompts_create_version_request\}

###### aliases \{#operation-prompts_create_version_request_aliases\}

Aliases pointing to this version.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### definition \{#operation-prompts_create_version_request_definition\}

Versioned prompt content.

##### PromptDefinition \{#operation-prompts_create_version_request_definition_promptdefinition\}

Versioned prompt content.

###### content \{#operation-prompts_create_version_request_definition_promptdefinition_content\}

Prompt template content.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### variables \{#operation-prompts_create_version_request_definition_promptdefinition_variables\}

Variables used by the prompt.

##### PromptVariable \{#operation-prompts_create_version_request_definition_promptdefinition_variables_promptvariable\}

###### name \{#operation-prompts_create_version_request_definition_promptdefinition_variables_promptvariable_name\}

Stable object name.

###### notes \{#operation-prompts_create_version_request_notes\}

Notes for this version.

#### Responses Examples \{#operation-prompts_create_version_responses-examples\}

200

```json
{}
```

#### Responses \{#operation-prompts_create_version_responses\}

200

Success

###### deduplicated \{#operation-prompts_create_version_responses_200_application-json_deduplicated\}

_Example:_

```
false
```

###### version \{#operation-prompts_create_version_responses_200_application-json_version\}

_Example:_

```
1
```

### <b>GET</b> /v2/prompts/\{prompt\_id\}/versions/\{version\} \{#operation-prompts_get_version\}

_GetPromptVersion_

GetPromptVersion

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.prompts.getVersion({
    promptId: "<id>",
    version: 1,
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

    res = mistral.beta.prompts.get_version(prompt_id="<id>", version=1)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v2/prompts/{prompt_id}/versions/{version} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-prompts_get_version_parameters\}

###### prompt_id \{#operation-prompts_get_version_parameters_prompt_id\}

###### version \{#operation-prompts_get_version_parameters_version\}

###### fields \{#operation-prompts_get_version_parameters_fields\}

#### Responses Examples \{#operation-prompts_get_version_responses-examples\}

200

```json
{}
```

#### Responses \{#operation-prompts_get_version_responses\}

200

Success

###### aliases \{#operation-prompts_get_version_responses_200_application-json_aliases\}

Aliases pointing to this version.

###### createdAt \{#operation-prompts_get_version_responses_200_application-json_createdat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

###### createdBy \{#operation-prompts_get_version_responses_200_application-json_createdby\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### definition \{#operation-prompts_get_version_responses_200_application-json_definition\}

Versioned prompt content.

##### PromptDefinition \{#operation-prompts_get_version_responses_200_application-json_definition_promptdefinition\}

Versioned prompt content.

###### content \{#operation-prompts_get_version_responses_200_application-json_definition_promptdefinition_content\}

Prompt template content.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### variables \{#operation-prompts_get_version_responses_200_application-json_definition_promptdefinition_variables\}

Variables used by the prompt.

##### PromptVariable \{#operation-prompts_get_version_responses_200_application-json_definition_promptdefinition_variables_promptvariable\}

###### name \{#operation-prompts_get_version_responses_200_application-json_definition_promptdefinition_variables_promptvariable_name\}

Stable object name.

###### description \{#operation-prompts_get_version_responses_200_application-json_description\}

Display description.

###### id \{#operation-prompts_get_version_responses_200_application-json_id\}

###### latestVersion \{#operation-prompts_get_version_responses_200_application-json_latestversion\}

Latest version number.

_Example:_

```
1
```

###### name \{#operation-prompts_get_version_responses_200_application-json_name\}

Stable object name.

###### notes \{#operation-prompts_get_version_responses_200_application-json_notes\}

Notes for this version.

###### sharingScope \{#operation-prompts_get_version_responses_200_application-json_sharingscope\}

###### title \{#operation-prompts_get_version_responses_200_application-json_title\}

Display title.

###### updatedAt \{#operation-prompts_get_version_responses_200_application-json_updatedat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

###### version \{#operation-prompts_get_version_responses_200_application-json_version\}

_Example:_

```
1
```

###### versionCreatedAt \{#operation-prompts_get_version_responses_200_application-json_versioncreatedat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

### <b>PATCH</b> /v2/prompts/\{prompt\_id\}/versions/\{version\} \{#operation-prompts_update_version_metadata\}

_UpdatePromptVersionMetadata_

UpdatePromptVersionMetadata

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.prompts.updateVersionMetadata("<id>", 1, {});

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

    res = mistral.beta.prompts.update_version_metadata(prompt_id="<id>", version=1)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v2/prompts/{prompt_id}/versions/{version} \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-prompts_update_version_metadata_parameters\}

###### prompt_id \{#operation-prompts_update_version_metadata_parameters_prompt_id\}

###### version \{#operation-prompts_update_version_metadata_parameters_version\}

#### Request Example \{#operation-prompts_update_version_metadata_request-examples\}

```json
{}
```

#### Request Body \{#operation-prompts_update_version_metadata_request\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### aliases \{#operation-prompts_update_version_metadata_request_aliases\}

Presence wrapper for a set of alias labels on update RPCs. As a message field it carries presence, so callers can distinguish "leave aliases unchanged" (field omitted) from "clear all aliases" (field set, empty ``values``).

##### AliasList \{#operation-prompts_update_version_metadata_request_aliases_aliaslist\}

Presence wrapper for a set of alias labels on update RPCs. As a message field it carries presence, so callers can distinguish "leave aliases unchanged" (field omitted) from "clear all aliases" (field set, empty ``values``).

###### values \{#operation-prompts_update_version_metadata_request_aliases_aliaslist_values\}

###### notes \{#operation-prompts_update_version_metadata_request_notes\}

Notes for this version.

#### Responses Examples \{#operation-prompts_update_version_metadata_responses-examples\}

200

```json
{}
```

#### Responses \{#operation-prompts_update_version_metadata_responses\}

200

Success

###### aliases \{#operation-prompts_update_version_metadata_responses_200_application-json_aliases\}

Aliases pointing to this version.

###### createdAt \{#operation-prompts_update_version_metadata_responses_200_application-json_createdat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

###### createdBy \{#operation-prompts_update_version_metadata_responses_200_application-json_createdby\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### definition \{#operation-prompts_update_version_metadata_responses_200_application-json_definition\}

Versioned prompt content.

##### PromptDefinition \{#operation-prompts_update_version_metadata_responses_200_application-json_definition_promptdefinition\}

Versioned prompt content.

###### content \{#operation-prompts_update_version_metadata_responses_200_application-json_definition_promptdefinition_content\}

Prompt template content.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### variables \{#operation-prompts_update_version_metadata_responses_200_application-json_definition_promptdefinition_variables\}

Variables used by the prompt.

##### PromptVariable \{#operation-prompts_update_version_metadata_responses_200_application-json_definition_promptdefinition_variables_promptvariable\}

###### name \{#operation-prompts_update_version_metadata_responses_200_application-json_definition_promptdefinition_variables_promptvariable_name\}

Stable object name.

###### description \{#operation-prompts_update_version_metadata_responses_200_application-json_description\}

Display description.

###### id \{#operation-prompts_update_version_metadata_responses_200_application-json_id\}

###### latestVersion \{#operation-prompts_update_version_metadata_responses_200_application-json_latestversion\}

Latest version number.

_Example:_

```
1
```

###### name \{#operation-prompts_update_version_metadata_responses_200_application-json_name\}

Stable object name.

###### notes \{#operation-prompts_update_version_metadata_responses_200_application-json_notes\}

Notes for this version.

###### sharingScope \{#operation-prompts_update_version_metadata_responses_200_application-json_sharingscope\}

###### title \{#operation-prompts_update_version_metadata_responses_200_application-json_title\}

Display title.

###### updatedAt \{#operation-prompts_update_version_metadata_responses_200_application-json_updatedat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

###### version \{#operation-prompts_update_version_metadata_responses_200_application-json_version\}

_Example:_

```
1
```

###### versionCreatedAt \{#operation-prompts_update_version_metadata_responses_200_application-json_versioncreatedat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```
