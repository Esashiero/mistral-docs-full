# Beta Admin Billing

Source: /api/endpoint/beta/admin/billing

> (beta) Admin API - manage spend limits, rate limits and roles. Requires an admin API key.

## Beta Admin Billing Endpoints

(beta) Admin API - manage spend limits, rate limits and roles. Requires an admin API key.

### <b>POST</b> /v1/admin/usage/query \{#operation-users_api_admin_usage_query_usage\}

_Detailed Usage Query_

Query the organization's detailed usage for a required time range.

Optional filters, caller-selected grouping and time buckets, pagination, aggregates, and distinct API-call counts
are supported. The response contains usage quantities only; it does not include prices, currency, or calculated
costs. For a fixed monthly report with pricing, use `GET /v1/admin/usage`.

cURL

```curl
curl https://api.mistral.ai/v1/admin/usage/query \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "end": "2026-09-01T00:00:00Z",
  "start": "2026-08-01T00:00:00Z"
}'
```

#### Security \{#operation-users_api_admin_usage_query_usage_security\}

###### AdminApiKey \{#operation-users_api_admin_usage_query_usage_security_adminapikey\}

#### Request Example \{#operation-users_api_admin_usage_query_usage_request-examples\}

```json
{
  "end": "2026-09-01T00:00:00Z",
  "start": "2026-08-01T00:00:00Z"
}
```

#### Request Body \{#operation-users_api_admin_usage_query_usage_request\}

###### api_key_id \{#operation-users_api_admin_usage_query_usage_request_api_key_id\}

API key IDs to include.

###### api_zone \{#operation-users_api_admin_usage_query_usage_request_api_zone\}

Inference regions to include.

###### billing_display_name \{#operation-users_api_admin_usage_query_usage_request_billing_display_name\}

Customer-facing billing metric names to include.

###### billing_group \{#operation-users_api_admin_usage_query_usage_request_billing_group\}

Billing metric components to include.

###### billing_metric \{#operation-users_api_admin_usage_query_usage_request_billing_metric\}

Billing metric identifiers to include.

###### end \{#operation-users_api_admin_usage_query_usage_request_end\}

Exclusive end of the usage interval.

_Example:_

```
2026-09-01T00:00:00Z
```

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filters \{#operation-users_api_admin_usage_query_usage_request_filters\}

Additional inclusion or exclusion filters applied alongside the dimension fields.

##### AdminUsageQueryFilter \{#operation-users_api_admin_usage_query_usage_request_filters_adminusagequeryfilter\}

###### field \{#operation-users_api_admin_usage_query_usage_request_filters_adminusagequeryfilter_field\}

Usage dimension to filter.

_Example:_

```
billing_metric
```

###### operator \{#operation-users_api_admin_usage_query_usage_request_filters_adminusagequeryfilter_operator\}

Whether rows must match or must not match the supplied values.

_Example:_

```
is
```

###### values \{#operation-users_api_admin_usage_query_usage_request_filters_adminusagequeryfilter_values\}

Accepted or excluded values. Use null to filter missing dimension values.

###### group_by \{#operation-users_api_admin_usage_query_usage_request_group_by\}

Dimensions used to group the returned usage rows.

###### include_aggregates \{#operation-users_api_admin_usage_query_usage_request_include_aggregates\}

Return aggregates computed over the complete filtered result set.

_Example:_

```
true
```

_Default Value:_ `false`

###### include_nb_api_calls \{#operation-users_api_admin_usage_query_usage_request_include_nb_api_calls\}

Include the number of distinct API calls in grouped rows and aggregates.

_Example:_

```
true
```

_Default Value:_ `false`

###### limit \{#operation-users_api_admin_usage_query_usage_request_limit\}

Maximum number of grouped rows to return.

_Example:_

```
1000
```

###### offset \{#operation-users_api_admin_usage_query_usage_request_offset\}

Number of grouped rows to skip.

_Example:_

```
0
```

###### organization_id \{#operation-users_api_admin_usage_query_usage_request_organization_id\}

Organization IDs to include within the authenticated customer.

###### service_account_id \{#operation-users_api_admin_usage_query_usage_request_service_account_id\}

Service account IDs to include.

###### service_tier \{#operation-users_api_admin_usage_query_usage_request_service_tier\}

Service tiers to include.

###### start \{#operation-users_api_admin_usage_query_usage_request_start\}

Inclusive start of the usage interval.

_Example:_

```
2026-08-01T00:00:00Z
```

###### time_bucket \{#operation-users_api_admin_usage_query_usage_request_time_bucket\}

Time interval used to bucket grouped rows.

_Example:_

```
day
```

###### untracked \{#operation-users_api_admin_usage_query_usage_request_untracked\}

Filter by attribution status. Omit or use null to include both tracked and untracked usage.

_Example:_

```
false
```

###### usage_type \{#operation-users_api_admin_usage_query_usage_request_usage_type\}

Usage event types to include.

###### user_id \{#operation-users_api_admin_usage_query_usage_request_user_id\}

User IDs to include.

###### workspace_ids \{#operation-users_api_admin_usage_query_usage_request_workspace_ids\}

Workspace IDs to include. Use null to include usage without a workspace.

#### Responses Examples \{#operation-users_api_admin_usage_query_usage_responses-examples\}

200

```json
{
  "groups": [
    {}
  ],
  "metadata": {
    "has_more": "false",
    "query_params": {
      "end": "2026-09-01T00:00:00Z",
      "start": "2026-08-01T00:00:00Z"
    }
  }
}
```

#### Responses \{#operation-users_api_admin_usage_query_usage_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### aggregates \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_aggregates\}

Aggregates over the complete filtered result set when requested.

##### UsageQueryAggregatesOUT \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_aggregates_usagequeryaggregatesout\}

Aggregates over the complete filtered result set when requested.

###### customer_count \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_aggregates_usagequeryaggregatesout_customer_count\}

Number of matching customers.

_Example:_

```
1
```

###### total_api_calls \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_aggregates_usagequeryaggregatesout_total_api_calls\}

Total number of distinct API calls.

_Example:_

```
10
```

###### total_count \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_aggregates_usagequeryaggregatesout_total_count\}

Total number of matching usage records.

_Example:_

```
12
```

###### total_value \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_aggregates_usagequeryaggregatesout_total_value\}

Total usage value across all matching rows.

_Example:_

```
1500
```

###### usage_type_count \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_aggregates_usagequeryaggregatesout_usage_type_count\}

Number of matching usage types.

_Example:_

```
2
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### groups \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups\}

Grouped usage rows.

##### UsageQueryRowOUT \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout\}

###### api_key_id \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_api_key_id\}

API key ID.

_Example:_

```
api-key-id
```

###### api_zone \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_api_zone\}

Inference region.

_Example:_

```
us
```

###### billing_display_name \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_billing_display_name\}

Customer-facing billing metric name.

_Example:_

```
mistral-large-latest
```

###### billing_group \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_billing_group\}

Billing metric component.

_Example:_

```
input
```

###### billing_metric \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_billing_metric\}

Billing metric identifier.

_Example:_

```
mistral-large
```

###### call_source \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_call_source\}

Product source of the call.

_Example:_

```
api
```

###### call_type \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_call_type\}

Type of call within its source.

_Example:_

```
completion
```

###### count \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_count\}

Number of usage records in this row.

_Example:_

```
12
```

###### customer_id \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_customer_id\}

Customer ID for this row.

_Example:_

```
customer-id
```

###### customer_tier \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_customer_tier\}

Customer tier.

_Example:_

```
enterprise
```

###### nb_api_calls \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_nb_api_calls\}

Number of distinct API calls.

_Example:_

```
10
```

###### organization_id \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_organization_id\}

Organization ID.

_Example:_

```
organization-id
```

###### resource_id \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_resource_id\}

ID of the resource the usage is attributed to, such as a workflow ID.

_Example:_

```
0199a6f5-7c3e-7b1a-9d2e-4f5a6b7c8d9e
```

###### resource_version \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_resource_version\}

Version of the resource the usage is attributed to, when the resource is versioned.

_Example:_

```
1
```

###### service_account_id \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_service_account_id\}

Service account ID.

_Example:_

```
service-account-id
```

###### service_tier \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_service_tier\}

Service tier.

_Example:_

```
standard
```

###### time_bucket \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_time_bucket\}

Start of the UTC time bucket, expressed using the request start timestamp's UTC offset.

_Example:_

```
2026-08-01T00:00:00Z
```

###### timestamp \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_timestamp\}

Timestamp of an unbucketed usage row, expressed using the request start timestamp's UTC offset.

_Example:_

```
2026-08-01T12:00:00Z
```

###### untracked \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_untracked\}

Whether attribution was unavailable.

_Example:_

```
false
```

###### usage_type \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_usage_type\}

Usage event type.

_Example:_

```
usage
```

###### user_agent \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_user_agent\}

Harness identified from the request User-Agent header.

_Example:_

```
claude_code
```

###### user_id \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_user_id\}

User ID.

_Example:_

```
user-id
```

###### value \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_value\}

Total usage value for this row.

_Example:_

```
1500
```

###### workspace_id \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout_workspace_id\}

Workspace ID.

_Example:_

```
workspace-id
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### metadata \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata\}

##### UsageQueryMetadataOUT \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout\}

###### has_more \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_has_more\}

Whether another page of grouped rows is available.

_Example:_

```
false
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### query_params \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params\}

##### UsageQueryParamsOUT \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout\}

###### api_key_id \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_api_key_id\}

API key IDs to include.

###### api_zone \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_api_zone\}

Inference regions to include.

###### billing_display_name \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_billing_display_name\}

Customer-facing billing metric names to include.

###### billing_group \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_billing_group\}

Billing metric components to include.

###### billing_metric \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_billing_metric\}

Billing metric identifiers to include.

###### customer_id \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_customer_id\}

Customer scope derived from the authenticated Admin API key.

_Example:_

```
69bc23d6-4db3-47ad-9cce-bda1b24509f2
```

###### end \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_end\}

Exclusive end of the queried interval.

_Example:_

```
2026-09-01T00:00:00Z
```

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### filters \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_filters\}

Additional inclusion or exclusion filters applied alongside the dimension fields.

##### AdminUsageQueryFilter \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_filters_adminusagequeryfilter\}

###### field \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_filters_adminusagequeryfilter_field\}

Usage dimension to filter.

_Example:_

```
billing_metric
```

###### operator \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_filters_adminusagequeryfilter_operator\}

Whether rows must match or must not match the supplied values.

_Example:_

```
is
```

###### values \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_filters_adminusagequeryfilter_values\}

Accepted or excluded values. Use null to filter missing dimension values.

###### group_by \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_group_by\}

Dimensions used to group the returned usage rows.

###### include_nb_api_calls \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_include_nb_api_calls\}

Whether distinct API-call counts were requested.

_Example:_

```
true
```

_Default Value:_ `false`

###### limit \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_limit\}

Applied row limit.

_Example:_

```
1000
```

###### offset \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_offset\}

Applied row offset.

_Example:_

```
0
```

###### organization_id \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_organization_id\}

Organization IDs to include within the authenticated customer.

###### service_account_id \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_service_account_id\}

Service account IDs to include.

###### service_tier \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_service_tier\}

Service tiers to include.

###### start \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_start\}

Inclusive start of the queried interval.

_Example:_

```
2026-08-01T00:00:00Z
```

###### time_bucket \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_time_bucket\}

Time interval used to bucket grouped rows.

_Example:_

```
day
```

###### untracked \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_untracked\}

Applied attribution filter.

_Example:_

```
false
```

###### usage_type \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_usage_type\}

Usage event types to include.

###### user_id \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_user_id\}

User IDs to include.

###### workspace_ids \{#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout_query_params_usagequeryparamsout_workspace_ids\}

Workspace IDs to include. Use null to include usage without a workspace.

### <b>GET</b> /v1/admin/budget/seats \{#operation-admin_list_seat_budgets\}

_List Seat Budgets_

List each seat's month on the organization's API and Vibe budgets, with the user who holds it: what it used, its
cap and when it resets, largest use first.

On a plan with seats (Team). Every seat is listed, $0 used included: held ones with their holder, empty ones with
none (`unassigned_seats` counts them). What seats removed since used is in `removed_seats_used`. Before the plan
enforces each seat's month, the list is empty and the amounts are null.

cURL

```curl
curl https://api.mistral.ai/v1/admin/budget/seats \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-admin_list_seat_budgets_security\}

###### AdminApiKey \{#operation-admin_list_seat_budgets_security_adminapikey\}

#### Parameters \{#operation-admin_list_seat_budgets_parameters\}

###### user_id \{#operation-admin_list_seat_budgets_parameters_user_id\}

Only the seats these users hold (up to 100).

###### page \{#operation-admin_list_seat_budgets_parameters_page\}

The page to return.

###### page_size \{#operation-admin_list_seat_budgets_parameters_page_size\}

The most results on a page.

#### Responses Examples \{#operation-admin_list_seat_budgets_responses-examples\}

200

```json
{
  "api_amount": null,
  "currency": "EUR",
  "page": "1",
  "page_size": "25",
  "removed_seats_used": null,
  "resets_at": "2027-01-01T00:00:00Z",
  "seats": [
    {
      "api": {
        "amount": null,
        "counts_for": "user",
        "name": "week",
        "resets_at": null,
        "usage_percentage": "40",
        "used": null
      },
      "seat_uuid": "0b5d9e7a-3f1c-4c2e-8a6b-2d4f6e8a0c13",
      "user_id": null,
      "vibe": {
        "amount": null,
        "counts_for": "user",
        "name": "week",
        "resets_at": null,
        "usage_percentage": "40",
        "used": null
      }
    }
  ],
  "total": "3",
  "unassigned_seats": null,
  "vibe_amount": null
}
```

#### Responses \{#operation-admin_list_seat_budgets_responses\}

200

Successful Response

###### api_amount \{#operation-admin_list_seat_budgets_responses_200_application-json_api_amount\}

What the API budget pays at most for each seat in its month, the same for every seat, in the budget currency. Null when the plan gives no month per seat on the API budget, or doesn't enforce it yet.

_Example:_

```
30
```

###### currency \{#operation-admin_list_seat_budgets_responses_200_application-json_currency\}

ISO 4217 currency code of the amounts.

_Example:_

```
EUR
```

###### page \{#operation-admin_list_seat_budgets_responses_200_application-json_page\}

The page returned.

_Example:_

```
1
```

###### page_size \{#operation-admin_list_seat_budgets_responses_200_application-json_page_size\}

The most seats on a page.

_Example:_

```
25
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### removed_seats_used \{#operation-admin_list_seat_budgets_responses_200_application-json_removed_seats_used\}

What seats removed since used of their months this period, in no row: the rows and this add up to the organization's seat use (a seat two users hold counts in each of their rows). Before Dashboard sends the organization's seats, also what seats no one holds used, as those aren't rows then. Null when no month per seat applies.

##### SeatsUseJSON \{#operation-admin_list_seat_budgets_responses_200_application-json_removed_seats_used_seatsusejson\}

What seats removed since used of their months this period, in no row: the rows and this add up to the organization's seat use (a seat two users hold counts in each of their rows). Before Dashboard sends the organization's seats, also what seats no one holds used, as those aren't rows then. Null when no month per seat applies.

###### api \{#operation-admin_list_seat_budgets_responses_200_application-json_removed_seats_used_seatsusejson_api\}

On the API budget, in the budget currency. Null when the plan gives no month per seat on it.

_Example:_

```
12.5
```

###### vibe \{#operation-admin_list_seat_budgets_responses_200_application-json_removed_seats_used_seatsusejson_vibe\}

On the Vibe budget, as `api`.

_Example:_

```
40
```

###### resets_at \{#operation-admin_list_seat_budgets_responses_200_application-json_resets_at\}

When every seat's month resets: the end of the organization's billing period.

_Example:_

```
2027-01-01T00:00:00Z
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### seats \{#operation-admin_list_seat_budgets_responses_200_application-json_seats\}

This page of the organization's seats, $0 used included: held ones with their holder (a seat two users hold has a row for each), empty ones with a null `user_id` and what they used before their holder left; largest use first, in the budget currency on both budgets.

##### SeatBudgetJSON \{#operation-admin_list_seat_budgets_responses_200_application-json_seats_seatbudgetjson\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### api \{#operation-admin_list_seat_budgets_responses_200_application-json_seats_seatbudgetjson_api\}

##### BudgetWindow \{#operation-admin_list_seat_budgets_responses_200_application-json_seats_seatbudgetjson_api_budgetwindow\}

###### amount \{#operation-admin_list_seat_budgets_responses_200_application-json_seats_seatbudgetjson_api_budgetwindow_amount\}

What the budget pays at most in the window, in the budget currency.

_Example:_

```
300
```

###### counts_for \{#operation-admin_list_seat_budgets_responses_200_application-json_seats_seatbudgetjson_api_budgetwindow_counts_for\}

Whose usage the window counts: `customer` (the organization), `seat` (one seat, on a plan with seats: the seat the user asking holds, or the seat listed) or `user` (the user asking, alone).

_Example:_

```
user
```

###### name \{#operation-admin_list_seat_budgets_responses_200_application-json_seats_seatbudgetjson_api_budgetwindow_name\}

The window: `month` for the budget's billing period (a member's seat month included, there), `seat_month` for a seat's own month in the list of the organization's seats, or a window inside the month, such as `week` or `5h`. A name this list doesn't show today may come later.

_Example:_

```
week
```

###### resets_at \{#operation-admin_list_seat_budgets_responses_200_application-json_seats_seatbudgetjson_api_budgetwindow_resets_at\}

When the window resets. Null for a user's window that starts with their next request.

_Example:_

```
2026-12-14T09:00:00Z
```

###### usage_percentage \{#operation-admin_list_seat_budgets_responses_200_application-json_seats_seatbudgetjson_api_budgetwindow_usage_percentage\}

Percentage of the window's amount used (0-100).

_Example:_

```
40
```

###### used \{#operation-admin_list_seat_budgets_responses_200_application-json_seats_seatbudgetjson_api_budgetwindow_used\}

What the budget has paid in the window, in the budget currency.

_Example:_

```
120
```

###### seat_uuid \{#operation-admin_list_seat_budgets_responses_200_application-json_seats_seatbudgetjson_seat_uuid\}

The seat.

_Example:_

```
0b5d9e7a-3f1c-4c2e-8a6b-2d4f6e8a0c13
```

###### user_id \{#operation-admin_list_seat_budgets_responses_200_application-json_seats_seatbudgetjson_user_id\}

The user who holds the seat now. Null for an empty seat.

_Example:_

```
6e1f1d2c-0b8a-4b7e-9d1c-3c5f0a9e7b21
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### vibe \{#operation-admin_list_seat_budgets_responses_200_application-json_seats_seatbudgetjson_vibe\}

##### BudgetWindow \{#operation-admin_list_seat_budgets_responses_200_application-json_seats_seatbudgetjson_vibe_budgetwindow\}

###### amount \{#operation-admin_list_seat_budgets_responses_200_application-json_seats_seatbudgetjson_vibe_budgetwindow_amount\}

What the budget pays at most in the window, in the budget currency.

_Example:_

```
300
```

###### counts_for \{#operation-admin_list_seat_budgets_responses_200_application-json_seats_seatbudgetjson_vibe_budgetwindow_counts_for\}

Whose usage the window counts: `customer` (the organization), `seat` (one seat, on a plan with seats: the seat the user asking holds, or the seat listed) or `user` (the user asking, alone).

_Example:_

```
user
```

###### name \{#operation-admin_list_seat_budgets_responses_200_application-json_seats_seatbudgetjson_vibe_budgetwindow_name\}

The window: `month` for the budget's billing period (a member's seat month included, there), `seat_month` for a seat's own month in the list of the organization's seats, or a window inside the month, such as `week` or `5h`. A name this list doesn't show today may come later.

_Example:_

```
week
```

###### resets_at \{#operation-admin_list_seat_budgets_responses_200_application-json_seats_seatbudgetjson_vibe_budgetwindow_resets_at\}

When the window resets. Null for a user's window that starts with their next request.

_Example:_

```
2026-12-14T09:00:00Z
```

###### usage_percentage \{#operation-admin_list_seat_budgets_responses_200_application-json_seats_seatbudgetjson_vibe_budgetwindow_usage_percentage\}

Percentage of the window's amount used (0-100).

_Example:_

```
40
```

###### used \{#operation-admin_list_seat_budgets_responses_200_application-json_seats_seatbudgetjson_vibe_budgetwindow_used\}

What the budget has paid in the window, in the budget currency.

_Example:_

```
120
```

###### total \{#operation-admin_list_seat_budgets_responses_200_application-json_total\}

How many seats there are to list, the `user_id` filter applied.

_Example:_

```
3
```

###### unassigned_seats \{#operation-admin_list_seat_budgets_responses_200_application-json_unassigned_seats\}

How many of the organization's seats are empty: the rows with a null `user_id`, all pages and no filter. Before Dashboard sends the organization's seats, the seats less the held ones, with no row of their own. Null when no month per seat applies.

_Example:_

```
2
```

###### vibe_amount \{#operation-admin_list_seat_budgets_responses_200_application-json_vibe_amount\}

What the Vibe budget pays at most for each seat in its month, as `api_amount` for the API budget.

_Example:_

```
300
```

### <b>GET</b> /v1/admin/spending-cap \{#operation-admin_get_spending_cap\}

_Get Admin Spending Cap_

Get the organization's spending cap, the monthly cap on what it is billed beyond its included usage, with
this month's billed usage.

The spending limits, which count all usage, are at `/v1/admin/spending-limits`.

cURL

```curl
curl https://api.mistral.ai/v1/admin/spending-cap \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-admin_get_spending_cap_security\}

###### AdminApiKey \{#operation-admin_get_spending_cap_security_adminapikey\}

#### Responses Examples \{#operation-admin_get_spending_cap_responses-examples\}

200

```json
{
  "limits": {
    "completion": {
      "monthly_limit_reached": false,
      "no_monthly_limit": false,
      "total_usage": 87,
      "usage": 14,
      "usage_limit": null,
      "vibe_usage": 56
    },
    "currency": "USD",
    "last_payment_failure": false,
    "last_payment_failure_protection": false
  }
}
```

#### Responses \{#operation-admin_get_spending_cap_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### limits \{#operation-admin_get_spending_cap_responses_200_application-json_limits\}

##### SpendingCapLimits \{#operation-admin_get_spending_cap_responses_200_application-json_limits_spendingcaplimits\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### completion \{#operation-admin_get_spending_cap_responses_200_application-json_limits_spendingcaplimits_completion\}

##### SpendingCapUsage \{#operation-admin_get_spending_cap_responses_200_application-json_limits_spendingcaplimits_completion_spendingcapusage\}

###### monthly_limit_reached \{#operation-admin_get_spending_cap_responses_200_application-json_limits_spendingcaplimits_completion_spendingcapusage_monthly_limit_reached\}

Whether this month's billed usage has reached the cap.

###### no_monthly_limit \{#operation-admin_get_spending_cap_responses_200_application-json_limits_spendingcaplimits_completion_spendingcapusage_no_monthly_limit\}

Whether no spending cap is set.

###### total_usage \{#operation-admin_get_spending_cap_responses_200_application-json_limits_spendingcaplimits_completion_spendingcapusage_total_usage\}

Usage billed this month beyond the included usage.

###### usage \{#operation-admin_get_spending_cap_responses_200_application-json_limits_spendingcaplimits_completion_spendingcapusage_usage\}

Usage billed this month beyond the included usage.

###### usage_limit \{#operation-admin_get_spending_cap_responses_200_application-json_limits_spendingcaplimits_completion_spendingcapusage_usage_limit\}

The spending cap, or null when none is set.

###### vibe_usage \{#operation-admin_get_spending_cap_responses_200_application-json_limits_spendingcaplimits_completion_spendingcapusage_vibe_usage\}

Always 0: Vibe usage is included in `usage`.

###### currency \{#operation-admin_get_spending_cap_responses_200_application-json_limits_spendingcaplimits_currency\}

The currency of every amount.

_Example:_

```
USD
```

###### last_payment_failure \{#operation-admin_get_spending_cap_responses_200_application-json_limits_spendingcaplimits_last_payment_failure\}

Whether the latest payment attempt failed.

###### last_payment_failure_protection \{#operation-admin_get_spending_cap_responses_200_application-json_limits_spendingcaplimits_last_payment_failure_protection\}

Whether API access stays on when a payment fails.

### <b>POST</b> /v1/admin/spending-cap \{#operation-admin_update_spending_cap\}

_Update Admin Spending Cap_

Set or remove the organization's spending cap, the monthly cap on what it is billed beyond its included usage.

The spending limits, which count all usage, are at `/v1/admin/spending-limits`.

cURL

```curl
curl https://api.mistral.ai/v1/admin/spending-cap \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "amount": 87
}'
```

#### Security \{#operation-admin_update_spending_cap_security\}

###### AdminApiKey \{#operation-admin_update_spending_cap_security_adminapikey\}

#### Request Example \{#operation-admin_update_spending_cap_request-examples\}

```json
{
  "amount": 87
}
```

#### Request Body \{#operation-admin_update_spending_cap_request\}

###### amount \{#operation-admin_update_spending_cap_request_amount\}

The monthly cap on what the organization is billed beyond its included usage.

###### no_monthly_limit \{#operation-admin_update_spending_cap_request_no_monthly_limit\}

Whether to remove the cap. `amount` is then ignored.

_Default Value:_ `false`

#### Responses Examples \{#operation-admin_update_spending_cap_responses-examples\}

200

```json
{
  "limits": {
    "completion": {
      "monthly_limit_reached": false,
      "no_monthly_limit": false,
      "total_usage": 87,
      "usage": 14,
      "usage_limit": null,
      "vibe_usage": 56
    },
    "currency": "USD",
    "last_payment_failure": false,
    "last_payment_failure_protection": false
  }
}
```

#### Responses \{#operation-admin_update_spending_cap_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### limits \{#operation-admin_update_spending_cap_responses_200_application-json_limits\}

##### SpendingCapLimits \{#operation-admin_update_spending_cap_responses_200_application-json_limits_spendingcaplimits\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### completion \{#operation-admin_update_spending_cap_responses_200_application-json_limits_spendingcaplimits_completion\}

##### SpendingCapUsage \{#operation-admin_update_spending_cap_responses_200_application-json_limits_spendingcaplimits_completion_spendingcapusage\}

###### monthly_limit_reached \{#operation-admin_update_spending_cap_responses_200_application-json_limits_spendingcaplimits_completion_spendingcapusage_monthly_limit_reached\}

Whether this month's billed usage has reached the cap.

###### no_monthly_limit \{#operation-admin_update_spending_cap_responses_200_application-json_limits_spendingcaplimits_completion_spendingcapusage_no_monthly_limit\}

Whether no spending cap is set.

###### total_usage \{#operation-admin_update_spending_cap_responses_200_application-json_limits_spendingcaplimits_completion_spendingcapusage_total_usage\}

Usage billed this month beyond the included usage.

###### usage \{#operation-admin_update_spending_cap_responses_200_application-json_limits_spendingcaplimits_completion_spendingcapusage_usage\}

Usage billed this month beyond the included usage.

###### usage_limit \{#operation-admin_update_spending_cap_responses_200_application-json_limits_spendingcaplimits_completion_spendingcapusage_usage_limit\}

The spending cap, or null when none is set.

###### vibe_usage \{#operation-admin_update_spending_cap_responses_200_application-json_limits_spendingcaplimits_completion_spendingcapusage_vibe_usage\}

Always 0: Vibe usage is included in `usage`.

###### currency \{#operation-admin_update_spending_cap_responses_200_application-json_limits_spendingcaplimits_currency\}

The currency of every amount.

_Example:_

```
USD
```

###### last_payment_failure \{#operation-admin_update_spending_cap_responses_200_application-json_limits_spendingcaplimits_last_payment_failure\}

Whether the latest payment attempt failed.

###### last_payment_failure_protection \{#operation-admin_update_spending_cap_responses_200_application-json_limits_spendingcaplimits_last_payment_failure_protection\}

Whether API access stays on when a payment fails.

### <b>GET</b> /v1/admin/spending-limits \{#operation-admin_list_spending_limits\}

_List Spending Limits_

List the organization's spending limits. Each one's spend is at `/v1/admin/spending-limits/\{limit_id\}/spend`.
Exemptions are listed at `/v1/admin/spending-limits/exemptions`.

These limits count all usage, the included usage too. The monthly cap on what the organization is billed beyond its
included usage is a different limit, the spending cap: `/v1/admin/spending-cap`.

cURL

```curl
curl https://api.mistral.ai/v1/admin/spending-limits \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-admin_list_spending_limits_security\}

###### AdminApiKey \{#operation-admin_list_spending_limits_security_adminapikey\}

#### Parameters \{#operation-admin_list_spending_limits_parameters\}

###### scope \{#operation-admin_list_spending_limits_parameters_scope\}

What the limit applies to: the organization, a workspace, a user group, a user or an API key.

###### subject_id \{#operation-admin_list_spending_limits_parameters_subject_id\}

Needs a scope.

###### page \{#operation-admin_list_spending_limits_parameters_page\}

The page to return.

###### page_size \{#operation-admin_list_spending_limits_parameters_page_size\}

The most results on a page.

#### Responses Examples \{#operation-admin_list_spending_limits_responses-examples\}

200

```json
{
  "limits": [
    {
      "amount": null,
      "anchor": "calendar",
      "anchor_at": null,
      "currency": "EUR",
      "email_admins": "true",
      "email_user": "false",
      "group_kind": "null",
      "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
      "locked": "false",
      "period": "minute",
      "period_count": "1",
      "product": "all",
      "resets_at": null,
      "scope": "org",
      "set_by_actor_metadata": [
        "consequat do"
      ],
      "set_by_actor_type": "HUMAN",
      "starts_at": "2026-11-19T10:00:00Z",
      "subject_id": null,
      "target": {
        "type": "USER"
      },
      "updated_at": "2026-11-19T10:00:00Z",
      "used": null
    }
  ],
  "page": "1",
  "page_size": "25",
  "total": "1"
}
```

#### Responses \{#operation-admin_list_spending_limits_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### limits \{#operation-admin_list_spending_limits_responses_200_application-json_limits\}

The limits on this page.

##### AdminLimitOut \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout\}

###### amount \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_amount\}

The limit, in `currency`. `null` for an exemption.

_Example:_

```
100
```

###### anchor \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_anchor\}

Where a limit's windows are counted from.

###### anchor_at \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_anchor_at\}

With anchor `start`: when windows start.

_Example:_

```
null
```

###### currency \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_currency\}

###### email_admins \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_email_admins\}

Whether the admins get the limit's emails.

_Example:_

```
true
```

###### email_user \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_email_user\}

Whether the user gets the limit's emails.

_Example:_

```
false
```

###### group_kind \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_group_kind\}

Deprecated: read `target`. User group limits only.

_Example:_

```
null
```

###### id \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_id\}

The limit's ID.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### locked \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_locked\}

Whether Mistral set the limit: it can't be changed or deleted through this API.

_Example:_

```
false
```

###### period \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_period\}

The unit of a limit's window, in UTC: the window is period_count of them (six hours are hour×6, a quarter
month×3).

###### period_count \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_period_count\}

How many periods a window lasts.

_Example:_

```
1
```

###### product \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_product\}

###### resets_at \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_resets_at\}

When the current window ends. `null` for a fixed amount, which never resets, and for windows from first use that aren't one subject's. Deprecated: read it from `/v1/admin/spending-limits/\{limit_id\}/spend`. `null` while the spend can't be read.

_Example:_

```
2026-12-01T00:00:00Z
```

###### scope \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_scope\}

###### set_by_actor_metadata \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_set_by_actor_metadata\}

Who last saved the limit: their IDs.

###### set_by_actor_type \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_set_by_actor_type\}

###### starts_at \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_starts_at\}

When the limit was saved: spend from before may not count toward it.

_Example:_

```
2026-11-19T10:00:00Z
```

###### subject_id \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_subject_id\}

Deprecated: read `target`. The workspace, user group, user or API key the limit applies to. Left out for the organization, and for the default every user (scope `user`), or every API key (scope `api_key`), without a limit of their own gets.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### target \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_target\}

##### LimitTarget \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_target_limittarget\}

###### group_kind \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_target_limittarget_group_kind\}

Deprecated: read `target`. User group limits only.

_Example:_

```
null
```

###### id \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_target_limittarget_id\}

The workspace, user group, user or API key. Required for those types, left out for the others.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### type \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_target_limittarget_type\}

###### updated_at \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_updated_at\}

When the limit was last saved.

_Example:_

```
2026-11-19T10:00:00Z
```

###### used \{#operation-admin_list_spending_limits_responses_200_application-json_limits_adminlimitout_used\}

Spent in the current window, in `currency`. `null` when each user or key is counted on their own (the defaults, a group's allowance for each member) and for an exemption. Deprecated: read it from `/v1/admin/spending-limits/\{limit_id\}/spend`. `null` while the spend can't be read.

_Example:_

```
42.17
```

###### page \{#operation-admin_list_spending_limits_responses_200_application-json_page\}

The page returned.

_Example:_

```
1
```

###### page_size \{#operation-admin_list_spending_limits_responses_200_application-json_page_size\}

The most limits on a page.

_Example:_

```
25
```

###### total \{#operation-admin_list_spending_limits_responses_200_application-json_total\}

How many limits match the request.

_Example:_

```
1
```

### <b>POST</b> /v1/admin/spending-limits \{#operation-admin_create_spending_limit\}

_Create Spending Limit_

Create a spending limit. A 409 names the limit the subject already has on that product and window.

These limits count all usage, the included usage too. The monthly cap on what the organization is billed beyond its
included usage is a different limit, the spending cap: `/v1/admin/spending-cap`.

The flat `scope`, `subject_id` and `group_kind` fields, with a null `amount` for an exemption, are still accepted
in place of `target`, but deprecated.

cURL

```curl
curl https://api.mistral.ai/v1/admin/spending-limits \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "amount": "100",
  "period": "minute",
  "target": {
    "type": "USER"
  }
}'
```

#### Security \{#operation-admin_create_spending_limit_security\}

###### AdminApiKey \{#operation-admin_create_spending_limit_security_adminapikey\}

#### Request Example \{#operation-admin_create_spending_limit_request-examples\}

```json
{
  "amount": "100",
  "period": "minute",
  "target": {
    "type": "USER"
  }
}
```

#### Request Body \{#operation-admin_create_spending_limit_request\}

###### amount \{#operation-admin_create_spending_limit_request_amount\}

The limit, a whole amount in the organization's currency. To exempt a user, an API key or a group's members from the defaults, use `/v1/admin/spending-limits/exemptions`.

_Example:_

```
100
```

###### anchor \{#operation-admin_create_spending_limit_request_anchor\}

Where a limit's windows are counted from.

###### anchor_at \{#operation-admin_create_spending_limit_request_anchor_at\}

With anchor `start` only, and required with it: when the first window starts.

_Example:_

```
2026-12-01T00:00:00Z
```

###### email_admins \{#operation-admin_create_spending_limit_request_email_admins\}

Whether the organization's admins (a workspace's admins, for a workspace limit) get an email at 90% and 100% of the limit. Left out: false for a user's limit and a group's allowance for each member, true for the others.

_Example:_

```
true
```

###### email_user \{#operation-admin_create_spending_limit_request_email_user\}

Whether the user gets an email at 90% and 100% of the limit. A user's limit and a group's allowance for each member only. Left out: true for those.

_Example:_

```
true
```

###### period \{#operation-admin_create_spending_limit_request_period\}

The unit of a limit's window, in UTC: the window is period_count of them (six hours are hour×6, a quarter
month×3).

###### period_count \{#operation-admin_create_spending_limit_request_period_count\}

How many periods a window lasts, for example 6 with `hour` for six hours. Left out: 1. A fixed amount takes none.

_Example:_

```
1
```

###### product \{#operation-admin_create_spending_limit_request_product\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### target \{#operation-admin_create_spending_limit_request_target\}

##### LimitTarget \{#operation-admin_create_spending_limit_request_target_limittarget\}

###### group_kind \{#operation-admin_create_spending_limit_request_target_limittarget_group_kind\}

Deprecated: read `target`. User group limits only.

_Example:_

```
null
```

###### id \{#operation-admin_create_spending_limit_request_target_limittarget_id\}

The workspace, user group, user or API key. Required for those types, left out for the others.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### type \{#operation-admin_create_spending_limit_request_target_limittarget_type\}

#### Responses Examples \{#operation-admin_create_spending_limit_responses-examples\}

201

```json
{
  "amount": null,
  "anchor": "calendar",
  "anchor_at": null,
  "currency": "EUR",
  "email_admins": "true",
  "email_user": "false",
  "group_kind": "null",
  "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "locked": "false",
  "period": "minute",
  "period_count": "1",
  "product": "all",
  "resets_at": null,
  "scope": "org",
  "set_by_actor_metadata": [
    "consequat do"
  ],
  "set_by_actor_type": "HUMAN",
  "starts_at": "2026-11-19T10:00:00Z",
  "subject_id": null,
  "target": {
    "type": "USER"
  },
  "updated_at": "2026-11-19T10:00:00Z",
  "used": null
}
```

#### Server-Side Events \{#operation-admin_create_spending_limit_responses\}

201

Successful Response

###### amount \{#operation-admin_create_spending_limit_responses_201_application-json_amount\}

The limit, in `currency`. `null` for an exemption.

_Example:_

```
100
```

###### anchor \{#operation-admin_create_spending_limit_responses_201_application-json_anchor\}

Where a limit's windows are counted from.

###### anchor_at \{#operation-admin_create_spending_limit_responses_201_application-json_anchor_at\}

With anchor `start`: when windows start.

_Example:_

```
null
```

###### currency \{#operation-admin_create_spending_limit_responses_201_application-json_currency\}

###### email_admins \{#operation-admin_create_spending_limit_responses_201_application-json_email_admins\}

Whether the admins get the limit's emails.

_Example:_

```
true
```

###### email_user \{#operation-admin_create_spending_limit_responses_201_application-json_email_user\}

Whether the user gets the limit's emails.

_Example:_

```
false
```

###### group_kind \{#operation-admin_create_spending_limit_responses_201_application-json_group_kind\}

Deprecated: read `target`. User group limits only.

_Example:_

```
null
```

###### id \{#operation-admin_create_spending_limit_responses_201_application-json_id\}

The limit's ID.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### locked \{#operation-admin_create_spending_limit_responses_201_application-json_locked\}

Whether Mistral set the limit: it can't be changed or deleted through this API.

_Example:_

```
false
```

###### period \{#operation-admin_create_spending_limit_responses_201_application-json_period\}

The unit of a limit's window, in UTC: the window is period_count of them (six hours are hour×6, a quarter
month×3).

###### period_count \{#operation-admin_create_spending_limit_responses_201_application-json_period_count\}

How many periods a window lasts.

_Example:_

```
1
```

###### product \{#operation-admin_create_spending_limit_responses_201_application-json_product\}

###### resets_at \{#operation-admin_create_spending_limit_responses_201_application-json_resets_at\}

When the current window ends. `null` for a fixed amount, which never resets, and for windows from first use that aren't one subject's. Deprecated: read it from `/v1/admin/spending-limits/\{limit_id\}/spend`. `null` while the spend can't be read.

_Example:_

```
2026-12-01T00:00:00Z
```

###### scope \{#operation-admin_create_spending_limit_responses_201_application-json_scope\}

###### set_by_actor_metadata \{#operation-admin_create_spending_limit_responses_201_application-json_set_by_actor_metadata\}

Who last saved the limit: their IDs.

###### set_by_actor_type \{#operation-admin_create_spending_limit_responses_201_application-json_set_by_actor_type\}

###### starts_at \{#operation-admin_create_spending_limit_responses_201_application-json_starts_at\}

When the limit was saved: spend from before may not count toward it.

_Example:_

```
2026-11-19T10:00:00Z
```

###### subject_id \{#operation-admin_create_spending_limit_responses_201_application-json_subject_id\}

Deprecated: read `target`. The workspace, user group, user or API key the limit applies to. Left out for the organization, and for the default every user (scope `user`), or every API key (scope `api_key`), without a limit of their own gets.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### target \{#operation-admin_create_spending_limit_responses_201_application-json_target\}

##### LimitTarget \{#operation-admin_create_spending_limit_responses_201_application-json_target_limittarget\}

###### group_kind \{#operation-admin_create_spending_limit_responses_201_application-json_target_limittarget_group_kind\}

Deprecated: read `target`. User group limits only.

_Example:_

```
null
```

###### id \{#operation-admin_create_spending_limit_responses_201_application-json_target_limittarget_id\}

The workspace, user group, user or API key. Required for those types, left out for the others.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### type \{#operation-admin_create_spending_limit_responses_201_application-json_target_limittarget_type\}

###### updated_at \{#operation-admin_create_spending_limit_responses_201_application-json_updated_at\}

When the limit was last saved.

_Example:_

```
2026-11-19T10:00:00Z
```

###### used \{#operation-admin_create_spending_limit_responses_201_application-json_used\}

Spent in the current window, in `currency`. `null` when each user or key is counted on their own (the defaults, a group's allowance for each member) and for an exemption. Deprecated: read it from `/v1/admin/spending-limits/\{limit_id\}/spend`. `null` while the spend can't be read.

_Example:_

```
42.17
```

### <b>GET</b> /v1/admin/spending-limits/applied \{#operation-admin_get_applied_spending_limits\}

_Get Applied Spending Limits_

The spending limits that hold a user, as requests are checked against them, with the user's usage.

cURL

```curl
curl https://api.mistral.ai/v1/admin/spending-limits/applied \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-admin_get_applied_spending_limits_security\}

###### AdminApiKey \{#operation-admin_get_applied_spending_limits_security_adminapikey\}

#### Parameters \{#operation-admin_get_applied_spending_limits_parameters\}

###### user_id \{#operation-admin_get_applied_spending_limits_parameters_user_id\}

The user.

#### Responses Examples \{#operation-admin_get_applied_spending_limits_responses-examples\}

200

```json
{
  "limits": [
    {
      "amount": null,
      "anchor": "calendar",
      "anchor_at": null,
      "currency": "EUR",
      "email_admins": "true",
      "email_user": "false",
      "group_kind": "null",
      "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
      "locked": "false",
      "period": "minute",
      "period_count": "1",
      "product": "all",
      "resets_at": null,
      "scope": "org",
      "set_by_actor_metadata": [
        "consequat do"
      ],
      "set_by_actor_type": "HUMAN",
      "starts_at": "2026-11-19T10:00:00Z",
      "subject_id": null,
      "target": {
        "type": "USER"
      },
      "updated_at": "2026-11-19T10:00:00Z",
      "used": null
    }
  ]
}
```

#### Responses \{#operation-admin_get_applied_spending_limits_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### limits \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits\}

The limits that hold the user, with the user's own usage: their own limits (or exemption), else their groups' allowances for each member, else the default every user gets, window by window.

##### AdminAppliedLimitOut \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout\}

###### amount \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_amount\}

The limit, in `currency`. `null` for an exemption.

_Example:_

```
100
```

###### anchor \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_anchor\}

Where a limit's windows are counted from.

###### anchor_at \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_anchor_at\}

With anchor `start`: when windows start.

_Example:_

```
null
```

###### currency \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_currency\}

###### email_admins \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_email_admins\}

Whether the admins get the limit's emails.

_Example:_

```
true
```

###### email_user \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_email_user\}

Whether the user gets the limit's emails.

_Example:_

```
false
```

###### group_kind \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_group_kind\}

Deprecated: read `target`. User group limits only.

_Example:_

```
null
```

###### id \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_id\}

The limit's ID.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### locked \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_locked\}

Whether Mistral set the limit: it can't be changed or deleted through this API.

_Example:_

```
false
```

###### period \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_period\}

The unit of a limit's window, in UTC: the window is period_count of them (six hours are hour×6, a quarter
month×3).

###### period_count \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_period_count\}

How many periods a window lasts.

_Example:_

```
1
```

###### product \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_product\}

###### resets_at \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_resets_at\}

When the current window ends. `null` for a fixed amount, which never resets, and for windows from first use that aren't one subject's.

_Example:_

```
2026-12-01T00:00:00Z
```

###### scope \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_scope\}

###### set_by_actor_metadata \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_set_by_actor_metadata\}

Who last saved the limit: their IDs.

###### set_by_actor_type \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_set_by_actor_type\}

###### starts_at \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_starts_at\}

When the limit was saved: spend from before may not count toward it.

_Example:_

```
2026-11-19T10:00:00Z
```

###### subject_id \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_subject_id\}

Deprecated: read `target`. The workspace, user group, user or API key the limit applies to. Left out for the organization, and for the default every user (scope `user`), or every API key (scope `api_key`), without a limit of their own gets.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### target \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_target\}

##### LimitTarget \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_target_limittarget\}

###### group_kind \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_target_limittarget_group_kind\}

Deprecated: read `target`. User group limits only.

_Example:_

```
null
```

###### id \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_target_limittarget_id\}

The workspace, user group, user or API key. Required for those types, left out for the others.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### type \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_target_limittarget_type\}

###### updated_at \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_updated_at\}

When the limit was last saved.

_Example:_

```
2026-11-19T10:00:00Z
```

###### used \{#operation-admin_get_applied_spending_limits_responses_200_application-json_limits_adminappliedlimitout_used\}

Spent in the current window, in `currency`. `null` when each user or key is counted on their own (the defaults, a group's allowance for each member) and for an exemption.

_Example:_

```
42.17
```

### <b>GET</b> /v1/admin/spending-limits/exemptions \{#operation-admin_list_spending_limit_exemptions\}

_List Spending Limit Exemptions_

List the organization's exemptions: the users, API keys and user groups' members freed from the defaults.

cURL

```curl
curl https://api.mistral.ai/v1/admin/spending-limits/exemptions \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-admin_list_spending_limit_exemptions_security\}

###### AdminApiKey \{#operation-admin_list_spending_limit_exemptions_security_adminapikey\}

#### Parameters \{#operation-admin_list_spending_limit_exemptions_parameters\}

###### page \{#operation-admin_list_spending_limit_exemptions_parameters_page\}

The page to return.

###### page_size \{#operation-admin_list_spending_limit_exemptions_parameters_page_size\}

The most results on a page.

#### Responses Examples \{#operation-admin_list_spending_limit_exemptions_responses-examples\}

200

```json
{
  "exemptions": [
    {
      "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
      "locked": "false",
      "set_by_actor_metadata": [
        "consequat do"
      ],
      "set_by_actor_type": "HUMAN",
      "starts_at": "2026-11-19T10:00:00Z",
      "target": {
        "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
        "type": "user"
      },
      "updated_at": "2026-11-19T10:00:00Z"
    }
  ],
  "page": "1",
  "page_size": "25",
  "total": "1"
}
```

#### Responses \{#operation-admin_list_spending_limit_exemptions_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### exemptions \{#operation-admin_list_spending_limit_exemptions_responses_200_application-json_exemptions\}

The exemptions on this page.

##### AdminExemptionOut \{#operation-admin_list_spending_limit_exemptions_responses_200_application-json_exemptions_adminexemptionout\}

###### id \{#operation-admin_list_spending_limit_exemptions_responses_200_application-json_exemptions_adminexemptionout_id\}

The exemption's ID.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### locked \{#operation-admin_list_spending_limit_exemptions_responses_200_application-json_exemptions_adminexemptionout_locked\}

Whether Mistral set the exemption: it can't be deleted through this API.

_Example:_

```
false
```

###### set_by_actor_metadata \{#operation-admin_list_spending_limit_exemptions_responses_200_application-json_exemptions_adminexemptionout_set_by_actor_metadata\}

Who saved the exemption: their IDs.

###### set_by_actor_type \{#operation-admin_list_spending_limit_exemptions_responses_200_application-json_exemptions_adminexemptionout_set_by_actor_type\}

###### starts_at \{#operation-admin_list_spending_limit_exemptions_responses_200_application-json_exemptions_adminexemptionout_starts_at\}

When the exemption was saved.

_Example:_

```
2026-11-19T10:00:00Z
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### target \{#operation-admin_list_spending_limit_exemptions_responses_200_application-json_exemptions_adminexemptionout_target\}

##### ExemptionTarget \{#operation-admin_list_spending_limit_exemptions_responses_200_application-json_exemptions_adminexemptionout_target_exemptiontarget\}

###### id \{#operation-admin_list_spending_limit_exemptions_responses_200_application-json_exemptions_adminexemptionout_target_exemptiontarget_id\}

The user, API key or user group.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### type \{#operation-admin_list_spending_limit_exemptions_responses_200_application-json_exemptions_adminexemptionout_target_exemptiontarget_type\}

###### updated_at \{#operation-admin_list_spending_limit_exemptions_responses_200_application-json_exemptions_adminexemptionout_updated_at\}

When the exemption was last saved.

_Example:_

```
2026-11-19T10:00:00Z
```

###### page \{#operation-admin_list_spending_limit_exemptions_responses_200_application-json_page\}

The page returned.

_Example:_

```
1
```

###### page_size \{#operation-admin_list_spending_limit_exemptions_responses_200_application-json_page_size\}

The most exemptions on a page.

_Example:_

```
25
```

###### total \{#operation-admin_list_spending_limit_exemptions_responses_200_application-json_total\}

How many exemptions the organization has.

_Example:_

```
1
```

### <b>POST</b> /v1/admin/spending-limits/exemptions \{#operation-admin_create_spending_limit_exemption\}

_Create Spending Limit Exemption_

Exempt a user or an API key from the default, or a user group's members from the default every user gets.

A user's exemption also frees them from their groups' limits for each member. A 409 names the exemption already
saved, or answers `error_code` 40021 when the subject has limits of its own: delete them first.

cURL

```curl
curl https://api.mistral.ai/v1/admin/spending-limits/exemptions \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "target": {
    "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
    "type": "user"
  }
}'
```

#### Security \{#operation-admin_create_spending_limit_exemption_security\}

###### AdminApiKey \{#operation-admin_create_spending_limit_exemption_security_adminapikey\}

#### Request Example \{#operation-admin_create_spending_limit_exemption_request-examples\}

```json
{
  "target": {
    "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
    "type": "user"
  }
}
```

#### Request Body \{#operation-admin_create_spending_limit_exemption_request\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### target \{#operation-admin_create_spending_limit_exemption_request_target\}

##### ExemptionTarget \{#operation-admin_create_spending_limit_exemption_request_target_exemptiontarget\}

###### id \{#operation-admin_create_spending_limit_exemption_request_target_exemptiontarget_id\}

The user, API key or user group.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### type \{#operation-admin_create_spending_limit_exemption_request_target_exemptiontarget_type\}

#### Responses Examples \{#operation-admin_create_spending_limit_exemption_responses-examples\}

201

```json
{
  "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "locked": "false",
  "set_by_actor_metadata": [
    "consequat do"
  ],
  "set_by_actor_type": "HUMAN",
  "starts_at": "2026-11-19T10:00:00Z",
  "target": {
    "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
    "type": "user"
  },
  "updated_at": "2026-11-19T10:00:00Z"
}
```

#### Server-Side Events \{#operation-admin_create_spending_limit_exemption_responses\}

201

Successful Response

###### id \{#operation-admin_create_spending_limit_exemption_responses_201_application-json_id\}

The exemption's ID.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### locked \{#operation-admin_create_spending_limit_exemption_responses_201_application-json_locked\}

Whether Mistral set the exemption: it can't be deleted through this API.

_Example:_

```
false
```

###### set_by_actor_metadata \{#operation-admin_create_spending_limit_exemption_responses_201_application-json_set_by_actor_metadata\}

Who saved the exemption: their IDs.

###### set_by_actor_type \{#operation-admin_create_spending_limit_exemption_responses_201_application-json_set_by_actor_type\}

###### starts_at \{#operation-admin_create_spending_limit_exemption_responses_201_application-json_starts_at\}

When the exemption was saved.

_Example:_

```
2026-11-19T10:00:00Z
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### target \{#operation-admin_create_spending_limit_exemption_responses_201_application-json_target\}

##### ExemptionTarget \{#operation-admin_create_spending_limit_exemption_responses_201_application-json_target_exemptiontarget\}

###### id \{#operation-admin_create_spending_limit_exemption_responses_201_application-json_target_exemptiontarget_id\}

The user, API key or user group.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### type \{#operation-admin_create_spending_limit_exemption_responses_201_application-json_target_exemptiontarget_type\}

###### updated_at \{#operation-admin_create_spending_limit_exemption_responses_201_application-json_updated_at\}

When the exemption was last saved.

_Example:_

```
2026-11-19T10:00:00Z
```

### <b>GET</b> /v1/admin/spending-limits/exemptions/\{exemption\_id\} \{#operation-admin_get_spending_limit_exemption\}

_Get Spending Limit Exemption_

Get an exemption.

cURL

```curl
curl https://api.mistral.ai/v1/admin/spending-limits/exemptions/{exemption_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-admin_get_spending_limit_exemption_security\}

###### AdminApiKey \{#operation-admin_get_spending_limit_exemption_security_adminapikey\}

#### Parameters \{#operation-admin_get_spending_limit_exemption_parameters\}

###### exemption_id \{#operation-admin_get_spending_limit_exemption_parameters_exemption_id\}

#### Responses Examples \{#operation-admin_get_spending_limit_exemption_responses-examples\}

200

```json
{
  "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "locked": "false",
  "set_by_actor_metadata": [
    "consequat do"
  ],
  "set_by_actor_type": "HUMAN",
  "starts_at": "2026-11-19T10:00:00Z",
  "target": {
    "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
    "type": "user"
  },
  "updated_at": "2026-11-19T10:00:00Z"
}
```

#### Responses \{#operation-admin_get_spending_limit_exemption_responses\}

200

Successful Response

###### id \{#operation-admin_get_spending_limit_exemption_responses_200_application-json_id\}

The exemption's ID.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### locked \{#operation-admin_get_spending_limit_exemption_responses_200_application-json_locked\}

Whether Mistral set the exemption: it can't be deleted through this API.

_Example:_

```
false
```

###### set_by_actor_metadata \{#operation-admin_get_spending_limit_exemption_responses_200_application-json_set_by_actor_metadata\}

Who saved the exemption: their IDs.

###### set_by_actor_type \{#operation-admin_get_spending_limit_exemption_responses_200_application-json_set_by_actor_type\}

###### starts_at \{#operation-admin_get_spending_limit_exemption_responses_200_application-json_starts_at\}

When the exemption was saved.

_Example:_

```
2026-11-19T10:00:00Z
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### target \{#operation-admin_get_spending_limit_exemption_responses_200_application-json_target\}

##### ExemptionTarget \{#operation-admin_get_spending_limit_exemption_responses_200_application-json_target_exemptiontarget\}

###### id \{#operation-admin_get_spending_limit_exemption_responses_200_application-json_target_exemptiontarget_id\}

The user, API key or user group.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### type \{#operation-admin_get_spending_limit_exemption_responses_200_application-json_target_exemptiontarget_type\}

###### updated_at \{#operation-admin_get_spending_limit_exemption_responses_200_application-json_updated_at\}

When the exemption was last saved.

_Example:_

```
2026-11-19T10:00:00Z
```

### <b>DELETE</b> /v1/admin/spending-limits/exemptions/\{exemption\_id\} \{#operation-admin_delete_spending_limit_exemption\}

_Delete Spending Limit Exemption_

Delete an exemption: the subject is held by the defaults again. One Mistral set (`locked`) can't be deleted:
403 with `error_code` 40040.

cURL

```curl
curl https://api.mistral.ai/v1/admin/spending-limits/exemptions/{exemption_id} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Security \{#operation-admin_delete_spending_limit_exemption_security\}

###### AdminApiKey \{#operation-admin_delete_spending_limit_exemption_security_adminapikey\}

#### Parameters \{#operation-admin_delete_spending_limit_exemption_parameters\}

###### exemption_id \{#operation-admin_delete_spending_limit_exemption_parameters_exemption_id\}

### <b>GET</b> /v1/admin/spending-limits/\{limit\_id\} \{#operation-admin_get_spending_limit\}

_Get Spending Limit_

Get a spending limit. Its spend is at `/v1/admin/spending-limits/\{limit_id\}/spend`.

cURL

```curl
curl https://api.mistral.ai/v1/admin/spending-limits/{limit_id} \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-admin_get_spending_limit_security\}

###### AdminApiKey \{#operation-admin_get_spending_limit_security_adminapikey\}

#### Parameters \{#operation-admin_get_spending_limit_parameters\}

###### limit_id \{#operation-admin_get_spending_limit_parameters_limit_id\}

#### Responses Examples \{#operation-admin_get_spending_limit_responses-examples\}

200

```json
{
  "amount": null,
  "anchor": "calendar",
  "anchor_at": null,
  "currency": "EUR",
  "email_admins": "true",
  "email_user": "false",
  "group_kind": "null",
  "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "locked": "false",
  "period": "minute",
  "period_count": "1",
  "product": "all",
  "resets_at": null,
  "scope": "org",
  "set_by_actor_metadata": [
    "consequat do"
  ],
  "set_by_actor_type": "HUMAN",
  "starts_at": "2026-11-19T10:00:00Z",
  "subject_id": null,
  "target": {
    "type": "USER"
  },
  "updated_at": "2026-11-19T10:00:00Z",
  "used": null
}
```

#### Responses \{#operation-admin_get_spending_limit_responses\}

200

Successful Response

###### amount \{#operation-admin_get_spending_limit_responses_200_application-json_amount\}

The limit, in `currency`. `null` for an exemption.

_Example:_

```
100
```

###### anchor \{#operation-admin_get_spending_limit_responses_200_application-json_anchor\}

Where a limit's windows are counted from.

###### anchor_at \{#operation-admin_get_spending_limit_responses_200_application-json_anchor_at\}

With anchor `start`: when windows start.

_Example:_

```
null
```

###### currency \{#operation-admin_get_spending_limit_responses_200_application-json_currency\}

###### email_admins \{#operation-admin_get_spending_limit_responses_200_application-json_email_admins\}

Whether the admins get the limit's emails.

_Example:_

```
true
```

###### email_user \{#operation-admin_get_spending_limit_responses_200_application-json_email_user\}

Whether the user gets the limit's emails.

_Example:_

```
false
```

###### group_kind \{#operation-admin_get_spending_limit_responses_200_application-json_group_kind\}

Deprecated: read `target`. User group limits only.

_Example:_

```
null
```

###### id \{#operation-admin_get_spending_limit_responses_200_application-json_id\}

The limit's ID.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### locked \{#operation-admin_get_spending_limit_responses_200_application-json_locked\}

Whether Mistral set the limit: it can't be changed or deleted through this API.

_Example:_

```
false
```

###### period \{#operation-admin_get_spending_limit_responses_200_application-json_period\}

The unit of a limit's window, in UTC: the window is period_count of them (six hours are hour×6, a quarter
month×3).

###### period_count \{#operation-admin_get_spending_limit_responses_200_application-json_period_count\}

How many periods a window lasts.

_Example:_

```
1
```

###### product \{#operation-admin_get_spending_limit_responses_200_application-json_product\}

###### resets_at \{#operation-admin_get_spending_limit_responses_200_application-json_resets_at\}

When the current window ends. `null` for a fixed amount, which never resets, and for windows from first use that aren't one subject's. Deprecated: read it from `/v1/admin/spending-limits/\{limit_id\}/spend`. `null` while the spend can't be read.

_Example:_

```
2026-12-01T00:00:00Z
```

###### scope \{#operation-admin_get_spending_limit_responses_200_application-json_scope\}

###### set_by_actor_metadata \{#operation-admin_get_spending_limit_responses_200_application-json_set_by_actor_metadata\}

Who last saved the limit: their IDs.

###### set_by_actor_type \{#operation-admin_get_spending_limit_responses_200_application-json_set_by_actor_type\}

###### starts_at \{#operation-admin_get_spending_limit_responses_200_application-json_starts_at\}

When the limit was saved: spend from before may not count toward it.

_Example:_

```
2026-11-19T10:00:00Z
```

###### subject_id \{#operation-admin_get_spending_limit_responses_200_application-json_subject_id\}

Deprecated: read `target`. The workspace, user group, user or API key the limit applies to. Left out for the organization, and for the default every user (scope `user`), or every API key (scope `api_key`), without a limit of their own gets.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### target \{#operation-admin_get_spending_limit_responses_200_application-json_target\}

##### LimitTarget \{#operation-admin_get_spending_limit_responses_200_application-json_target_limittarget\}

###### group_kind \{#operation-admin_get_spending_limit_responses_200_application-json_target_limittarget_group_kind\}

Deprecated: read `target`. User group limits only.

_Example:_

```
null
```

###### id \{#operation-admin_get_spending_limit_responses_200_application-json_target_limittarget_id\}

The workspace, user group, user or API key. Required for those types, left out for the others.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### type \{#operation-admin_get_spending_limit_responses_200_application-json_target_limittarget_type\}

###### updated_at \{#operation-admin_get_spending_limit_responses_200_application-json_updated_at\}

When the limit was last saved.

_Example:_

```
2026-11-19T10:00:00Z
```

###### used \{#operation-admin_get_spending_limit_responses_200_application-json_used\}

Spent in the current window, in `currency`. `null` when each user or key is counted on their own (the defaults, a group's allowance for each member) and for an exemption. Deprecated: read it from `/v1/admin/spending-limits/\{limit_id\}/spend`. `null` while the spend can't be read.

_Example:_

```
42.17
```

### <b>DELETE</b> /v1/admin/spending-limits/\{limit\_id\} \{#operation-admin_delete_spending_limit\}

_Delete Spending Limit_

Delete a spending limit. A limit Mistral set (`locked`) can't be deleted: 403 with `error_code` 40040.

cURL

```curl
curl https://api.mistral.ai/v1/admin/spending-limits/{limit_id} \
 -X DELETE \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json'
```

#### Security \{#operation-admin_delete_spending_limit_security\}

###### AdminApiKey \{#operation-admin_delete_spending_limit_security_adminapikey\}

#### Parameters \{#operation-admin_delete_spending_limit_parameters\}

###### limit_id \{#operation-admin_delete_spending_limit_parameters_limit_id\}

### <b>PATCH</b> /v1/admin/spending-limits/\{limit\_id\} \{#operation-admin_update_spending_limit\}

_Update Spending Limit_

Change a spending limit's amount, or who gets its emails. To change its window, delete it and create another.

A limit Mistral set (`locked`) can't be changed: 403 with `error_code` 40040.

cURL

```curl
curl https://api.mistral.ai/v1/admin/spending-limits/{limit_id} \
 -X PATCH \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{}'
```

#### Security \{#operation-admin_update_spending_limit_security\}

###### AdminApiKey \{#operation-admin_update_spending_limit_security_adminapikey\}

#### Parameters \{#operation-admin_update_spending_limit_parameters\}

###### limit_id \{#operation-admin_update_spending_limit_parameters_limit_id\}

#### Request Example \{#operation-admin_update_spending_limit_request-examples\}

```json
{}
```

#### Request Body \{#operation-admin_update_spending_limit_request\}

###### amount \{#operation-admin_update_spending_limit_request_amount\}

The new limit, a whole amount in the limit's currency. Left out: unchanged. An exemption has no amount to change: delete it, then create a limit.

_Example:_

```
200
```

###### email_admins \{#operation-admin_update_spending_limit_request_email_admins\}

Left out: unchanged.

_Example:_

```
true
```

###### email_user \{#operation-admin_update_spending_limit_request_email_user\}

Left out: unchanged.

_Example:_

```
false
```

#### Responses Examples \{#operation-admin_update_spending_limit_responses-examples\}

200

```json
{
  "amount": null,
  "anchor": "calendar",
  "anchor_at": null,
  "currency": "EUR",
  "email_admins": "true",
  "email_user": "false",
  "group_kind": "null",
  "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "locked": "false",
  "period": "minute",
  "period_count": "1",
  "product": "all",
  "resets_at": null,
  "scope": "org",
  "set_by_actor_metadata": [
    "consequat do"
  ],
  "set_by_actor_type": "HUMAN",
  "starts_at": "2026-11-19T10:00:00Z",
  "subject_id": null,
  "target": {
    "type": "USER"
  },
  "updated_at": "2026-11-19T10:00:00Z",
  "used": null
}
```

#### Responses \{#operation-admin_update_spending_limit_responses\}

200

Successful Response

###### amount \{#operation-admin_update_spending_limit_responses_200_application-json_amount\}

The limit, in `currency`. `null` for an exemption.

_Example:_

```
100
```

###### anchor \{#operation-admin_update_spending_limit_responses_200_application-json_anchor\}

Where a limit's windows are counted from.

###### anchor_at \{#operation-admin_update_spending_limit_responses_200_application-json_anchor_at\}

With anchor `start`: when windows start.

_Example:_

```
null
```

###### currency \{#operation-admin_update_spending_limit_responses_200_application-json_currency\}

###### email_admins \{#operation-admin_update_spending_limit_responses_200_application-json_email_admins\}

Whether the admins get the limit's emails.

_Example:_

```
true
```

###### email_user \{#operation-admin_update_spending_limit_responses_200_application-json_email_user\}

Whether the user gets the limit's emails.

_Example:_

```
false
```

###### group_kind \{#operation-admin_update_spending_limit_responses_200_application-json_group_kind\}

Deprecated: read `target`. User group limits only.

_Example:_

```
null
```

###### id \{#operation-admin_update_spending_limit_responses_200_application-json_id\}

The limit's ID.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### locked \{#operation-admin_update_spending_limit_responses_200_application-json_locked\}

Whether Mistral set the limit: it can't be changed or deleted through this API.

_Example:_

```
false
```

###### period \{#operation-admin_update_spending_limit_responses_200_application-json_period\}

The unit of a limit's window, in UTC: the window is period_count of them (six hours are hour×6, a quarter
month×3).

###### period_count \{#operation-admin_update_spending_limit_responses_200_application-json_period_count\}

How many periods a window lasts.

_Example:_

```
1
```

###### product \{#operation-admin_update_spending_limit_responses_200_application-json_product\}

###### resets_at \{#operation-admin_update_spending_limit_responses_200_application-json_resets_at\}

When the current window ends. `null` for a fixed amount, which never resets, and for windows from first use that aren't one subject's. Deprecated: read it from `/v1/admin/spending-limits/\{limit_id\}/spend`. `null` while the spend can't be read.

_Example:_

```
2026-12-01T00:00:00Z
```

###### scope \{#operation-admin_update_spending_limit_responses_200_application-json_scope\}

###### set_by_actor_metadata \{#operation-admin_update_spending_limit_responses_200_application-json_set_by_actor_metadata\}

Who last saved the limit: their IDs.

###### set_by_actor_type \{#operation-admin_update_spending_limit_responses_200_application-json_set_by_actor_type\}

###### starts_at \{#operation-admin_update_spending_limit_responses_200_application-json_starts_at\}

When the limit was saved: spend from before may not count toward it.

_Example:_

```
2026-11-19T10:00:00Z
```

###### subject_id \{#operation-admin_update_spending_limit_responses_200_application-json_subject_id\}

Deprecated: read `target`. The workspace, user group, user or API key the limit applies to. Left out for the organization, and for the default every user (scope `user`), or every API key (scope `api_key`), without a limit of their own gets.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### target \{#operation-admin_update_spending_limit_responses_200_application-json_target\}

##### LimitTarget \{#operation-admin_update_spending_limit_responses_200_application-json_target_limittarget\}

###### group_kind \{#operation-admin_update_spending_limit_responses_200_application-json_target_limittarget_group_kind\}

Deprecated: read `target`. User group limits only.

_Example:_

```
null
```

###### id \{#operation-admin_update_spending_limit_responses_200_application-json_target_limittarget_id\}

The workspace, user group, user or API key. Required for those types, left out for the others.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### type \{#operation-admin_update_spending_limit_responses_200_application-json_target_limittarget_type\}

###### updated_at \{#operation-admin_update_spending_limit_responses_200_application-json_updated_at\}

When the limit was last saved.

_Example:_

```
2026-11-19T10:00:00Z
```

###### used \{#operation-admin_update_spending_limit_responses_200_application-json_used\}

Spent in the current window, in `currency`. `null` when each user or key is counted on their own (the defaults, a group's allowance for each member) and for an exemption. Deprecated: read it from `/v1/admin/spending-limits/\{limit_id\}/spend`. `null` while the spend can't be read.

_Example:_

```
42.17
```

### <b>GET</b> /v1/admin/spending-limits/\{limit\_id\}/api-keys \{#operation-admin_get_spending_limit_api_keys\}

_Get Spending Limit Api Keys_

Each API key's usage of the default every API key gets, largest first.

cURL

```curl
curl https://api.mistral.ai/v1/admin/spending-limits/{limit_id}/api-keys \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-admin_get_spending_limit_api_keys_security\}

###### AdminApiKey \{#operation-admin_get_spending_limit_api_keys_security_adminapikey\}

#### Parameters \{#operation-admin_get_spending_limit_api_keys_parameters\}

###### limit_id \{#operation-admin_get_spending_limit_api_keys_parameters_limit_id\}

###### api_key_id \{#operation-admin_get_spending_limit_api_keys_parameters_api_key_id\}

Only these API keys.

###### page \{#operation-admin_get_spending_limit_api_keys_parameters_page\}

The page to return.

###### page_size \{#operation-admin_get_spending_limit_api_keys_parameters_page_size\}

The most results on a page.

#### Responses Examples \{#operation-admin_get_spending_limit_api_keys_responses-examples\}

200

```json
{
  "api_keys": [
    {
      "api_key_id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
      "held_by": null,
      "products": [
        "consequat do"
      ],
      "resets_at": null,
      "used": "12.5"
    }
  ],
  "page": "1",
  "page_size": "25",
  "total": "1"
}
```

#### Responses \{#operation-admin_get_spending_limit_api_keys_responses\}

200

Successful Response

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### api_keys \{#operation-admin_get_spending_limit_api_keys_responses_200_application-json_api_keys\}

This page, largest spend first.

##### AdminApiKeyUsageOut \{#operation-admin_get_spending_limit_api_keys_responses_200_application-json_api_keys_adminapikeyusageout\}

###### api_key_id \{#operation-admin_get_spending_limit_api_keys_responses_200_application-json_api_keys_adminapikeyusageout_api_key_id\}

The API key.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### held_by \{#operation-admin_get_spending_limit_api_keys_responses_200_application-json_api_keys_adminapikeyusageout_held_by\}

For the default: the limit that holds this user or key instead of it, when one does.

_Example:_

```
null
```

##### AdminHeldByOut \{#operation-admin_get_spending_limit_api_keys_responses_200_application-json_api_keys_adminapikeyusageout_held_by_adminheldbyout\}

For the default: the limit that holds this user or key instead of it, when one does.

_Example:_

```
null
```

###### amount \{#operation-admin_get_spending_limit_api_keys_responses_200_application-json_api_keys_adminapikeyusageout_held_by_adminheldbyout_amount\}

`null` for an exemption.

_Example:_

```
500
```

###### limit_id \{#operation-admin_get_spending_limit_api_keys_responses_200_application-json_api_keys_adminapikeyusageout_held_by_adminheldbyout_limit_id\}

The limit that holds the user or key instead.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### locked \{#operation-admin_get_spending_limit_api_keys_responses_200_application-json_api_keys_adminapikeyusageout_held_by_adminheldbyout_locked\}

Whether Mistral set the limit: it can't be changed or deleted through this API.

_Example:_

```
false
```

###### scope \{#operation-admin_get_spending_limit_api_keys_responses_200_application-json_api_keys_adminapikeyusageout_held_by_adminheldbyout_scope\}

###### used \{#operation-admin_get_spending_limit_api_keys_responses_200_application-json_api_keys_adminapikeyusageout_held_by_adminheldbyout_used\}

What it counts for the user or key in its window, in its currency.

_Example:_

```
12.5
```

###### products \{#operation-admin_get_spending_limit_api_keys_responses_200_application-json_api_keys_adminapikeyusageout_products\}

The products `used` counts.

###### resets_at \{#operation-admin_get_spending_limit_api_keys_responses_200_application-json_api_keys_adminapikeyusageout_resets_at\}

When this window ends, for windows from first use.

_Example:_

```
null
```

###### used \{#operation-admin_get_spending_limit_api_keys_responses_200_application-json_api_keys_adminapikeyusageout_used\}

Spent in the current window, in the limit's currency.

_Example:_

```
12.5
```

###### page \{#operation-admin_get_spending_limit_api_keys_responses_200_application-json_page\}

The page returned.

_Example:_

```
1
```

###### page_size \{#operation-admin_get_spending_limit_api_keys_responses_200_application-json_page_size\}

The most API keys on a page.

_Example:_

```
25
```

###### total \{#operation-admin_get_spending_limit_api_keys_responses_200_application-json_total\}

How many API keys spent in the window.

_Example:_

```
1
```

### <b>GET</b> /v1/admin/spending-limits/\{limit\_id\}/spend \{#operation-admin_get_spending_limit_spend\}

_Get Spending Limit Spend_

Get a spending limit's spend in its current window, and when the window resets.

For the default every user or API key gets, and a group's allowance for each member, each user or key is counted
on their own: `/users` and `/api-keys` list their spend.

cURL

```curl
curl https://api.mistral.ai/v1/admin/spending-limits/{limit_id}/spend \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-admin_get_spending_limit_spend_security\}

###### AdminApiKey \{#operation-admin_get_spending_limit_spend_security_adminapikey\}

#### Parameters \{#operation-admin_get_spending_limit_spend_parameters\}

###### limit_id \{#operation-admin_get_spending_limit_spend_parameters_limit_id\}

#### Responses Examples \{#operation-admin_get_spending_limit_spend_responses-examples\}

200

```json
{
  "currency": "EUR",
  "limit_id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "resets_at": null,
  "used": null
}
```

#### Responses \{#operation-admin_get_spending_limit_spend_responses\}

200

Successful Response

###### currency \{#operation-admin_get_spending_limit_spend_responses_200_application-json_currency\}

###### limit_id \{#operation-admin_get_spending_limit_spend_responses_200_application-json_limit_id\}

The limit.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### resets_at \{#operation-admin_get_spending_limit_spend_responses_200_application-json_resets_at\}

When the current window ends. `null` for a fixed amount, which never resets, and for windows from first use that aren't one subject's.

_Example:_

```
2026-12-01T00:00:00Z
```

###### used \{#operation-admin_get_spending_limit_spend_responses_200_application-json_used\}

Spent in the current window, in `currency`. `null` when each user or key is counted on their own (the defaults, a group's allowance for each member) and for an exemption.

_Example:_

```
42.17
```

### <b>GET</b> /v1/admin/spending-limits/\{limit\_id\}/users \{#operation-admin_get_spending_limit_users\}

_Get Spending Limit Users_

Each user's usage of the default every user gets, or of a group's allowance for each member, largest first.

cURL

```curl
curl https://api.mistral.ai/v1/admin/spending-limits/{limit_id}/users \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-admin_get_spending_limit_users_security\}

###### AdminApiKey \{#operation-admin_get_spending_limit_users_security_adminapikey\}

#### Parameters \{#operation-admin_get_spending_limit_users_parameters\}

###### limit_id \{#operation-admin_get_spending_limit_users_parameters_limit_id\}

###### user_id \{#operation-admin_get_spending_limit_users_parameters_user_id\}

Only these users.

###### page \{#operation-admin_get_spending_limit_users_parameters_page\}

The page to return.

###### page_size \{#operation-admin_get_spending_limit_users_parameters_page_size\}

The most results on a page.

#### Responses Examples \{#operation-admin_get_spending_limit_users_responses-examples\}

200

```json
{
  "page": "1",
  "page_size": "25",
  "total": "1",
  "users": [
    {
      "held_by": null,
      "products": [
        "ipsum eiusmod"
      ],
      "resets_at": null,
      "used": "12.5",
      "user_id": "3fa85f64-5717-4562-b3fc-2c963f66afa6"
    }
  ]
}
```

#### Responses \{#operation-admin_get_spending_limit_users_responses\}

200

Successful Response

###### page \{#operation-admin_get_spending_limit_users_responses_200_application-json_page\}

The page returned.

_Example:_

```
1
```

###### page_size \{#operation-admin_get_spending_limit_users_responses_200_application-json_page_size\}

The most users on a page.

_Example:_

```
25
```

###### total \{#operation-admin_get_spending_limit_users_responses_200_application-json_total\}

How many users spent in the window.

_Example:_

```
1
```

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### users \{#operation-admin_get_spending_limit_users_responses_200_application-json_users\}

This page, largest spend first.

##### AdminUserUsageOut \{#operation-admin_get_spending_limit_users_responses_200_application-json_users_adminuserusageout\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### held_by \{#operation-admin_get_spending_limit_users_responses_200_application-json_users_adminuserusageout_held_by\}

For the default: the limit that holds this user or key instead of it, when one does.

_Example:_

```
null
```

##### AdminHeldByOut \{#operation-admin_get_spending_limit_users_responses_200_application-json_users_adminuserusageout_held_by_adminheldbyout\}

For the default: the limit that holds this user or key instead of it, when one does.

_Example:_

```
null
```

###### amount \{#operation-admin_get_spending_limit_users_responses_200_application-json_users_adminuserusageout_held_by_adminheldbyout_amount\}

`null` for an exemption.

_Example:_

```
500
```

###### limit_id \{#operation-admin_get_spending_limit_users_responses_200_application-json_users_adminuserusageout_held_by_adminheldbyout_limit_id\}

The limit that holds the user or key instead.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

###### locked \{#operation-admin_get_spending_limit_users_responses_200_application-json_users_adminuserusageout_held_by_adminheldbyout_locked\}

Whether Mistral set the limit: it can't be changed or deleted through this API.

_Example:_

```
false
```

###### scope \{#operation-admin_get_spending_limit_users_responses_200_application-json_users_adminuserusageout_held_by_adminheldbyout_scope\}

###### used \{#operation-admin_get_spending_limit_users_responses_200_application-json_users_adminuserusageout_held_by_adminheldbyout_used\}

What it counts for the user or key in its window, in its currency.

_Example:_

```
12.5
```

###### products \{#operation-admin_get_spending_limit_users_responses_200_application-json_users_adminuserusageout_products\}

The products `used` counts.

###### resets_at \{#operation-admin_get_spending_limit_users_responses_200_application-json_users_adminuserusageout_resets_at\}

When this window ends, for windows from first use.

_Example:_

```
null
```

###### used \{#operation-admin_get_spending_limit_users_responses_200_application-json_users_adminuserusageout_used\}

Spent in the current window, in the limit's currency.

_Example:_

```
12.5
```

###### user_id \{#operation-admin_get_spending_limit_users_responses_200_application-json_users_adminuserusageout_user_id\}

The user.

_Example:_

```
3fa85f64-5717-4562-b3fc-2c963f66afa6
```

### <b>GET</b> /v1/admin/rate-limit \{#operation-users_api_admin_rate_limits_get_rate_limits\}

_Get Rate Limits_

Get Rate Limits

cURL

```curl
curl https://api.mistral.ai/v1/admin/rate-limit \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-users_api_admin_rate_limits_get_rate_limits_security\}

###### AdminApiKey \{#operation-users_api_admin_rate_limits_get_rate_limits_security_adminapikey\}

#### Responses Examples \{#operation-users_api_admin_rate_limits_get_rate_limits_responses-examples\}

200

```json
{
  "requests_per_second": 87,
  "tokens_limits_by_model": [
    {
      "tokens_per_minute": 14,
      "tokens_per_month": 56
    }
  ]
}
```

#### Responses \{#operation-users_api_admin_rate_limits_get_rate_limits_responses\}

200

OK

###### requests_per_second \{#operation-users_api_admin_rate_limits_get_rate_limits_responses_200_application-json_requests_per_second\}

Maximum API requests allowed per second.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### tokens_limits_by_model \{#operation-users_api_admin_rate_limits_get_rate_limits_responses_200_application-json_tokens_limits_by_model\}

Token limits for each model.

##### TokenLimitsByModel \{#operation-users_api_admin_rate_limits_get_rate_limits_responses_200_application-json_tokens_limits_by_model_tokenlimitsbymodel\}

###### tokens_per_minute \{#operation-users_api_admin_rate_limits_get_rate_limits_responses_200_application-json_tokens_limits_by_model_tokenlimitsbymodel_tokens_per_minute\}

Maximum tokens allowed per minute.

###### tokens_per_month \{#operation-users_api_admin_rate_limits_get_rate_limits_responses_200_application-json_tokens_limits_by_model_tokenlimitsbymodel_tokens_per_month\}

Maximum tokens allowed per month.

### <b>GET</b> /v1/admin/spend-limit \{#operation-users_api_admin_spend_limits_get_spend_limits\}

_Get Spend Limits_

Get the organization's monthly cap on what it is billed beyond its included usage, with this month's usage.

Deprecated: use `/v1/admin/spending-cap`, which this path will stop serving on 2027-03-31.

The spending limits on all usage (organization, workspace, user group, user, API key) are at
`/v1/admin/spending-limits`.

cURL

```curl
curl https://api.mistral.ai/v1/admin/spend-limit \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-users_api_admin_spend_limits_get_spend_limits_security\}

###### AdminApiKey \{#operation-users_api_admin_spend_limits_get_spend_limits_security_adminapikey\}

#### Responses Examples \{#operation-users_api_admin_spend_limits_get_spend_limits_responses-examples\}

200

```json
{
  "limits": {
    "completion": {
      "monthly_limit_reached": false
    },
    "currency": "USD",
    "last_payment_failure": false,
    "last_payment_failure_protection": null
  }
}
```

#### Responses \{#operation-users_api_admin_spend_limits_get_spend_limits_responses\}

200

OK

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### limits \{#operation-users_api_admin_spend_limits_get_spend_limits_responses_200_application-json_limits\}

##### LimitsContext \{#operation-users_api_admin_spend_limits_get_spend_limits_responses_200_application-json_limits_limitscontext\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### completion \{#operation-users_api_admin_spend_limits_get_spend_limits_responses_200_application-json_limits_limitscontext_completion\}

##### UsageLimits \{#operation-users_api_admin_spend_limits_get_spend_limits_responses_200_application-json_limits_limitscontext_completion_usagelimits\}

###### monthly_limit_reached \{#operation-users_api_admin_spend_limits_get_spend_limits_responses_200_application-json_limits_limitscontext_completion_usagelimits_monthly_limit_reached\}

Whether the monthly usage limit has been reached.

###### no_monthly_limit \{#operation-users_api_admin_spend_limits_get_spend_limits_responses_200_application-json_limits_limitscontext_completion_usagelimits_no_monthly_limit\}

Whether no monthly usage limit is configured.

_Default Value:_ `false`

###### total_usage \{#operation-users_api_admin_spend_limits_get_spend_limits_responses_200_application-json_limits_limitscontext_completion_usagelimits_total_usage\}

Total current usage counted against the limit.

###### usage \{#operation-users_api_admin_spend_limits_get_spend_limits_responses_200_application-json_limits_limitscontext_completion_usagelimits_usage\}

Current usage counted against the limit.

###### usage_limit \{#operation-users_api_admin_spend_limits_get_spend_limits_responses_200_application-json_limits_limitscontext_completion_usagelimits_usage_limit\}

Current usage limit.

###### vibe_usage \{#operation-users_api_admin_spend_limits_get_spend_limits_responses_200_application-json_limits_limitscontext_completion_usagelimits_vibe_usage\}

Current Vibe usage counted against the limit.

###### currency \{#operation-users_api_admin_spend_limits_get_spend_limits_responses_200_application-json_limits_limitscontext_currency\}

Currency used for usage and limit amounts.

_Example:_

```
USD
```

###### last_payment_failure \{#operation-users_api_admin_spend_limits_get_spend_limits_responses_200_application-json_limits_limitscontext_last_payment_failure\}

Whether the latest payment attempt failed.

###### last_payment_failure_protection \{#operation-users_api_admin_spend_limits_get_spend_limits_responses_200_application-json_limits_limitscontext_last_payment_failure_protection\}

Whether payment failure protection is enabled.

### <b>POST</b> /v1/admin/spend-limit \{#operation-users_api_admin_spend_limits_update_spend_limits\}

_Update Spend Limits_

Set or remove the organization's monthly cap on what it is billed beyond its included usage.

Deprecated: use `/v1/admin/spending-cap`, which this path will stop serving on 2027-03-31.

The spending limits on all usage (organization, workspace, user group, user, API key) are at
`/v1/admin/spending-limits`.

cURL

```curl
curl https://api.mistral.ai/v1/admin/spend-limit \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "amount": 87
}'
```

#### Security \{#operation-users_api_admin_spend_limits_update_spend_limits_security\}

###### AdminApiKey \{#operation-users_api_admin_spend_limits_update_spend_limits_security_adminapikey\}

#### Request Example \{#operation-users_api_admin_spend_limits_update_spend_limits_request-examples\}

```json
{
  "amount": 87
}
```

#### Request Body \{#operation-users_api_admin_spend_limits_update_spend_limits_request\}

###### amount \{#operation-users_api_admin_spend_limits_update_spend_limits_request_amount\}

The monthly cap on what the organization is billed beyond its included usage.

###### no_monthly_limit \{#operation-users_api_admin_spend_limits_update_spend_limits_request_no_monthly_limit\}

Whether to remove the monthly cap.

_Default Value:_ `false`

#### Responses Examples \{#operation-users_api_admin_spend_limits_update_spend_limits_responses-examples\}

200

```json
{
  "limits": {
    "completion": {
      "monthly_limit_reached": false
    },
    "currency": "USD",
    "last_payment_failure": false,
    "last_payment_failure_protection": null
  }
}
```

#### Responses \{#operation-users_api_admin_spend_limits_update_spend_limits_responses\}

200

OK

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### limits \{#operation-users_api_admin_spend_limits_update_spend_limits_responses_200_application-json_limits\}

##### LimitsContext \{#operation-users_api_admin_spend_limits_update_spend_limits_responses_200_application-json_limits_limitscontext\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### completion \{#operation-users_api_admin_spend_limits_update_spend_limits_responses_200_application-json_limits_limitscontext_completion\}

##### UsageLimits \{#operation-users_api_admin_spend_limits_update_spend_limits_responses_200_application-json_limits_limitscontext_completion_usagelimits\}

###### monthly_limit_reached \{#operation-users_api_admin_spend_limits_update_spend_limits_responses_200_application-json_limits_limitscontext_completion_usagelimits_monthly_limit_reached\}

Whether the monthly usage limit has been reached.

###### no_monthly_limit \{#operation-users_api_admin_spend_limits_update_spend_limits_responses_200_application-json_limits_limitscontext_completion_usagelimits_no_monthly_limit\}

Whether no monthly usage limit is configured.

_Default Value:_ `false`

###### total_usage \{#operation-users_api_admin_spend_limits_update_spend_limits_responses_200_application-json_limits_limitscontext_completion_usagelimits_total_usage\}

Total current usage counted against the limit.

###### usage \{#operation-users_api_admin_spend_limits_update_spend_limits_responses_200_application-json_limits_limitscontext_completion_usagelimits_usage\}

Current usage counted against the limit.

###### usage_limit \{#operation-users_api_admin_spend_limits_update_spend_limits_responses_200_application-json_limits_limitscontext_completion_usagelimits_usage_limit\}

Current usage limit.

###### vibe_usage \{#operation-users_api_admin_spend_limits_update_spend_limits_responses_200_application-json_limits_limitscontext_completion_usagelimits_vibe_usage\}

Current Vibe usage counted against the limit.

###### currency \{#operation-users_api_admin_spend_limits_update_spend_limits_responses_200_application-json_limits_limitscontext_currency\}

Currency used for usage and limit amounts.

_Example:_

```
USD
```

###### last_payment_failure \{#operation-users_api_admin_spend_limits_update_spend_limits_responses_200_application-json_limits_limitscontext_last_payment_failure\}

Whether the latest payment attempt failed.

###### last_payment_failure_protection \{#operation-users_api_admin_spend_limits_update_spend_limits_responses_200_application-json_limits_limitscontext_last_payment_failure_protection\}

Whether payment failure protection is enabled.

### <b>GET</b> /v1/admin/usage \{#operation-users_api_admin_usage_get_usage\}

_Monthly Usage and Pricing_

Return the organization's usage for a calendar month in a fixed, product-oriented format.

The response includes the applicable price catalog and currency. For custom time ranges, filters, grouping, and
pagination, use `POST /v1/admin/usage/query`.

cURL

```curl
curl https://api.mistral.ai/v1/admin/usage \
 -X GET \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE'
```

#### Security \{#operation-users_api_admin_usage_get_usage_security\}

###### AdminApiKey \{#operation-users_api_admin_usage_get_usage_security_adminapikey\}

#### Parameters \{#operation-users_api_admin_usage_get_usage_parameters\}

###### month \{#operation-users_api_admin_usage_get_usage_parameters_month\}

Month to return usage for.

###### year \{#operation-users_api_admin_usage_get_usage_parameters_year\}

Year to return usage for.

###### workspace_id \{#operation-users_api_admin_usage_get_usage_parameters_workspace_id\}

Workspace ID to filter results.

###### api_zone \{#operation-users_api_admin_usage_get_usage_parameters_api_zone\}

Regional inference zone to filter results.

#### Responses Examples \{#operation-users_api_admin_usage_get_usage_responses-examples\}

200

```json
{
  "audio": {
    "models": [
      [
        [
          [
            null
          ]
        ]
      ]
    ]
  },
  "audio_agents": {
    "models": [
      [
        [
          [
            null
          ]
        ]
      ]
    ]
  },
  "audio_characters": {
    "models": [
      [
        [
          [
            null
          ]
        ]
      ]
    ]
  },
  "chat": {
    "models": [
      [
        [
          [
            null
          ]
        ]
      ]
    ]
  },
  "completion": {
    "models": [
      [
        [
          [
            null
          ]
        ]
      ]
    ]
  },
  "connectors": {
    "models": [
      [
        [
          [
            null
          ]
        ]
      ]
    ]
  },
  "currency": null,
  "currency_symbol": null,
  "date": "2025-10-07T20:56:01.974Z",
  "end_date": "2025-10-07T20:56:01.974Z",
  "fine_tuning": {
    "storage": [
      87
    ],
    "training": [
      [
        [
          [
            null
          ]
        ]
      ]
    ]
  },
  "libraries_api": {
    "audio_seconds": {
      "models": [
        [
          [
            [
              null
            ]
          ]
        ]
      ]
    },
    "pages": {
      "models": [
        [
          [
            [
              null
            ]
          ]
        ]
      ]
    },
    "tokens": {
      "models": [
        [
          [
            [
              null
            ]
          ]
        ]
      ]
    }
  },
  "next_month": null,
  "ocr": {
    "models": [
      [
        [
          [
            null
          ]
        ]
      ]
    ]
  },
  "previous_month": null,
  "prices": null,
  "start_date": "2025-10-07T20:56:01.974Z",
  "vibe_code": {
    "audio": {
      "models": [
        [
          [
            [
              null
            ]
          ]
        ]
      ]
    },
    "audio_characters": {
      "models": [
        [
          [
            [
              null
            ]
          ]
        ]
      ]
    },
    "completion": {
      "models": [
        [
          [
            [
              null
            ]
          ]
        ]
      ]
    },
    "connectors": {
      "models": [
        [
          [
            [
              null
            ]
          ]
        ]
      ]
    },
    "ocr": {
      "models": [
        [
          [
            [
              null
            ]
          ]
        ]
      ]
    }
  },
  "vibe_usage": 14
}
```

#### Responses \{#operation-users_api_admin_usage_get_usage_responses\}

200

OK

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### audio \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_audio\}

##### BasicModelUsageDataJSON \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_audio_basicmodelusagedatajson\}

###### models \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_audio_basicmodelusagedatajson_models\}

Usage data grouped by model.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### audio_agents \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_audio_agents\}

##### BasicModelUsageDataJSON \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_audio_agents_basicmodelusagedatajson\}

###### models \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_audio_agents_basicmodelusagedatajson_models\}

Usage data grouped by model.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### audio_characters \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_audio_characters\}

##### BasicModelUsageDataJSON \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_audio_characters_basicmodelusagedatajson\}

###### models \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_audio_characters_basicmodelusagedatajson_models\}

Usage data grouped by model.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### chat \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_chat\}

##### BasicModelUsageDataJSON \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_chat_basicmodelusagedatajson\}

###### models \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_chat_basicmodelusagedatajson_models\}

Usage data grouped by model.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### completion \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_completion\}

##### BasicModelUsageDataJSON \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_completion_basicmodelusagedatajson\}

###### models \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_completion_basicmodelusagedatajson_models\}

Usage data grouped by model.

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### connectors \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_connectors\}

##### BasicModelUsageDataJSON \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_connectors_basicmodelusagedatajson\}

###### models \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_connectors_basicmodelusagedatajson_models\}

Usage data grouped by model.

###### currency \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_currency\}

Currency used for usage prices.

###### currency_symbol \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_currency_symbol\}

Currency symbol used for usage prices.

###### date \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_date\}

Reference date for the usage period.

###### end_date \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_end_date\}

End of the usage period.

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### fine_tuning \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_fine_tuning\}

##### FineTuningDataJSON \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_fine_tuning_finetuningdatajson\}

###### storage \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_fine_tuning_finetuningdatajson_storage\}

Fine-tuning storage usage.

###### training \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_fine_tuning_finetuningdatajson_training\}

Fine-tuning training usage.

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### libraries_api \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_libraries_api\}

##### LibrariesAPIUsageDataJSON \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_libraries_api_librariesapiusagedatajson\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### audio_seconds \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_libraries_api_librariesapiusagedatajson_audio_seconds\}

##### BasicModelUsageDataJSON \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_libraries_api_librariesapiusagedatajson_audio_seconds_basicmodelusagedatajson\}

###### models \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_libraries_api_librariesapiusagedatajson_audio_seconds_basicmodelusagedatajson_models\}

Usage data grouped by model.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### pages \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_libraries_api_librariesapiusagedatajson_pages\}

##### BasicModelUsageDataJSON \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_libraries_api_librariesapiusagedatajson_pages_basicmodelusagedatajson\}

###### models \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_libraries_api_librariesapiusagedatajson_pages_basicmodelusagedatajson_models\}

Usage data grouped by model.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### tokens \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_libraries_api_librariesapiusagedatajson_tokens\}

##### BasicModelUsageDataJSON \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_libraries_api_librariesapiusagedatajson_tokens_basicmodelusagedatajson\}

###### models \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_libraries_api_librariesapiusagedatajson_tokens_basicmodelusagedatajson_models\}

Usage data grouped by model.

###### next_month \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_next_month\}

Next month in the usage report.

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### ocr \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_ocr\}

##### BasicModelUsageDataJSON \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_ocr_basicmodelusagedatajson\}

###### models \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_ocr_basicmodelusagedatajson_models\}

Usage data grouped by model.

###### previous_month \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_previous_month\}

Previous month in the usage report.

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### prices \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_prices\}

Prices used to calculate usage amounts.

##### PriceData \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_prices_pricedata\}

###### api_zone \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_prices_pricedata_api_zone\}

###### billing_group \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_prices_pricedata_billing_group\}

Billing metric group this price applies to.

###### billing_metric \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_prices_pricedata_billing_metric\}

Billing metric this price applies to.

###### event_type \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_prices_pricedata_event_type\}

Billing event type for the price.

###### price \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_prices_pricedata_price\}

Unit price for the billing metric.

###### service_tier \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_prices_pricedata_service_tier\}

The service tier a request is resolved to and routed on.

###### start_date \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_start_date\}

Start of the usage period.

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### vibe_code \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_vibe_code\}

##### VibeCodeUsageDataJSON \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_vibe_code_vibecodeusagedatajson\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### audio \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_vibe_code_vibecodeusagedatajson_audio\}

##### BasicModelUsageDataJSON \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_vibe_code_vibecodeusagedatajson_audio_basicmodelusagedatajson\}

###### models \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_vibe_code_vibecodeusagedatajson_audio_basicmodelusagedatajson_models\}

Usage data grouped by model.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### audio_characters \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_vibe_code_vibecodeusagedatajson_audio_characters\}

##### BasicModelUsageDataJSON \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_vibe_code_vibecodeusagedatajson_audio_characters_basicmodelusagedatajson\}

###### models \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_vibe_code_vibecodeusagedatajson_audio_characters_basicmodelusagedatajson_models\}

Usage data grouped by model.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### completion \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_vibe_code_vibecodeusagedatajson_completion\}

##### BasicModelUsageDataJSON \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_vibe_code_vibecodeusagedatajson_completion_basicmodelusagedatajson\}

###### models \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_vibe_code_vibecodeusagedatajson_completion_basicmodelusagedatajson_models\}

Usage data grouped by model.

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### connectors \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_vibe_code_vibecodeusagedatajson_connectors\}

##### BasicModelUsageDataJSON \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_vibe_code_vibecodeusagedatajson_connectors_basicmodelusagedatajson\}

###### models \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_vibe_code_vibecodeusagedatajson_connectors_basicmodelusagedatajson_models\}

Usage data grouped by model.

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### ocr \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_vibe_code_vibecodeusagedatajson_ocr\}

##### BasicModelUsageDataJSON \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_vibe_code_vibecodeusagedatajson_ocr_basicmodelusagedatajson\}

###### models \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_vibe_code_vibecodeusagedatajson_ocr_basicmodelusagedatajson_models\}

Usage data grouped by model.

###### vibe_usage \{#operation-users_api_admin_usage_get_usage_responses_200_application-json_vibe_usage\}

Legacy Vibe usage field. Always 0; use the Vibe usage API instead.
