# Beta Admin Vibe Work Analytics Endpoints

Admin usage analytics for Vibe Work.

### Examples

Real world code examples

_Usage by user_

**GET** /v1/admin/analytics/vibe/work/usage/by\_user\_stats

---

Get Vibe Work usage by user for a time range.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### start\_time

\*integer

Start of the queried window, as a Unix timestamp in seconds.

##### end\_time

\*integer

End of the queried window, as a Unix timestamp in seconds.

200

Successful Response

##### data

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-work-analytics#operation-get_by_user_stats_v1_admin_analytics_vibe_work_usage_by_user_stats_responses_200_application-json_data_vibeworkbyuserstat)
<[VibeWorkByUserStat](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-work-analytics#operation-get_by_user_stats_v1_admin_analytics_vibe_work_usage_by_user_stats_responses_200_application-json_data_vibeworkbyuserstat)
\>

##### end\_time

\*integer

End of the queried window, as a Unix timestamp in seconds.

##### start\_time

\*integer

Start of the queried window, as a Unix timestamp in seconds.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/analytics/vibe/work/usage/by_user_stats \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/admin/analytics/vibe/work/usage/by_user_stats \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "data": [\
        {\
          "files_count": "87",\
          "images_count": "42",\
          "last_message_at": "2025-12-17T10:25:07Z",\
          "messages_count": "1543",\
          "messages_to_agents_count": "214",\
          "spreadsheets_count": "15",\
          "unique_agents_count": "8",\
          "unique_conversations_count": "312",\
          "user_id": "9c0ab39f-0cd0-46cd-bd30-8bf2d50be5ce"\
        }\
      ],
      "end_time": "1767225600",
      "start_time": "1764547200"
    }

    {
      "data": [\
        {\
          "files_count": "87",\
          "images_count": "42",\
          "last_message_at": "2025-12-17T10:25:07Z",\
          "messages_count": "1543",\
          "messages_to_agents_count": "214",\
          "spreadsheets_count": "15",\
          "unique_agents_count": "8",\
          "unique_conversations_count": "312",\
          "user_id": "9c0ab39f-0cd0-46cd-bd30-8bf2d50be5ce"\
        }\
      ],
      "end_time": "1767225600",
      "start_time": "1764547200"
    }

_Usage by agent_

**GET** /v1/admin/analytics/vibe/work/usage/by\_agent\_stats

---

Get Vibe Work usage by agent for a time range.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### start\_time

\*integer

Start of the queried window, as a Unix timestamp in seconds.

##### end\_time

\*integer

End of the queried window, as a Unix timestamp in seconds.

200

Successful Response

##### data

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-work-analytics#operation-get_by_agent_stats_v1_admin_analytics_vibe_work_usage_by_agent_stats_responses_200_application-json_data_vibeworkbyagentstat)
<[VibeWorkByAgentStat](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-work-analytics#operation-get_by_agent_stats_v1_admin_analytics_vibe_work_usage_by_agent_stats_responses_200_application-json_data_vibeworkbyagentstat)
\>

##### end\_time

\*integer

End of the queried window, as a Unix timestamp in seconds.

##### start\_time

\*integer

Start of the queried window, as a Unix timestamp in seconds.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/analytics/vibe/work/usage/by_agent_stats \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/admin/analytics/vibe/work/usage/by_agent_stats \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "data": [\
        {\
          "agent_id": "5d1f2a3b-4c5d-6e7f-8a9b-0c1d2e3f4a5b",\
          "files_count": "87",\
          "images_count": "42",\
          "last_message_at": "2025-12-17T10:25:07Z",\
          "messages_count": "1543",\
          "spreadsheets_count": "15",\
          "unique_conversations_count": "312",\
          "unique_users_count": "64"\
        }\
      ],
      "end_time": "1767225600",
      "start_time": "1764547200"
    }

    {
      "data": [\
        {\
          "agent_id": "5d1f2a3b-4c5d-6e7f-8a9b-0c1d2e3f4a5b",\
          "files_count": "87",\
          "images_count": "42",\
          "last_message_at": "2025-12-17T10:25:07Z",\
          "messages_count": "1543",\
          "spreadsheets_count": "15",\
          "unique_conversations_count": "312",\
          "unique_users_count": "64"\
        }\
      ],
      "end_time": "1767225600",
      "start_time": "1764547200"
    }

_Usage over time_

**GET** /v1/admin/analytics/vibe/work/usage/by\_time\_stats

---

Get Vibe Work usage over time.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### start\_time

\*integer

Start of the queried window, as a Unix timestamp in seconds.

##### end\_time

\*integer

End of the queried window, as a Unix timestamp in seconds.

##### granularity

"hour"|"day"|"week"|"month"

Time interval used to group usage results.

200

Successful Response

##### data

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-work-analytics#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats_responses_200_application-json_data_vibeworkbytimestat)
<[VibeWorkByTimeStat](https://docs.mistral.ai/api/endpoint/beta/admin/vibe-work-analytics#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats_responses_200_application-json_data_vibeworkbytimestat)
\>

##### end\_time

\*integer

End of the queried window, as a Unix timestamp in seconds.

##### start\_time

\*integer

Start of the queried window, as a Unix timestamp in seconds.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/analytics/vibe/work/usage/by_time_stats \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/admin/analytics/vibe/work/usage/by_time_stats \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "data": [\
        {\
          "files_count": "87",\
          "images_count": "42",\
          "messages_count": "1543",\
          "messages_to_agents_count": "640",\
          "spreadsheets_count": "15",\
          "time_bucket": null,\
          "unique_agents_count": "12",\
          "unique_conversations_count": "312",\
          "unique_users_count": "128"\
        }\
      ],
      "end_time": "1767225600",
      "start_time": "1764547200"
    }

    {
      "data": [\
        {\
          "files_count": "87",\
          "images_count": "42",\
          "messages_count": "1543",\
          "messages_to_agents_count": "640",\
          "spreadsheets_count": "15",\
          "time_bucket": null,\
          "unique_agents_count": "12",\
          "unique_conversations_count": "312",\
          "unique_users_count": "128"\
        }\
      ],
      "end_time": "1767225600",
      "start_time": "1764547200"
    }
