# Beta Admin Billing Endpoints

(beta) Admin API - manage spend limits, rate limits and roles. Requires an admin API key.

### Examples

Real world code examples

_Detailed Usage Query_

**POST** /v1/admin/usage/query

---

Query the organization's detailed usage for a required time range.

Optional filters, caller-selected grouping and time buckets, pagination, aggregates, and distinct API-call counts are supported. The response contains usage quantities only; it does not include prices, currency, or calculated costs. For a fixed monthly report with pricing, use `GET /v1/admin/usage`.

### Security

application/json

##### AdminApiKey

### Request Body

application/json

##### api\_key\_id

array<string\>|null

API key IDs to include.

##### api\_zone

array<string\>|null

Inference regions to include.

##### billing\_display\_name

array<string\>|null

Customer-facing billing metric names to include.

##### billing\_group

array<string\>|null

Billing metric components to include.

##### billing\_metric

array<string\>|null

Billing metric identifiers to include.

##### end

\*date-time

Exclusive end of the usage interval.

##### filters

[array](https://docs.mistral.ai/api/endpoint/beta/admin/billing#operation-users_api_admin_usage_query_usage_request_filters_adminusagequeryfilter)
<[AdminUsageQueryFilter](https://docs.mistral.ai/api/endpoint/beta/admin/billing#operation-users_api_admin_usage_query_usage_request_filters_adminusagequeryfilter)
\>|null

Additional inclusion or exclusion filters applied alongside the dimension fields.

##### group\_by

array<"api\_zone"|"service\_tier"|"customer\_id"|"usage\_type"|"billing\_metric"|"billing\_group"|"billing\_display\_name"|"workspace\_id"|"organization\_id"|"user\_id"|"service\_account\_id"|"api\_key\_id"|"untracked"|"call\_source"|"call\_type"|"customer\_tier"\>|null

Dimensions used to group the returned usage rows.

##### include\_aggregates

boolean

_Default Value:_ `false`

Return aggregates computed over the complete filtered result set.

##### include\_nb\_api\_calls

boolean

_Default Value:_ `false`

Include the number of distinct API calls in grouped rows and aggregates.

##### limit

integer|null

Maximum number of grouped rows to return.

##### offset

integer|null

Number of grouped rows to skip.

##### organization\_id

array<string\>|null

Organization IDs to include within the authenticated customer.

##### service\_account\_id

array<string\>|null

Service account IDs to include.

##### service\_tier

array<string\>|null

Service tiers to include.

##### start

\*date-time

Inclusive start of the usage interval.

##### time\_bucket

"second"|"1min"|"5min"|"15min"|"30min"|"hour"|"4hours"|"day"|"week"|"month"

Time interval used to bucket grouped rows.

##### untracked

boolean|null

Filter by attribution status. Omit or use null to include both tracked and untracked usage.

##### usage\_type

array<"usage"|"codestral"|"document\_library"|"document\_library\_api"|"libraries\_pages"|"libraries\_tokens"|"libraries\_audio"|"chat"|"rlhf"|"ocr"|"audio\_seconds"|"audio\_characters"|"audio\_agents"|"connectors"|"workflow\_executions"|"vibe"|"vibe\_connectors"|"vibe\_ocr"|"vibe\_audio\_seconds"|"vibe\_audio\_characters"\>|null

Usage event types to include.

##### user\_id

array<string\>|null

User IDs to include.

##### workspace\_ids

array<string|null\>|null

Workspace IDs to include. Use null to include usage without a workspace.

200

Successful Response

##### aggregates

[UsageQueryAggregatesOUT](https://docs.mistral.ai/api/endpoint/beta/admin/billing#operation-users_api_admin_usage_query_usage_responses_200_application-json_aggregates_usagequeryaggregatesout)
|null

Aggregates over the complete filtered result set when requested.

##### groups

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/billing#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout)
<[UsageQueryRowOUT](https://docs.mistral.ai/api/endpoint/beta/admin/billing#operation-users_api_admin_usage_query_usage_responses_200_application-json_groups_usagequeryrowout)
\>

Grouped usage rows.

##### metadata

\*[UsageQueryMetadataOUT](https://docs.mistral.ai/api/endpoint/beta/admin/billing#operation-users_api_admin_usage_query_usage_responses_200_application-json_metadata_usagequerymetadataout)

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/usage/query \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "end": "2026-09-01T00:00:00Z",
      "start": "2026-08-01T00:00:00Z"
    }'

    curl https://api.mistral.ai/v1/admin/usage/query \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "end": "2026-09-01T00:00:00Z",
      "start": "2026-08-01T00:00:00Z"
    }'

200

    {
      "groups": [\
        {}\
      ],
      "metadata": {
        "has_more": "false",
        "query_params": {
          "end": "2026-09-01T00:00:00Z",
          "start": "2026-08-01T00:00:00Z"
        }
      }
    }

    {
      "groups": [\
        {}\
      ],
      "metadata": {
        "has_more": "false",
        "query_params": {
          "end": "2026-09-01T00:00:00Z",
          "start": "2026-08-01T00:00:00Z"
        }
      }
    }

_Get Rate Limits_

**GET** /v1/admin/rate-limit

---

Get Rate Limits

### Security

application/json

##### AdminApiKey

200

OK

##### requests\_per\_second

\*integer

Maximum API requests allowed per second.

##### tokens\_limits\_by\_model

\*[map](https://docs.mistral.ai/api/endpoint/beta/admin/billing#operation-users_api_admin_rate_limits_get_rate_limits_responses_200_application-json_tokens_limits_by_model_tokenlimitsbymodel)
<[TokenLimitsByModel](https://docs.mistral.ai/api/endpoint/beta/admin/billing#operation-users_api_admin_rate_limits_get_rate_limits_responses_200_application-json_tokens_limits_by_model_tokenlimitsbymodel)
\>

Token limits for each model.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/rate-limit \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/admin/rate-limit \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "requests_per_second": 87,
      "tokens_limits_by_model": [\
        {\
          "tokens_per_minute": 14,\
          "tokens_per_month": 56\
        }\
      ]
    }

    {
      "requests_per_second": 87,
      "tokens_limits_by_model": [\
        {\
          "tokens_per_minute": 14,\
          "tokens_per_month": 56\
        }\
      ]
    }

_Get Spend Limits_

**GET** /v1/admin/spend-limit

---

Get usage, rate, and job limits for the Organization.

### Security

application/json

##### AdminApiKey

200

OK

##### limits

\*[LimitsContext](https://docs.mistral.ai/api/endpoint/beta/admin/billing#operation-users_api_admin_spend_limits_get_spend_limits_responses_200_application-json_limits_limitscontext)

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/spend-limit \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/admin/spend-limit \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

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

_Update Spend Limits_

**POST** /v1/admin/spend-limit

---

Update the Organization usage limit.

### Security

application/json

##### AdminApiKey

### Request Body

application/json

##### amount

\*integer

New monthly usage limit amount.

##### no\_monthly\_limit

boolean

_Default Value:_ `false`

Whether to remove the monthly usage limit.

200

OK

##### limits

\*[LimitsContext](https://docs.mistral.ai/api/endpoint/beta/admin/billing#operation-users_api_admin_spend_limits_update_spend_limits_responses_200_application-json_limits_limitscontext)

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/spend-limit \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "amount": 87
    }'

    curl https://api.mistral.ai/v1/admin/spend-limit \
     -X POST \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
     -H 'Content-Type: application/json' \
     -d '{
      "amount": 87
    }'

200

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

_Monthly Usage and Pricing_

**GET** /v1/admin/usage

---

Return the organization's usage for a calendar month in a fixed, product-oriented format.

The response includes the applicable price catalog and currency. For custom time ranges, filters, grouping, and pagination, use `POST /v1/admin/usage/query`.

### Security

application/json

##### AdminApiKey

### Parameters

application/json

##### month

string|null

Month to return usage for.

##### year

string|null

Year to return usage for.

##### workspace\_id

string|null

Workspace ID to filter results.

##### api\_zone

"global"|"us"|"eu"

Regional inference zone to filter results.

200

OK

##### audio

\*[BasicModelUsageDataJSON](https://docs.mistral.ai/api/endpoint/beta/admin/billing#operation-users_api_admin_usage_get_usage_responses_200_application-json_audio_basicmodelusagedatajson)

##### audio\_agents

\*[BasicModelUsageDataJSON](https://docs.mistral.ai/api/endpoint/beta/admin/billing#operation-users_api_admin_usage_get_usage_responses_200_application-json_audio_agents_basicmodelusagedatajson)

##### audio\_characters

\*[BasicModelUsageDataJSON](https://docs.mistral.ai/api/endpoint/beta/admin/billing#operation-users_api_admin_usage_get_usage_responses_200_application-json_audio_characters_basicmodelusagedatajson)

##### chat

\*[BasicModelUsageDataJSON](https://docs.mistral.ai/api/endpoint/beta/admin/billing#operation-users_api_admin_usage_get_usage_responses_200_application-json_chat_basicmodelusagedatajson)

##### completion

\*[BasicModelUsageDataJSON](https://docs.mistral.ai/api/endpoint/beta/admin/billing#operation-users_api_admin_usage_get_usage_responses_200_application-json_completion_basicmodelusagedatajson)

##### connectors

\*[BasicModelUsageDataJSON](https://docs.mistral.ai/api/endpoint/beta/admin/billing#operation-users_api_admin_usage_get_usage_responses_200_application-json_connectors_basicmodelusagedatajson)

##### currency

\*string|null

Currency used for usage prices.

##### currency\_symbol

\*string|null

Currency symbol used for usage prices.

##### date

\*date-time

Reference date for the usage period.

##### end\_date

\*date-time

End of the usage period.

##### fine\_tuning

\*[FineTuningDataJSON](https://docs.mistral.ai/api/endpoint/beta/admin/billing#operation-users_api_admin_usage_get_usage_responses_200_application-json_fine_tuning_finetuningdatajson)

##### libraries\_api

\*[LibrariesAPIUsageDataJSON](https://docs.mistral.ai/api/endpoint/beta/admin/billing#operation-users_api_admin_usage_get_usage_responses_200_application-json_libraries_api_librariesapiusagedatajson)

##### next\_month

\*string|null

Next month in the usage report.

##### ocr

\*[BasicModelUsageDataJSON](https://docs.mistral.ai/api/endpoint/beta/admin/billing#operation-users_api_admin_usage_get_usage_responses_200_application-json_ocr_basicmodelusagedatajson)

##### previous\_month

\*string|null

Previous month in the usage report.

##### prices

\*[array](https://docs.mistral.ai/api/endpoint/beta/admin/billing#operation-users_api_admin_usage_get_usage_responses_200_application-json_prices_pricedata)
<[PriceData](https://docs.mistral.ai/api/endpoint/beta/admin/billing#operation-users_api_admin_usage_get_usage_responses_200_application-json_prices_pricedata)
\>|null

Prices used to calculate usage amounts.

##### start\_date

\*date-time

Start of the usage period.

##### vibe\_code

\*[VibeCodeUsageDataJSON](https://docs.mistral.ai/api/endpoint/beta/admin/billing#operation-users_api_admin_usage_get_usage_responses_200_application-json_vibe_code_vibecodeusagedatajson)

##### vibe\_usage

\*number

Legacy Vibe usage field. Always 0; use the Vibe usage API instead.

#### Playground

Test the endpoints **live**

cURL

    curl https://api.mistral.ai/v1/admin/usage \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

    curl https://api.mistral.ai/v1/admin/usage \
     -X GET \
     -H 'Authorization: Bearer YOUR_APIKEY_HERE'

200

    {
      "audio": {
        "models": [\
          [\
            [\
              [\
                null\
              ]\
            ]\
          ]\
        ]
      },
      "audio_agents": {
        "models": [\
          [\
            [\
              [\
                null\
              ]\
            ]\
          ]\
        ]
      },
      "audio_characters": {
        "models": [\
          [\
            [\
              [\
                null\
              ]\
            ]\
          ]\
        ]
      },
      "chat": {
        "models": [\
          [\
            [\
              [\
                null\
              ]\
            ]\
          ]\
        ]
      },
      "completion": {
        "models": [\
          [\
            [\
              [\
                null\
              ]\
            ]\
          ]\
        ]
      },
      "connectors": {
        "models": [\
          [\
            [\
              [\
                null\
              ]\
            ]\
          ]\
        ]
      },
      "currency": null,
      "currency_symbol": null,
      "date": "2025-12-17T10:25:07.818693Z",
      "end_date": "2025-12-17T10:25:07.818693Z",
      "fine_tuning": {
        "storage": [\
          87\
        ],
        "training": [\
          [\
            [\
              [\
                null\
              ]\
            ]\
          ]\
        ]
      },
      "libraries_api": {
        "audio_seconds": {
          "models": [\
            [\
              [\
                [\
                  null\
                ]\
              ]\
            ]\
          ]
        },
        "pages": {
          "models": [\
            [\
              [\
                [\
                  null\
                ]\
              ]\
            ]\
          ]
        },
        "tokens": {
          "models": [\
            [\
              [\
                [\
                  null\
                ]\
              ]\
            ]\
          ]
        }
      },
      "next_month": null,
      "ocr": {
        "models": [\
          [\
            [\
              [\
                null\
              ]\
            ]\
          ]\
        ]
      },
      "previous_month": null,
      "prices": null,
      "start_date": "2025-12-17T10:25:07.818693Z",
      "vibe_code": {
        "audio": {
          "models": [\
            [\
              [\
                [\
                  null\
                ]\
              ]\
            ]\
          ]
        },
        "audio_characters": {
          "models": [\
            [\
              [\
                [\
                  null\
                ]\
              ]\
            ]\
          ]
        },
        "completion": {
          "models": [\
            [\
              [\
                [\
                  null\
                ]\
              ]\
            ]\
          ]
        },
        "connectors": {
          "models": [\
            [\
              [\
                [\
                  null\
                ]\
              ]\
            ]\
          ]
        },
        "ocr": {
          "models": [\
            [\
              [\
                [\
                  null\
                ]\
              ]\
            ]\
          ]
        }
      },
      "vibe_usage": 14
    }

    {
      "audio": {
        "models": [\
          [\
            [\
              [\
                null\
              ]\
            ]\
          ]\
        ]
      },
      "audio_agents": {
        "models": [\
          [\
            [\
              [\
                null\
              ]\
            ]\
          ]\
        ]
      },
      "audio_characters": {
        "models": [\
          [\
            [\
              [\
                null\
              ]\
            ]\
          ]\
        ]
      },
      "chat": {
        "models": [\
          [\
            [\
              [\
                null\
              ]\
            ]\
          ]\
        ]
      },
      "completion": {
        "models": [\
          [\
            [\
              [\
                null\
              ]\
            ]\
          ]\
        ]
      },
      "connectors": {
        "models": [\
          [\
            [\
              [\
                null\
              ]\
            ]\
          ]\
        ]
      },
      "currency": null,
      "currency_symbol": null,
      "date": "2025-12-17T10:25:07.818693Z",
      "end_date": "2025-12-17T10:25:07.818693Z",
      "fine_tuning": {
        "storage": [\
          87\
        ],
        "training": [\
          [\
            [\
              [\
                null\
              ]\
            ]\
          ]\
        ]
      },
      "libraries_api": {
        "audio_seconds": {
          "models": [\
            [\
              [\
                [\
                  null\
                ]\
              ]\
            ]\
          ]
        },
        "pages": {
          "models": [\
            [\
              [\
                [\
                  null\
                ]\
              ]\
            ]\
          ]
        },
        "tokens": {
          "models": [\
            [\
              [\
                [\
                  null\
                ]\
              ]\
            ]\
          ]
        }
      },
      "next_month": null,
      "ocr": {
        "models": [\
          [\
            [\
              [\
                null\
              ]\
            ]\
          ]\
        ]
      },
      "previous_month": null,
      "prices": null,
      "start_date": "2025-12-17T10:25:07.818693Z",
      "vibe_code": {
        "audio": {
          "models": [\
            [\
              [\
                [\
                  null\
                ]\
              ]\
            ]\
          ]
        },
        "audio_characters": {
          "models": [\
            [\
              [\
                [\
                  null\
                ]\
              ]\
            ]\
          ]
        },
        "completion": {
          "models": [\
            [\
              [\
                [\
                  null\
                ]\
              ]\
            ]\
          ]
        },
        "connectors": {
          "models": [\
            [\
              [\
                [\
                  null\
                ]\
              ]\
            ]\
          ]
        },
        "ocr": {
          "models": [\
            [\
              [\
                [\
                  null\
                ]\
              ]\
            ]\
          ]
        }
      },
      "vibe_usage": 14
    }
