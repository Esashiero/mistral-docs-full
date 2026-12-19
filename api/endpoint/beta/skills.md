# Beta Skills

Source: /api/endpoint/beta/skills

> (beta) Skills API.

## Beta Skills Endpoints

(beta) Skills API.

### <b>GET</b> /v2/skills \{#operation-skills_list\}

_ListSkills_

ListSkills

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.skills.list();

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

    res = mistral.beta.skills.list()

    while res is not None:
        # Handle items

        res = res.next()

```

cURL

```curl
curl https://api.mistral.ai/v2/skills \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-skills_list_parameters\}

###### pageSize \{#operation-skills_list_parameters_pagesize\}

###### pageToken \{#operation-skills_list_parameters_pagetoken\}

###### alias \{#operation-skills_list_parameters_alias\}

###### fields \{#operation-skills_list_parameters_fields\}

Projection over each listed Skill. definition.description is the only definition path a list accepts; body and assets are read one skill at a time with GetSkill.

###### sort.field \{#operation-skills_list_parameters_sort.field\}

Defaults to created_at when omitted.

###### sort.direction \{#operation-skills_list_parameters_sort.direction\}

Defaults to descending for timestamp fields and ascending for text fields.

###### sort_by \{#operation-skills_list_parameters_sort_by\}

REST-friendly alias for sort.field. Supported values: created_at, last_modified_at, name, title.

###### sort_direction \{#operation-skills_list_parameters_sort_direction\}

REST-friendly alias for sort.direction. Supported values: asc, desc.

#### Responses Examples \{#operation-skills_list_responses-examples\}

200

```json
{}
```

#### Responses \{#operation-skills_list_responses\}

200

Success

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-skills_list_responses_200_application-json_data\}

##### Skill \{#operation-skills_list_responses_200_application-json_data_skill\}

###### aliases \{#operation-skills_list_responses_200_application-json_data_skill_aliases\}

Aliases pointing to this version.

###### createdAt \{#operation-skills_list_responses_200_application-json_data_skill_createdat\}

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

###### definition \{#operation-skills_list_responses_200_application-json_data_skill_definition\}

Versioned skill content.

##### SkillDefinition \{#operation-skills_list_responses_200_application-json_data_skill_definition_skilldefinition\}

Versioned skill content.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### assets \{#operation-skills_list_responses_200_application-json_data_skill_definition_skilldefinition_assets\}

Additional files available to the skill.

##### raw\_content \{#operation-skills_list_responses_200_application-json_data_skill_definition_skilldefinition_assets_raw_content\}

###### isExecutable \{#operation-skills_list_responses_200_application-json_data_skill_definition_skilldefinition_assets_raw_content_isexecutable\}

###### rawContent \{#operation-skills_list_responses_200_application-json_data_skill_definition_skilldefinition_assets_raw_content_rawcontent\}

##### text\_content \{#operation-skills_list_responses_200_application-json_data_skill_definition_skilldefinition_assets_text_content\}

###### isExecutable \{#operation-skills_list_responses_200_application-json_data_skill_definition_skilldefinition_assets_text_content_isexecutable\}

###### textContent \{#operation-skills_list_responses_200_application-json_data_skill_definition_skilldefinition_assets_text_content_textcontent\}

###### body \{#operation-skills_list_responses_200_application-json_data_skill_definition_skilldefinition_body\}

Skill body content.

###### description \{#operation-skills_list_responses_200_application-json_data_skill_definition_skilldefinition_description\}

Model-facing trigger and usage description.

###### id \{#operation-skills_list_responses_200_application-json_data_skill_id\}

###### latestVersion \{#operation-skills_list_responses_200_application-json_data_skill_latestversion\}

Latest version number.

_Example:_

```
1
```

###### name \{#operation-skills_list_responses_200_application-json_data_skill_name\}

Stable object name.

###### notes \{#operation-skills_list_responses_200_application-json_data_skill_notes\}

Notes for this version.

###### sharingScope \{#operation-skills_list_responses_200_application-json_data_skill_sharingscope\}

###### updatedAt \{#operation-skills_list_responses_200_application-json_data_skill_updatedat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

###### version \{#operation-skills_list_responses_200_application-json_data_skill_version\}

_Example:_

```
1
```

###### nextPageToken \{#operation-skills_list_responses_200_application-json_nextpagetoken\}

### <b>POST</b> /v2/skills \{#operation-skills_create\}

_CreateSkill_

CreateSkill

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.skills.create({
    name: "<value>",
    definition: {},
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

    res = mistral.beta.skills.create(name="<value>", definition={})

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v2/skills \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "definition": {},
  "name": "ipsum eiusmod"
}'
```

#### Request Example \{#operation-skills_create_request-examples\}

```json
{
  "definition": {},
  "name": "ipsum eiusmod"
}
```

#### Request Body \{#operation-skills_create_request\}

###### aliases \{#operation-skills_create_request_aliases\}

Aliases pointing to this version.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### definition \{#operation-skills_create_request_definition\}

Versioned skill content.

##### SkillDefinition \{#operation-skills_create_request_definition_skilldefinition\}

Versioned skill content.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### assets \{#operation-skills_create_request_definition_skilldefinition_assets\}

Additional files available to the skill.

##### raw\_content \{#operation-skills_create_request_definition_skilldefinition_assets_raw_content\}

###### isExecutable \{#operation-skills_create_request_definition_skilldefinition_assets_raw_content_isexecutable\}

###### rawContent \{#operation-skills_create_request_definition_skilldefinition_assets_raw_content_rawcontent\}

##### text\_content \{#operation-skills_create_request_definition_skilldefinition_assets_text_content\}

###### isExecutable \{#operation-skills_create_request_definition_skilldefinition_assets_text_content_isexecutable\}

###### textContent \{#operation-skills_create_request_definition_skilldefinition_assets_text_content_textcontent\}

###### body \{#operation-skills_create_request_definition_skilldefinition_body\}

Skill body content.

###### description \{#operation-skills_create_request_definition_skilldefinition_description\}

Model-facing trigger and usage description.

###### name \{#operation-skills_create_request_name\}

Stable object name.

###### notes \{#operation-skills_create_request_notes\}

Notes for this version.

###### sharingScope \{#operation-skills_create_request_sharingscope\}

###### workspaceRelation \{#operation-skills_create_request_workspacerelation\}

Relation a subject holds on a shared registry object.

#### Responses Examples \{#operation-skills_create_responses-examples\}

200

```json
{}
```

#### Responses \{#operation-skills_create_responses\}

200

Success

###### aliases \{#operation-skills_create_responses_200_application-json_aliases\}

Aliases pointing to this version.

###### createdAt \{#operation-skills_create_responses_200_application-json_createdat\}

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

###### definition \{#operation-skills_create_responses_200_application-json_definition\}

Versioned skill content.

##### SkillDefinition \{#operation-skills_create_responses_200_application-json_definition_skilldefinition\}

Versioned skill content.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### assets \{#operation-skills_create_responses_200_application-json_definition_skilldefinition_assets\}

Additional files available to the skill.

##### raw\_content \{#operation-skills_create_responses_200_application-json_definition_skilldefinition_assets_raw_content\}

###### isExecutable \{#operation-skills_create_responses_200_application-json_definition_skilldefinition_assets_raw_content_isexecutable\}

###### rawContent \{#operation-skills_create_responses_200_application-json_definition_skilldefinition_assets_raw_content_rawcontent\}

##### text\_content \{#operation-skills_create_responses_200_application-json_definition_skilldefinition_assets_text_content\}

###### isExecutable \{#operation-skills_create_responses_200_application-json_definition_skilldefinition_assets_text_content_isexecutable\}

###### textContent \{#operation-skills_create_responses_200_application-json_definition_skilldefinition_assets_text_content_textcontent\}

###### body \{#operation-skills_create_responses_200_application-json_definition_skilldefinition_body\}

Skill body content.

###### description \{#operation-skills_create_responses_200_application-json_definition_skilldefinition_description\}

Model-facing trigger and usage description.

###### id \{#operation-skills_create_responses_200_application-json_id\}

###### latestVersion \{#operation-skills_create_responses_200_application-json_latestversion\}

Latest version number.

_Example:_

```
1
```

###### name \{#operation-skills_create_responses_200_application-json_name\}

Stable object name.

###### notes \{#operation-skills_create_responses_200_application-json_notes\}

Notes for this version.

###### sharingScope \{#operation-skills_create_responses_200_application-json_sharingscope\}

###### updatedAt \{#operation-skills_create_responses_200_application-json_updatedat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

###### version \{#operation-skills_create_responses_200_application-json_version\}

_Example:_

```
1
```

### <b>GET</b> /v2/skills/\{skill\_id\} \{#operation-skills_get\}

_GetSkill_

GetSkill

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.skills.get({
    skillId: "<id>",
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

    res = mistral.beta.skills.get(skill_id="<id>", version=1)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v2/skills/{skill_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-skills_get_parameters\}

###### skill_id \{#operation-skills_get_parameters_skill_id\}

###### version \{#operation-skills_get_parameters_version\}

###### alias \{#operation-skills_get_parameters_alias\}

###### fields \{#operation-skills_get_parameters_fields\}

#### Responses Examples \{#operation-skills_get_responses-examples\}

200

```json
{}
```

#### Responses \{#operation-skills_get_responses\}

200

Success

###### aliases \{#operation-skills_get_responses_200_application-json_aliases\}

Aliases pointing to this version.

###### createdAt \{#operation-skills_get_responses_200_application-json_createdat\}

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

###### definition \{#operation-skills_get_responses_200_application-json_definition\}

Versioned skill content.

##### SkillDefinition \{#operation-skills_get_responses_200_application-json_definition_skilldefinition\}

Versioned skill content.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### assets \{#operation-skills_get_responses_200_application-json_definition_skilldefinition_assets\}

Additional files available to the skill.

##### raw\_content \{#operation-skills_get_responses_200_application-json_definition_skilldefinition_assets_raw_content\}

###### isExecutable \{#operation-skills_get_responses_200_application-json_definition_skilldefinition_assets_raw_content_isexecutable\}

###### rawContent \{#operation-skills_get_responses_200_application-json_definition_skilldefinition_assets_raw_content_rawcontent\}

##### text\_content \{#operation-skills_get_responses_200_application-json_definition_skilldefinition_assets_text_content\}

###### isExecutable \{#operation-skills_get_responses_200_application-json_definition_skilldefinition_assets_text_content_isexecutable\}

###### textContent \{#operation-skills_get_responses_200_application-json_definition_skilldefinition_assets_text_content_textcontent\}

###### body \{#operation-skills_get_responses_200_application-json_definition_skilldefinition_body\}

Skill body content.

###### description \{#operation-skills_get_responses_200_application-json_definition_skilldefinition_description\}

Model-facing trigger and usage description.

###### id \{#operation-skills_get_responses_200_application-json_id\}

###### latestVersion \{#operation-skills_get_responses_200_application-json_latestversion\}

Latest version number.

_Example:_

```
1
```

###### name \{#operation-skills_get_responses_200_application-json_name\}

Stable object name.

###### notes \{#operation-skills_get_responses_200_application-json_notes\}

Notes for this version.

###### sharingScope \{#operation-skills_get_responses_200_application-json_sharingscope\}

###### updatedAt \{#operation-skills_get_responses_200_application-json_updatedat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

###### version \{#operation-skills_get_responses_200_application-json_version\}

_Example:_

```
1
```

### <b>DELETE</b> /v2/skills/\{skill\_id\} \{#operation-skills_delete\}

_DeleteSkill_

DeleteSkill

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.skills.delete({
    skillId: "<id>",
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

    res = mistral.beta.skills.delete(skill_id="<id>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v2/skills/{skill_id} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-skills_delete_parameters\}

###### skill_id \{#operation-skills_delete_parameters_skill_id\}

#### Responses Examples \{#operation-skills_delete_responses-examples\}

200

```json
{}
```

#### Responses \{#operation-skills_delete_responses\}

200

Success

### <b>PATCH</b> /v2/skills/\{skill\_id\} \{#operation-skills_update\}

_UpdateSkill_

UpdateSkill

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.skills.updateMetadata("<id>", {});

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

    res = mistral.beta.skills.update_metadata(skill_id="<id>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v2/skills/{skill_id} \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-skills_update_parameters\}

###### skill_id \{#operation-skills_update_parameters_skill_id\}

#### Request Example \{#operation-skills_update_request-examples\}

```json
{}
```

#### Request Body \{#operation-skills_update_request\}

###### sharingScope \{#operation-skills_update_request_sharingscope\}

###### workspaceRelation \{#operation-skills_update_request_workspacerelation\}

Relation a subject holds on a shared registry object.

#### Responses Examples \{#operation-skills_update_responses-examples\}

200

```json
{}
```

#### Responses \{#operation-skills_update_responses\}

200

Success

###### aliases \{#operation-skills_update_responses_200_application-json_aliases\}

Aliases pointing to this version.

###### createdAt \{#operation-skills_update_responses_200_application-json_createdat\}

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

###### definition \{#operation-skills_update_responses_200_application-json_definition\}

Versioned skill content.

##### SkillDefinition \{#operation-skills_update_responses_200_application-json_definition_skilldefinition\}

Versioned skill content.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### assets \{#operation-skills_update_responses_200_application-json_definition_skilldefinition_assets\}

Additional files available to the skill.

##### raw\_content \{#operation-skills_update_responses_200_application-json_definition_skilldefinition_assets_raw_content\}

###### isExecutable \{#operation-skills_update_responses_200_application-json_definition_skilldefinition_assets_raw_content_isexecutable\}

###### rawContent \{#operation-skills_update_responses_200_application-json_definition_skilldefinition_assets_raw_content_rawcontent\}

##### text\_content \{#operation-skills_update_responses_200_application-json_definition_skilldefinition_assets_text_content\}

###### isExecutable \{#operation-skills_update_responses_200_application-json_definition_skilldefinition_assets_text_content_isexecutable\}

###### textContent \{#operation-skills_update_responses_200_application-json_definition_skilldefinition_assets_text_content_textcontent\}

###### body \{#operation-skills_update_responses_200_application-json_definition_skilldefinition_body\}

Skill body content.

###### description \{#operation-skills_update_responses_200_application-json_definition_skilldefinition_description\}

Model-facing trigger and usage description.

###### id \{#operation-skills_update_responses_200_application-json_id\}

###### latestVersion \{#operation-skills_update_responses_200_application-json_latestversion\}

Latest version number.

_Example:_

```
1
```

###### name \{#operation-skills_update_responses_200_application-json_name\}

Stable object name.

###### notes \{#operation-skills_update_responses_200_application-json_notes\}

Notes for this version.

###### sharingScope \{#operation-skills_update_responses_200_application-json_sharingscope\}

###### updatedAt \{#operation-skills_update_responses_200_application-json_updatedat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

###### version \{#operation-skills_update_responses_200_application-json_version\}

_Example:_

```
1
```

### <b>GET</b> /v2/skills/\{skill\_id\}/versions \{#operation-skills_list_versions\}

_ListSkillVersions_

ListSkillVersions

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.skills.listVersions({
    skillId: "<id>",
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

    res = mistral.beta.skills.list_versions(skill_id="<id>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v2/skills/{skill_id}/versions \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-skills_list_versions_parameters\}

###### skill_id \{#operation-skills_list_versions_parameters_skill_id\}

#### Responses Examples \{#operation-skills_list_versions_responses-examples\}

200

```json
{}
```

#### Responses \{#operation-skills_list_versions_responses\}

200

Success

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-skills_list_versions_responses_200_application-json_data\}

##### SkillVersion \{#operation-skills_list_versions_responses_200_application-json_data_skillversion\}

###### aliases \{#operation-skills_list_versions_responses_200_application-json_data_skillversion_aliases\}

Aliases pointing to this version.

###### createdAt \{#operation-skills_list_versions_responses_200_application-json_data_skillversion_createdat\}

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

###### definition \{#operation-skills_list_versions_responses_200_application-json_data_skillversion_definition\}

Versioned skill content.

##### SkillDefinition \{#operation-skills_list_versions_responses_200_application-json_data_skillversion_definition_skilldefinition\}

Versioned skill content.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### assets \{#operation-skills_list_versions_responses_200_application-json_data_skillversion_definition_skilldefinition_assets\}

Additional files available to the skill.

##### raw\_content \{#operation-skills_list_versions_responses_200_application-json_data_skillversion_definition_skilldefinition_assets_raw_content\}

###### isExecutable \{#operation-skills_list_versions_responses_200_application-json_data_skillversion_definition_skilldefinition_assets_raw_content_isexecutable\}

###### rawContent \{#operation-skills_list_versions_responses_200_application-json_data_skillversion_definition_skilldefinition_assets_raw_content_rawcontent\}

##### text\_content \{#operation-skills_list_versions_responses_200_application-json_data_skillversion_definition_skilldefinition_assets_text_content\}

###### isExecutable \{#operation-skills_list_versions_responses_200_application-json_data_skillversion_definition_skilldefinition_assets_text_content_isexecutable\}

###### textContent \{#operation-skills_list_versions_responses_200_application-json_data_skillversion_definition_skilldefinition_assets_text_content_textcontent\}

###### body \{#operation-skills_list_versions_responses_200_application-json_data_skillversion_definition_skilldefinition_body\}

Skill body content.

###### description \{#operation-skills_list_versions_responses_200_application-json_data_skillversion_definition_skilldefinition_description\}

Model-facing trigger and usage description.

###### notes \{#operation-skills_list_versions_responses_200_application-json_data_skillversion_notes\}

Notes for this version.

###### version \{#operation-skills_list_versions_responses_200_application-json_data_skillversion_version\}

_Example:_

```
1
```

### <b>POST</b> /v2/skills/\{skill\_id\}/versions \{#operation-skills_create_version\}

_CreateSkillVersion_

CreateSkillVersion

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.skills.createVersion("<id>", {
    definition: {},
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

    res = mistral.beta.skills.create_version(skill_id="<id>", definition={})

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v2/skills/{skill_id}/versions \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "definition": {}
}'
```

#### Parameters \{#operation-skills_create_version_parameters\}

###### skill_id \{#operation-skills_create_version_parameters_skill_id\}

#### Request Example \{#operation-skills_create_version_request-examples\}

```json
{
  "definition": {}
}
```

#### Request Body \{#operation-skills_create_version_request\}

###### aliases \{#operation-skills_create_version_request_aliases\}

Aliases pointing to this version.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### definition \{#operation-skills_create_version_request_definition\}

Versioned skill content.

##### SkillDefinition \{#operation-skills_create_version_request_definition_skilldefinition\}

Versioned skill content.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### assets \{#operation-skills_create_version_request_definition_skilldefinition_assets\}

Additional files available to the skill.

##### raw\_content \{#operation-skills_create_version_request_definition_skilldefinition_assets_raw_content\}

###### isExecutable \{#operation-skills_create_version_request_definition_skilldefinition_assets_raw_content_isexecutable\}

###### rawContent \{#operation-skills_create_version_request_definition_skilldefinition_assets_raw_content_rawcontent\}

##### text\_content \{#operation-skills_create_version_request_definition_skilldefinition_assets_text_content\}

###### isExecutable \{#operation-skills_create_version_request_definition_skilldefinition_assets_text_content_isexecutable\}

###### textContent \{#operation-skills_create_version_request_definition_skilldefinition_assets_text_content_textcontent\}

###### body \{#operation-skills_create_version_request_definition_skilldefinition_body\}

Skill body content.

###### description \{#operation-skills_create_version_request_definition_skilldefinition_description\}

Model-facing trigger and usage description.

###### notes \{#operation-skills_create_version_request_notes\}

Notes for this version.

#### Responses Examples \{#operation-skills_create_version_responses-examples\}

200

```json
{}
```

#### Responses \{#operation-skills_create_version_responses\}

200

Success

###### deduplicated \{#operation-skills_create_version_responses_200_application-json_deduplicated\}

_Example:_

```
false
```

###### version \{#operation-skills_create_version_responses_200_application-json_version\}

_Example:_

```
1
```

### <b>GET</b> /v2/skills/\{skill\_id\}/versions/\{version\} \{#operation-skills_get_version\}

_GetSkillVersion_

GetSkillVersion

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.skills.getVersion({
    skillId: "<id>",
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

    res = mistral.beta.skills.get_version(skill_id="<id>", version=1)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v2/skills/{skill_id}/versions/{version} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-skills_get_version_parameters\}

###### skill_id \{#operation-skills_get_version_parameters_skill_id\}

###### version \{#operation-skills_get_version_parameters_version\}

###### fields \{#operation-skills_get_version_parameters_fields\}

#### Responses Examples \{#operation-skills_get_version_responses-examples\}

200

```json
{}
```

#### Responses \{#operation-skills_get_version_responses\}

200

Success

###### aliases \{#operation-skills_get_version_responses_200_application-json_aliases\}

Aliases pointing to this version.

###### createdAt \{#operation-skills_get_version_responses_200_application-json_createdat\}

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

###### definition \{#operation-skills_get_version_responses_200_application-json_definition\}

Versioned skill content.

##### SkillDefinition \{#operation-skills_get_version_responses_200_application-json_definition_skilldefinition\}

Versioned skill content.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### assets \{#operation-skills_get_version_responses_200_application-json_definition_skilldefinition_assets\}

Additional files available to the skill.

##### raw\_content \{#operation-skills_get_version_responses_200_application-json_definition_skilldefinition_assets_raw_content\}

###### isExecutable \{#operation-skills_get_version_responses_200_application-json_definition_skilldefinition_assets_raw_content_isexecutable\}

###### rawContent \{#operation-skills_get_version_responses_200_application-json_definition_skilldefinition_assets_raw_content_rawcontent\}

##### text\_content \{#operation-skills_get_version_responses_200_application-json_definition_skilldefinition_assets_text_content\}

###### isExecutable \{#operation-skills_get_version_responses_200_application-json_definition_skilldefinition_assets_text_content_isexecutable\}

###### textContent \{#operation-skills_get_version_responses_200_application-json_definition_skilldefinition_assets_text_content_textcontent\}

###### body \{#operation-skills_get_version_responses_200_application-json_definition_skilldefinition_body\}

Skill body content.

###### description \{#operation-skills_get_version_responses_200_application-json_definition_skilldefinition_description\}

Model-facing trigger and usage description.

###### id \{#operation-skills_get_version_responses_200_application-json_id\}

###### latestVersion \{#operation-skills_get_version_responses_200_application-json_latestversion\}

Latest version number.

_Example:_

```
1
```

###### name \{#operation-skills_get_version_responses_200_application-json_name\}

Stable object name.

###### notes \{#operation-skills_get_version_responses_200_application-json_notes\}

Notes for this version.

###### sharingScope \{#operation-skills_get_version_responses_200_application-json_sharingscope\}

###### updatedAt \{#operation-skills_get_version_responses_200_application-json_updatedat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

###### version \{#operation-skills_get_version_responses_200_application-json_version\}

_Example:_

```
1
```

### <b>PATCH</b> /v2/skills/\{skill\_id\}/versions/\{version\} \{#operation-skills_update_version_metadata\}

_UpdateSkillVersionMetadata_

UpdateSkillVersionMetadata

TypeScript

```typescript
import { Mistral } from "@mistralai/mistralai";

const mistral = new Mistral({
  apiKey: "MISTRAL_API_KEY",
});

async function run() {
  const result = await mistral.beta.skills.updateVersionMetadata("<id>", 1, {});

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

    res = mistral.beta.skills.update_version_metadata(skill_id="<id>", version=1)

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v2/skills/{skill_id}/versions/{version} \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Parameters \{#operation-skills_update_version_metadata_parameters\}

###### skill_id \{#operation-skills_update_version_metadata_parameters_skill_id\}

###### version \{#operation-skills_update_version_metadata_parameters_version\}

#### Request Example \{#operation-skills_update_version_metadata_request-examples\}

```json
{}
```

#### Request Body \{#operation-skills_update_version_metadata_request\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### aliases \{#operation-skills_update_version_metadata_request_aliases\}

Presence wrapper for a set of alias labels on update RPCs. As a message field it carries presence, so callers can distinguish "leave aliases unchanged" (field omitted) from "clear all aliases" (field set, empty ``values``).

##### AliasList \{#operation-skills_update_version_metadata_request_aliases_aliaslist\}

Presence wrapper for a set of alias labels on update RPCs. As a message field it carries presence, so callers can distinguish "leave aliases unchanged" (field omitted) from "clear all aliases" (field set, empty ``values``).

###### values \{#operation-skills_update_version_metadata_request_aliases_aliaslist_values\}

###### notes \{#operation-skills_update_version_metadata_request_notes\}

Notes for this version.

#### Responses Examples \{#operation-skills_update_version_metadata_responses-examples\}

200

```json
{}
```

#### Responses \{#operation-skills_update_version_metadata_responses\}

200

Success

###### aliases \{#operation-skills_update_version_metadata_responses_200_application-json_aliases\}

Aliases pointing to this version.

###### createdAt \{#operation-skills_update_version_metadata_responses_200_application-json_createdat\}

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

###### definition \{#operation-skills_update_version_metadata_responses_200_application-json_definition\}

Versioned skill content.

##### SkillDefinition \{#operation-skills_update_version_metadata_responses_200_application-json_definition_skilldefinition\}

Versioned skill content.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### assets \{#operation-skills_update_version_metadata_responses_200_application-json_definition_skilldefinition_assets\}

Additional files available to the skill.

##### raw\_content \{#operation-skills_update_version_metadata_responses_200_application-json_definition_skilldefinition_assets_raw_content\}

###### isExecutable \{#operation-skills_update_version_metadata_responses_200_application-json_definition_skilldefinition_assets_raw_content_isexecutable\}

###### rawContent \{#operation-skills_update_version_metadata_responses_200_application-json_definition_skilldefinition_assets_raw_content_rawcontent\}

##### text\_content \{#operation-skills_update_version_metadata_responses_200_application-json_definition_skilldefinition_assets_text_content\}

###### isExecutable \{#operation-skills_update_version_metadata_responses_200_application-json_definition_skilldefinition_assets_text_content_isexecutable\}

###### textContent \{#operation-skills_update_version_metadata_responses_200_application-json_definition_skilldefinition_assets_text_content_textcontent\}

###### body \{#operation-skills_update_version_metadata_responses_200_application-json_definition_skilldefinition_body\}

Skill body content.

###### description \{#operation-skills_update_version_metadata_responses_200_application-json_definition_skilldefinition_description\}

Model-facing trigger and usage description.

###### id \{#operation-skills_update_version_metadata_responses_200_application-json_id\}

###### latestVersion \{#operation-skills_update_version_metadata_responses_200_application-json_latestversion\}

Latest version number.

_Example:_

```
1
```

###### name \{#operation-skills_update_version_metadata_responses_200_application-json_name\}

Stable object name.

###### notes \{#operation-skills_update_version_metadata_responses_200_application-json_notes\}

Notes for this version.

###### sharingScope \{#operation-skills_update_version_metadata_responses_200_application-json_sharingscope\}

###### updatedAt \{#operation-skills_update_version_metadata_responses_200_application-json_updatedat\}

RFC 3339 timestamp.

_Examples:_

```
1s
```

```
1.000340012s
```

###### version \{#operation-skills_update_version_metadata_responses_200_application-json_version\}

_Example:_

```
1
```
