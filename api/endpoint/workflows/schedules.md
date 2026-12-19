# Workflows Schedules

Source: /api/endpoint/workflows/schedules

> Workflows API - schedules.

## Workflows Schedules Endpoints

Workflows API - schedules.

### <b>GET</b> /v1/workflows/schedules \{#operation-get_schedules_v1_workflows_schedules_get\}

_Get Schedules_

Get Schedules

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.workflows.schedules.get_schedules()

    while res is not None:
        # Handle items

        res = res.next()

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/schedules \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_schedules_v1_workflows_schedules_get_parameters\}

###### workflow_name \{#operation-get_schedules_v1_workflows_schedules_get_parameters_workflow_name\}

Filter by exact workflow name

###### user_id \{#operation-get_schedules_v1_workflows_schedules_get_parameters_user_id\}

Filter by user ID. Pass 'current' to resolve to the authenticated user's ID.

###### status \{#operation-get_schedules_v1_workflows_schedules_get_parameters_status\}

Filter by schedule status: 'active' or 'paused'

###### search \{#operation-get_schedules_v1_workflows_schedules_get_parameters_search\}

Fuzzy search query for workflow name, display name, description, or ID

###### page_size \{#operation-get_schedules_v1_workflows_schedules_get_parameters_page_size\}

Number of items per page. Omitting this parameter fetches all results at once (deprecated — pass page_size to use pagination).

###### next_page_token \{#operation-get_schedules_v1_workflows_schedules_get_parameters_next_page_token\}

Token for the next page of results

#### Responses Examples \{#operation-get_schedules_v1_workflows_schedules_get_responses-examples\}

200

```json
{
  "schedules": [
    {
      "input": null,
      "paused": false,
      "schedule_id": "ipsum eiusmod",
      "workflow_name": "consequat do"
    }
  ]
}
```

#### Responses \{#operation-get_schedules_v1_workflows_schedules_get_responses\}

200

Successful Response

###### next_page_token \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_next_page_token\}

Token for the next page of results

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### schedules \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules\}

A list of workflow schedules

##### ScheduleDefinitionOutput \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput\}

Output representation of a schedule with required schedule_id.

Used when returning schedules from the API where schedule_id is always present.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### calendars \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars\}

Calendar-based specification of times.

##### ScheduleCalendar \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar\}

###### comment \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_comment\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### day_of_month \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_day_of_month\}

##### ScheduleRange \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_day_of_month_schedulerange\}

###### end \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_day_of_month_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_day_of_month_schedulerange_start\}

###### step \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_day_of_month_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### day_of_week \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_day_of_week\}

##### ScheduleRange \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_day_of_week_schedulerange\}

###### end \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_day_of_week_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_day_of_week_schedulerange_start\}

###### step \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_day_of_week_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### hour \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_hour\}

##### ScheduleRange \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_hour_schedulerange\}

###### end \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_hour_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_hour_schedulerange_start\}

###### step \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_hour_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### minute \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_minute\}

##### ScheduleRange \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_minute_schedulerange\}

###### end \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_minute_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_minute_schedulerange_start\}

###### step \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_minute_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### month \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_month\}

##### ScheduleRange \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_month_schedulerange\}

###### end \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_month_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_month_schedulerange_start\}

###### step \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_month_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### second \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_second\}

##### ScheduleRange \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_second_schedulerange\}

###### end \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_second_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_second_schedulerange_start\}

###### step \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_second_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### year \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_year\}

##### ScheduleRange \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_year_schedulerange\}

###### end \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_year_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_year_schedulerange_start\}

###### step \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_calendars_schedulecalendar_year_schedulerange_step\}

_Default Value:_ `0`

###### cron_expressions \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_cron_expressions\}

Cron-based specification of times.

###### deployment_name \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_deployment_name\}

Name of the deployment this schedule targets.

###### end_at \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_end_at\}

Time after which no more actions will be run.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### future_executions \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_future_executions\}

Upcoming scheduled executions (10 next executions, earliest first).

##### ScheduleFutureExecution \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_future_executions_schedulefutureexecution\}

###### scheduled_at \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_future_executions_schedulefutureexecution_scheduled_at\}

Time the execution is scheduled to run.

###### input \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_input\}

Input to provide to the workflow when starting it.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### intervals \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_intervals\}

Interval-based specification of times.

##### ScheduleInterval \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_intervals_scheduleinterval\}

###### every \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_intervals_scheduleinterval_every\}

###### offset \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_intervals_scheduleinterval_offset\}

###### jitter \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_jitter\}

Jitter to apply each action.

An action's scheduled time will be incremented by a random value between 0
and this value if present (but not past the next schedule).

###### note \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_note\}

Human-readable note associated with the current pause or resume state.

###### paused \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_paused\}

Whether the schedule is currently paused.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### policy \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_policy\}

##### SchedulePolicy \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_policy_schedulepolicy\}

###### catchup_window_seconds \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_policy_schedulepolicy_catchup_window_seconds\}

After a Temporal server is unavailable, amount of time in seconds in the past to execute missed actions.

_Default Value:_ `31536000`

###### overlap \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_policy_schedulepolicy_overlap\}

Controls what happens when a workflow would be started by a schedule but
one is already running.

###### pause_on_failure \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_policy_schedulepolicy_pause_on_failure\}

Whether to pause the schedule after a workflow failure.

_Default Value:_ `false`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### recent_executions \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_recent_executions\}

Most recent scheduled executions (10 most recent, newest last).

##### ScheduleRecentExecution \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_recent_executions_schedulerecentexecution\}

###### execution_id \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_recent_executions_schedulerecentexecution_execution_id\}

ID of the workflow execution that was started.

###### scheduled_at \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_recent_executions_schedulerecentexecution_scheduled_at\}

Time the execution was scheduled to run.

###### started_at \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_recent_executions_schedulerecentexecution_started_at\}

Actual time the execution started.

###### remaining_executions \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_remaining_executions\}

Remaining workflow executions before this schedule stops triggering automatically. null means unlimited; 0 means the limit has been reached and the schedule is exhausted.

###### schedule_id \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_schedule_id\}

Unique identifier for the schedule.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### skip \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip\}

Calendar-based specification of times.

##### ScheduleCalendar \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar\}

###### comment \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_comment\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### day_of_month \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_day_of_month\}

##### ScheduleRange \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_day_of_month_schedulerange\}

###### end \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_day_of_month_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_day_of_month_schedulerange_start\}

###### step \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_day_of_month_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### day_of_week \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_day_of_week\}

##### ScheduleRange \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_day_of_week_schedulerange\}

###### end \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_day_of_week_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_day_of_week_schedulerange_start\}

###### step \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_day_of_week_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### hour \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_hour\}

##### ScheduleRange \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_hour_schedulerange\}

###### end \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_hour_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_hour_schedulerange_start\}

###### step \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_hour_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### minute \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_minute\}

##### ScheduleRange \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_minute_schedulerange\}

###### end \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_minute_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_minute_schedulerange_start\}

###### step \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_minute_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### month \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_month\}

##### ScheduleRange \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_month_schedulerange\}

###### end \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_month_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_month_schedulerange_start\}

###### step \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_month_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### second \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_second\}

##### ScheduleRange \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_second_schedulerange\}

###### end \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_second_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_second_schedulerange_start\}

###### step \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_second_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### year \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_year\}

##### ScheduleRange \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_year_schedulerange\}

###### end \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_year_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_year_schedulerange_start\}

###### step \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_skip_schedulecalendar_year_schedulerange_step\}

_Default Value:_ `0`

###### start_at \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_start_at\}

Time after which the first action may be run.

###### time_zone_name \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_time_zone_name\}

IANA time zone name, for example ``US/Central``.

###### user_id \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_user_id\}

ID of the user who created the schedule.

###### workflow_name \{#operation-get_schedules_v1_workflows_schedules_get_responses_200_application-json_schedules_scheduledefinitionoutput_workflow_name\}

Name of the workflow this schedule triggers.

### <b>POST</b> /v1/workflows/schedules \{#operation-schedule_workflow_v1_workflows_schedules_post\}

_Schedule Workflow_

Schedule Workflow

TypeScript

```typescript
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

```

Python

```python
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

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/schedules \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "schedule": {
    "input": null
  }
}'
```

#### Request Example \{#operation-schedule_workflow_v1_workflows_schedules_post_request-examples\}

```json
{
  "schedule": {
    "input": null
  }
}
```

#### Request Body \{#operation-schedule_workflow_v1_workflows_schedules_post_request\}

###### deployment_name \{#operation-schedule_workflow_v1_workflows_schedules_post_request_deployment_name\}

Name of the deployment to route this schedule to

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### schedule \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule\}

Specification of the times scheduled actions may occur.

The times are the union of :py:attr:`calendars`, :py:attr:`intervals`, and
:py:attr:`cron_expressions` excluding anything in :py:attr:`skip`.

Used for input where schedule_id is optional (can be provided or auto-generated).

##### ScheduleDefinition \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition\}

Specification of the times scheduled actions may occur.

The times are the union of :py:attr:`calendars`, :py:attr:`intervals`, and
:py:attr:`cron_expressions` excluding anything in :py:attr:`skip`.

Used for input where schedule_id is optional (can be provided or auto-generated).

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### calendars \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars\}

Calendar-based specification of times.

##### ScheduleCalendar \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar\}

###### comment \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_comment\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### day_of_month \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_day_of_month\}

##### ScheduleRange \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_day_of_month_schedulerange\}

###### end \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_day_of_month_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_day_of_month_schedulerange_start\}

###### step \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_day_of_month_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### day_of_week \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_day_of_week\}

##### ScheduleRange \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_day_of_week_schedulerange\}

###### end \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_day_of_week_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_day_of_week_schedulerange_start\}

###### step \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_day_of_week_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### hour \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_hour\}

##### ScheduleRange \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_hour_schedulerange\}

###### end \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_hour_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_hour_schedulerange_start\}

###### step \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_hour_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### minute \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_minute\}

##### ScheduleRange \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_minute_schedulerange\}

###### end \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_minute_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_minute_schedulerange_start\}

###### step \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_minute_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### month \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_month\}

##### ScheduleRange \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_month_schedulerange\}

###### end \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_month_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_month_schedulerange_start\}

###### step \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_month_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### second \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_second\}

##### ScheduleRange \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_second_schedulerange\}

###### end \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_second_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_second_schedulerange_start\}

###### step \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_second_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### year \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_year\}

##### ScheduleRange \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_year_schedulerange\}

###### end \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_year_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_year_schedulerange_start\}

###### step \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_calendars_schedulecalendar_year_schedulerange_step\}

_Default Value:_ `0`

###### cron_expressions \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_cron_expressions\}

Cron-based specification of times.

###### end_at \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_end_at\}

Time after which no more actions will be run.

###### input \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_input\}

Input to provide to the workflow when starting it.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### intervals \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_intervals\}

Interval-based specification of times.

##### ScheduleInterval \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_intervals_scheduleinterval\}

###### every \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_intervals_scheduleinterval_every\}

###### offset \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_intervals_scheduleinterval_offset\}

###### jitter \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_jitter\}

Jitter to apply each action.

An action's scheduled time will be incremented by a random value between 0
and this value if present (but not past the next schedule).

###### max_executions \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_max_executions\}

Maximum number of times this schedule will trigger a workflow execution. Once this limit is reached, no further executions are triggered automatically. null means unlimited.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### policy \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_policy\}

##### SchedulePolicy \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_policy_schedulepolicy\}

###### catchup_window_seconds \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_policy_schedulepolicy_catchup_window_seconds\}

After a Temporal server is unavailable, amount of time in seconds in the past to execute missed actions.

_Default Value:_ `31536000`

###### overlap \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_policy_schedulepolicy_overlap\}

Controls what happens when a workflow would be started by a schedule but
one is already running.

###### pause_on_failure \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_policy_schedulepolicy_pause_on_failure\}

Whether to pause the schedule after a workflow failure.

_Default Value:_ `false`

###### schedule_id \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_schedule_id\}

Unique identifier for the schedule.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### skip \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip\}

Calendar-based specification of times.

##### ScheduleCalendar \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar\}

###### comment \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_comment\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### day_of_month \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_day_of_month\}

##### ScheduleRange \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_day_of_month_schedulerange\}

###### end \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_day_of_month_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_day_of_month_schedulerange_start\}

###### step \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_day_of_month_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### day_of_week \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_day_of_week\}

##### ScheduleRange \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_day_of_week_schedulerange\}

###### end \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_day_of_week_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_day_of_week_schedulerange_start\}

###### step \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_day_of_week_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### hour \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_hour\}

##### ScheduleRange \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_hour_schedulerange\}

###### end \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_hour_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_hour_schedulerange_start\}

###### step \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_hour_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### minute \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_minute\}

##### ScheduleRange \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_minute_schedulerange\}

###### end \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_minute_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_minute_schedulerange_start\}

###### step \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_minute_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### month \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_month\}

##### ScheduleRange \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_month_schedulerange\}

###### end \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_month_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_month_schedulerange_start\}

###### step \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_month_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### second \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_second\}

##### ScheduleRange \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_second_schedulerange\}

###### end \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_second_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_second_schedulerange_start\}

###### step \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_second_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### year \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_year\}

##### ScheduleRange \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_year_schedulerange\}

###### end \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_year_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_year_schedulerange_start\}

###### step \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_skip_schedulecalendar_year_schedulerange_step\}

_Default Value:_ `0`

###### start_at \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_start_at\}

Time after which the first action may be run.

###### time_zone_name \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_scheduledefinition_time_zone_name\}

IANA time zone name, for example ``US/Central``.

###### schedule_id \{#operation-schedule_workflow_v1_workflows_schedules_post_request_schedule_id\}

Allows you to specify a custom schedule ID. If not provided, a random ID will be generated.

###### workflow_identifier \{#operation-schedule_workflow_v1_workflows_schedules_post_request_workflow_identifier\}

The name or ID of the workflow to schedule

###### workflow_registration_id \{#operation-schedule_workflow_v1_workflows_schedules_post_request_workflow_registration_id\}

The ID of the workflow registration to schedule

###### workflow_task_queue \{#operation-schedule_workflow_v1_workflows_schedules_post_request_workflow_task_queue\}

Deprecated. Use deployment_name instead.

###### workflow_version_id \{#operation-schedule_workflow_v1_workflows_schedules_post_request_workflow_version_id\}

Deprecated: use workflow_registration_id

#### Responses Examples \{#operation-schedule_workflow_v1_workflows_schedules_post_responses-examples\}

201

```json
{
  "schedule_id": "ipsum eiusmod"
}
```

#### Server-Side Events \{#operation-schedule_workflow_v1_workflows_schedules_post_responses\}

201

Successful Response

###### schedule_id \{#operation-schedule_workflow_v1_workflows_schedules_post_responses_201_application-json_schedule_id\}

The ID of the schedule

### <b>GET</b> /v1/workflows/schedules/\{schedule\_id\} \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get\}

_Get Schedule_

Get Schedule

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.workflows.schedules.get_schedule(schedule_id="<id>")

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/schedules/{schedule_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Parameters \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_parameters\}

###### schedule_id \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_parameters_schedule_id\}

#### Responses Examples \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses-examples\}

200

```json
{
  "input": null,
  "paused": false,
  "schedule_id": "ipsum eiusmod",
  "workflow_name": "consequat do"
}
```

#### Responses \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### calendars \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars\}

Calendar-based specification of times.

##### ScheduleCalendar \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar\}

###### comment \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_comment\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### day_of_month \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_day_of_month\}

##### ScheduleRange \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_day_of_month_schedulerange\}

###### end \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_day_of_month_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_day_of_month_schedulerange_start\}

###### step \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_day_of_month_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### day_of_week \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_day_of_week\}

##### ScheduleRange \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_day_of_week_schedulerange\}

###### end \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_day_of_week_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_day_of_week_schedulerange_start\}

###### step \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_day_of_week_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### hour \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_hour\}

##### ScheduleRange \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_hour_schedulerange\}

###### end \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_hour_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_hour_schedulerange_start\}

###### step \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_hour_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### minute \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_minute\}

##### ScheduleRange \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_minute_schedulerange\}

###### end \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_minute_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_minute_schedulerange_start\}

###### step \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_minute_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### month \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_month\}

##### ScheduleRange \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_month_schedulerange\}

###### end \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_month_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_month_schedulerange_start\}

###### step \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_month_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### second \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_second\}

##### ScheduleRange \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_second_schedulerange\}

###### end \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_second_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_second_schedulerange_start\}

###### step \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_second_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### year \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_year\}

##### ScheduleRange \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_year_schedulerange\}

###### end \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_year_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_year_schedulerange_start\}

###### step \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_calendars_schedulecalendar_year_schedulerange_step\}

_Default Value:_ `0`

###### cron_expressions \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_cron_expressions\}

Cron-based specification of times.

###### deployment_name \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_deployment_name\}

Name of the deployment this schedule targets.

###### end_at \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_end_at\}

Time after which no more actions will be run.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### future_executions \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_future_executions\}

Upcoming scheduled executions (10 next executions, earliest first).

##### ScheduleFutureExecution \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_future_executions_schedulefutureexecution\}

###### scheduled_at \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_future_executions_schedulefutureexecution_scheduled_at\}

Time the execution is scheduled to run.

###### input \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_input\}

Input to provide to the workflow when starting it.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### intervals \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_intervals\}

Interval-based specification of times.

##### ScheduleInterval \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_intervals_scheduleinterval\}

###### every \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_intervals_scheduleinterval_every\}

###### offset \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_intervals_scheduleinterval_offset\}

###### jitter \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_jitter\}

Jitter to apply each action.

An action's scheduled time will be incremented by a random value between 0
and this value if present (but not past the next schedule).

###### note \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_note\}

Human-readable note associated with the current pause or resume state.

###### paused \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_paused\}

Whether the schedule is currently paused.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### policy \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_policy\}

##### SchedulePolicy \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_policy_schedulepolicy\}

###### catchup_window_seconds \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_policy_schedulepolicy_catchup_window_seconds\}

After a Temporal server is unavailable, amount of time in seconds in the past to execute missed actions.

_Default Value:_ `31536000`

###### overlap \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_policy_schedulepolicy_overlap\}

Controls what happens when a workflow would be started by a schedule but
one is already running.

###### pause_on_failure \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_policy_schedulepolicy_pause_on_failure\}

Whether to pause the schedule after a workflow failure.

_Default Value:_ `false`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### recent_executions \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_recent_executions\}

Most recent scheduled executions (10 most recent, newest last).

##### ScheduleRecentExecution \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_recent_executions_schedulerecentexecution\}

###### execution_id \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_recent_executions_schedulerecentexecution_execution_id\}

ID of the workflow execution that was started.

###### scheduled_at \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_recent_executions_schedulerecentexecution_scheduled_at\}

Time the execution was scheduled to run.

###### started_at \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_recent_executions_schedulerecentexecution_started_at\}

Actual time the execution started.

###### remaining_executions \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_remaining_executions\}

Remaining workflow executions before this schedule stops triggering automatically. null means unlimited; 0 means the limit has been reached and the schedule is exhausted.

###### schedule_id \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_schedule_id\}

Unique identifier for the schedule.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### skip \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip\}

Calendar-based specification of times.

##### ScheduleCalendar \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar\}

###### comment \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_comment\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### day_of_month \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_day_of_month\}

##### ScheduleRange \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_day_of_month_schedulerange\}

###### end \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_day_of_month_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_day_of_month_schedulerange_start\}

###### step \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_day_of_month_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### day_of_week \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_day_of_week\}

##### ScheduleRange \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_day_of_week_schedulerange\}

###### end \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_day_of_week_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_day_of_week_schedulerange_start\}

###### step \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_day_of_week_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### hour \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_hour\}

##### ScheduleRange \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_hour_schedulerange\}

###### end \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_hour_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_hour_schedulerange_start\}

###### step \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_hour_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### minute \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_minute\}

##### ScheduleRange \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_minute_schedulerange\}

###### end \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_minute_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_minute_schedulerange_start\}

###### step \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_minute_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### month \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_month\}

##### ScheduleRange \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_month_schedulerange\}

###### end \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_month_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_month_schedulerange_start\}

###### step \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_month_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### second \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_second\}

##### ScheduleRange \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_second_schedulerange\}

###### end \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_second_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_second_schedulerange_start\}

###### step \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_second_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### year \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_year\}

##### ScheduleRange \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_year_schedulerange\}

###### end \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_year_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_year_schedulerange_start\}

###### step \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_skip_schedulecalendar_year_schedulerange_step\}

_Default Value:_ `0`

###### start_at \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_start_at\}

Time after which the first action may be run.

###### time_zone_name \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_time_zone_name\}

IANA time zone name, for example ``US/Central``.

###### user_id \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_user_id\}

ID of the user who created the schedule.

###### workflow_name \{#operation-get_schedule_v1_workflows_schedules_schedule_id_get_responses_200_application-json_workflow_name\}

Name of the workflow this schedule triggers.

### <b>DELETE</b> /v1/workflows/schedules/\{schedule\_id\} \{#operation-unschedule_workflow_v1_workflows_schedules_schedule_id_delete\}

_Unschedule Workflow_

Unschedule Workflow

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    mistral.workflows.schedules.unschedule_workflow(schedule_id="<id>")

    # Use the SDK ...

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/schedules/{schedule_id} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Parameters \{#operation-unschedule_workflow_v1_workflows_schedules_schedule_id_delete_parameters\}

###### schedule_id \{#operation-unschedule_workflow_v1_workflows_schedules_schedule_id_delete_parameters_schedule_id\}

### <b>PATCH</b> /v1/workflows/schedules/\{schedule\_id\} \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch\}

_Update Schedule_

Update Schedule

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    res = mistral.workflows.schedules.update_schedule(schedule_id="<id>", schedule={})

    # Handle response
    print(res)

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/schedules/{schedule_id} \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "schedule": {}
}'
```

#### Parameters \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_parameters\}

###### schedule_id \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_parameters_schedule_id\}

#### Request Example \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request-examples\}

```json
{
  "schedule": {}
}
```

#### Request Body \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### schedule \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule\}

Schedule definition for partial updates.

All fields are optional (inherited from _ScheduleRequestBase). Only explicitly-set
fields are applied during an update; unset fields preserve the existing schedule values.

##### PartialScheduleDefinition \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition\}

Schedule definition for partial updates.

All fields are optional (inherited from _ScheduleRequestBase). Only explicitly-set
fields are applied during an update; unset fields preserve the existing schedule values.

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### calendars \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars\}

Calendar-based specification of times.

##### ScheduleCalendar \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar\}

###### comment \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_comment\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### day_of_month \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_day_of_month\}

##### ScheduleRange \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_day_of_month_schedulerange\}

###### end \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_day_of_month_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_day_of_month_schedulerange_start\}

###### step \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_day_of_month_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### day_of_week \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_day_of_week\}

##### ScheduleRange \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_day_of_week_schedulerange\}

###### end \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_day_of_week_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_day_of_week_schedulerange_start\}

###### step \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_day_of_week_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### hour \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_hour\}

##### ScheduleRange \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_hour_schedulerange\}

###### end \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_hour_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_hour_schedulerange_start\}

###### step \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_hour_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### minute \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_minute\}

##### ScheduleRange \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_minute_schedulerange\}

###### end \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_minute_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_minute_schedulerange_start\}

###### step \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_minute_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### month \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_month\}

##### ScheduleRange \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_month_schedulerange\}

###### end \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_month_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_month_schedulerange_start\}

###### step \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_month_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### second \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_second\}

##### ScheduleRange \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_second_schedulerange\}

###### end \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_second_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_second_schedulerange_start\}

###### step \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_second_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### year \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_year\}

##### ScheduleRange \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_year_schedulerange\}

###### end \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_year_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_year_schedulerange_start\}

###### step \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_calendars_schedulecalendar_year_schedulerange_step\}

_Default Value:_ `0`

###### cron_expressions \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_cron_expressions\}

Cron-based specification of times.

###### end_at \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_end_at\}

Time after which no more actions will be run.

###### input \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_input\}

Input to provide to the workflow when starting it.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### intervals \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_intervals\}

Interval-based specification of times.

##### ScheduleInterval \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_intervals_scheduleinterval\}

###### every \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_intervals_scheduleinterval_every\}

###### offset \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_intervals_scheduleinterval_offset\}

###### jitter \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_jitter\}

Jitter to apply each action.

An action's scheduled time will be incremented by a random value between 0
and this value if present (but not past the next schedule).

###### max_executions \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_max_executions\}

Maximum number of times this schedule will trigger a workflow execution. Once this limit is reached, no further executions are triggered automatically. null means unlimited.

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### policy \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_policy\}

##### SchedulePolicy \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_policy_schedulepolicy\}

###### catchup_window_seconds \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_policy_schedulepolicy_catchup_window_seconds\}

After a Temporal server is unavailable, amount of time in seconds in the past to execute missed actions.

_Default Value:_ `31536000`

###### overlap \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_policy_schedulepolicy_overlap\}

Controls what happens when a workflow would be started by a schedule but
one is already running.

###### pause_on_failure \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_policy_schedulepolicy_pause_on_failure\}

Whether to pause the schedule after a workflow failure.

_Default Value:_ `false`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### skip \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip\}

Calendar-based specification of times.

##### ScheduleCalendar \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar\}

###### comment \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_comment\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### day_of_month \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_day_of_month\}

##### ScheduleRange \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_day_of_month_schedulerange\}

###### end \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_day_of_month_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_day_of_month_schedulerange_start\}

###### step \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_day_of_month_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### day_of_week \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_day_of_week\}

##### ScheduleRange \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_day_of_week_schedulerange\}

###### end \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_day_of_week_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_day_of_week_schedulerange_start\}

###### step \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_day_of_week_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### hour \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_hour\}

##### ScheduleRange \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_hour_schedulerange\}

###### end \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_hour_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_hour_schedulerange_start\}

###### step \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_hour_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### minute \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_minute\}

##### ScheduleRange \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_minute_schedulerange\}

###### end \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_minute_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_minute_schedulerange_start\}

###### step \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_minute_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### month \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_month\}

##### ScheduleRange \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_month_schedulerange\}

###### end \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_month_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_month_schedulerange_start\}

###### step \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_month_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### second \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_second\}

##### ScheduleRange \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_second_schedulerange\}

###### end \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_second_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_second_schedulerange_start\}

###### step \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_second_schedulerange_step\}

_Default Value:_ `0`

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### year \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_year\}

##### ScheduleRange \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_year_schedulerange\}

###### end \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_year_schedulerange_end\}

_Default Value:_ `0`

###### start \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_year_schedulerange_start\}

###### step \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_skip_schedulecalendar_year_schedulerange_step\}

_Default Value:_ `0`

###### start_at \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_start_at\}

Time after which the first action may be run.

###### time_zone_name \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_request_schedule_partialscheduledefinition_time_zone_name\}

IANA time zone name, for example ``US/Central``.

#### Responses Examples \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_responses-examples\}

200

```json
{
  "schedule_id": "ipsum eiusmod"
}
```

#### Responses \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_responses\}

200

Successful Response

###### schedule_id \{#operation-update_schedule_v1_workflows_schedules_schedule_id_patch_responses_200_application-json_schedule_id\}

The ID of the schedule

### <b>POST</b> /v1/workflows/schedules/\{schedule\_id\}/pause \{#operation-pause_schedule_v1_workflows_schedules_schedule_id_pause_post\}

_Pause Schedule_

Pause Schedule

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    mistral.workflows.schedules.pause_schedule(schedule_id="<id>")

    # Use the SDK ...

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/schedules/{schedule_id}/pause \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d 'null'
```

#### Parameters \{#operation-pause_schedule_v1_workflows_schedules_schedule_id_pause_post_parameters\}

###### schedule_id \{#operation-pause_schedule_v1_workflows_schedules_schedule_id_pause_post_parameters_schedule_id\}

#### Request Example \{#operation-pause_schedule_v1_workflows_schedules_schedule_id_pause_post_request-examples\}

```json
null
```

#### Request Body \{#operation-pause_schedule_v1_workflows_schedules_schedule_id_pause_post_request\}

<FrontMatterDisplayType
/>

##### WorkflowSchedulePauseRequest \{#operation-pause_schedule_v1_workflows_schedules_schedule_id_pause_post_request_workflowschedulepauserequest\}

###### note \{#operation-pause_schedule_v1_workflows_schedules_schedule_id_pause_post_request_workflowschedulepauserequest_note\}

Optional note recorded in Temporal when pausing or resuming a schedule

### <b>POST</b> /v1/workflows/schedules/\{schedule\_id\}/resume \{#operation-resume_schedule_v1_workflows_schedules_schedule_id_resume_post\}

_Resume Schedule_

Resume Schedule

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    mistral.workflows.schedules.resume_schedule(schedule_id="<id>")

    # Use the SDK ...

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/schedules/{schedule_id}/resume \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d 'null'
```

#### Parameters \{#operation-resume_schedule_v1_workflows_schedules_schedule_id_resume_post_parameters\}

###### schedule_id \{#operation-resume_schedule_v1_workflows_schedules_schedule_id_resume_post_parameters_schedule_id\}

#### Request Example \{#operation-resume_schedule_v1_workflows_schedules_schedule_id_resume_post_request-examples\}

```json
null
```

#### Request Body \{#operation-resume_schedule_v1_workflows_schedules_schedule_id_resume_post_request\}

<FrontMatterDisplayType
/>

##### WorkflowSchedulePauseRequest \{#operation-resume_schedule_v1_workflows_schedules_schedule_id_resume_post_request_workflowschedulepauserequest\}

###### note \{#operation-resume_schedule_v1_workflows_schedules_schedule_id_resume_post_request_workflowschedulepauserequest_note\}

Optional note recorded in Temporal when pausing or resuming a schedule

### <b>POST</b> /v1/workflows/schedules/\{schedule\_id\}/trigger \{#operation-trigger_schedule_v1_workflows_schedules_schedule_id_trigger_post\}

_Trigger Schedule_

Trigger Schedule

TypeScript

```typescript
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

```

Python

```python
from mistralai.client import Mistral
import os

with Mistral(
    api_key=os.getenv("MISTRAL_API_KEY", ""),
) as mistral:

    mistral.workflows.schedules.trigger_schedule(schedule_id="<id>")

    # Use the SDK ...

```

cURL

```curl
curl https://api.mistral.ai/v1/workflows/schedules/{schedule_id}/trigger \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d 'null'
```

#### Parameters \{#operation-trigger_schedule_v1_workflows_schedules_schedule_id_trigger_post_parameters\}

###### schedule_id \{#operation-trigger_schedule_v1_workflows_schedules_schedule_id_trigger_post_parameters_schedule_id\}

#### Request Example \{#operation-trigger_schedule_v1_workflows_schedules_schedule_id_trigger_post_request-examples\}

```json
null
```

#### Request Body \{#operation-trigger_schedule_v1_workflows_schedules_schedule_id_trigger_post_request\}

<FrontMatterDisplayType
/>

##### WorkflowScheduleTriggerRequest \{#operation-trigger_schedule_v1_workflows_schedules_schedule_id_trigger_post_request_workflowscheduletriggerrequest\}

###### overlap \{#operation-trigger_schedule_v1_workflows_schedules_schedule_id_trigger_post_request_workflowscheduletriggerrequest_overlap\}

Controls what happens when a workflow would be started by a schedule but
one is already running.
