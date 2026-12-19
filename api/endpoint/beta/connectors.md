# Beta Connectors Endpoints

(beta) Connectors API - manage your connectors

### Examples

Real world code examples

_List all connectors._

**GET** /v1/connectors

---

List all your custom connectors with keyset pagination and filters.

### Parameters

application/json

##### query\_filters

[ConnectorsQueryFilters](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_list_v1_parameters_query_filters_connectorsqueryfilters)

##### cursor

string|null

##### page\_size

integer

200

Successful Response

##### items

\*array<[MCPConnector](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_list_v1_responses_200_application-json_items_mcpconnector)
|[HTTPConnector](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_list_v1_responses_200_application-json_items_httpconnector)
\>

##### pagination

\*[PaginationResponse](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_list_v1_responses_200_application-json_pagination_paginationresponse)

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
      const result = await mistral.beta.connectors.list({});

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.connectors.list({});

      console.log(result);
    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.connectors.list(page_size=100)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.connectors.list(page_size=100)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/connectors \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/connectors \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "items": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "description": "My resource description.",\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "modified_at": "2025-12-17T10:41:03.469341Z",\
          "name": "My resource",\
          "owner_type": "user",\
          "private_tool_execution": false,\
          "protocol": "occaecat dolor sit",\
          "supports_mcp": false,\
          "visibility": "shared_global"\
        }\
      ],
      "pagination": {
        "page_size": "1000"
      }
    }

    {
      "items": [\
        {\
          "created_at": "2025-12-17T10:25:07.818693Z",\
          "description": "My resource description.",\
          "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "modified_at": "2025-12-17T10:41:03.469341Z",\
          "name": "My resource",\
          "owner_type": "user",\
          "private_tool_execution": false,\
          "protocol": "occaecat dolor sit",\
          "supports_mcp": false,\
          "visibility": "shared_global"\
        }\
      ],
      "pagination": {
        "page_size": "1000"
      }
    }

_Create a new connector._

**POST** /v1/connectors

---

Create a new MCP or HTTP connector. You can customize its visibility, URL, and auth type.

### Request Body

application/json

[CreateConnectorRequest](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_create_v1_createconnectorrequest)
|[CreateHTTPConnectorRequest](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_create_v1_createhttpconnectorrequest)

#### CreateConnectorRequest

{object}

#### CreateHTTPConnectorRequest

{object}

201

Response Type

[MCPConnector](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_create_v1_responses_mcpconnector)
|[HTTPConnector](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_create_v1_responses_httpconnector)

Successful Response

#### MCPConnector

{object}

#### HTTPConnector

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
      const result = await mistral.beta.connectors.create({
        name: "<value>",
        description: "unibody usually despite slushy wherever reward stingy from",
        server: "https://royal-majority.net/",
        protocol: "mcp",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.connectors.create({
        name: "<value>",
        description: "unibody usually despite slushy wherever reward stingy from",
        server: "https://royal-majority.net/",
        protocol: "mcp",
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

        res = mistral.beta.connectors.create(request={
            "name": "<value>",
            "description": "unibody usually despite slushy wherever reward stingy from",
            "server": "https://royal-majority.net/",
            "protocol": "mcp",
        })

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.connectors.create(request={
            "name": "<value>",
            "description": "unibody usually despite slushy wherever reward stingy from",
            "server": "https://royal-majority.net/",
            "protocol": "mcp",
        })

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/connectors \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "description": "My resource description.",
      "name": "My resource",
      "server": "https://mcp.example.com"
    }'

    curl https://api.mistral.ai/v1/connectors \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "description": "My resource description.",
      "name": "My resource",
      "server": "https://mcp.example.com"
    }'

201

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "description": "My resource description.",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "modified_at": "2025-12-17T10:41:03.469341Z",
      "name": "My resource",
      "owner_type": "user",
      "private_tool_execution": false,
      "protocol": "occaecat dolor sit",
      "supports_mcp": false,
      "visibility": "shared_global"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "description": "My resource description.",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "modified_at": "2025-12-17T10:41:03.469341Z",
      "name": "My resource",
      "owner_type": "user",
      "private_tool_execution": false,
      "protocol": "occaecat dolor sit",
      "supports_mcp": false,
      "visibility": "shared_global"
    }

_Get the auth URL for a connector._

**GET** /v1/connectors/{connector\_id\_or\_name}/auth\_url

---

Get the OAuth2 authorization URL for a connector to initiate user authentication.

### Parameters

application/json

##### connector\_id\_or\_name

\*string

##### app\_return\_url

string|null

##### method\_type

"oauth2"|"bearer"|"none"|"github\_app"|"slack\_app"

Auth method type to use for the authorization URL. Required when the connector supports multiple interactive auth methods; otherwise the sole method is selected automatically. Use this to pick a specific method (e.g. 'oauth2' vs 'github\_app').

##### credentials\_name

string|null

##### credentials\_title

string|null

##### github\_installation\_link

boolean

Only valid with method\_type=oauth2. When true, returns a GitHub App installation URL ([https://github.com/apps/&lt;slug&gt;/installations/new](https://github.com/apps/&lt;slug&gt;/installations/new)
) if the connector has the proper configuration The Github application needs to have 'Request user authorization (OAuth) during installation' enabled to perform the proper auth loop.

200

Successful Response

##### auth\_url

\*string

##### ttl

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
      const result = await mistral.beta.connectors.getAuthUrl({
        connectorIdOrName: "<value>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.connectors.getAuthUrl({
        connectorIdOrName: "<value>",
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

        res = mistral.beta.connectors.get_auth_url(connector_id_or_name="<value>", github_installation_link=False)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.connectors.get_auth_url(connector_id_or_name="<value>", github_installation_link=False)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/auth_url \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/auth_url \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "auth_url": "https://auth.example.com/oauth/authorize",
      "ttl": 87
    }

    {
      "auth_url": "https://auth.example.com/oauth/authorize",
      "ttl": 87
    }

_Share a private connector to the current workspace._

**PUT** /v1/connectors/{connector\_id}/share

---

Transfers ownership of a private user-owned connector to the current workspace, making it available to all workspace members. The creator can later revert this via the unshare endpoint. Any authentication flows that rely on the original owner's identity (e.g. OAuth on-behalf-of) will be affected and must be reconfigured after sharing. Only the connector's creator can call this endpoint. Requires the ShareConnectorToWorkspace workspace permission.

### Parameters

application/json

##### connector\_id

\*string

200

Successful Response

##### message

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
      const result = await mistral.beta.connectors.share({
        connectorId: "cf748b50-632b-46d6-98c3-b015086cb194",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.connectors.share({
        connectorId: "cf748b50-632b-46d6-98c3-b015086cb194",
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

        res = mistral.beta.connectors.share(connector_id="cf748b50-632b-46d6-98c3-b015086cb194")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.connectors.share(connector_id="cf748b50-632b-46d6-98c3-b015086cb194")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/connectors/{connector_id}/share \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/connectors/{connector_id}/share \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {
      "message": "Example message."
    }

    {
      "message": "Example message."
    }

_Unshare a connector from the current workspace._

**DELETE** /v1/connectors/{connector\_id}/share

---

Reverts a workspace-shared connector back to a private, creator-owned connector. Workspace-scoped connections and other members' connections are removed; the creator's own connection is preserved. Only the connector's creator can call this endpoint. Requires the ShareConnectorToWorkspace workspace permission.

### Parameters

application/json

##### connector\_id

\*string

200

Successful Response

##### message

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
      const result = await mistral.beta.connectors.unshare({
        connectorId: "d5bd99ac-c46d-43bb-835c-cb4833bf101d",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.connectors.unshare({
        connectorId: "d5bd99ac-c46d-43bb-835c-cb4833bf101d",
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

        res = mistral.beta.connectors.unshare(connector_id="d5bd99ac-c46d-43bb-835c-cb4833bf101d")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.connectors.unshare(connector_id="d5bd99ac-c46d-43bb-835c-cb4833bf101d")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/connectors/{connector_id}/share \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/connectors/{connector_id}/share \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {
      "message": "Example message."
    }

    {
      "message": "Example message."
    }

_Share a connector to the current organization._

**PUT** /v1/connectors/{connector\_id}/organization/share

---

Transfers ownership of a private user-owned connector to the current organization, making it available to all organization members. The creator can later revert this via the unshare endpoint. Any authentication flows that rely on the original owner's identity (e.g. OAuth on-behalf-of) will be affected and must be reconfigured after sharing. Requires the ShareConnectorToOrg organization permission.

### Parameters

application/json

##### connector\_id

\*string

200

Successful Response

##### message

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
      const result = await mistral.beta.connectors.shareToOrganization({
        connectorId: "9dc7017e-ae2f-451c-9b03-623aab4aecde",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.connectors.shareToOrganization({
        connectorId: "9dc7017e-ae2f-451c-9b03-623aab4aecde",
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

        res = mistral.beta.connectors.share_to_organization(connector_id="9dc7017e-ae2f-451c-9b03-623aab4aecde")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.connectors.share_to_organization(connector_id="9dc7017e-ae2f-451c-9b03-623aab4aecde")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/connectors/{connector_id}/organization/share \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/connectors/{connector_id}/organization/share \
     -X PUT \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {
      "message": "Example message."
    }

    {
      "message": "Example message."
    }

_Unshare a connector from the current organization._

**DELETE** /v1/connectors/{connector\_id}/organization/share

---

Reverts an organization-shared connector back to a private, creator-owned connector. Organization-scoped connections and other members' connections are removed; the creator's own connection is preserved. Requires the ShareConnectorToOrg organization permission.

### Parameters

application/json

##### connector\_id

\*string

200

Successful Response

##### message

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
      const result = await mistral.beta.connectors.unshareFromOrganization({
        connectorId: "def26f6b-c03a-4deb-9726-3771c1dd3388",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.connectors.unshareFromOrganization({
        connectorId: "def26f6b-c03a-4deb-9726-3771c1dd3388",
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

        res = mistral.beta.connectors.unshare_from_organization(connector_id="def26f6b-c03a-4deb-9726-3771c1dd3388")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.connectors.unshare_from_organization(connector_id="def26f6b-c03a-4deb-9726-3771c1dd3388")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/connectors/{connector_id}/organization/share \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/connectors/{connector_id}/organization/share \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {
      "message": "Example message."
    }

    {
      "message": "Example message."
    }

_Activate a connector for the given consumer (organization, workspace, user)._

**POST** /v1/connectors/{connector\_id}/{consumer\_scope}/activate

---

Enable a connector for the consumer.

### Parameters

application/json

##### connector\_id

\*string

##### consumer\_scope

\*"user"|"workspace"|"organization"

200

Successful Response

##### message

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
      const result = await mistral.beta.connectors.activateForConsumer({
        connectorId: "1637d954-8ef0-4080-9228-89d4c05c915f",
        consumerScope: "workspace",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.connectors.activateForConsumer({
        connectorId: "1637d954-8ef0-4080-9228-89d4c05c915f",
        consumerScope: "workspace",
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

        res = mistral.beta.connectors.activate_for_consumer(connector_id="1637d954-8ef0-4080-9228-89d4c05c915f", consumer_scope="workspace")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.connectors.activate_for_consumer(connector_id="1637d954-8ef0-4080-9228-89d4c05c915f", consumer_scope="workspace")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/connectors/{connector_id}/{consumer_scope}/activate \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/connectors/{connector_id}/{consumer_scope}/activate \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {
      "message": "Example message."
    }

    {
      "message": "Example message."
    }

_Deactivate a connector for the current consumer (at organization, workspace or user level)._

**POST** /v1/connectors/{connector\_id}/{consumer\_scope}/deactivate

---

Disable a connector for the calling consumer only.

### Parameters

application/json

##### connector\_id

\*string

##### consumer\_scope

\*"user"|"workspace"|"organization"

200

Successful Response

##### message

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
      const result = await mistral.beta.connectors.deactivateForConsumer({
        connectorId: "1266a170-0379-4b3f-9305-d10fd2a83d29",
        consumerScope: "workspace",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.connectors.deactivateForConsumer({
        connectorId: "1266a170-0379-4b3f-9305-d10fd2a83d29",
        consumerScope: "workspace",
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

        res = mistral.beta.connectors.deactivate_for_consumer(connector_id="1266a170-0379-4b3f-9305-d10fd2a83d29", consumer_scope="workspace")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.connectors.deactivate_for_consumer(connector_id="1266a170-0379-4b3f-9305-d10fd2a83d29", consumer_scope="workspace")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/connectors/{connector_id}/{consumer_scope}/deactivate \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/connectors/{connector_id}/{consumer_scope}/deactivate \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {
      "message": "Example message."
    }

    {
      "message": "Example message."
    }

_Call Connector Tool_

**POST** /v1/connectors/{connector\_id\_or\_name}/tools/{tool\_name}/call

---

Call a tool on an MCP connector.

### Parameters

application/json

##### tool\_name

\*string

##### connector\_id\_or\_name

\*string

##### credentials\_name

string|null

### Request Body

application/json

Request body for calling an MCP tool.

##### arguments

map<any\>

200

Successful Response

##### AdditionalProperties

map<any\>

##### content

\*array<[TextContent](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_call_tool_v1_responses_200_application-json_content_textcontent)
|[ImageContent](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_call_tool_v1_responses_200_application-json_content_imagecontent)
|[AudioContent](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_call_tool_v1_responses_200_application-json_content_audiocontent)
|[ResourceLink](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_call_tool_v1_responses_200_application-json_content_resourcelink)
|[EmbeddedResource](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_call_tool_v1_responses_200_application-json_content_embeddedresource)
\>

##### metadata

[ConnectorToolCallMetadata](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_call_tool_v1_responses_200_application-json_metadata_connectortoolcallmetadata)
|null

Metadata wrapper for MCP tool call responses.

Nests MCP-specific fields under `mcp_meta` to avoid collisions with other metadata keys (e.g. `tool_call_result`) in Harmattan's streaming deltas.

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
      const result = await mistral.beta.connectors.callTool({
        toolName: "<value>",
        connectorIdOrName: "<value>",
        connectorCallToolRequest: {},
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.connectors.callTool({
        toolName: "<value>",
        connectorIdOrName: "<value>",
        connectorCallToolRequest: {},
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

        res = mistral.beta.connectors.call_tool(tool_name="<value>", connector_id_or_name="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.connectors.call_tool(tool_name="<value>", connector_id_or_name="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/tools/{tool_name}/call \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/tools/{tool_name}/call \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    {
      "content": [\
        {\
          "text": "Example text."\
        }\
      ]
    }

    {
      "content": [\
        {\
          "text": "Example text."\
        }\
      ]
    }

_List tools for a connector._

**GET** /v1/connectors/{connector\_id\_or\_name}/tools

---

List all tools available for an MCP connector.

### Parameters

application/json

##### connector\_id\_or\_name

\*string

##### page\_size

integer

##### refresh

boolean

##### pretty

boolean

Return a simplified payload with only name, description, annotations, and a compact inputSchema.

##### credentials\_name

string|null

200

Response Type

[array](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_list_tools_v1_responses_mcptool)
<[MCPTool](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_list_tools_v1_responses_mcptool)
\>|array<map<any\>\>

Successful Response

#### MCPTool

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
      const result = await mistral.beta.connectors.listTools({
        connectorIdOrName: "<value>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.connectors.listTools({
        connectorIdOrName: "<value>",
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

        res = mistral.beta.connectors.list_tools(connector_id_or_name="<value>", page_size=100, refresh=False, pretty=False)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.connectors.list_tools(connector_id_or_name="<value>", page_size=100, refresh=False, pretty=False)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/tools \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/tools \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    [\
      {\
        "inputSchema": [\
          null\
        ],\
        "name": "My resource"\
      }\
    ]

    [\
      {\
        "inputSchema": [\
          null\
        ],\
        "name": "My resource"\
      }\
    ]

_Get authentication methods for a connector._

**GET** /v1/connectors/{connector\_id\_or\_name}/authentication\_methods

---

Get the authentication schema for a connector. Returns the list of supported authentication methods and their required headers.

### Parameters

application/json

##### connector\_id\_or\_name

\*string

200

Response Type

[array](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_get_authentication_methods_v1_responses_publicauthenticationmethod)
<[PublicAuthenticationMethod](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_get_authentication_methods_v1_responses_publicauthenticationmethod)
\>|null

Successful Response

#### PublicAuthenticationMethod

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
      const result = await mistral.beta.connectors.getAuthenticationMethods({
        connectorIdOrName: "<value>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.connectors.getAuthenticationMethods({
        connectorIdOrName: "<value>",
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

        res = mistral.beta.connectors.get_authentication_methods(connector_id_or_name="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.connectors.get_authentication_methods(connector_id_or_name="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/authentication_methods \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/authentication_methods \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    null

    null

_List organization credentials for a connector._

**GET** /v1/connectors/{connector\_id\_or\_name}/organization/credentials

---

List all credentials configured at the organization level for a given connector.

### Parameters

application/json

##### connector\_id\_or\_name

\*string

##### auth\_type

"oauth2"|"bearer"|"none"|"github\_app"|"slack\_app"

##### fetch\_default

boolean

200

Successful Response

##### connector\_preset\_credentials\_for\_auth

array<"oauth2"|"bearer"|"none"|"github\_app"|"slack\_app"\>

##### credentials

\*[array](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_list_organization_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration)
<[AuthenticationConfiguration](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_list_organization_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration)
\>|null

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
      const result = await mistral.beta.connectors.listOrganizationCredentials({
        connectorIdOrName: "<value>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.connectors.listOrganizationCredentials({
        connectorIdOrName: "<value>",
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

        res = mistral.beta.connectors.list_organization_credentials(connector_id_or_name="<value>", fetch_default=False)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.connectors.list_organization_credentials(connector_id_or_name="<value>", fetch_default=False)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/organization/credentials \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/organization/credentials \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "credentials": null
    }

    {
      "credentials": null
    }

_List workspace credentials for a connector._

**GET** /v1/connectors/{connector\_id\_or\_name}/workspace/credentials

---

List all credentials configured at the workspace level for a given connector.

### Parameters

application/json

##### connector\_id\_or\_name

\*string

##### auth\_type

"oauth2"|"bearer"|"none"|"github\_app"|"slack\_app"

##### fetch\_default

boolean

200

Successful Response

##### connector\_preset\_credentials\_for\_auth

array<"oauth2"|"bearer"|"none"|"github\_app"|"slack\_app"\>

##### credentials

\*[array](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_list_workspace_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration)
<[AuthenticationConfiguration](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_list_workspace_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration)
\>|null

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
      const result = await mistral.beta.connectors.listWorkspaceCredentials({
        connectorIdOrName: "<value>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.connectors.listWorkspaceCredentials({
        connectorIdOrName: "<value>",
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

        res = mistral.beta.connectors.list_workspace_credentials(connector_id_or_name="<value>", fetch_default=False)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.connectors.list_workspace_credentials(connector_id_or_name="<value>", fetch_default=False)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/workspace/credentials \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/workspace/credentials \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "credentials": null
    }

    {
      "credentials": null
    }

_List user credentials for a connector._

**GET** /v1/connectors/{connector\_id\_or\_name}/user/credentials

---

List all credentials configured at the user level for a given connector.

### Parameters

application/json

##### connector\_id\_or\_name

\*string

##### auth\_type

"oauth2"|"bearer"|"none"|"github\_app"|"slack\_app"

##### fetch\_default

boolean

200

Successful Response

##### connector\_preset\_credentials\_for\_auth

array<"oauth2"|"bearer"|"none"|"github\_app"|"slack\_app"\>

##### credentials

\*[array](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_list_user_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration)
<[AuthenticationConfiguration](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_list_user_credentials_v1_responses_200_application-json_credentials_authenticationconfiguration)
\>|null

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
      const result = await mistral.beta.connectors.listUserCredentials({
        connectorIdOrName: "<value>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.connectors.listUserCredentials({
        connectorIdOrName: "<value>",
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

        res = mistral.beta.connectors.list_user_credentials(connector_id_or_name="<value>", fetch_default=False)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.connectors.list_user_credentials(connector_id_or_name="<value>", fetch_default=False)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/user/credentials \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/user/credentials \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "credentials": null
    }

    {
      "credentials": null
    }

_Delete all user credentials for a connector._

**DELETE** /v1/connectors/{connector\_id\_or\_name}/user/credentials

---

Delete all credentials configured at the user level for a given connector.

### Parameters

application/json

##### connector\_id\_or\_name

\*string

200

Successful Response

##### message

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
      const result = await mistral.beta.connectors.deleteAllUserCredentials({
        connectorIdOrName: "5d332e4a-b496-4634-bfa5-8233e837b143",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.connectors.deleteAllUserCredentials({
        connectorIdOrName: "5d332e4a-b496-4634-bfa5-8233e837b143",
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

        res = mistral.beta.connectors.delete_all_user_credentials(connector_id_or_name="5d332e4a-b496-4634-bfa5-8233e837b143")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.connectors.delete_all_user_credentials(connector_id_or_name="5d332e4a-b496-4634-bfa5-8233e837b143")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/user/credentials \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/user/credentials \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {
      "message": "Example message."
    }

    {
      "message": "Example message."
    }

_Create consumer credentials for a connector._

**POST** /v1/connectors/{connector\_id\_or\_name}/{consumer\_scope}/credentials

---

Create consumer credentials for a given connector and consumer scope (organization, workspace, user)

### Parameters

application/json

##### connector\_id\_or\_name

\*string

##### consumer\_scope

\*"user"|"workspace"|"organization"

### Request Body

application/json

Request to create or update credentials for a connector.

##### credentials

[ConnectionCredentialsInput](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_create_credentials_v1_request_credentials_connectioncredentialsinput)
|null

The credential data (headers, bearer\_token, or OAuth2 client credentials).

##### is\_default

boolean|null

Controls whether this credential is the default for its auth method. On creation: if no credential exists yet for this auth method, the credential is automatically set as default when is\_default is true or omitted; setting is\_default to false is rejected because a default must exist. If other credentials already exist, setting is\_default to true promotes this credential (demoting the previous default); false or omitted creates it as non-default. On update: true promotes this credential, false is rejected if it is currently the default (promote another credential first), omitted leaves the default status unchanged.

##### name

\*string

Name of the credentials. Use this name to access or modify your credentials.

##### title

string|null

Human-readable title for the credentials.

200

Successful Response

##### message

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
      const result = await mistral.beta.connectors.createCredentials({
        connectorIdOrName: "b7170011-bca4-40c2-8f3d-4f646a544062",
        consumerScope: "organization",
        credentialsCreateOrUpdate: {
          name: "<value>",
        },
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.connectors.createCredentials({
        connectorIdOrName: "b7170011-bca4-40c2-8f3d-4f646a544062",
        consumerScope: "organization",
        credentialsCreateOrUpdate: {
          name: "<value>",
        },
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

        res = mistral.beta.connectors.create_credentials(connector_id_or_name="b7170011-bca4-40c2-8f3d-4f646a544062", consumer_scope="organization", name="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.connectors.create_credentials(connector_id_or_name="b7170011-bca4-40c2-8f3d-4f646a544062", consumer_scope="organization", name="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/{consumer_scope}/credentials \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "name": "My resource"
    }'

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/{consumer_scope}/credentials \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "name": "My resource"
    }'

200

    {
      "message": "Example message."
    }

    {
      "message": "Example message."
    }

_Create or update consumer credentials for a connector._

**PATCH** /v1/connectors/{connector\_id\_or\_name}/{consumer\_scope}/credentials

---

Create or update consumer credentials for a given connector.

### Parameters

application/json

##### connector\_id\_or\_name

\*string

##### consumer\_scope

\*"user"|"workspace"|"organization"

### Request Body

application/json

Request to create or update credentials for a connector.

##### credentials

[ConnectionCredentialsInput](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_update_credentials_request_credentials_connectioncredentialsinput)
|null

The credential data (headers, bearer\_token, or OAuth2 client credentials).

##### is\_default

boolean|null

Controls whether this credential is the default for its auth method. On creation: if no credential exists yet for this auth method, the credential is automatically set as default when is\_default is true or omitted; setting is\_default to false is rejected because a default must exist. If other credentials already exist, setting is\_default to true promotes this credential (demoting the previous default); false or omitted creates it as non-default. On update: true promotes this credential, false is rejected if it is currently the default (promote another credential first), omitted leaves the default status unchanged.

##### name

\*string

Name of the credentials. Use this name to access or modify your credentials.

##### title

string|null

Human-readable title for the credentials.

200

Successful Response

##### message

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
      const result = await mistral.beta.connectors.updateCredentials({
        connectorIdOrName: "7b7eceb1-b6c5-44e4-8382-f2bba1886c77",
        consumerScope: "workspace",
        credentialsCreateOrUpdate: {
          name: "<value>",
        },
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.connectors.updateCredentials({
        connectorIdOrName: "7b7eceb1-b6c5-44e4-8382-f2bba1886c77",
        consumerScope: "workspace",
        credentialsCreateOrUpdate: {
          name: "<value>",
        },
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

        res = mistral.beta.connectors.update_credentials(connector_id_or_name="7b7eceb1-b6c5-44e4-8382-f2bba1886c77", consumer_scope="workspace", name="<value>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.connectors.update_credentials(connector_id_or_name="7b7eceb1-b6c5-44e4-8382-f2bba1886c77", consumer_scope="workspace", name="<value>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/{consumer_scope}/credentials \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "name": "My resource"
    }'

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/{consumer_scope}/credentials \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "name": "My resource"
    }'

200

    {
      "message": "Example message."
    }

    {
      "message": "Example message."
    }

_Delete credentials for a consumer._

**DELETE** /v1/connectors/{connector\_id\_or\_name}/{consumer\_scope}/credentials/{credentials\_name}

---

Delete connector credentials for a given consumer.

### Parameters

application/json

##### credentials\_name

\*string

##### connector\_id\_or\_name

\*string

##### consumer\_scope

\*"user"|"workspace"|"organization"

200

Successful Response

##### message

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
      const result = await mistral.beta.connectors.deleteCredentials({
        credentialsName: "<value>",
        connectorIdOrName: "0f7c9a94-b4f7-44d9-aa77-e9f28f561e03",
        consumerScope: "user",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.connectors.deleteCredentials({
        credentialsName: "<value>",
        connectorIdOrName: "0f7c9a94-b4f7-44d9-aa77-e9f28f561e03",
        consumerScope: "user",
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

        res = mistral.beta.connectors.delete_credentials(credentials_name="<value>", connector_id_or_name="<value>", consumer_scope="user")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.connectors.delete_credentials(credentials_name="<value>", connector_id_or_name="<value>", consumer_scope="user")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/{consumer_scope}/credentials/{credentials_name} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}/{consumer_scope}/credentials/{credentials_name} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {
      "message": "Example message."
    }

    {
      "message": "Example message."
    }

_Get a connector._

**GET** /v1/connectors/{connector\_id\_or\_name}#idOrName

---

Get a connector by its ID or name.

### Parameters

application/json

##### connector\_id\_or\_name

\*string

##### fetch\_user\_data

boolean

Fetch the user-level data associated with the connector (e.g. connection credentials).

200

Response Type

[MCPConnector](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_get_v1_responses_mcpconnector)
|[HTTPConnector](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_get_v1_responses_httpconnector)

Successful Response

#### MCPConnector

{object}

#### HTTPConnector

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
      const result = await mistral.beta.connectors.get({
        connectorIdOrName: "<value>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.connectors.get({
        connectorIdOrName: "<value>",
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

        res = mistral.beta.connectors.get(connector_id_or_name="<value>", fetch_user_data=False)

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.connectors.get(connector_id_or_name="<value>", fetch_user_data=False)

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}#idOrName \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/connectors/{connector_id_or_name}#idOrName \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "description": "My resource description.",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "modified_at": "2025-12-17T10:41:03.469341Z",
      "name": "My resource",
      "owner_type": "user",
      "private_tool_execution": false,
      "protocol": "occaecat dolor sit",
      "supports_mcp": false,
      "visibility": "shared_global"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "description": "My resource description.",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "modified_at": "2025-12-17T10:41:03.469341Z",
      "name": "My resource",
      "owner_type": "user",
      "private_tool_execution": false,
      "protocol": "occaecat dolor sit",
      "supports_mcp": false,
      "visibility": "shared_global"
    }

_Delete a connector._

**DELETE** /v1/connectors/{connector\_id}#id

---

Delete a connector by its ID.

### Parameters

application/json

##### connector\_id

\*string

200

Successful Response

##### message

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
      const result = await mistral.beta.connectors.delete({
        connectorId: "5c3269fe-6a18-4216-b1fb-b093005874cd",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.connectors.delete({
        connectorId: "5c3269fe-6a18-4216-b1fb-b093005874cd",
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

        res = mistral.beta.connectors.delete(connector_id="5c3269fe-6a18-4216-b1fb-b093005874cd")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.connectors.delete(connector_id="5c3269fe-6a18-4216-b1fb-b093005874cd")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/connectors/{connector_id}#id \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/connectors/{connector_id}#id \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

200

    {
      "message": "Example message."
    }

    {
      "message": "Example message."
    }

_Update a connector._

**PATCH** /v1/connectors/{connector\_id}#id

---

Update a connector by its ID.

### Parameters

application/json

##### connector\_id

\*string

### Request Body

application/json

[ConnectorMCPPublicUpdate](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_update_v1_connectormcppublicupdate)
|[UpdateHTTPConnectorRequest](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_update_v1_updatehttpconnectorrequest)

#### ConnectorMCPPublicUpdate

{object}

#### UpdateHTTPConnectorRequest

{object}

200

Response Type

[MCPConnector](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_update_v1_responses_mcpconnector)
|[HTTPConnector](https://docs.mistral.ai/api/endpoint/beta/connectors#operation-connector_update_v1_responses_httpconnector)

Successful Response

#### MCPConnector

{object}

#### HTTPConnector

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
      const result = await mistral.beta.connectors.update({
        connectorId: "81d30634-113f-4dce-a89e-7786be2d8693",
        requestBody: {
          protocol: "mcp",
        },
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.beta.connectors.update({
        connectorId: "81d30634-113f-4dce-a89e-7786be2d8693",
        requestBody: {
          protocol: "mcp",
        },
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

        res = mistral.beta.connectors.update(connector_id="81d30634-113f-4dce-a89e-7786be2d8693", request_body={
            "protocol": "mcp",
        })

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.beta.connectors.update(connector_id="81d30634-113f-4dce-a89e-7786be2d8693", request_body={
            "protocol": "mcp",
        })

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/connectors/{connector_id}#id \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

    curl https://api.mistral.ai/v1/connectors/{connector_id}#id \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{}'

200

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "description": "My resource description.",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "modified_at": "2025-12-17T10:41:03.469341Z",
      "name": "My resource",
      "owner_type": "user",
      "private_tool_execution": false,
      "protocol": "occaecat dolor sit",
      "supports_mcp": false,
      "visibility": "shared_global"
    }

    {
      "created_at": "2025-12-17T10:25:07.818693Z",
      "description": "My resource description.",
      "id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "modified_at": "2025-12-17T10:41:03.469341Z",
      "name": "My resource",
      "owner_type": "user",
      "private_tool_execution": false,
      "protocol": "occaecat dolor sit",
      "supports_mcp": false,
      "visibility": "shared_global"
    }
