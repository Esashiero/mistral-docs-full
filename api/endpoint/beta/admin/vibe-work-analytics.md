# Beta Admin Vibe Work Analytics

Source: /api/endpoint/beta/admin/vibe-work-analytics

> Admin usage analytics for Vibe Work.

## Beta Admin Vibe Work Analytics Endpoints

Admin usage analytics for Vibe Work.

### <b>GET</b> /v1/admin/analytics/vibe/work/usage/by\_user\_stats \{#operation-get_by_user_stats_v1_admin_analytics_vibe_work_usage_by_user_stats\}

_Usage by user_

Get Vibe Work usage by user for a time range.

cURL

```curl
curl https://api.mistral.ai/v1/admin/analytics/vibe/work/usage/by_user_stats \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-get_by_user_stats_v1_admin_analytics_vibe_work_usage_by_user_stats_security\}

###### AdminApiKey \{#operation-get_by_user_stats_v1_admin_analytics_vibe_work_usage_by_user_stats_security_adminapikey\}

#### Parameters \{#operation-get_by_user_stats_v1_admin_analytics_vibe_work_usage_by_user_stats_parameters\}

###### start_time \{#operation-get_by_user_stats_v1_admin_analytics_vibe_work_usage_by_user_stats_parameters_start_time\}

Start of the queried window, as a Unix timestamp in seconds.

###### end_time \{#operation-get_by_user_stats_v1_admin_analytics_vibe_work_usage_by_user_stats_parameters_end_time\}

End of the queried window, as a Unix timestamp in seconds.

#### Responses Examples \{#operation-get_by_user_stats_v1_admin_analytics_vibe_work_usage_by_user_stats_responses-examples\}

200

```json
{
  "data": [
    {
      "files_count": "87",
      "images_count": "42",
      "last_message_at": "2025-12-17T10:25:07Z",
      "messages_count": "1543",
      "messages_to_agents_count": "214",
      "spreadsheets_count": "15",
      "unique_agents_count": "8",
      "unique_conversations_count": "312",
      "user_id": "9c0ab39f-0cd0-46cd-bd30-8bf2d50be5ce"
    }
  ],
  "end_time": "1767225600",
  "start_time": "1764547200"
}
```

#### Responses \{#operation-get_by_user_stats_v1_admin_analytics_vibe_work_usage_by_user_stats_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-get_by_user_stats_v1_admin_analytics_vibe_work_usage_by_user_stats_responses_200_application-json_data\}

##### VibeWorkByUserStat \{#operation-get_by_user_stats_v1_admin_analytics_vibe_work_usage_by_user_stats_responses_200_application-json_data_vibeworkbyuserstat\}

###### files_count \{#operation-get_by_user_stats_v1_admin_analytics_vibe_work_usage_by_user_stats_responses_200_application-json_data_vibeworkbyuserstat_files_count\}

_Example:_

```
87
```

###### images_count \{#operation-get_by_user_stats_v1_admin_analytics_vibe_work_usage_by_user_stats_responses_200_application-json_data_vibeworkbyuserstat_images_count\}

_Example:_

```
42
```

###### last_message_at \{#operation-get_by_user_stats_v1_admin_analytics_vibe_work_usage_by_user_stats_responses_200_application-json_data_vibeworkbyuserstat_last_message_at\}

_Example:_

```
2025-12-17T10:25:07Z
```

###### messages_count \{#operation-get_by_user_stats_v1_admin_analytics_vibe_work_usage_by_user_stats_responses_200_application-json_data_vibeworkbyuserstat_messages_count\}

_Example:_

```
1543
```

###### messages_to_agents_count \{#operation-get_by_user_stats_v1_admin_analytics_vibe_work_usage_by_user_stats_responses_200_application-json_data_vibeworkbyuserstat_messages_to_agents_count\}

_Example:_

```
214
```

###### spreadsheets_count \{#operation-get_by_user_stats_v1_admin_analytics_vibe_work_usage_by_user_stats_responses_200_application-json_data_vibeworkbyuserstat_spreadsheets_count\}

_Example:_

```
15
```

###### unique_agents_count \{#operation-get_by_user_stats_v1_admin_analytics_vibe_work_usage_by_user_stats_responses_200_application-json_data_vibeworkbyuserstat_unique_agents_count\}

_Example:_

```
8
```

###### unique_conversations_count \{#operation-get_by_user_stats_v1_admin_analytics_vibe_work_usage_by_user_stats_responses_200_application-json_data_vibeworkbyuserstat_unique_conversations_count\}

_Example:_

```
312
```

###### user_id \{#operation-get_by_user_stats_v1_admin_analytics_vibe_work_usage_by_user_stats_responses_200_application-json_data_vibeworkbyuserstat_user_id\}

_Example:_

```
9c0ab39f-0cd0-46cd-bd30-8bf2d50be5ce
```

###### end_time \{#operation-get_by_user_stats_v1_admin_analytics_vibe_work_usage_by_user_stats_responses_200_application-json_end_time\}

End of the queried window, as a Unix timestamp in seconds.

_Example:_

```
1767225600
```

###### start_time \{#operation-get_by_user_stats_v1_admin_analytics_vibe_work_usage_by_user_stats_responses_200_application-json_start_time\}

Start of the queried window, as a Unix timestamp in seconds.

_Example:_

```
1764547200
```

### <b>GET</b> /v1/admin/analytics/vibe/work/usage/by\_agent\_stats \{#operation-get_by_agent_stats_v1_admin_analytics_vibe_work_usage_by_agent_stats\}

_Usage by agent_

Get Vibe Work usage by agent for a time range.

cURL

```curl
curl https://api.mistral.ai/v1/admin/analytics/vibe/work/usage/by_agent_stats \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-get_by_agent_stats_v1_admin_analytics_vibe_work_usage_by_agent_stats_security\}

###### AdminApiKey \{#operation-get_by_agent_stats_v1_admin_analytics_vibe_work_usage_by_agent_stats_security_adminapikey\}

#### Parameters \{#operation-get_by_agent_stats_v1_admin_analytics_vibe_work_usage_by_agent_stats_parameters\}

###### start_time \{#operation-get_by_agent_stats_v1_admin_analytics_vibe_work_usage_by_agent_stats_parameters_start_time\}

Start of the queried window, as a Unix timestamp in seconds.

###### end_time \{#operation-get_by_agent_stats_v1_admin_analytics_vibe_work_usage_by_agent_stats_parameters_end_time\}

End of the queried window, as a Unix timestamp in seconds.

#### Responses Examples \{#operation-get_by_agent_stats_v1_admin_analytics_vibe_work_usage_by_agent_stats_responses-examples\}

200

```json
{
  "data": [
    {
      "agent_id": "5d1f2a3b-4c5d-6e7f-8a9b-0c1d2e3f4a5b",
      "files_count": "87",
      "images_count": "42",
      "last_message_at": "2025-12-17T10:25:07Z",
      "messages_count": "1543",
      "spreadsheets_count": "15",
      "unique_conversations_count": "312",
      "unique_users_count": "64"
    }
  ],
  "end_time": "1767225600",
  "start_time": "1764547200"
}
```

#### Responses \{#operation-get_by_agent_stats_v1_admin_analytics_vibe_work_usage_by_agent_stats_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-get_by_agent_stats_v1_admin_analytics_vibe_work_usage_by_agent_stats_responses_200_application-json_data\}

##### VibeWorkByAgentStat \{#operation-get_by_agent_stats_v1_admin_analytics_vibe_work_usage_by_agent_stats_responses_200_application-json_data_vibeworkbyagentstat\}

###### agent_id \{#operation-get_by_agent_stats_v1_admin_analytics_vibe_work_usage_by_agent_stats_responses_200_application-json_data_vibeworkbyagentstat_agent_id\}

_Example:_

```
5d1f2a3b-4c5d-6e7f-8a9b-0c1d2e3f4a5b
```

###### files_count \{#operation-get_by_agent_stats_v1_admin_analytics_vibe_work_usage_by_agent_stats_responses_200_application-json_data_vibeworkbyagentstat_files_count\}

_Example:_

```
87
```

###### images_count \{#operation-get_by_agent_stats_v1_admin_analytics_vibe_work_usage_by_agent_stats_responses_200_application-json_data_vibeworkbyagentstat_images_count\}

_Example:_

```
42
```

###### last_message_at \{#operation-get_by_agent_stats_v1_admin_analytics_vibe_work_usage_by_agent_stats_responses_200_application-json_data_vibeworkbyagentstat_last_message_at\}

_Example:_

```
2025-12-17T10:25:07Z
```

###### messages_count \{#operation-get_by_agent_stats_v1_admin_analytics_vibe_work_usage_by_agent_stats_responses_200_application-json_data_vibeworkbyagentstat_messages_count\}

_Example:_

```
1543
```

###### spreadsheets_count \{#operation-get_by_agent_stats_v1_admin_analytics_vibe_work_usage_by_agent_stats_responses_200_application-json_data_vibeworkbyagentstat_spreadsheets_count\}

_Example:_

```
15
```

###### unique_conversations_count \{#operation-get_by_agent_stats_v1_admin_analytics_vibe_work_usage_by_agent_stats_responses_200_application-json_data_vibeworkbyagentstat_unique_conversations_count\}

_Example:_

```
312
```

###### unique_users_count \{#operation-get_by_agent_stats_v1_admin_analytics_vibe_work_usage_by_agent_stats_responses_200_application-json_data_vibeworkbyagentstat_unique_users_count\}

_Example:_

```
64
```

###### end_time \{#operation-get_by_agent_stats_v1_admin_analytics_vibe_work_usage_by_agent_stats_responses_200_application-json_end_time\}

End of the queried window, as a Unix timestamp in seconds.

_Example:_

```
1767225600
```

###### start_time \{#operation-get_by_agent_stats_v1_admin_analytics_vibe_work_usage_by_agent_stats_responses_200_application-json_start_time\}

Start of the queried window, as a Unix timestamp in seconds.

_Example:_

```
1764547200
```

### <b>GET</b> /v1/admin/analytics/vibe/work/usage/by\_time\_stats \{#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats\}

_Usage over time_

Get Vibe Work usage over time.

cURL

```curl
curl https://api.mistral.ai/v1/admin/analytics/vibe/work/usage/by_time_stats \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats_security\}

###### AdminApiKey \{#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats_security_adminapikey\}

#### Parameters \{#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats_parameters\}

###### start_time \{#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats_parameters_start_time\}

Start of the queried window, as a Unix timestamp in seconds.

###### end_time \{#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats_parameters_end_time\}

End of the queried window, as a Unix timestamp in seconds.

###### granularity \{#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats_parameters_granularity\}

Time interval used to group usage results.

#### Responses Examples \{#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats_responses-examples\}

200

```json
{
  "data": [
    {
      "files_count": "87",
      "images_count": "42",
      "messages_count": "1543",
      "messages_to_agents_count": "640",
      "spreadsheets_count": "15",
      "time_bucket": null,
      "unique_agents_count": "12",
      "unique_conversations_count": "312",
      "unique_users_count": "128"
    }
  ],
  "end_time": "1767225600",
  "start_time": "1764547200"
}
```

#### Responses \{#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats_responses_200_application-json_data\}

##### VibeWorkByTimeStat \{#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats_responses_200_application-json_data_vibeworkbytimestat\}

###### files_count \{#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats_responses_200_application-json_data_vibeworkbytimestat_files_count\}

_Example:_

```
87
```

###### images_count \{#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats_responses_200_application-json_data_vibeworkbytimestat_images_count\}

_Example:_

```
42
```

###### messages_count \{#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats_responses_200_application-json_data_vibeworkbytimestat_messages_count\}

_Example:_

```
1543
```

###### messages_to_agents_count \{#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats_responses_200_application-json_data_vibeworkbytimestat_messages_to_agents_count\}

_Example:_

```
640
```

###### spreadsheets_count \{#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats_responses_200_application-json_data_vibeworkbytimestat_spreadsheets_count\}

_Example:_

```
15
```

###### time_bucket \{#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats_responses_200_application-json_data_vibeworkbytimestat_time_bucket\}

_Example:_

```
2025-12-17T00:00:00Z
```

###### unique_agents_count \{#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats_responses_200_application-json_data_vibeworkbytimestat_unique_agents_count\}

_Example:_

```
12
```

###### unique_conversations_count \{#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats_responses_200_application-json_data_vibeworkbytimestat_unique_conversations_count\}

_Example:_

```
312
```

###### unique_users_count \{#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats_responses_200_application-json_data_vibeworkbytimestat_unique_users_count\}

_Example:_

```
128
```

###### end_time \{#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats_responses_200_application-json_end_time\}

End of the queried window, as a Unix timestamp in seconds.

_Example:_

```
1767225600
```

###### start_time \{#operation-get_by_time_stats_v1_admin_analytics_vibe_work_usage_by_time_stats_responses_200_application-json_start_time\}

Start of the queried window, as a Unix timestamp in seconds.

_Example:_

```
1764547200
```
