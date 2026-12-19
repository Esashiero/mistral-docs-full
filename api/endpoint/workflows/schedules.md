# Workflows Schedules Endpoints

Workflows API - schedules.

### Examples

Real world code examples

_Get Schedules_

**GET** /v1/workflows/schedules

---

Get Schedules

### Parameters

application/json

##### workflow\_name

string|null

Filter by exact workflow name

##### user\_id

string|null

Filter by user ID. Pass 'current' to resolve to the authenticated user's ID.

##### status

"active"|"paused"

Filter by schedule status: 'active' or 'paused'

##### search

string|null

Prefix search query for workflow name

##### page\_size

integer|null

Number of items per page. Omitting this parameter fetches all results at once (deprecated — pass page\_size to use pagination).

##### next\_page\_token

string|null

Token for the next page of results

200

Successful Response

##### next\_page\_token

string|null

Token for the next page of results

##### schedules

\*[array](https://docs.mistral.ai/api/endpoint/workflows/schedules#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput)
<[ScheduleDefinitionOutput](https://docs.mistral.ai/api/endpoint/workflows/schedules#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput)
\>

A list of workflow schedules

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
      const result = await mistral.workflows.schedules.getSchedules();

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
      const result = await mistral.workflows.schedules.getSchedules();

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

        res = mistral.workflows.schedules.get_schedules()

        while res is not None:
            # Handle items

            res = res.next()

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.schedules.get_schedules()

        while res is not None:
            # Handle items

            res = res.next()

    curl https://api.mistral.ai/v1/workflows/schedules \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/schedules \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "schedules": [\
        {\
          "input": "Example input.",\
          "paused": false,\
          "schedule_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "workflow_name": "support-workflow"\
        }\
      ]
    }

    {
      "schedules": [\
        {\
          "input": "Example input.",\
          "paused": false,\
          "schedule_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",\
          "workflow_name": "support-workflow"\
        }\
      ]
    }

_Schedule Workflow_

**POST** /v1/workflows/schedules

---

Schedule Workflow

### Request Body

application/json

##### deployment\_name

string|null

Name of the deployment to route this schedule to

##### schedule

\*[ScheduleDefinition](https://docs.mistral.ai/api/endpoint/workflows/schedules#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition)

Specification of the times scheduled actions may occur.

The times are the union of :py:attr:`calendars`, :py:attr:`intervals`, and :py:attr:`cron_expressions` excluding anything in :py:attr:`skip`.

Used for input where schedule\_id is optional (can be provided or auto-generated).

##### schedule\_id

string|null

Allows you to specify a custom schedule ID. If not provided, a random ID will be generated.

##### workflow\_identifier

string|null

The name or ID of the workflow to schedule

##### workflow\_registration\_id

string|null

The ID of the workflow registration to schedule

##### workflow\_version\_id

string|null

Deprecated: use workflow\_registration\_id

201

Successful Response

##### schedule\_id

\*string

The ID of the schedule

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
      const result = await mistral.workflows.schedules.scheduleWorkflow({
        schedule: {
          input: "<value>",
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
      const result = await mistral.workflows.schedules.scheduleWorkflow({
        schedule: {
          input: "<value>",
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

        res = mistral.workflows.schedules.schedule_workflow(schedule={
            "input": "<value>",
        })

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.schedules.schedule_workflow(schedule={
            "input": "<value>",
        })

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/schedules \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "schedule": {
        "input": "Example input."
      }
    }'

    curl https://api.mistral.ai/v1/workflows/schedules \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "schedule": {
        "input": "Example input."
      }
    }'

201

    {
      "schedule_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "schedule_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_Get Schedule_

**GET** /v1/workflows/schedules/{schedule\_id}

---

Get Schedule

### Parameters

application/json

##### schedule\_id

\*string

200

Successful Response

##### calendars

[array](https://docs.mistral.ai/api/endpoint/workflows/schedules#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar)
<[ScheduleCalendar](https://docs.mistral.ai/api/endpoint/workflows/schedules#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar)
\>

Calendar-based specification of times.

##### cron\_expressions

array<string\>

Cron-based specification of times.

##### deployment\_name

string|null

Name of the deployment this schedule targets.

##### end\_at

date-time|null

Time after which no more actions will be run.

##### future\_executions

[array](https://docs.mistral.ai/api/endpoint/workflows/schedules#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_future_executions_schedulefutureexecution)
<[ScheduleFutureExecution](https://docs.mistral.ai/api/endpoint/workflows/schedules#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_future_executions_schedulefutureexecution)
\>

Upcoming scheduled executions (10 next executions, earliest first).

##### input

\*any

Input to provide to the workflow when starting it.

##### intervals

[array](https://docs.mistral.ai/api/endpoint/workflows/schedules#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_intervals_scheduleinterval)
<[ScheduleInterval](https://docs.mistral.ai/api/endpoint/workflows/schedules#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_intervals_scheduleinterval)
\>

Interval-based specification of times.

##### jitter

string|null

Jitter to apply each action.

An action's scheduled time will be incremented by a random value between 0 and this value if present (but not past the next schedule).

##### note

string|null

Human-readable note associated with the current pause or resume state.

##### paused

\*boolean

Whether the schedule is currently paused.

##### policy

[SchedulePolicy](https://docs.mistral.ai/api/endpoint/workflows/schedules#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_policy_schedulepolicy)

##### recent\_executions

[array](https://docs.mistral.ai/api/endpoint/workflows/schedules#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_recent_executions_schedulerecentexecution)
<[ScheduleRecentExecution](https://docs.mistral.ai/api/endpoint/workflows/schedules#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_recent_executions_schedulerecentexecution)
\>

Most recent scheduled executions (10 most recent, newest last).

##### remaining\_executions

integer|null

Remaining workflow executions before this schedule stops triggering automatically. null means unlimited; 0 means the limit has been reached and the schedule is exhausted.

##### schedule\_id

\*string

Unique identifier for the schedule.

##### skip

[array](https://docs.mistral.ai/api/endpoint/workflows/schedules#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar)
<[ScheduleCalendar](https://docs.mistral.ai/api/endpoint/workflows/schedules#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar)
\>

Calendar-based specification of times.

##### start\_at

date-time|null

Time after which the first action may be run.

##### time\_zone\_name

string|null

IANA time zone name, for example `US/Central`.

##### workflow\_name

\*string

Name of the workflow this schedule triggers.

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
      const result = await mistral.workflows.schedules.getSchedule({
        scheduleId: "<id>",
      });

      console.log(result);
    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      const result = await mistral.workflows.schedules.getSchedule({
        scheduleId: "<id>",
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

        res = mistral.workflows.schedules.get_schedule(schedule_id="<id>")

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.schedules.get_schedule(schedule_id="<id>")

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/schedules/{schedule_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/workflows/schedules/{schedule_id} \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "input": "Example input.",
      "paused": false,
      "schedule_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "workflow_name": "support-workflow"
    }

    {
      "input": "Example input.",
      "paused": false,
      "schedule_id": "019b2bd7-96e7-7219-8c0b-45a73da50088",
      "workflow_name": "support-workflow"
    }

_Unschedule Workflow_

**DELETE** /v1/workflows/schedules/{schedule\_id}

---

Unschedule Workflow

### Parameters

application/json

##### schedule\_id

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
      await mistral.workflows.schedules.unscheduleWorkflow({
        scheduleId: "<id>",
      });

    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      await mistral.workflows.schedules.unscheduleWorkflow({
        scheduleId: "<id>",
      });

    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.workflows.schedules.unschedule_workflow(schedule_id="<id>")

        # Use the SDK ...

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.workflows.schedules.unschedule_workflow(schedule_id="<id>")

        # Use the SDK ...

    curl https://api.mistral.ai/v1/workflows/schedules/{schedule_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

    curl https://api.mistral.ai/v1/workflows/schedules/{schedule_id} \
     -X DELETE \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json'

_Update Schedule_

**PATCH** /v1/workflows/schedules/{schedule\_id}

---

Update Schedule

### Parameters

application/json

##### schedule\_id

\*string

### Request Body

application/json

##### schedule

\*[PartialScheduleDefinition](https://docs.mistral.ai/api/endpoint/workflows/schedules#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition)

Schedule definition for partial updates.

All fields are optional (inherited from \_ScheduleRequestBase). Only explicitly-set fields are applied during an update; unset fields preserve the existing schedule values.

200

Successful Response

##### schedule\_id

\*string

The ID of the schedule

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
      const result = await mistral.workflows.schedules.updateSchedule({
        scheduleId: "<id>",
        workflowScheduleUpdateRequest: {
          schedule: {},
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
      const result = await mistral.workflows.schedules.updateSchedule({
        scheduleId: "<id>",
        workflowScheduleUpdateRequest: {
          schedule: {},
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

        res = mistral.workflows.schedules.update_schedule(schedule_id="<id>", schedule={})

        # Handle response
        print(res)

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        res = mistral.workflows.schedules.update_schedule(schedule_id="<id>", schedule={})

        # Handle response
        print(res)

    curl https://api.mistral.ai/v1/workflows/schedules/{schedule_id} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "schedule": {}
    }'

    curl https://api.mistral.ai/v1/workflows/schedules/{schedule_id} \
     -X PATCH \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "schedule": {}
    }'

200

    {
      "schedule_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

    {
      "schedule_id": "019b2bd7-96e7-7219-8c0b-45a73da50088"
    }

_Pause Schedule_

**POST** /v1/workflows/schedules/{schedule\_id}/pause

---

Pause Schedule

### Parameters

application/json

##### schedule\_id

\*string

### Request Body

application/json

[WorkflowSchedulePauseRequest](https://docs.mistral.ai/api/endpoint/workflows/schedules#operation-pause_schedule_v1_workflows_schedules_schedule_id_pause_post_workflowschedulepauserequest)
|null

#### WorkflowSchedulePauseRequest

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
      await mistral.workflows.schedules.pauseSchedule({
        scheduleId: "<id>",
      });

    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      await mistral.workflows.schedules.pauseSchedule({
        scheduleId: "<id>",
      });

    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.workflows.schedules.pause_schedule(schedule_id="<id>")

        # Use the SDK ...

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.workflows.schedules.pause_schedule(schedule_id="<id>")

        # Use the SDK ...

    curl https://api.mistral.ai/v1/workflows/schedules/{schedule_id}/pause \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d 'null'

    curl https://api.mistral.ai/v1/workflows/schedules/{schedule_id}/pause \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d 'null'

_Resume Schedule_

**POST** /v1/workflows/schedules/{schedule\_id}/resume

---

Resume Schedule

### Parameters

application/json

##### schedule\_id

\*string

### Request Body

application/json

[WorkflowSchedulePauseRequest](https://docs.mistral.ai/api/endpoint/workflows/schedules#operation-resume_schedule_v1_workflows_schedules_schedule_id_resume_post_workflowschedulepauserequest)
|null

#### WorkflowSchedulePauseRequest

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
      await mistral.workflows.schedules.resumeSchedule({
        scheduleId: "<id>",
      });

    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      await mistral.workflows.schedules.resumeSchedule({
        scheduleId: "<id>",
      });

    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.workflows.schedules.resume_schedule(schedule_id="<id>")

        # Use the SDK ...

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.workflows.schedules.resume_schedule(schedule_id="<id>")

        # Use the SDK ...

    curl https://api.mistral.ai/v1/workflows/schedules/{schedule_id}/resume \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d 'null'

    curl https://api.mistral.ai/v1/workflows/schedules/{schedule_id}/resume \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d 'null'

_Trigger Schedule_

**POST** /v1/workflows/schedules/{schedule\_id}/trigger

---

Trigger Schedule

### Parameters

application/json

##### schedule\_id

\*string

### Request Body

application/json

[WorkflowScheduleTriggerRequest](https://docs.mistral.ai/api/endpoint/workflows/schedules#operation-trigger_schedule_v1_workflows_schedules_schedule_id_trigger_post_workflowscheduletriggerrequest)
|null

#### WorkflowScheduleTriggerRequest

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
      await mistral.workflows.schedules.triggerSchedule({
        scheduleId: "<id>",
      });

    }

    run();

    import { Mistral } from "@mistralai/mistralai";

    const mistral = new Mistral({
      apiKey: "MISTRAL_API_KEY",
    });

    async function run() {
      await mistral.workflows.schedules.triggerSchedule({
        scheduleId: "<id>",
      });

    }

    run();

V2

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.workflows.schedules.trigger_schedule(schedule_id="<id>")

        # Use the SDK ...

    from mistralai.client import Mistral
    import os

    with Mistral(
        api_key=os.getenv("MISTRAL_API_KEY", ""),
    ) as mistral:

        mistral.workflows.schedules.trigger_schedule(schedule_id="<id>")

        # Use the SDK ...

    curl https://api.mistral.ai/v1/workflows/schedules/{schedule_id}/trigger \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d 'null'

    curl https://api.mistral.ai/v1/workflows/schedules/{schedule_id}/trigger \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d 'null'
