# Responses

Source: /api/endpoint/responses

> Stateless Responses API for text, images, reasoning, function calls, and streaming.

## Responses Endpoints

Stateless Responses API for text, images, reasoning, function calls, and streaming.

### <b>POST</b> /v1/responses \{#operation-create_response_v1_responses_post\}

_Create Response_

Create a response.

Generate a model response from text, image, or file inputs. The response can
include text, reasoning, and function calls. Set stream to true to
receive Server-Sent Events.

For multi-turn conversations, send the full history in input, including
prior output items and function results. Responses are not stored. Only
client-executed function tools are supported.

cURL

```curl
curl https://api.mistral.ai/v1/responses \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "input": "ipsum eiusmod",
  "model": "consequat do"
}'
```

#### Request Example \{#operation-create_response_v1_responses_post_request-examples\}

```json
{
  "input": "ipsum eiusmod",
  "model": "consequat do"
}
```

#### Request Body \{#operation-create_response_v1_responses_post_request\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_additionalproperties\}

###### background \{#operation-create_response_v1_responses_post_request_background\}

_Default Value:_ `false`

###### conversation \{#operation-create_response_v1_responses_post_request_conversation\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### input \{#operation-create_response_v1_responses_post_request_input\}

##### ResponsesEasyInputMessage \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content\}

##### ResponsesInputText \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputtext\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputtext_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_cache_breakpoint \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputtext_prompt_cache_breakpoint\}

##### ResponsesPromptCacheBreakpoint \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputtext_prompt_cache_breakpoint_responsespromptcachebreakpoint\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputtext_prompt_cache_breakpoint_responsespromptcachebreakpoint_additionalproperties\}

###### mode \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputtext_prompt_cache_breakpoint_responsespromptcachebreakpoint_mode\}

###### ttl \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputtext_prompt_cache_breakpoint_responsespromptcachebreakpoint_ttl\}

###### text \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputtext_text\}

###### type \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputtext_type\}

##### ResponsesInputImage \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputimage\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputimage_additionalproperties\}

###### detail \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputimage_detail\}

###### file_id \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputimage_file_id\}

###### image_url \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputimage_image_url\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_cache_breakpoint \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputimage_prompt_cache_breakpoint\}

##### ResponsesPromptCacheBreakpoint \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputimage_prompt_cache_breakpoint_responsespromptcachebreakpoint\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputimage_prompt_cache_breakpoint_responsespromptcachebreakpoint_additionalproperties\}

###### mode \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputimage_prompt_cache_breakpoint_responsespromptcachebreakpoint_mode\}

###### ttl \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputimage_prompt_cache_breakpoint_responsespromptcachebreakpoint_ttl\}

###### type \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputimage_type\}

##### ResponsesInputFile \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputfile\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputfile_additionalproperties\}

###### detail \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputfile_detail\}

###### file_data \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputfile_file_data\}

###### file_id \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputfile_file_id\}

###### file_url \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputfile_file_url\}

###### filename \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputfile_filename\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_cache_breakpoint \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputfile_prompt_cache_breakpoint\}

##### ResponsesPromptCacheBreakpoint \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputfile_prompt_cache_breakpoint_responsespromptcachebreakpoint\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputfile_prompt_cache_breakpoint_responsespromptcachebreakpoint_additionalproperties\}

###### mode \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputfile_prompt_cache_breakpoint_responsespromptcachebreakpoint_mode\}

###### ttl \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputfile_prompt_cache_breakpoint_responsespromptcachebreakpoint_ttl\}

###### type \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_content_responsesinputfile_type\}

###### phase \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_phase\}

###### role \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_role\}

###### type \{#operation-create_response_v1_responses_post_request_input_responseseasyinputmessage_type\}

##### ResponsesMessage \{#operation-create_response_v1_responses_post_request_input_responsesmessage\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesmessage_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content\}

##### ResponsesInputText \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputtext\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputtext_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_cache_breakpoint \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputtext_prompt_cache_breakpoint\}

##### ResponsesPromptCacheBreakpoint \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputtext_prompt_cache_breakpoint_responsespromptcachebreakpoint\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputtext_prompt_cache_breakpoint_responsespromptcachebreakpoint_additionalproperties\}

###### mode \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputtext_prompt_cache_breakpoint_responsespromptcachebreakpoint_mode\}

###### ttl \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputtext_prompt_cache_breakpoint_responsespromptcachebreakpoint_ttl\}

###### text \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputtext_text\}

###### type \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputtext_type\}

##### ResponsesInputImage \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputimage\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputimage_additionalproperties\}

###### detail \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputimage_detail\}

###### file_id \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputimage_file_id\}

###### image_url \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputimage_image_url\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_cache_breakpoint \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputimage_prompt_cache_breakpoint\}

##### ResponsesPromptCacheBreakpoint \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputimage_prompt_cache_breakpoint_responsespromptcachebreakpoint\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputimage_prompt_cache_breakpoint_responsespromptcachebreakpoint_additionalproperties\}

###### mode \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputimage_prompt_cache_breakpoint_responsespromptcachebreakpoint_mode\}

###### ttl \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputimage_prompt_cache_breakpoint_responsespromptcachebreakpoint_ttl\}

###### type \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputimage_type\}

##### ResponsesInputFile \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputfile\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputfile_additionalproperties\}

###### detail \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputfile_detail\}

###### file_data \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputfile_file_data\}

###### file_id \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputfile_file_id\}

###### file_url \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputfile_file_url\}

###### filename \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputfile_filename\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_cache_breakpoint \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputfile_prompt_cache_breakpoint\}

##### ResponsesPromptCacheBreakpoint \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputfile_prompt_cache_breakpoint_responsespromptcachebreakpoint\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputfile_prompt_cache_breakpoint_responsespromptcachebreakpoint_additionalproperties\}

###### mode \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputfile_prompt_cache_breakpoint_responsespromptcachebreakpoint_mode\}

###### ttl \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputfile_prompt_cache_breakpoint_responsespromptcachebreakpoint_ttl\}

###### type \{#operation-create_response_v1_responses_post_request_input_responsesmessage_content_responsesinputfile_type\}

###### role \{#operation-create_response_v1_responses_post_request_input_responsesmessage_role\}

###### status \{#operation-create_response_v1_responses_post_request_input_responsesmessage_status\}

###### type \{#operation-create_response_v1_responses_post_request_input_responsesmessage_type\}

##### ResponsesOutputMessage \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content\}

##### ResponsesOutputText \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations\}

##### ResponsesAnnotationFileCitation \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_additionalproperties\}

###### file_id \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_file_id\}

###### filename \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_filename\}

###### index \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_index\}

###### type \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_type\}

##### ResponsesAnnotationURLCitation \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_additionalproperties\}

###### end_index \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_end_index\}

###### start_index \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_start_index\}

###### title \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_title\}

###### type \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_type\}

###### url \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_url\}

##### ResponsesAnnotationContainerFileCitation \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_additionalproperties\}

###### container_id \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_container_id\}

###### end_index \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_end_index\}

###### file_id \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_file_id\}

###### filename \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_filename\}

###### start_index \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_start_index\}

###### type \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_type\}

##### ResponsesAnnotationFilePath \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_additionalproperties\}

###### file_id \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_file_id\}

###### index \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_index\}

###### type \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logprobs \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs\}

##### ResponsesOutputTextLogprob \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_additionalproperties\}

###### bytes \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_bytes\}

###### logprob \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_token\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs\}

##### ResponsesOutputTextLogprobTopLogprob \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_additionalproperties\}

###### bytes \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_bytes\}

###### logprob \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_token\}

###### text \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_text\}

###### type \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputtext_type\}

##### ResponsesOutputRefusal \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputrefusal\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputrefusal_additionalproperties\}

###### refusal \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputrefusal_refusal\}

###### type \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_content_responsesoutputrefusal_type\}

###### id \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_id\}

###### phase \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_phase\}

###### role \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_role\}

###### status \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_status\}

###### type \{#operation-create_response_v1_responses_post_request_input_responsesoutputmessage_type\}

##### ResponsesFunctionToolCall \{#operation-create_response_v1_responses_post_request_input_responsesfunctiontoolcall\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesfunctiontoolcall_additionalproperties\}

###### arguments \{#operation-create_response_v1_responses_post_request_input_responsesfunctiontoolcall_arguments\}

###### async \{#operation-create_response_v1_responses_post_request_input_responsesfunctiontoolcall_async\}

###### call_id \{#operation-create_response_v1_responses_post_request_input_responsesfunctiontoolcall_call_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### caller \{#operation-create_response_v1_responses_post_request_input_responsesfunctiontoolcall_caller\}

##### ResponsesCallerDirect \{#operation-create_response_v1_responses_post_request_input_responsesfunctiontoolcall_caller_responsescallerdirect\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesfunctiontoolcall_caller_responsescallerdirect_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_request_input_responsesfunctiontoolcall_caller_responsescallerdirect_type\}

##### ResponsesCallerProgram \{#operation-create_response_v1_responses_post_request_input_responsesfunctiontoolcall_caller_responsescallerprogram\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesfunctiontoolcall_caller_responsescallerprogram_additionalproperties\}

###### caller_id \{#operation-create_response_v1_responses_post_request_input_responsesfunctiontoolcall_caller_responsescallerprogram_caller_id\}

###### type \{#operation-create_response_v1_responses_post_request_input_responsesfunctiontoolcall_caller_responsescallerprogram_type\}

###### id \{#operation-create_response_v1_responses_post_request_input_responsesfunctiontoolcall_id\}

###### name \{#operation-create_response_v1_responses_post_request_input_responsesfunctiontoolcall_name\}

###### namespace \{#operation-create_response_v1_responses_post_request_input_responsesfunctiontoolcall_namespace\}

###### status \{#operation-create_response_v1_responses_post_request_input_responsesfunctiontoolcall_status\}

###### type \{#operation-create_response_v1_responses_post_request_input_responsesfunctiontoolcall_type\}

##### ResponsesFunctionCallOutput \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_additionalproperties\}

###### call_id \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_call_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### caller \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_caller\}

##### ResponsesFunctionCallOutputCallerDirect \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_caller_responsesfunctioncalloutputcallerdirect\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_caller_responsesfunctioncalloutputcallerdirect_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_caller_responsesfunctioncalloutputcallerdirect_type\}

##### ResponsesFunctionCallOutputCallerProgram \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_caller_responsesfunctioncalloutputcallerprogram\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_caller_responsesfunctioncalloutputcallerprogram_additionalproperties\}

###### caller_id \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_caller_responsesfunctioncalloutputcallerprogram_caller_id\}

###### type \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_caller_responsesfunctioncalloutputcallerprogram_type\}

###### id \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_id\}

###### name \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_name\}

###### namespace \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_namespace\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### output \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output\}

##### ResponsesInputTextContent \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputtextcontent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputtextcontent_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_cache_breakpoint \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputtextcontent_prompt_cache_breakpoint\}

##### ResponsesPromptCacheBreakpoint \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputtextcontent_prompt_cache_breakpoint_responsespromptcachebreakpoint\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputtextcontent_prompt_cache_breakpoint_responsespromptcachebreakpoint_additionalproperties\}

###### mode \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputtextcontent_prompt_cache_breakpoint_responsespromptcachebreakpoint_mode\}

###### ttl \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputtextcontent_prompt_cache_breakpoint_responsespromptcachebreakpoint_ttl\}

###### text \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputtextcontent_text\}

###### type \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputtextcontent_type\}

##### ResponsesInputImageContent \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputimagecontent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputimagecontent_additionalproperties\}

###### detail \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputimagecontent_detail\}

###### file_id \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputimagecontent_file_id\}

###### image_url \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputimagecontent_image_url\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_cache_breakpoint \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputimagecontent_prompt_cache_breakpoint\}

##### ResponsesPromptCacheBreakpoint \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputimagecontent_prompt_cache_breakpoint_responsespromptcachebreakpoint\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputimagecontent_prompt_cache_breakpoint_responsespromptcachebreakpoint_additionalproperties\}

###### mode \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputimagecontent_prompt_cache_breakpoint_responsespromptcachebreakpoint_mode\}

###### ttl \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputimagecontent_prompt_cache_breakpoint_responsespromptcachebreakpoint_ttl\}

###### type \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputimagecontent_type\}

##### ResponsesInputFileContent \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_additionalproperties\}

###### detail \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_detail\}

###### file_data \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_file_data\}

###### file_id \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_file_id\}

###### file_url \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_file_url\}

###### filename \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_filename\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_cache_breakpoint \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_prompt_cache_breakpoint\}

##### ResponsesPromptCacheBreakpoint \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_prompt_cache_breakpoint_responsespromptcachebreakpoint\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_prompt_cache_breakpoint_responsespromptcachebreakpoint_additionalproperties\}

###### mode \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_prompt_cache_breakpoint_responsespromptcachebreakpoint_mode\}

###### ttl \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_prompt_cache_breakpoint_responsespromptcachebreakpoint_ttl\}

###### type \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_type\}

###### status \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_status\}

###### type \{#operation-create_response_v1_responses_post_request_input_responsesfunctioncalloutput_type\}

##### ResponsesReasoningItem \{#operation-create_response_v1_responses_post_request_input_responsesreasoningitem\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesreasoningitem_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-create_response_v1_responses_post_request_input_responsesreasoningitem_content\}

##### ResponsesContent \{#operation-create_response_v1_responses_post_request_input_responsesreasoningitem_content_responsescontent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesreasoningitem_content_responsescontent_additionalproperties\}

###### text \{#operation-create_response_v1_responses_post_request_input_responsesreasoningitem_content_responsescontent_text\}

###### type \{#operation-create_response_v1_responses_post_request_input_responsesreasoningitem_content_responsescontent_type\}

###### encrypted_content \{#operation-create_response_v1_responses_post_request_input_responsesreasoningitem_encrypted_content\}

###### id \{#operation-create_response_v1_responses_post_request_input_responsesreasoningitem_id\}

###### status \{#operation-create_response_v1_responses_post_request_input_responsesreasoningitem_status\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### summary \{#operation-create_response_v1_responses_post_request_input_responsesreasoningitem_summary\}

##### ResponsesSummary \{#operation-create_response_v1_responses_post_request_input_responsesreasoningitem_summary_responsessummary\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_input_responsesreasoningitem_summary_responsessummary_additionalproperties\}

###### text \{#operation-create_response_v1_responses_post_request_input_responsesreasoningitem_summary_responsessummary_text\}

###### type \{#operation-create_response_v1_responses_post_request_input_responsesreasoningitem_summary_responsessummary_type\}

###### type \{#operation-create_response_v1_responses_post_request_input_responsesreasoningitem_type\}

###### instructions \{#operation-create_response_v1_responses_post_request_instructions\}

###### max_output_tokens \{#operation-create_response_v1_responses_post_request_max_output_tokens\}

###### max_tool_calls \{#operation-create_response_v1_responses_post_request_max_tool_calls\}

###### metadata \{#operation-create_response_v1_responses_post_request_metadata\}

###### model \{#operation-create_response_v1_responses_post_request_model\}

###### moderation \{#operation-create_response_v1_responses_post_request_moderation\}

###### parallel_tool_calls \{#operation-create_response_v1_responses_post_request_parallel_tool_calls\}

_Default Value:_ `true`

###### previous_response_id \{#operation-create_response_v1_responses_post_request_previous_response_id\}

###### prompt \{#operation-create_response_v1_responses_post_request_prompt\}

###### prompt_cache_key \{#operation-create_response_v1_responses_post_request_prompt_cache_key\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### reasoning \{#operation-create_response_v1_responses_post_request_reasoning\}

##### ResponsesSupportedReasoning \{#operation-create_response_v1_responses_post_request_reasoning_responsessupportedreasoning\}

###### effort \{#operation-create_response_v1_responses_post_request_reasoning_responsessupportedreasoning_effort\}

###### store \{#operation-create_response_v1_responses_post_request_store\}

###### stream \{#operation-create_response_v1_responses_post_request_stream\}

_Default Value:_ `false`

###### temperature \{#operation-create_response_v1_responses_post_request_temperature\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### text \{#operation-create_response_v1_responses_post_request_text\}

##### ResponsesTextConfig \{#operation-create_response_v1_responses_post_request_text_responsestextconfig\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_text_responsestextconfig_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### format \{#operation-create_response_v1_responses_post_request_text_responsestextconfig_format\}

##### ResponsesFormatText \{#operation-create_response_v1_responses_post_request_text_responsestextconfig_format_responsesformattext\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_text_responsestextconfig_format_responsesformattext_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_request_text_responsestextconfig_format_responsesformattext_type\}

##### ResponsesFormatTextJSONSchemaConfig \{#operation-create_response_v1_responses_post_request_text_responsestextconfig_format_responsesformattextjsonschemaconfig\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_text_responsestextconfig_format_responsesformattextjsonschemaconfig_additionalproperties\}

###### description \{#operation-create_response_v1_responses_post_request_text_responsestextconfig_format_responsesformattextjsonschemaconfig_description\}

###### name \{#operation-create_response_v1_responses_post_request_text_responsestextconfig_format_responsesformattextjsonschemaconfig_name\}

###### schema \{#operation-create_response_v1_responses_post_request_text_responsestextconfig_format_responsesformattextjsonschemaconfig_schema\}

###### strict \{#operation-create_response_v1_responses_post_request_text_responsestextconfig_format_responsesformattextjsonschemaconfig_strict\}

###### type \{#operation-create_response_v1_responses_post_request_text_responsestextconfig_format_responsesformattextjsonschemaconfig_type\}

##### ResponsesFormatJSONObject \{#operation-create_response_v1_responses_post_request_text_responsestextconfig_format_responsesformatjsonobject\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_text_responsestextconfig_format_responsesformatjsonobject_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_request_text_responsestextconfig_format_responsesformatjsonobject_type\}

###### verbosity \{#operation-create_response_v1_responses_post_request_text_responsestextconfig_verbosity\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_choice \{#operation-create_response_v1_responses_post_request_tool_choice\}

##### ResponsesToolChoiceFunction \{#operation-create_response_v1_responses_post_request_tool_choice_responsestoolchoicefunction\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_tool_choice_responsestoolchoicefunction_additionalproperties\}

###### name \{#operation-create_response_v1_responses_post_request_tool_choice_responsestoolchoicefunction_name\}

###### type \{#operation-create_response_v1_responses_post_request_tool_choice_responsestoolchoicefunction_type\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-create_response_v1_responses_post_request_tools\}

##### ResponsesFunctionTool \{#operation-create_response_v1_responses_post_request_tools_responsesfunctiontool\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_tools_responsesfunctiontool_additionalproperties\}

###### allowed_callers \{#operation-create_response_v1_responses_post_request_tools_responsesfunctiontool_allowed_callers\}

###### async \{#operation-create_response_v1_responses_post_request_tools_responsesfunctiontool_async\}

###### defer_loading \{#operation-create_response_v1_responses_post_request_tools_responsesfunctiontool_defer_loading\}

###### description \{#operation-create_response_v1_responses_post_request_tools_responsesfunctiontool_description\}

###### name \{#operation-create_response_v1_responses_post_request_tools_responsesfunctiontool_name\}

###### output_schema \{#operation-create_response_v1_responses_post_request_tools_responsesfunctiontool_output_schema\}

###### parameters \{#operation-create_response_v1_responses_post_request_tools_responsesfunctiontool_parameters\}

###### strict \{#operation-create_response_v1_responses_post_request_tools_responsesfunctiontool_strict\}

###### type \{#operation-create_response_v1_responses_post_request_tools_responsesfunctiontool_type\}

##### ResponsesNamespaceTool \{#operation-create_response_v1_responses_post_request_tools_responsesnamespacetool\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_request_tools_responsesnamespacetool_additionalproperties\}

###### description \{#operation-create_response_v1_responses_post_request_tools_responsesnamespacetool_description\}

###### name \{#operation-create_response_v1_responses_post_request_tools_responsesnamespacetool_name\}

###### type \{#operation-create_response_v1_responses_post_request_tools_responsesnamespacetool_type\}

###### top_logprobs \{#operation-create_response_v1_responses_post_request_top_logprobs\}

###### top_p \{#operation-create_response_v1_responses_post_request_top_p\}

###### truncation \{#operation-create_response_v1_responses_post_request_truncation\}

_Default Value:_ `"disabled"`

#### Responses Examples \{#operation-create_response_v1_responses_post_responses-examples\}

200 (application/json)

```json
{
  "created_at": 87,
  "id": "ipsum eiusmod",
  "model": "consequat do",
  "object": "reprehenderit ut dolore",
  "output": [
    {
      "content": [
        {
          "annotations": [
            {
              "file_id": "occaecat dolor sit",
              "filename": "nostrud",
              "index": 14,
              "type": "aute aliqua aute commodo"
            }
          ],
          "text": "irure",
          "type": "dolor"
        }
      ],
      "id": "sunt",
      "role": "nisi minim commodo irure minim",
      "status": "in_progress",
      "type": "do do sint mollit"
    }
  ],
  "parallel_tool_calls": false,
  "tool_choice": "none",
  "tools": [
    {
      "name": "occaecat",
      "type": "fugiat"
    }
  ]
}
```

200 (text/event-stream)

```json
null
```

#### Responses \{#operation-create_response_v1_responses_post_responses\}

200 (application/json)

Successful Response

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_additionalproperties\}

###### background \{#operation-create_response_v1_responses_post_responses_200_application-json_background\}

###### completed_at \{#operation-create_response_v1_responses_post_responses_200_application-json_completed_at\}

###### created_at \{#operation-create_response_v1_responses_post_responses_200_application-json_created_at\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### error \{#operation-create_response_v1_responses_post_responses_200_application-json_error\}

##### ResponsesError \{#operation-create_response_v1_responses_post_responses_200_application-json_error_responseserror\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_error_responseserror_additionalproperties\}

###### code \{#operation-create_response_v1_responses_post_responses_200_application-json_error_responseserror_code\}

###### message \{#operation-create_response_v1_responses_post_responses_200_application-json_error_responseserror_message\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### misalignment \{#operation-create_response_v1_responses_post_responses_200_application-json_error_responseserror_misalignment\}

##### ResponsesMisalignment \{#operation-create_response_v1_responses_post_responses_200_application-json_error_responseserror_misalignment_responsesmisalignment\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_error_responseserror_misalignment_responsesmisalignment_additionalproperties\}

###### detailed_explanation \{#operation-create_response_v1_responses_post_responses_200_application-json_error_responseserror_misalignment_responsesmisalignment_detailed_explanation\}

###### error_type \{#operation-create_response_v1_responses_post_responses_200_application-json_error_responseserror_misalignment_responsesmisalignment_error_type\}

###### review_target \{#operation-create_response_v1_responses_post_responses_200_application-json_error_responseserror_misalignment_responsesmisalignment_review_target\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### steer \{#operation-create_response_v1_responses_post_responses_200_application-json_error_responseserror_misalignment_responsesmisalignment_steer\}

##### ResponsesMisalignmentSteer \{#operation-create_response_v1_responses_post_responses_200_application-json_error_responseserror_misalignment_responsesmisalignment_steer_responsesmisalignmentsteer\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_error_responseserror_misalignment_responsesmisalignment_steer_responsesmisalignmentsteer_additionalproperties\}

###### message \{#operation-create_response_v1_responses_post_responses_200_application-json_error_responseserror_misalignment_responsesmisalignment_steer_responsesmisalignmentsteer_message\}

###### param \{#operation-create_response_v1_responses_post_responses_200_application-json_error_responseserror_param\}

###### reason \{#operation-create_response_v1_responses_post_responses_200_application-json_error_responseserror_reason\}

###### type \{#operation-create_response_v1_responses_post_responses_200_application-json_error_responseserror_type\}

###### id \{#operation-create_response_v1_responses_post_responses_200_application-json_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### incomplete_details \{#operation-create_response_v1_responses_post_responses_200_application-json_incomplete_details\}

##### ResponsesIncompleteDetails \{#operation-create_response_v1_responses_post_responses_200_application-json_incomplete_details_responsesincompletedetails\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_incomplete_details_responsesincompletedetails_additionalproperties\}

###### reason \{#operation-create_response_v1_responses_post_responses_200_application-json_incomplete_details_responsesincompletedetails_reason\}

###### instructions \{#operation-create_response_v1_responses_post_responses_200_application-json_instructions\}

###### max_output_tokens \{#operation-create_response_v1_responses_post_responses_200_application-json_max_output_tokens\}

###### max_tool_calls \{#operation-create_response_v1_responses_post_responses_200_application-json_max_tool_calls\}

###### metadata \{#operation-create_response_v1_responses_post_responses_200_application-json_metadata\}

###### model \{#operation-create_response_v1_responses_post_responses_200_application-json_model\}

###### object \{#operation-create_response_v1_responses_post_responses_200_application-json_object\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### output \{#operation-create_response_v1_responses_post_responses_200_application-json_output\}

##### ResponsesOutputMessage \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content\}

##### ResponsesOutputText \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations\}

##### ResponsesAnnotationFileCitation \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_additionalproperties\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_file_id\}

###### filename \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_filename\}

###### index \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_type\}

##### ResponsesAnnotationURLCitation \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_additionalproperties\}

###### end_index \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_end_index\}

###### start_index \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_start_index\}

###### title \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_title\}

###### type \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_type\}

###### url \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_url\}

##### ResponsesAnnotationContainerFileCitation \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_additionalproperties\}

###### container_id \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_container_id\}

###### end_index \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_end_index\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_file_id\}

###### filename \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_filename\}

###### start_index \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_start_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_type\}

##### ResponsesAnnotationFilePath \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_additionalproperties\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_file_id\}

###### index \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logprobs \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_logprobs\}

##### ResponsesOutputTextLogprob \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_additionalproperties\}

###### bytes \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_bytes\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_token\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs\}

##### ResponsesOutputTextLogprobTopLogprob \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_additionalproperties\}

###### bytes \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_bytes\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_token\}

###### text \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputtext_type\}

##### ResponsesOutputRefusal \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputrefusal\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputrefusal_additionalproperties\}

###### refusal \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputrefusal_refusal\}

###### type \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_content_responsesoutputrefusal_type\}

###### id \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_id\}

###### phase \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_phase\}

###### role \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_role\}

###### status \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_status\}

###### type \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesoutputmessage_type\}

##### ResponsesFunctionToolCall \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesfunctiontoolcall\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesfunctiontoolcall_additionalproperties\}

###### arguments \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesfunctiontoolcall_arguments\}

###### async \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesfunctiontoolcall_async\}

###### call_id \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesfunctiontoolcall_call_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### caller \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesfunctiontoolcall_caller\}

##### ResponsesCallerDirect \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesfunctiontoolcall_caller_responsescallerdirect\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesfunctiontoolcall_caller_responsescallerdirect_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesfunctiontoolcall_caller_responsescallerdirect_type\}

##### ResponsesCallerProgram \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesfunctiontoolcall_caller_responsescallerprogram\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesfunctiontoolcall_caller_responsescallerprogram_additionalproperties\}

###### caller_id \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesfunctiontoolcall_caller_responsescallerprogram_caller_id\}

###### type \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesfunctiontoolcall_caller_responsescallerprogram_type\}

###### id \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesfunctiontoolcall_id\}

###### name \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesfunctiontoolcall_name\}

###### namespace \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesfunctiontoolcall_namespace\}

###### status \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesfunctiontoolcall_status\}

###### type \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesfunctiontoolcall_type\}

##### ResponsesReasoningItem \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesreasoningitem\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesreasoningitem_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesreasoningitem_content\}

##### ResponsesContent \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesreasoningitem_content_responsescontent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesreasoningitem_content_responsescontent_additionalproperties\}

###### text \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesreasoningitem_content_responsescontent_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesreasoningitem_content_responsescontent_type\}

###### encrypted_content \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesreasoningitem_encrypted_content\}

###### id \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesreasoningitem_id\}

###### status \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesreasoningitem_status\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### summary \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesreasoningitem_summary\}

##### ResponsesSummary \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesreasoningitem_summary_responsessummary\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesreasoningitem_summary_responsessummary_additionalproperties\}

###### text \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesreasoningitem_summary_responsessummary_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesreasoningitem_summary_responsessummary_type\}

###### type \{#operation-create_response_v1_responses_post_responses_200_application-json_output_responsesreasoningitem_type\}

###### parallel_tool_calls \{#operation-create_response_v1_responses_post_responses_200_application-json_parallel_tool_calls\}

###### previous_response_id \{#operation-create_response_v1_responses_post_responses_200_application-json_previous_response_id\}

###### prompt_cache_key \{#operation-create_response_v1_responses_post_responses_200_application-json_prompt_cache_key\}

###### prompt_cache_retention \{#operation-create_response_v1_responses_post_responses_200_application-json_prompt_cache_retention\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### reasoning \{#operation-create_response_v1_responses_post_responses_200_application-json_reasoning\}

##### ResponsesSupportedReasoning \{#operation-create_response_v1_responses_post_responses_200_application-json_reasoning_responsessupportedreasoning\}

###### effort \{#operation-create_response_v1_responses_post_responses_200_application-json_reasoning_responsessupportedreasoning_effort\}

###### safety_identifier \{#operation-create_response_v1_responses_post_responses_200_application-json_safety_identifier\}

###### service_tier \{#operation-create_response_v1_responses_post_responses_200_application-json_service_tier\}

###### status \{#operation-create_response_v1_responses_post_responses_200_application-json_status\}

###### temperature \{#operation-create_response_v1_responses_post_responses_200_application-json_temperature\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### text \{#operation-create_response_v1_responses_post_responses_200_application-json_text\}

##### ResponsesTextConfig \{#operation-create_response_v1_responses_post_responses_200_application-json_text_responsestextconfig\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_text_responsestextconfig_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### format \{#operation-create_response_v1_responses_post_responses_200_application-json_text_responsestextconfig_format\}

##### ResponsesFormatText \{#operation-create_response_v1_responses_post_responses_200_application-json_text_responsestextconfig_format_responsesformattext\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_text_responsestextconfig_format_responsesformattext_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_responses_200_application-json_text_responsestextconfig_format_responsesformattext_type\}

##### ResponsesFormatTextJSONSchemaConfig \{#operation-create_response_v1_responses_post_responses_200_application-json_text_responsestextconfig_format_responsesformattextjsonschemaconfig\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_text_responsestextconfig_format_responsesformattextjsonschemaconfig_additionalproperties\}

###### description \{#operation-create_response_v1_responses_post_responses_200_application-json_text_responsestextconfig_format_responsesformattextjsonschemaconfig_description\}

###### name \{#operation-create_response_v1_responses_post_responses_200_application-json_text_responsestextconfig_format_responsesformattextjsonschemaconfig_name\}

###### schema \{#operation-create_response_v1_responses_post_responses_200_application-json_text_responsestextconfig_format_responsesformattextjsonschemaconfig_schema\}

###### strict \{#operation-create_response_v1_responses_post_responses_200_application-json_text_responsestextconfig_format_responsesformattextjsonschemaconfig_strict\}

###### type \{#operation-create_response_v1_responses_post_responses_200_application-json_text_responsestextconfig_format_responsesformattextjsonschemaconfig_type\}

##### ResponsesFormatJSONObject \{#operation-create_response_v1_responses_post_responses_200_application-json_text_responsestextconfig_format_responsesformatjsonobject\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_text_responsestextconfig_format_responsesformatjsonobject_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_responses_200_application-json_text_responsestextconfig_format_responsesformatjsonobject_type\}

###### verbosity \{#operation-create_response_v1_responses_post_responses_200_application-json_text_responsestextconfig_verbosity\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_choice \{#operation-create_response_v1_responses_post_responses_200_application-json_tool_choice\}

##### ResponsesToolChoiceFunction \{#operation-create_response_v1_responses_post_responses_200_application-json_tool_choice_responsestoolchoicefunction\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_tool_choice_responsestoolchoicefunction_additionalproperties\}

###### name \{#operation-create_response_v1_responses_post_responses_200_application-json_tool_choice_responsestoolchoicefunction_name\}

###### type \{#operation-create_response_v1_responses_post_responses_200_application-json_tool_choice_responsestoolchoicefunction_type\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-create_response_v1_responses_post_responses_200_application-json_tools\}

##### ResponsesFunctionTool \{#operation-create_response_v1_responses_post_responses_200_application-json_tools_responsesfunctiontool\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_tools_responsesfunctiontool_additionalproperties\}

###### allowed_callers \{#operation-create_response_v1_responses_post_responses_200_application-json_tools_responsesfunctiontool_allowed_callers\}

###### async \{#operation-create_response_v1_responses_post_responses_200_application-json_tools_responsesfunctiontool_async\}

###### defer_loading \{#operation-create_response_v1_responses_post_responses_200_application-json_tools_responsesfunctiontool_defer_loading\}

###### description \{#operation-create_response_v1_responses_post_responses_200_application-json_tools_responsesfunctiontool_description\}

###### name \{#operation-create_response_v1_responses_post_responses_200_application-json_tools_responsesfunctiontool_name\}

###### output_schema \{#operation-create_response_v1_responses_post_responses_200_application-json_tools_responsesfunctiontool_output_schema\}

###### parameters \{#operation-create_response_v1_responses_post_responses_200_application-json_tools_responsesfunctiontool_parameters\}

###### strict \{#operation-create_response_v1_responses_post_responses_200_application-json_tools_responsesfunctiontool_strict\}

###### type \{#operation-create_response_v1_responses_post_responses_200_application-json_tools_responsesfunctiontool_type\}

##### ResponsesNamespaceTool \{#operation-create_response_v1_responses_post_responses_200_application-json_tools_responsesnamespacetool\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_tools_responsesnamespacetool_additionalproperties\}

###### description \{#operation-create_response_v1_responses_post_responses_200_application-json_tools_responsesnamespacetool_description\}

###### name \{#operation-create_response_v1_responses_post_responses_200_application-json_tools_responsesnamespacetool_name\}

###### type \{#operation-create_response_v1_responses_post_responses_200_application-json_tools_responsesnamespacetool_type\}

###### top_logprobs \{#operation-create_response_v1_responses_post_responses_200_application-json_top_logprobs\}

###### top_p \{#operation-create_response_v1_responses_post_responses_200_application-json_top_p\}

###### truncation \{#operation-create_response_v1_responses_post_responses_200_application-json_truncation\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### usage \{#operation-create_response_v1_responses_post_responses_200_application-json_usage\}

##### ResponsesUsage \{#operation-create_response_v1_responses_post_responses_200_application-json_usage_responsesusage\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_usage_responsesusage_additionalproperties\}

###### input_tokens \{#operation-create_response_v1_responses_post_responses_200_application-json_usage_responsesusage_input_tokens\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### input_tokens_details \{#operation-create_response_v1_responses_post_responses_200_application-json_usage_responsesusage_input_tokens_details\}

##### ResponsesInputTokensDetails \{#operation-create_response_v1_responses_post_responses_200_application-json_usage_responsesusage_input_tokens_details_responsesinputtokensdetails\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_usage_responsesusage_input_tokens_details_responsesinputtokensdetails_additionalproperties\}

###### cache_write_tokens \{#operation-create_response_v1_responses_post_responses_200_application-json_usage_responsesusage_input_tokens_details_responsesinputtokensdetails_cache_write_tokens\}

###### cached_tokens \{#operation-create_response_v1_responses_post_responses_200_application-json_usage_responsesusage_input_tokens_details_responsesinputtokensdetails_cached_tokens\}

###### output_tokens \{#operation-create_response_v1_responses_post_responses_200_application-json_usage_responsesusage_output_tokens\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### output_tokens_details \{#operation-create_response_v1_responses_post_responses_200_application-json_usage_responsesusage_output_tokens_details\}

##### ResponsesOutputTokensDetails \{#operation-create_response_v1_responses_post_responses_200_application-json_usage_responsesusage_output_tokens_details_responsesoutputtokensdetails\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_application-json_usage_responsesusage_output_tokens_details_responsesoutputtokensdetails_additionalproperties\}

###### reasoning_tokens \{#operation-create_response_v1_responses_post_responses_200_application-json_usage_responsesusage_output_tokens_details_responsesoutputtokensdetails_reasoning_tokens\}

###### total_tokens \{#operation-create_response_v1_responses_post_responses_200_application-json_usage_responsesusage_total_tokens\}

###### user \{#operation-create_response_v1_responses_post_responses_200_application-json_user\}

200 (text/event-stream)

<FrontMatterDisplayType
/>

Successful Response

##### ResponsesStreamFrame \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### data \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data\}

##### ResponsesCreatedEvent \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### response \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response\}

##### CreateResponseResponse \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_additionalproperties\}

###### background \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_background\}

###### completed_at \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_completed_at\}

###### created_at \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_created_at\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### error \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_error\}

##### ResponsesError \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_error_responseserror\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_error_responseserror_additionalproperties\}

###### code \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_error_responseserror_code\}

###### message \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_error_responseserror_message\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### misalignment \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_error_responseserror_misalignment\}

##### ResponsesMisalignment \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_additionalproperties\}

###### detailed_explanation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_detailed_explanation\}

###### error_type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_error_type\}

###### review_target \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_review_target\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### steer \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_steer\}

##### ResponsesMisalignmentSteer \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_steer_responsesmisalignmentsteer\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_steer_responsesmisalignmentsteer_additionalproperties\}

###### message \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_steer_responsesmisalignmentsteer_message\}

###### param \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_error_responseserror_param\}

###### reason \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_error_responseserror_reason\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_error_responseserror_type\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### incomplete_details \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_incomplete_details\}

##### ResponsesIncompleteDetails \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_incomplete_details_responsesincompletedetails\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_incomplete_details_responsesincompletedetails_additionalproperties\}

###### reason \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_incomplete_details_responsesincompletedetails_reason\}

###### instructions \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_instructions\}

###### max_output_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_max_output_tokens\}

###### max_tool_calls \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_max_tool_calls\}

###### metadata \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_metadata\}

###### model \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_model\}

###### object \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_object\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### output \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output\}

##### ResponsesOutputMessage \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content\}

##### ResponsesOutputText \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations\}

##### ResponsesAnnotationFileCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_additionalproperties\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_file_id\}

###### filename \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_filename\}

###### index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_type\}

##### ResponsesAnnotationURLCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_additionalproperties\}

###### end_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_end_index\}

###### start_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_start_index\}

###### title \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_title\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_type\}

###### url \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_url\}

##### ResponsesAnnotationContainerFileCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_additionalproperties\}

###### container_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_container_id\}

###### end_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_end_index\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_file_id\}

###### filename \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_filename\}

###### start_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_start_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_type\}

##### ResponsesAnnotationFilePath \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_additionalproperties\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_file_id\}

###### index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs\}

##### ResponsesOutputTextLogprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_additionalproperties\}

###### bytes \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_bytes\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_token\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs\}

##### ResponsesOutputTextLogprobTopLogprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_additionalproperties\}

###### bytes \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_bytes\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_token\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_type\}

##### ResponsesOutputRefusal \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputrefusal\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputrefusal_additionalproperties\}

###### refusal \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputrefusal_refusal\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputrefusal_type\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_id\}

###### phase \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_phase\}

###### role \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_role\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_status\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesoutputmessage_type\}

##### ResponsesFunctionToolCall \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesfunctiontoolcall\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesfunctiontoolcall_additionalproperties\}

###### arguments \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesfunctiontoolcall_arguments\}

###### async \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesfunctiontoolcall_async\}

###### call_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesfunctiontoolcall_call_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### caller \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller\}

##### ResponsesCallerDirect \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerdirect\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerdirect_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerdirect_type\}

##### ResponsesCallerProgram \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerprogram\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerprogram_additionalproperties\}

###### caller_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerprogram_caller_id\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerprogram_type\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesfunctiontoolcall_id\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesfunctiontoolcall_name\}

###### namespace \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesfunctiontoolcall_namespace\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesfunctiontoolcall_status\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesfunctiontoolcall_type\}

##### ResponsesReasoningItem \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesreasoningitem\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesreasoningitem_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesreasoningitem_content\}

##### ResponsesContent \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesreasoningitem_content_responsescontent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesreasoningitem_content_responsescontent_additionalproperties\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesreasoningitem_content_responsescontent_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesreasoningitem_content_responsescontent_type\}

###### encrypted_content \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesreasoningitem_encrypted_content\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesreasoningitem_id\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesreasoningitem_status\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### summary \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesreasoningitem_summary\}

##### ResponsesSummary \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesreasoningitem_summary_responsessummary\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesreasoningitem_summary_responsessummary_additionalproperties\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesreasoningitem_summary_responsessummary_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesreasoningitem_summary_responsessummary_type\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_output_responsesreasoningitem_type\}

###### parallel_tool_calls \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_parallel_tool_calls\}

###### previous_response_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_previous_response_id\}

###### prompt_cache_key \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_prompt_cache_key\}

###### prompt_cache_retention \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_prompt_cache_retention\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### reasoning \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_reasoning\}

##### ResponsesSupportedReasoning \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_reasoning_responsessupportedreasoning\}

###### effort \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_reasoning_responsessupportedreasoning_effort\}

###### safety_identifier \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_safety_identifier\}

###### service_tier \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_service_tier\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_status\}

###### temperature \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_temperature\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_text\}

##### ResponsesTextConfig \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_text_responsestextconfig\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_text_responsestextconfig_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### format \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_text_responsestextconfig_format\}

##### ResponsesFormatText \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattext\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattext_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattext_type\}

##### ResponsesFormatTextJSONSchemaConfig \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_additionalproperties\}

###### description \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_description\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_name\}

###### schema \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_schema\}

###### strict \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_strict\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_type\}

##### ResponsesFormatJSONObject \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformatjsonobject\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformatjsonobject_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformatjsonobject_type\}

###### verbosity \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_text_responsestextconfig_verbosity\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_choice \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_tool_choice\}

##### ResponsesToolChoiceFunction \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_tool_choice_responsestoolchoicefunction\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_tool_choice_responsestoolchoicefunction_additionalproperties\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_tool_choice_responsestoolchoicefunction_name\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_tool_choice_responsestoolchoicefunction_type\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_tools\}

##### ResponsesFunctionTool \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_tools_responsesfunctiontool\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_tools_responsesfunctiontool_additionalproperties\}

###### allowed_callers \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_tools_responsesfunctiontool_allowed_callers\}

###### async \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_tools_responsesfunctiontool_async\}

###### defer_loading \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_tools_responsesfunctiontool_defer_loading\}

###### description \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_tools_responsesfunctiontool_description\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_tools_responsesfunctiontool_name\}

###### output_schema \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_tools_responsesfunctiontool_output_schema\}

###### parameters \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_tools_responsesfunctiontool_parameters\}

###### strict \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_tools_responsesfunctiontool_strict\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_tools_responsesfunctiontool_type\}

##### ResponsesNamespaceTool \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_tools_responsesnamespacetool\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_tools_responsesnamespacetool_additionalproperties\}

###### description \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_tools_responsesnamespacetool_description\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_tools_responsesnamespacetool_name\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_tools_responsesnamespacetool_type\}

###### top_logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_top_logprobs\}

###### top_p \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_top_p\}

###### truncation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_truncation\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### usage \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_usage\}

##### ResponsesUsage \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_usage_responsesusage\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_usage_responsesusage_additionalproperties\}

###### input_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_usage_responsesusage_input_tokens\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### input_tokens_details \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_usage_responsesusage_input_tokens_details\}

##### ResponsesInputTokensDetails \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_usage_responsesusage_input_tokens_details_responsesinputtokensdetails\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_usage_responsesusage_input_tokens_details_responsesinputtokensdetails_additionalproperties\}

###### cache_write_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_usage_responsesusage_input_tokens_details_responsesinputtokensdetails_cache_write_tokens\}

###### cached_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_usage_responsesusage_input_tokens_details_responsesinputtokensdetails_cached_tokens\}

###### output_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_usage_responsesusage_output_tokens\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### output_tokens_details \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_usage_responsesusage_output_tokens_details\}

##### ResponsesOutputTokensDetails \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_usage_responsesusage_output_tokens_details_responsesoutputtokensdetails\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_usage_responsesusage_output_tokens_details_responsesoutputtokensdetails_additionalproperties\}

###### reasoning_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_usage_responsesusage_output_tokens_details_responsesoutputtokensdetails_reasoning_tokens\}

###### total_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_usage_responsesusage_total_tokens\}

###### user \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_response_createresponseresponse_user\}

###### sequence_number \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_sequence_number\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescreatedevent_type\}

##### ResponsesInProgressEvent \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### response \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response\}

##### CreateResponseResponse \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_additionalproperties\}

###### background \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_background\}

###### completed_at \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_completed_at\}

###### created_at \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_created_at\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### error \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_error\}

##### ResponsesError \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_error_responseserror\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_error_responseserror_additionalproperties\}

###### code \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_error_responseserror_code\}

###### message \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_error_responseserror_message\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### misalignment \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_error_responseserror_misalignment\}

##### ResponsesMisalignment \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_additionalproperties\}

###### detailed_explanation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_detailed_explanation\}

###### error_type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_error_type\}

###### review_target \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_review_target\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### steer \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_steer\}

##### ResponsesMisalignmentSteer \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_steer_responsesmisalignmentsteer\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_steer_responsesmisalignmentsteer_additionalproperties\}

###### message \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_steer_responsesmisalignmentsteer_message\}

###### param \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_error_responseserror_param\}

###### reason \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_error_responseserror_reason\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_error_responseserror_type\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### incomplete_details \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_incomplete_details\}

##### ResponsesIncompleteDetails \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_incomplete_details_responsesincompletedetails\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_incomplete_details_responsesincompletedetails_additionalproperties\}

###### reason \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_incomplete_details_responsesincompletedetails_reason\}

###### instructions \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_instructions\}

###### max_output_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_max_output_tokens\}

###### max_tool_calls \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_max_tool_calls\}

###### metadata \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_metadata\}

###### model \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_model\}

###### object \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_object\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### output \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output\}

##### ResponsesOutputMessage \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content\}

##### ResponsesOutputText \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations\}

##### ResponsesAnnotationFileCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_additionalproperties\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_file_id\}

###### filename \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_filename\}

###### index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_type\}

##### ResponsesAnnotationURLCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_additionalproperties\}

###### end_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_end_index\}

###### start_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_start_index\}

###### title \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_title\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_type\}

###### url \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_url\}

##### ResponsesAnnotationContainerFileCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_additionalproperties\}

###### container_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_container_id\}

###### end_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_end_index\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_file_id\}

###### filename \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_filename\}

###### start_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_start_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_type\}

##### ResponsesAnnotationFilePath \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_additionalproperties\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_file_id\}

###### index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs\}

##### ResponsesOutputTextLogprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_additionalproperties\}

###### bytes \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_bytes\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_token\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs\}

##### ResponsesOutputTextLogprobTopLogprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_additionalproperties\}

###### bytes \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_bytes\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_token\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_type\}

##### ResponsesOutputRefusal \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputrefusal\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputrefusal_additionalproperties\}

###### refusal \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputrefusal_refusal\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputrefusal_type\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_id\}

###### phase \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_phase\}

###### role \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_role\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_status\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesoutputmessage_type\}

##### ResponsesFunctionToolCall \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesfunctiontoolcall\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesfunctiontoolcall_additionalproperties\}

###### arguments \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesfunctiontoolcall_arguments\}

###### async \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesfunctiontoolcall_async\}

###### call_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesfunctiontoolcall_call_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### caller \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller\}

##### ResponsesCallerDirect \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerdirect\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerdirect_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerdirect_type\}

##### ResponsesCallerProgram \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerprogram\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerprogram_additionalproperties\}

###### caller_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerprogram_caller_id\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerprogram_type\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesfunctiontoolcall_id\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesfunctiontoolcall_name\}

###### namespace \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesfunctiontoolcall_namespace\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesfunctiontoolcall_status\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesfunctiontoolcall_type\}

##### ResponsesReasoningItem \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesreasoningitem\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesreasoningitem_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesreasoningitem_content\}

##### ResponsesContent \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesreasoningitem_content_responsescontent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesreasoningitem_content_responsescontent_additionalproperties\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesreasoningitem_content_responsescontent_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesreasoningitem_content_responsescontent_type\}

###### encrypted_content \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesreasoningitem_encrypted_content\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesreasoningitem_id\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesreasoningitem_status\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### summary \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesreasoningitem_summary\}

##### ResponsesSummary \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesreasoningitem_summary_responsessummary\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesreasoningitem_summary_responsessummary_additionalproperties\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesreasoningitem_summary_responsessummary_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesreasoningitem_summary_responsessummary_type\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_output_responsesreasoningitem_type\}

###### parallel_tool_calls \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_parallel_tool_calls\}

###### previous_response_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_previous_response_id\}

###### prompt_cache_key \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_prompt_cache_key\}

###### prompt_cache_retention \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_prompt_cache_retention\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### reasoning \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_reasoning\}

##### ResponsesSupportedReasoning \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_reasoning_responsessupportedreasoning\}

###### effort \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_reasoning_responsessupportedreasoning_effort\}

###### safety_identifier \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_safety_identifier\}

###### service_tier \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_service_tier\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_status\}

###### temperature \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_temperature\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_text\}

##### ResponsesTextConfig \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_text_responsestextconfig\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_text_responsestextconfig_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### format \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_text_responsestextconfig_format\}

##### ResponsesFormatText \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattext\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattext_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattext_type\}

##### ResponsesFormatTextJSONSchemaConfig \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_additionalproperties\}

###### description \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_description\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_name\}

###### schema \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_schema\}

###### strict \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_strict\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_type\}

##### ResponsesFormatJSONObject \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_text_responsestextconfig_format_responsesformatjsonobject\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_text_responsestextconfig_format_responsesformatjsonobject_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_text_responsestextconfig_format_responsesformatjsonobject_type\}

###### verbosity \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_text_responsestextconfig_verbosity\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_choice \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_tool_choice\}

##### ResponsesToolChoiceFunction \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_tool_choice_responsestoolchoicefunction\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_tool_choice_responsestoolchoicefunction_additionalproperties\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_tool_choice_responsestoolchoicefunction_name\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_tool_choice_responsestoolchoicefunction_type\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_tools\}

##### ResponsesFunctionTool \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_tools_responsesfunctiontool\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_tools_responsesfunctiontool_additionalproperties\}

###### allowed_callers \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_tools_responsesfunctiontool_allowed_callers\}

###### async \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_tools_responsesfunctiontool_async\}

###### defer_loading \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_tools_responsesfunctiontool_defer_loading\}

###### description \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_tools_responsesfunctiontool_description\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_tools_responsesfunctiontool_name\}

###### output_schema \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_tools_responsesfunctiontool_output_schema\}

###### parameters \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_tools_responsesfunctiontool_parameters\}

###### strict \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_tools_responsesfunctiontool_strict\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_tools_responsesfunctiontool_type\}

##### ResponsesNamespaceTool \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_tools_responsesnamespacetool\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_tools_responsesnamespacetool_additionalproperties\}

###### description \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_tools_responsesnamespacetool_description\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_tools_responsesnamespacetool_name\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_tools_responsesnamespacetool_type\}

###### top_logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_top_logprobs\}

###### top_p \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_top_p\}

###### truncation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_truncation\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### usage \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_usage\}

##### ResponsesUsage \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_usage_responsesusage\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_usage_responsesusage_additionalproperties\}

###### input_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_usage_responsesusage_input_tokens\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### input_tokens_details \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_usage_responsesusage_input_tokens_details\}

##### ResponsesInputTokensDetails \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_usage_responsesusage_input_tokens_details_responsesinputtokensdetails\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_usage_responsesusage_input_tokens_details_responsesinputtokensdetails_additionalproperties\}

###### cache_write_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_usage_responsesusage_input_tokens_details_responsesinputtokensdetails_cache_write_tokens\}

###### cached_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_usage_responsesusage_input_tokens_details_responsesinputtokensdetails_cached_tokens\}

###### output_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_usage_responsesusage_output_tokens\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### output_tokens_details \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_usage_responsesusage_output_tokens_details\}

##### ResponsesOutputTokensDetails \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_usage_responsesusage_output_tokens_details_responsesoutputtokensdetails\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_usage_responsesusage_output_tokens_details_responsesoutputtokensdetails_additionalproperties\}

###### reasoning_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_usage_responsesusage_output_tokens_details_responsesoutputtokensdetails_reasoning_tokens\}

###### total_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_usage_responsesusage_total_tokens\}

###### user \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_response_createresponseresponse_user\}

###### sequence_number \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_sequence_number\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesinprogressevent_type\}

##### ResponsesCompletedEvent \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### response \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response\}

##### CreateResponseResponse \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_additionalproperties\}

###### background \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_background\}

###### completed_at \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_completed_at\}

###### created_at \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_created_at\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### error \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_error\}

##### ResponsesError \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_error_responseserror\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_error_responseserror_additionalproperties\}

###### code \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_error_responseserror_code\}

###### message \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_error_responseserror_message\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### misalignment \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_error_responseserror_misalignment\}

##### ResponsesMisalignment \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_additionalproperties\}

###### detailed_explanation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_detailed_explanation\}

###### error_type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_error_type\}

###### review_target \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_review_target\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### steer \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_steer\}

##### ResponsesMisalignmentSteer \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_steer_responsesmisalignmentsteer\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_steer_responsesmisalignmentsteer_additionalproperties\}

###### message \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_steer_responsesmisalignmentsteer_message\}

###### param \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_error_responseserror_param\}

###### reason \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_error_responseserror_reason\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_error_responseserror_type\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### incomplete_details \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_incomplete_details\}

##### ResponsesIncompleteDetails \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_incomplete_details_responsesincompletedetails\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_incomplete_details_responsesincompletedetails_additionalproperties\}

###### reason \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_incomplete_details_responsesincompletedetails_reason\}

###### instructions \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_instructions\}

###### max_output_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_max_output_tokens\}

###### max_tool_calls \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_max_tool_calls\}

###### metadata \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_metadata\}

###### model \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_model\}

###### object \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_object\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### output \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output\}

##### ResponsesOutputMessage \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content\}

##### ResponsesOutputText \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations\}

##### ResponsesAnnotationFileCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_additionalproperties\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_file_id\}

###### filename \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_filename\}

###### index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_type\}

##### ResponsesAnnotationURLCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_additionalproperties\}

###### end_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_end_index\}

###### start_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_start_index\}

###### title \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_title\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_type\}

###### url \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_url\}

##### ResponsesAnnotationContainerFileCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_additionalproperties\}

###### container_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_container_id\}

###### end_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_end_index\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_file_id\}

###### filename \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_filename\}

###### start_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_start_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_type\}

##### ResponsesAnnotationFilePath \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_additionalproperties\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_file_id\}

###### index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs\}

##### ResponsesOutputTextLogprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_additionalproperties\}

###### bytes \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_bytes\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_token\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs\}

##### ResponsesOutputTextLogprobTopLogprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_additionalproperties\}

###### bytes \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_bytes\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_token\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_type\}

##### ResponsesOutputRefusal \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputrefusal\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputrefusal_additionalproperties\}

###### refusal \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputrefusal_refusal\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputrefusal_type\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_id\}

###### phase \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_phase\}

###### role \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_role\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_status\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesoutputmessage_type\}

##### ResponsesFunctionToolCall \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesfunctiontoolcall\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesfunctiontoolcall_additionalproperties\}

###### arguments \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesfunctiontoolcall_arguments\}

###### async \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesfunctiontoolcall_async\}

###### call_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesfunctiontoolcall_call_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### caller \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller\}

##### ResponsesCallerDirect \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerdirect\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerdirect_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerdirect_type\}

##### ResponsesCallerProgram \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerprogram\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerprogram_additionalproperties\}

###### caller_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerprogram_caller_id\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerprogram_type\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesfunctiontoolcall_id\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesfunctiontoolcall_name\}

###### namespace \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesfunctiontoolcall_namespace\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesfunctiontoolcall_status\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesfunctiontoolcall_type\}

##### ResponsesReasoningItem \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesreasoningitem\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesreasoningitem_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesreasoningitem_content\}

##### ResponsesContent \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesreasoningitem_content_responsescontent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesreasoningitem_content_responsescontent_additionalproperties\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesreasoningitem_content_responsescontent_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesreasoningitem_content_responsescontent_type\}

###### encrypted_content \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesreasoningitem_encrypted_content\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesreasoningitem_id\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesreasoningitem_status\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### summary \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesreasoningitem_summary\}

##### ResponsesSummary \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesreasoningitem_summary_responsessummary\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesreasoningitem_summary_responsessummary_additionalproperties\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesreasoningitem_summary_responsessummary_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesreasoningitem_summary_responsessummary_type\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_output_responsesreasoningitem_type\}

###### parallel_tool_calls \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_parallel_tool_calls\}

###### previous_response_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_previous_response_id\}

###### prompt_cache_key \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_prompt_cache_key\}

###### prompt_cache_retention \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_prompt_cache_retention\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### reasoning \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_reasoning\}

##### ResponsesSupportedReasoning \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_reasoning_responsessupportedreasoning\}

###### effort \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_reasoning_responsessupportedreasoning_effort\}

###### safety_identifier \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_safety_identifier\}

###### service_tier \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_service_tier\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_status\}

###### temperature \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_temperature\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_text\}

##### ResponsesTextConfig \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_text_responsestextconfig\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_text_responsestextconfig_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### format \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_text_responsestextconfig_format\}

##### ResponsesFormatText \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattext\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattext_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattext_type\}

##### ResponsesFormatTextJSONSchemaConfig \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_additionalproperties\}

###### description \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_description\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_name\}

###### schema \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_schema\}

###### strict \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_strict\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_type\}

##### ResponsesFormatJSONObject \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformatjsonobject\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformatjsonobject_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformatjsonobject_type\}

###### verbosity \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_text_responsestextconfig_verbosity\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_choice \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_tool_choice\}

##### ResponsesToolChoiceFunction \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_tool_choice_responsestoolchoicefunction\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_tool_choice_responsestoolchoicefunction_additionalproperties\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_tool_choice_responsestoolchoicefunction_name\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_tool_choice_responsestoolchoicefunction_type\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_tools\}

##### ResponsesFunctionTool \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_tools_responsesfunctiontool\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_tools_responsesfunctiontool_additionalproperties\}

###### allowed_callers \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_tools_responsesfunctiontool_allowed_callers\}

###### async \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_tools_responsesfunctiontool_async\}

###### defer_loading \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_tools_responsesfunctiontool_defer_loading\}

###### description \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_tools_responsesfunctiontool_description\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_tools_responsesfunctiontool_name\}

###### output_schema \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_tools_responsesfunctiontool_output_schema\}

###### parameters \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_tools_responsesfunctiontool_parameters\}

###### strict \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_tools_responsesfunctiontool_strict\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_tools_responsesfunctiontool_type\}

##### ResponsesNamespaceTool \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_tools_responsesnamespacetool\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_tools_responsesnamespacetool_additionalproperties\}

###### description \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_tools_responsesnamespacetool_description\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_tools_responsesnamespacetool_name\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_tools_responsesnamespacetool_type\}

###### top_logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_top_logprobs\}

###### top_p \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_top_p\}

###### truncation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_truncation\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### usage \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_usage\}

##### ResponsesUsage \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_usage_responsesusage\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_usage_responsesusage_additionalproperties\}

###### input_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_usage_responsesusage_input_tokens\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### input_tokens_details \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_usage_responsesusage_input_tokens_details\}

##### ResponsesInputTokensDetails \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_usage_responsesusage_input_tokens_details_responsesinputtokensdetails\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_usage_responsesusage_input_tokens_details_responsesinputtokensdetails_additionalproperties\}

###### cache_write_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_usage_responsesusage_input_tokens_details_responsesinputtokensdetails_cache_write_tokens\}

###### cached_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_usage_responsesusage_input_tokens_details_responsesinputtokensdetails_cached_tokens\}

###### output_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_usage_responsesusage_output_tokens\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### output_tokens_details \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_usage_responsesusage_output_tokens_details\}

##### ResponsesOutputTokensDetails \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_usage_responsesusage_output_tokens_details_responsesoutputtokensdetails\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_usage_responsesusage_output_tokens_details_responsesoutputtokensdetails_additionalproperties\}

###### reasoning_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_usage_responsesusage_output_tokens_details_responsesoutputtokensdetails_reasoning_tokens\}

###### total_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_usage_responsesusage_total_tokens\}

###### user \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_response_createresponseresponse_user\}

###### sequence_number \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_sequence_number\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescompletedevent_type\}

##### ResponsesIncompleteEvent \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### response \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response\}

##### CreateResponseResponse \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_additionalproperties\}

###### background \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_background\}

###### completed_at \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_completed_at\}

###### created_at \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_created_at\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### error \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_error\}

##### ResponsesError \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_error_responseserror\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_error_responseserror_additionalproperties\}

###### code \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_error_responseserror_code\}

###### message \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_error_responseserror_message\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### misalignment \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_error_responseserror_misalignment\}

##### ResponsesMisalignment \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_additionalproperties\}

###### detailed_explanation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_detailed_explanation\}

###### error_type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_error_type\}

###### review_target \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_review_target\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### steer \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_steer\}

##### ResponsesMisalignmentSteer \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_steer_responsesmisalignmentsteer\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_steer_responsesmisalignmentsteer_additionalproperties\}

###### message \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_steer_responsesmisalignmentsteer_message\}

###### param \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_error_responseserror_param\}

###### reason \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_error_responseserror_reason\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_error_responseserror_type\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### incomplete_details \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_incomplete_details\}

##### ResponsesIncompleteDetails \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_incomplete_details_responsesincompletedetails\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_incomplete_details_responsesincompletedetails_additionalproperties\}

###### reason \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_incomplete_details_responsesincompletedetails_reason\}

###### instructions \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_instructions\}

###### max_output_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_max_output_tokens\}

###### max_tool_calls \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_max_tool_calls\}

###### metadata \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_metadata\}

###### model \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_model\}

###### object \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_object\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### output \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output\}

##### ResponsesOutputMessage \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content\}

##### ResponsesOutputText \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations\}

##### ResponsesAnnotationFileCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_additionalproperties\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_file_id\}

###### filename \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_filename\}

###### index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_type\}

##### ResponsesAnnotationURLCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_additionalproperties\}

###### end_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_end_index\}

###### start_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_start_index\}

###### title \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_title\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_type\}

###### url \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_url\}

##### ResponsesAnnotationContainerFileCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_additionalproperties\}

###### container_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_container_id\}

###### end_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_end_index\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_file_id\}

###### filename \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_filename\}

###### start_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_start_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_type\}

##### ResponsesAnnotationFilePath \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_additionalproperties\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_file_id\}

###### index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs\}

##### ResponsesOutputTextLogprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_additionalproperties\}

###### bytes \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_bytes\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_token\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs\}

##### ResponsesOutputTextLogprobTopLogprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_additionalproperties\}

###### bytes \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_bytes\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_token\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_type\}

##### ResponsesOutputRefusal \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputrefusal\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputrefusal_additionalproperties\}

###### refusal \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputrefusal_refusal\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputrefusal_type\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_id\}

###### phase \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_phase\}

###### role \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_role\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_status\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesoutputmessage_type\}

##### ResponsesFunctionToolCall \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesfunctiontoolcall\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesfunctiontoolcall_additionalproperties\}

###### arguments \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesfunctiontoolcall_arguments\}

###### async \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesfunctiontoolcall_async\}

###### call_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesfunctiontoolcall_call_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### caller \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller\}

##### ResponsesCallerDirect \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerdirect\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerdirect_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerdirect_type\}

##### ResponsesCallerProgram \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerprogram\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerprogram_additionalproperties\}

###### caller_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerprogram_caller_id\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerprogram_type\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesfunctiontoolcall_id\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesfunctiontoolcall_name\}

###### namespace \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesfunctiontoolcall_namespace\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesfunctiontoolcall_status\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesfunctiontoolcall_type\}

##### ResponsesReasoningItem \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesreasoningitem\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesreasoningitem_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesreasoningitem_content\}

##### ResponsesContent \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesreasoningitem_content_responsescontent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesreasoningitem_content_responsescontent_additionalproperties\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesreasoningitem_content_responsescontent_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesreasoningitem_content_responsescontent_type\}

###### encrypted_content \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesreasoningitem_encrypted_content\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesreasoningitem_id\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesreasoningitem_status\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### summary \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesreasoningitem_summary\}

##### ResponsesSummary \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesreasoningitem_summary_responsessummary\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesreasoningitem_summary_responsessummary_additionalproperties\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesreasoningitem_summary_responsessummary_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesreasoningitem_summary_responsessummary_type\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_output_responsesreasoningitem_type\}

###### parallel_tool_calls \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_parallel_tool_calls\}

###### previous_response_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_previous_response_id\}

###### prompt_cache_key \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_prompt_cache_key\}

###### prompt_cache_retention \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_prompt_cache_retention\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### reasoning \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_reasoning\}

##### ResponsesSupportedReasoning \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_reasoning_responsessupportedreasoning\}

###### effort \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_reasoning_responsessupportedreasoning_effort\}

###### safety_identifier \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_safety_identifier\}

###### service_tier \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_service_tier\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_status\}

###### temperature \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_temperature\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_text\}

##### ResponsesTextConfig \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_text_responsestextconfig\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_text_responsestextconfig_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### format \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_text_responsestextconfig_format\}

##### ResponsesFormatText \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattext\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattext_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattext_type\}

##### ResponsesFormatTextJSONSchemaConfig \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_additionalproperties\}

###### description \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_description\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_name\}

###### schema \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_schema\}

###### strict \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_strict\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_type\}

##### ResponsesFormatJSONObject \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_text_responsestextconfig_format_responsesformatjsonobject\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_text_responsestextconfig_format_responsesformatjsonobject_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_text_responsestextconfig_format_responsesformatjsonobject_type\}

###### verbosity \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_text_responsestextconfig_verbosity\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_choice \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_tool_choice\}

##### ResponsesToolChoiceFunction \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_tool_choice_responsestoolchoicefunction\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_tool_choice_responsestoolchoicefunction_additionalproperties\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_tool_choice_responsestoolchoicefunction_name\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_tool_choice_responsestoolchoicefunction_type\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_tools\}

##### ResponsesFunctionTool \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_tools_responsesfunctiontool\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_tools_responsesfunctiontool_additionalproperties\}

###### allowed_callers \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_tools_responsesfunctiontool_allowed_callers\}

###### async \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_tools_responsesfunctiontool_async\}

###### defer_loading \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_tools_responsesfunctiontool_defer_loading\}

###### description \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_tools_responsesfunctiontool_description\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_tools_responsesfunctiontool_name\}

###### output_schema \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_tools_responsesfunctiontool_output_schema\}

###### parameters \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_tools_responsesfunctiontool_parameters\}

###### strict \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_tools_responsesfunctiontool_strict\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_tools_responsesfunctiontool_type\}

##### ResponsesNamespaceTool \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_tools_responsesnamespacetool\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_tools_responsesnamespacetool_additionalproperties\}

###### description \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_tools_responsesnamespacetool_description\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_tools_responsesnamespacetool_name\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_tools_responsesnamespacetool_type\}

###### top_logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_top_logprobs\}

###### top_p \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_top_p\}

###### truncation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_truncation\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### usage \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_usage\}

##### ResponsesUsage \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_usage_responsesusage\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_usage_responsesusage_additionalproperties\}

###### input_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_usage_responsesusage_input_tokens\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### input_tokens_details \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_usage_responsesusage_input_tokens_details\}

##### ResponsesInputTokensDetails \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_usage_responsesusage_input_tokens_details_responsesinputtokensdetails\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_usage_responsesusage_input_tokens_details_responsesinputtokensdetails_additionalproperties\}

###### cache_write_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_usage_responsesusage_input_tokens_details_responsesinputtokensdetails_cache_write_tokens\}

###### cached_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_usage_responsesusage_input_tokens_details_responsesinputtokensdetails_cached_tokens\}

###### output_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_usage_responsesusage_output_tokens\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### output_tokens_details \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_usage_responsesusage_output_tokens_details\}

##### ResponsesOutputTokensDetails \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_usage_responsesusage_output_tokens_details_responsesoutputtokensdetails\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_usage_responsesusage_output_tokens_details_responsesoutputtokensdetails_additionalproperties\}

###### reasoning_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_usage_responsesusage_output_tokens_details_responsesoutputtokensdetails_reasoning_tokens\}

###### total_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_usage_responsesusage_total_tokens\}

###### user \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_response_createresponseresponse_user\}

###### sequence_number \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_sequence_number\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesincompleteevent_type\}

##### ResponsesFailedEvent \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### response \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response\}

##### CreateResponseResponse \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_additionalproperties\}

###### background \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_background\}

###### completed_at \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_completed_at\}

###### created_at \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_created_at\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### error \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_error\}

##### ResponsesError \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_error_responseserror\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_error_responseserror_additionalproperties\}

###### code \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_error_responseserror_code\}

###### message \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_error_responseserror_message\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### misalignment \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_error_responseserror_misalignment\}

##### ResponsesMisalignment \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_additionalproperties\}

###### detailed_explanation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_detailed_explanation\}

###### error_type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_error_type\}

###### review_target \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_review_target\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### steer \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_steer\}

##### ResponsesMisalignmentSteer \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_steer_responsesmisalignmentsteer\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_steer_responsesmisalignmentsteer_additionalproperties\}

###### message \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_error_responseserror_misalignment_responsesmisalignment_steer_responsesmisalignmentsteer_message\}

###### param \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_error_responseserror_param\}

###### reason \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_error_responseserror_reason\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_error_responseserror_type\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### incomplete_details \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_incomplete_details\}

##### ResponsesIncompleteDetails \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_incomplete_details_responsesincompletedetails\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_incomplete_details_responsesincompletedetails_additionalproperties\}

###### reason \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_incomplete_details_responsesincompletedetails_reason\}

###### instructions \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_instructions\}

###### max_output_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_max_output_tokens\}

###### max_tool_calls \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_max_tool_calls\}

###### metadata \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_metadata\}

###### model \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_model\}

###### object \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_object\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### output \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output\}

##### ResponsesOutputMessage \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content\}

##### ResponsesOutputText \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations\}

##### ResponsesAnnotationFileCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_additionalproperties\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_file_id\}

###### filename \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_filename\}

###### index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_type\}

##### ResponsesAnnotationURLCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_additionalproperties\}

###### end_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_end_index\}

###### start_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_start_index\}

###### title \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_title\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_type\}

###### url \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_url\}

##### ResponsesAnnotationContainerFileCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_additionalproperties\}

###### container_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_container_id\}

###### end_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_end_index\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_file_id\}

###### filename \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_filename\}

###### start_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_start_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_type\}

##### ResponsesAnnotationFilePath \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_additionalproperties\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_file_id\}

###### index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs\}

##### ResponsesOutputTextLogprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_additionalproperties\}

###### bytes \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_bytes\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_token\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs\}

##### ResponsesOutputTextLogprobTopLogprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_additionalproperties\}

###### bytes \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_bytes\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_token\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputtext_type\}

##### ResponsesOutputRefusal \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputrefusal\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputrefusal_additionalproperties\}

###### refusal \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputrefusal_refusal\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_content_responsesoutputrefusal_type\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_id\}

###### phase \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_phase\}

###### role \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_role\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_status\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesoutputmessage_type\}

##### ResponsesFunctionToolCall \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesfunctiontoolcall\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesfunctiontoolcall_additionalproperties\}

###### arguments \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesfunctiontoolcall_arguments\}

###### async \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesfunctiontoolcall_async\}

###### call_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesfunctiontoolcall_call_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### caller \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller\}

##### ResponsesCallerDirect \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerdirect\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerdirect_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerdirect_type\}

##### ResponsesCallerProgram \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerprogram\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerprogram_additionalproperties\}

###### caller_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerprogram_caller_id\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesfunctiontoolcall_caller_responsescallerprogram_type\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesfunctiontoolcall_id\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesfunctiontoolcall_name\}

###### namespace \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesfunctiontoolcall_namespace\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesfunctiontoolcall_status\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesfunctiontoolcall_type\}

##### ResponsesReasoningItem \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesreasoningitem\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesreasoningitem_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesreasoningitem_content\}

##### ResponsesContent \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesreasoningitem_content_responsescontent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesreasoningitem_content_responsescontent_additionalproperties\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesreasoningitem_content_responsescontent_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesreasoningitem_content_responsescontent_type\}

###### encrypted_content \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesreasoningitem_encrypted_content\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesreasoningitem_id\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesreasoningitem_status\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### summary \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesreasoningitem_summary\}

##### ResponsesSummary \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesreasoningitem_summary_responsessummary\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesreasoningitem_summary_responsessummary_additionalproperties\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesreasoningitem_summary_responsessummary_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesreasoningitem_summary_responsessummary_type\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_output_responsesreasoningitem_type\}

###### parallel_tool_calls \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_parallel_tool_calls\}

###### previous_response_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_previous_response_id\}

###### prompt_cache_key \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_prompt_cache_key\}

###### prompt_cache_retention \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_prompt_cache_retention\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### reasoning \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_reasoning\}

##### ResponsesSupportedReasoning \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_reasoning_responsessupportedreasoning\}

###### effort \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_reasoning_responsessupportedreasoning_effort\}

###### safety_identifier \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_safety_identifier\}

###### service_tier \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_service_tier\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_status\}

###### temperature \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_temperature\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_text\}

##### ResponsesTextConfig \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_text_responsestextconfig\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_text_responsestextconfig_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### format \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_text_responsestextconfig_format\}

##### ResponsesFormatText \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattext\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattext_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattext_type\}

##### ResponsesFormatTextJSONSchemaConfig \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_additionalproperties\}

###### description \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_description\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_name\}

###### schema \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_schema\}

###### strict \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_strict\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformattextjsonschemaconfig_type\}

##### ResponsesFormatJSONObject \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformatjsonobject\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformatjsonobject_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_text_responsestextconfig_format_responsesformatjsonobject_type\}

###### verbosity \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_text_responsestextconfig_verbosity\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_choice \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_tool_choice\}

##### ResponsesToolChoiceFunction \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_tool_choice_responsestoolchoicefunction\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_tool_choice_responsestoolchoicefunction_additionalproperties\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_tool_choice_responsestoolchoicefunction_name\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_tool_choice_responsestoolchoicefunction_type\}

<ExpandableProperty
  typeAnnotations={[{"title":"required","variant":"warning"}]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_tools\}

##### ResponsesFunctionTool \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_tools_responsesfunctiontool\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_tools_responsesfunctiontool_additionalproperties\}

###### allowed_callers \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_tools_responsesfunctiontool_allowed_callers\}

###### async \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_tools_responsesfunctiontool_async\}

###### defer_loading \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_tools_responsesfunctiontool_defer_loading\}

###### description \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_tools_responsesfunctiontool_description\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_tools_responsesfunctiontool_name\}

###### output_schema \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_tools_responsesfunctiontool_output_schema\}

###### parameters \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_tools_responsesfunctiontool_parameters\}

###### strict \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_tools_responsesfunctiontool_strict\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_tools_responsesfunctiontool_type\}

##### ResponsesNamespaceTool \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_tools_responsesnamespacetool\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_tools_responsesnamespacetool_additionalproperties\}

###### description \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_tools_responsesnamespacetool_description\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_tools_responsesnamespacetool_name\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_tools_responsesnamespacetool_type\}

###### top_logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_top_logprobs\}

###### top_p \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_top_p\}

###### truncation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_truncation\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### usage \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_usage\}

##### ResponsesUsage \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_usage_responsesusage\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_usage_responsesusage_additionalproperties\}

###### input_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_usage_responsesusage_input_tokens\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### input_tokens_details \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_usage_responsesusage_input_tokens_details\}

##### ResponsesInputTokensDetails \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_usage_responsesusage_input_tokens_details_responsesinputtokensdetails\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_usage_responsesusage_input_tokens_details_responsesinputtokensdetails_additionalproperties\}

###### cache_write_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_usage_responsesusage_input_tokens_details_responsesinputtokensdetails_cache_write_tokens\}

###### cached_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_usage_responsesusage_input_tokens_details_responsesinputtokensdetails_cached_tokens\}

###### output_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_usage_responsesusage_output_tokens\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### output_tokens_details \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_usage_responsesusage_output_tokens_details\}

##### ResponsesOutputTokensDetails \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_usage_responsesusage_output_tokens_details_responsesoutputtokensdetails\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_usage_responsesusage_output_tokens_details_responsesoutputtokensdetails_additionalproperties\}

###### reasoning_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_usage_responsesusage_output_tokens_details_responsesoutputtokensdetails_reasoning_tokens\}

###### total_tokens \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_usage_responsesusage_total_tokens\}

###### user \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_response_createresponseresponse_user\}

###### sequence_number \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_sequence_number\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfailedevent_type\}

##### ResponsesErrorEvent \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responseserrorevent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responseserrorevent_additionalproperties\}

###### code \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responseserrorevent_code\}

###### message \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responseserrorevent_message\}

###### param \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responseserrorevent_param\}

###### sequence_number \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responseserrorevent_sequence_number\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responseserrorevent_type\}

##### ResponsesOutputItemAddedEvent \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### item \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item\}

##### ResponsesOutputMessage \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content\}

##### ResponsesOutputText \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations\}

##### ResponsesAnnotationFileCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_additionalproperties\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_file_id\}

###### filename \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_filename\}

###### index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_type\}

##### ResponsesAnnotationURLCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_additionalproperties\}

###### end_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_end_index\}

###### start_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_start_index\}

###### title \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_title\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_type\}

###### url \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_url\}

##### ResponsesAnnotationContainerFileCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_additionalproperties\}

###### container_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_container_id\}

###### end_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_end_index\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_file_id\}

###### filename \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_filename\}

###### start_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_start_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_type\}

##### ResponsesAnnotationFilePath \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_additionalproperties\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_file_id\}

###### index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs\}

##### ResponsesOutputTextLogprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_additionalproperties\}

###### bytes \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_bytes\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_token\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs\}

##### ResponsesOutputTextLogprobTopLogprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_additionalproperties\}

###### bytes \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_bytes\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_token\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputtext_type\}

##### ResponsesOutputRefusal \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputrefusal\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputrefusal_additionalproperties\}

###### refusal \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputrefusal_refusal\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_content_responsesoutputrefusal_type\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_id\}

###### phase \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_phase\}

###### role \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_role\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_status\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesoutputmessage_type\}

##### ResponsesFunctionToolCall \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesfunctiontoolcall\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesfunctiontoolcall_additionalproperties\}

###### arguments \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesfunctiontoolcall_arguments\}

###### async \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesfunctiontoolcall_async\}

###### call_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesfunctiontoolcall_call_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### caller \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesfunctiontoolcall_caller\}

##### ResponsesCallerDirect \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesfunctiontoolcall_caller_responsescallerdirect\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesfunctiontoolcall_caller_responsescallerdirect_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesfunctiontoolcall_caller_responsescallerdirect_type\}

##### ResponsesCallerProgram \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesfunctiontoolcall_caller_responsescallerprogram\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesfunctiontoolcall_caller_responsescallerprogram_additionalproperties\}

###### caller_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesfunctiontoolcall_caller_responsescallerprogram_caller_id\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesfunctiontoolcall_caller_responsescallerprogram_type\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesfunctiontoolcall_id\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesfunctiontoolcall_name\}

###### namespace \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesfunctiontoolcall_namespace\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesfunctiontoolcall_status\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesfunctiontoolcall_type\}

##### ResponsesReasoningItem \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesreasoningitem\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesreasoningitem_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesreasoningitem_content\}

##### ResponsesContent \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesreasoningitem_content_responsescontent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesreasoningitem_content_responsescontent_additionalproperties\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesreasoningitem_content_responsescontent_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesreasoningitem_content_responsescontent_type\}

###### encrypted_content \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesreasoningitem_encrypted_content\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesreasoningitem_id\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesreasoningitem_status\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### summary \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesreasoningitem_summary\}

##### ResponsesSummary \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesreasoningitem_summary_responsessummary\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesreasoningitem_summary_responsessummary_additionalproperties\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesreasoningitem_summary_responsessummary_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesreasoningitem_summary_responsessummary_type\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_item_responsesreasoningitem_type\}

###### output_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_output_index\}

###### sequence_number \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_sequence_number\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemaddedevent_type\}

##### ResponsesOutputItemDoneEvent \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### item \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item\}

##### ResponsesOutputMessage \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content\}

##### ResponsesOutputText \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations\}

##### ResponsesAnnotationFileCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_additionalproperties\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_file_id\}

###### filename \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_filename\}

###### index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_type\}

##### ResponsesAnnotationURLCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_additionalproperties\}

###### end_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_end_index\}

###### start_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_start_index\}

###### title \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_title\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_type\}

###### url \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_url\}

##### ResponsesAnnotationContainerFileCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_additionalproperties\}

###### container_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_container_id\}

###### end_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_end_index\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_file_id\}

###### filename \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_filename\}

###### start_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_start_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_type\}

##### ResponsesAnnotationFilePath \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_additionalproperties\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_file_id\}

###### index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs\}

##### ResponsesOutputTextLogprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_additionalproperties\}

###### bytes \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_bytes\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_token\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs\}

##### ResponsesOutputTextLogprobTopLogprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_additionalproperties\}

###### bytes \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_bytes\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_token\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputtext_type\}

##### ResponsesOutputRefusal \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputrefusal\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputrefusal_additionalproperties\}

###### refusal \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputrefusal_refusal\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_content_responsesoutputrefusal_type\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_id\}

###### phase \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_phase\}

###### role \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_role\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_status\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesoutputmessage_type\}

##### ResponsesFunctionToolCall \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesfunctiontoolcall\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesfunctiontoolcall_additionalproperties\}

###### arguments \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesfunctiontoolcall_arguments\}

###### async \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesfunctiontoolcall_async\}

###### call_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesfunctiontoolcall_call_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### caller \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesfunctiontoolcall_caller\}

##### ResponsesCallerDirect \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesfunctiontoolcall_caller_responsescallerdirect\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesfunctiontoolcall_caller_responsescallerdirect_additionalproperties\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesfunctiontoolcall_caller_responsescallerdirect_type\}

##### ResponsesCallerProgram \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesfunctiontoolcall_caller_responsescallerprogram\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesfunctiontoolcall_caller_responsescallerprogram_additionalproperties\}

###### caller_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesfunctiontoolcall_caller_responsescallerprogram_caller_id\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesfunctiontoolcall_caller_responsescallerprogram_type\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesfunctiontoolcall_id\}

###### name \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesfunctiontoolcall_name\}

###### namespace \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesfunctiontoolcall_namespace\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesfunctiontoolcall_status\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesfunctiontoolcall_type\}

##### ResponsesReasoningItem \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesreasoningitem\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesreasoningitem_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesreasoningitem_content\}

##### ResponsesContent \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesreasoningitem_content_responsescontent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesreasoningitem_content_responsescontent_additionalproperties\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesreasoningitem_content_responsescontent_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesreasoningitem_content_responsescontent_type\}

###### encrypted_content \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesreasoningitem_encrypted_content\}

###### id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesreasoningitem_id\}

###### status \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesreasoningitem_status\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### summary \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesreasoningitem_summary\}

##### ResponsesSummary \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesreasoningitem_summary_responsessummary\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesreasoningitem_summary_responsessummary_additionalproperties\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesreasoningitem_summary_responsessummary_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesreasoningitem_summary_responsessummary_type\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_item_responsesreasoningitem_type\}

###### output_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_output_index\}

###### sequence_number \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_sequence_number\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesoutputitemdoneevent_type\}

##### ResponsesContentPartAddedEvent \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_additionalproperties\}

###### content_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_content_index\}

###### item_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_item_id\}

###### output_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_output_index\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### part \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part\}

##### ResponsesOutputText \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations\}

##### ResponsesAnnotationFileCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationfilecitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationfilecitation_additionalproperties\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationfilecitation_file_id\}

###### filename \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationfilecitation_filename\}

###### index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationfilecitation_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationfilecitation_type\}

##### ResponsesAnnotationURLCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationurlcitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationurlcitation_additionalproperties\}

###### end_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationurlcitation_end_index\}

###### start_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationurlcitation_start_index\}

###### title \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationurlcitation_title\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationurlcitation_type\}

###### url \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationurlcitation_url\}

##### ResponsesAnnotationContainerFileCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationcontainerfilecitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_additionalproperties\}

###### container_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_container_id\}

###### end_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_end_index\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_file_id\}

###### filename \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_filename\}

###### start_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_start_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_type\}

##### ResponsesAnnotationFilePath \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationfilepath\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationfilepath_additionalproperties\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationfilepath_file_id\}

###### index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationfilepath_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_annotations_responsesannotationfilepath_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_logprobs\}

##### ResponsesOutputTextLogprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_logprobs_responsesoutputtextlogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_logprobs_responsesoutputtextlogprob_additionalproperties\}

###### bytes \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_logprobs_responsesoutputtextlogprob_bytes\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_logprobs_responsesoutputtextlogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_logprobs_responsesoutputtextlogprob_token\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs\}

##### ResponsesOutputTextLogprobTopLogprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_additionalproperties\}

###### bytes \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_bytes\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_token\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputtext_type\}

##### ResponsesOutputRefusal \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputrefusal\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputrefusal_additionalproperties\}

###### refusal \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputrefusal_refusal\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsesoutputrefusal_type\}

##### ResponsesPartReasoningText \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsespartreasoningtext\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsespartreasoningtext_additionalproperties\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsespartreasoningtext_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_part_responsespartreasoningtext_type\}

###### sequence_number \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_sequence_number\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartaddedevent_type\}

##### ResponsesContentPartDoneEvent \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_additionalproperties\}

###### content_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_content_index\}

###### item_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_item_id\}

###### output_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_output_index\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### part \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part\}

##### ResponsesOutputText \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations\}

##### ResponsesAnnotationFileCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationfilecitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationfilecitation_additionalproperties\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationfilecitation_file_id\}

###### filename \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationfilecitation_filename\}

###### index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationfilecitation_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationfilecitation_type\}

##### ResponsesAnnotationURLCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationurlcitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationurlcitation_additionalproperties\}

###### end_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationurlcitation_end_index\}

###### start_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationurlcitation_start_index\}

###### title \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationurlcitation_title\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationurlcitation_type\}

###### url \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationurlcitation_url\}

##### ResponsesAnnotationContainerFileCitation \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationcontainerfilecitation\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_additionalproperties\}

###### container_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_container_id\}

###### end_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_end_index\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_file_id\}

###### filename \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_filename\}

###### start_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_start_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_type\}

##### ResponsesAnnotationFilePath \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationfilepath\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationfilepath_additionalproperties\}

###### file_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationfilepath_file_id\}

###### index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationfilepath_index\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_annotations_responsesannotationfilepath_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_logprobs\}

##### ResponsesOutputTextLogprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_logprobs_responsesoutputtextlogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_logprobs_responsesoutputtextlogprob_additionalproperties\}

###### bytes \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_logprobs_responsesoutputtextlogprob_bytes\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_logprobs_responsesoutputtextlogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_logprobs_responsesoutputtextlogprob_token\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs\}

##### ResponsesOutputTextLogprobTopLogprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_additionalproperties\}

###### bytes \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_bytes\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_token\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputtext_type\}

##### ResponsesOutputRefusal \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputrefusal\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputrefusal_additionalproperties\}

###### refusal \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputrefusal_refusal\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsesoutputrefusal_type\}

##### ResponsesPartReasoningText \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsespartreasoningtext\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsespartreasoningtext_additionalproperties\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsespartreasoningtext_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_part_responsespartreasoningtext_type\}

###### sequence_number \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_sequence_number\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsescontentpartdoneevent_type\}

##### ResponsesTextDeltaEvent \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdeltaevent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdeltaevent_additionalproperties\}

###### content_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdeltaevent_content_index\}

###### delta \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdeltaevent_delta\}

###### item_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdeltaevent_item_id\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdeltaevent_logprobs\}

##### ResponsesTextDeltaEventLogprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdeltaevent_logprobs_responsestextdeltaeventlogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdeltaevent_logprobs_responsestextdeltaeventlogprob_additionalproperties\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdeltaevent_logprobs_responsestextdeltaeventlogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdeltaevent_logprobs_responsestextdeltaeventlogprob_token\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdeltaevent_logprobs_responsestextdeltaeventlogprob_top_logprobs\}

##### ResponsesTextDeltaEventLogprobTopLogprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdeltaevent_logprobs_responsestextdeltaeventlogprob_top_logprobs_responsestextdeltaeventlogprobtoplogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdeltaevent_logprobs_responsestextdeltaeventlogprob_top_logprobs_responsestextdeltaeventlogprobtoplogprob_additionalproperties\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdeltaevent_logprobs_responsestextdeltaeventlogprob_top_logprobs_responsestextdeltaeventlogprobtoplogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdeltaevent_logprobs_responsestextdeltaeventlogprob_top_logprobs_responsestextdeltaeventlogprobtoplogprob_token\}

###### output_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdeltaevent_output_index\}

###### sequence_number \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdeltaevent_sequence_number\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdeltaevent_type\}

##### ResponsesTextDoneEvent \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdoneevent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdoneevent_additionalproperties\}

###### content_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdoneevent_content_index\}

###### item_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdoneevent_item_id\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdoneevent_logprobs\}

##### ResponsesTextDoneEventLogprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdoneevent_logprobs_responsestextdoneeventlogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdoneevent_logprobs_responsestextdoneeventlogprob_additionalproperties\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdoneevent_logprobs_responsestextdoneeventlogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdoneevent_logprobs_responsestextdoneeventlogprob_token\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdoneevent_logprobs_responsestextdoneeventlogprob_top_logprobs\}

##### ResponsesTextDoneEventLogprobTopLogprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdoneevent_logprobs_responsestextdoneeventlogprob_top_logprobs_responsestextdoneeventlogprobtoplogprob\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdoneevent_logprobs_responsestextdoneeventlogprob_top_logprobs_responsestextdoneeventlogprobtoplogprob_additionalproperties\}

###### logprob \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdoneevent_logprobs_responsestextdoneeventlogprob_top_logprobs_responsestextdoneeventlogprobtoplogprob_logprob\}

###### token \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdoneevent_logprobs_responsestextdoneeventlogprob_top_logprobs_responsestextdoneeventlogprobtoplogprob_token\}

###### output_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdoneevent_output_index\}

###### sequence_number \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdoneevent_sequence_number\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdoneevent_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsestextdoneevent_type\}

##### ResponsesReasoningTextDeltaEvent \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesreasoningtextdeltaevent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesreasoningtextdeltaevent_additionalproperties\}

###### content_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesreasoningtextdeltaevent_content_index\}

###### delta \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesreasoningtextdeltaevent_delta\}

###### item_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesreasoningtextdeltaevent_item_id\}

###### output_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesreasoningtextdeltaevent_output_index\}

###### sequence_number \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesreasoningtextdeltaevent_sequence_number\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesreasoningtextdeltaevent_type\}

##### ResponsesReasoningTextDoneEvent \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesreasoningtextdoneevent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesreasoningtextdoneevent_additionalproperties\}

###### content_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesreasoningtextdoneevent_content_index\}

###### item_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesreasoningtextdoneevent_item_id\}

###### output_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesreasoningtextdoneevent_output_index\}

###### sequence_number \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesreasoningtextdoneevent_sequence_number\}

###### text \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesreasoningtextdoneevent_text\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesreasoningtextdoneevent_type\}

##### ResponsesFunctionCallArgumentsDeltaEvent \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfunctioncallargumentsdeltaevent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfunctioncallargumentsdeltaevent_additionalproperties\}

###### delta \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfunctioncallargumentsdeltaevent_delta\}

###### item_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfunctioncallargumentsdeltaevent_item_id\}

###### output_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfunctioncallargumentsdeltaevent_output_index\}

###### sequence_number \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfunctioncallargumentsdeltaevent_sequence_number\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfunctioncallargumentsdeltaevent_type\}

##### ResponsesFunctionCallArgumentsDoneEvent \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfunctioncallargumentsdoneevent\}

###### AdditionalProperties \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfunctioncallargumentsdoneevent_additionalproperties\}

###### arguments \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfunctioncallargumentsdoneevent_arguments\}

###### item_id \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfunctioncallargumentsdoneevent_item_id\}

###### output_index \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfunctioncallargumentsdoneevent_output_index\}

###### sequence_number \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfunctioncallargumentsdoneevent_sequence_number\}

###### type \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_data_responsesfunctioncallargumentsdoneevent_type\}

###### event \{#operation-create_response_v1_responses_post_responses_200_text-event-stream_responsesstreamframe_event\}

### <b>POST</b> /v1/responses/input\_tokens \{#operation-count_input_tokens_v1_responses_input_tokens_post\}

_Count Input Tokens_

Count response input tokens.

Count the input tokens for a Responses request without generating a
response. The count includes the supplied conversation, instructions,
and tool definitions.

Use the same input, instructions, and tools that you plan to send when
creating a response. For multi-turn conversations, include prior output
items and function results in input.

cURL

```curl
curl https://api.mistral.ai/v1/responses/input_tokens \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "input": "ipsum eiusmod",
  "model": "consequat do"
}'
```

#### Request Example \{#operation-count_input_tokens_v1_responses_input_tokens_post_request-examples\}

```json
{
  "input": "ipsum eiusmod",
  "model": "consequat do"
}
```

#### Request Body \{#operation-count_input_tokens_v1_responses_input_tokens_post_request\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_additionalproperties\}

###### conversation \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_conversation\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### input \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input\}

##### ResponsesEasyInputMessage \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content\}

##### ResponsesInputText \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputtext\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputtext_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_cache_breakpoint \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputtext_prompt_cache_breakpoint\}

##### ResponsesPromptCacheBreakpoint \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputtext_prompt_cache_breakpoint_responsespromptcachebreakpoint\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputtext_prompt_cache_breakpoint_responsespromptcachebreakpoint_additionalproperties\}

###### mode \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputtext_prompt_cache_breakpoint_responsespromptcachebreakpoint_mode\}

###### ttl \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputtext_prompt_cache_breakpoint_responsespromptcachebreakpoint_ttl\}

###### text \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputtext_text\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputtext_type\}

##### ResponsesInputImage \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputimage\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputimage_additionalproperties\}

###### detail \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputimage_detail\}

###### file_id \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputimage_file_id\}

###### image_url \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputimage_image_url\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_cache_breakpoint \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputimage_prompt_cache_breakpoint\}

##### ResponsesPromptCacheBreakpoint \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputimage_prompt_cache_breakpoint_responsespromptcachebreakpoint\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputimage_prompt_cache_breakpoint_responsespromptcachebreakpoint_additionalproperties\}

###### mode \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputimage_prompt_cache_breakpoint_responsespromptcachebreakpoint_mode\}

###### ttl \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputimage_prompt_cache_breakpoint_responsespromptcachebreakpoint_ttl\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputimage_type\}

##### ResponsesInputFile \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputfile\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputfile_additionalproperties\}

###### detail \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputfile_detail\}

###### file_data \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputfile_file_data\}

###### file_id \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputfile_file_id\}

###### file_url \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputfile_file_url\}

###### filename \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputfile_filename\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_cache_breakpoint \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputfile_prompt_cache_breakpoint\}

##### ResponsesPromptCacheBreakpoint \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputfile_prompt_cache_breakpoint_responsespromptcachebreakpoint\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputfile_prompt_cache_breakpoint_responsespromptcachebreakpoint_additionalproperties\}

###### mode \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputfile_prompt_cache_breakpoint_responsespromptcachebreakpoint_mode\}

###### ttl \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputfile_prompt_cache_breakpoint_responsespromptcachebreakpoint_ttl\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_content_responsesinputfile_type\}

###### phase \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_phase\}

###### role \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_role\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responseseasyinputmessage_type\}

##### ResponsesMessage \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content\}

##### ResponsesInputText \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputtext\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputtext_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_cache_breakpoint \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputtext_prompt_cache_breakpoint\}

##### ResponsesPromptCacheBreakpoint \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputtext_prompt_cache_breakpoint_responsespromptcachebreakpoint\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputtext_prompt_cache_breakpoint_responsespromptcachebreakpoint_additionalproperties\}

###### mode \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputtext_prompt_cache_breakpoint_responsespromptcachebreakpoint_mode\}

###### ttl \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputtext_prompt_cache_breakpoint_responsespromptcachebreakpoint_ttl\}

###### text \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputtext_text\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputtext_type\}

##### ResponsesInputImage \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputimage\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputimage_additionalproperties\}

###### detail \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputimage_detail\}

###### file_id \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputimage_file_id\}

###### image_url \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputimage_image_url\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_cache_breakpoint \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputimage_prompt_cache_breakpoint\}

##### ResponsesPromptCacheBreakpoint \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputimage_prompt_cache_breakpoint_responsespromptcachebreakpoint\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputimage_prompt_cache_breakpoint_responsespromptcachebreakpoint_additionalproperties\}

###### mode \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputimage_prompt_cache_breakpoint_responsespromptcachebreakpoint_mode\}

###### ttl \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputimage_prompt_cache_breakpoint_responsespromptcachebreakpoint_ttl\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputimage_type\}

##### ResponsesInputFile \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputfile\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputfile_additionalproperties\}

###### detail \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputfile_detail\}

###### file_data \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputfile_file_data\}

###### file_id \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputfile_file_id\}

###### file_url \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputfile_file_url\}

###### filename \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputfile_filename\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_cache_breakpoint \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputfile_prompt_cache_breakpoint\}

##### ResponsesPromptCacheBreakpoint \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputfile_prompt_cache_breakpoint_responsespromptcachebreakpoint\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputfile_prompt_cache_breakpoint_responsespromptcachebreakpoint_additionalproperties\}

###### mode \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputfile_prompt_cache_breakpoint_responsespromptcachebreakpoint_mode\}

###### ttl \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputfile_prompt_cache_breakpoint_responsespromptcachebreakpoint_ttl\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_content_responsesinputfile_type\}

###### role \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_role\}

###### status \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_status\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesmessage_type\}

##### ResponsesOutputMessage \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content\}

##### ResponsesOutputText \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_additionalproperties\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### annotations \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations\}

##### ResponsesAnnotationFileCitation \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_additionalproperties\}

###### file_id \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_file_id\}

###### filename \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_filename\}

###### index \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_index\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilecitation_type\}

##### ResponsesAnnotationURLCitation \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_additionalproperties\}

###### end_index \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_end_index\}

###### start_index \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_start_index\}

###### title \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_title\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_type\}

###### url \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationurlcitation_url\}

##### ResponsesAnnotationContainerFileCitation \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_additionalproperties\}

###### container_id \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_container_id\}

###### end_index \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_end_index\}

###### file_id \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_file_id\}

###### filename \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_filename\}

###### start_index \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_start_index\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationcontainerfilecitation_type\}

##### ResponsesAnnotationFilePath \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_additionalproperties\}

###### file_id \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_file_id\}

###### index \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_index\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_annotations_responsesannotationfilepath_type\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### logprobs \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs\}

##### ResponsesOutputTextLogprob \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_additionalproperties\}

###### bytes \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_bytes\}

###### logprob \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_logprob\}

###### token \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_token\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### top_logprobs \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs\}

##### ResponsesOutputTextLogprobTopLogprob \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_additionalproperties\}

###### bytes \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_bytes\}

###### logprob \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_logprob\}

###### token \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_logprobs_responsesoutputtextlogprob_top_logprobs_responsesoutputtextlogprobtoplogprob_token\}

###### text \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_text\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputtext_type\}

##### ResponsesOutputRefusal \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputrefusal\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputrefusal_additionalproperties\}

###### refusal \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputrefusal_refusal\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_content_responsesoutputrefusal_type\}

###### id \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_id\}

###### phase \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_phase\}

###### role \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_role\}

###### status \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_status\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesoutputmessage_type\}

##### ResponsesFunctionToolCall \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctiontoolcall\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctiontoolcall_additionalproperties\}

###### arguments \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctiontoolcall_arguments\}

###### async \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctiontoolcall_async\}

###### call_id \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctiontoolcall_call_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### caller \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctiontoolcall_caller\}

##### ResponsesCallerDirect \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctiontoolcall_caller_responsescallerdirect\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctiontoolcall_caller_responsescallerdirect_additionalproperties\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctiontoolcall_caller_responsescallerdirect_type\}

##### ResponsesCallerProgram \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctiontoolcall_caller_responsescallerprogram\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctiontoolcall_caller_responsescallerprogram_additionalproperties\}

###### caller_id \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctiontoolcall_caller_responsescallerprogram_caller_id\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctiontoolcall_caller_responsescallerprogram_type\}

###### id \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctiontoolcall_id\}

###### name \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctiontoolcall_name\}

###### namespace \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctiontoolcall_namespace\}

###### status \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctiontoolcall_status\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctiontoolcall_type\}

##### ResponsesFunctionCallOutput \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_additionalproperties\}

###### call_id \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_call_id\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### caller \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_caller\}

##### ResponsesFunctionCallOutputCallerDirect \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_caller_responsesfunctioncalloutputcallerdirect\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_caller_responsesfunctioncalloutputcallerdirect_additionalproperties\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_caller_responsesfunctioncalloutputcallerdirect_type\}

##### ResponsesFunctionCallOutputCallerProgram \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_caller_responsesfunctioncalloutputcallerprogram\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_caller_responsesfunctioncalloutputcallerprogram_additionalproperties\}

###### caller_id \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_caller_responsesfunctioncalloutputcallerprogram_caller_id\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_caller_responsesfunctioncalloutputcallerprogram_type\}

###### id \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_id\}

###### name \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_name\}

###### namespace \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_namespace\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### output \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output\}

##### ResponsesInputTextContent \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputtextcontent\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputtextcontent_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_cache_breakpoint \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputtextcontent_prompt_cache_breakpoint\}

##### ResponsesPromptCacheBreakpoint \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputtextcontent_prompt_cache_breakpoint_responsespromptcachebreakpoint\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputtextcontent_prompt_cache_breakpoint_responsespromptcachebreakpoint_additionalproperties\}

###### mode \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputtextcontent_prompt_cache_breakpoint_responsespromptcachebreakpoint_mode\}

###### ttl \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputtextcontent_prompt_cache_breakpoint_responsespromptcachebreakpoint_ttl\}

###### text \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputtextcontent_text\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputtextcontent_type\}

##### ResponsesInputImageContent \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputimagecontent\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputimagecontent_additionalproperties\}

###### detail \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputimagecontent_detail\}

###### file_id \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputimagecontent_file_id\}

###### image_url \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputimagecontent_image_url\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_cache_breakpoint \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputimagecontent_prompt_cache_breakpoint\}

##### ResponsesPromptCacheBreakpoint \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputimagecontent_prompt_cache_breakpoint_responsespromptcachebreakpoint\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputimagecontent_prompt_cache_breakpoint_responsespromptcachebreakpoint_additionalproperties\}

###### mode \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputimagecontent_prompt_cache_breakpoint_responsespromptcachebreakpoint_mode\}

###### ttl \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputimagecontent_prompt_cache_breakpoint_responsespromptcachebreakpoint_ttl\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputimagecontent_type\}

##### ResponsesInputFileContent \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_additionalproperties\}

###### detail \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_detail\}

###### file_data \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_file_data\}

###### file_id \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_file_id\}

###### file_url \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_file_url\}

###### filename \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_filename\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### prompt_cache_breakpoint \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_prompt_cache_breakpoint\}

##### ResponsesPromptCacheBreakpoint \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_prompt_cache_breakpoint_responsespromptcachebreakpoint\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_prompt_cache_breakpoint_responsespromptcachebreakpoint_additionalproperties\}

###### mode \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_prompt_cache_breakpoint_responsespromptcachebreakpoint_mode\}

###### ttl \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_prompt_cache_breakpoint_responsespromptcachebreakpoint_ttl\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_output_responsesinputfilecontent_type\}

###### status \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_status\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesfunctioncalloutput_type\}

##### ResponsesReasoningItem \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesreasoningitem\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesreasoningitem_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### content \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesreasoningitem_content\}

##### ResponsesContent \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesreasoningitem_content_responsescontent\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesreasoningitem_content_responsescontent_additionalproperties\}

###### text \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesreasoningitem_content_responsescontent_text\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesreasoningitem_content_responsescontent_type\}

###### encrypted_content \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesreasoningitem_encrypted_content\}

###### id \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesreasoningitem_id\}

###### status \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesreasoningitem_status\}

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### summary \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesreasoningitem_summary\}

##### ResponsesSummary \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesreasoningitem_summary_responsessummary\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesreasoningitem_summary_responsessummary_additionalproperties\}

###### text \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesreasoningitem_summary_responsessummary_text\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesreasoningitem_summary_responsessummary_type\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_input_responsesreasoningitem_type\}

###### instructions \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_instructions\}

###### model \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_model\}

###### parallel_tool_calls \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_parallel_tool_calls\}

_Default Value:_ `true`

###### previous_response_id \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_previous_response_id\}

###### prompt \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_prompt\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### reasoning \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_reasoning\}

##### ResponsesSupportedReasoning \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_reasoning_responsessupportedreasoning\}

###### effort \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_reasoning_responsessupportedreasoning_effort\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### text \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_text\}

##### ResponsesTextConfig \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_text_responsestextconfig\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_text_responsestextconfig_additionalproperties\}

<ExpandableProperty
typeAnnotations={[]}
hasExpandableContent={true}
expandByDefault={false}

###### format \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_text_responsestextconfig_format\}

##### ResponsesFormatText \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_text_responsestextconfig_format_responsesformattext\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_text_responsestextconfig_format_responsesformattext_additionalproperties\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_text_responsestextconfig_format_responsesformattext_type\}

##### ResponsesFormatTextJSONSchemaConfig \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_text_responsestextconfig_format_responsesformattextjsonschemaconfig\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_text_responsestextconfig_format_responsesformattextjsonschemaconfig_additionalproperties\}

###### description \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_text_responsestextconfig_format_responsesformattextjsonschemaconfig_description\}

###### name \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_text_responsestextconfig_format_responsesformattextjsonschemaconfig_name\}

###### schema \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_text_responsestextconfig_format_responsesformattextjsonschemaconfig_schema\}

###### strict \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_text_responsestextconfig_format_responsesformattextjsonschemaconfig_strict\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_text_responsestextconfig_format_responsesformattextjsonschemaconfig_type\}

##### ResponsesFormatJSONObject \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_text_responsestextconfig_format_responsesformatjsonobject\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_text_responsestextconfig_format_responsesformatjsonobject_additionalproperties\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_text_responsestextconfig_format_responsesformatjsonobject_type\}

###### verbosity \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_text_responsestextconfig_verbosity\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tool_choice \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_tool_choice\}

##### ResponsesToolChoiceFunction \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_tool_choice_responsestoolchoicefunction\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_tool_choice_responsestoolchoicefunction_additionalproperties\}

###### name \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_tool_choice_responsestoolchoicefunction_name\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_tool_choice_responsestoolchoicefunction_type\}

<ExpandableProperty
  typeAnnotations={[]}
  hasExpandableContent={true}
  expandByDefault={false}

###### tools \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_tools\}

##### ResponsesFunctionTool \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_tools_responsesfunctiontool\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_tools_responsesfunctiontool_additionalproperties\}

###### allowed_callers \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_tools_responsesfunctiontool_allowed_callers\}

###### async \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_tools_responsesfunctiontool_async\}

###### defer_loading \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_tools_responsesfunctiontool_defer_loading\}

###### description \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_tools_responsesfunctiontool_description\}

###### name \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_tools_responsesfunctiontool_name\}

###### output_schema \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_tools_responsesfunctiontool_output_schema\}

###### parameters \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_tools_responsesfunctiontool_parameters\}

###### strict \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_tools_responsesfunctiontool_strict\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_tools_responsesfunctiontool_type\}

##### ResponsesNamespaceTool \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_tools_responsesnamespacetool\}

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_tools_responsesnamespacetool_additionalproperties\}

###### description \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_tools_responsesnamespacetool_description\}

###### name \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_tools_responsesnamespacetool_name\}

###### type \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_tools_responsesnamespacetool_type\}

###### truncation \{#operation-count_input_tokens_v1_responses_input_tokens_post_request_truncation\}

_Default Value:_ `"disabled"`

#### Responses Examples \{#operation-count_input_tokens_v1_responses_input_tokens_post_responses-examples\}

200

```json
{
  "input_tokens": 87,
  "object": "ipsum eiusmod"
}
```

#### Responses \{#operation-count_input_tokens_v1_responses_input_tokens_post_responses\}

200

Successful Response

###### AdditionalProperties \{#operation-count_input_tokens_v1_responses_input_tokens_post_responses_200_application-json_additionalproperties\}

###### input_tokens \{#operation-count_input_tokens_v1_responses_input_tokens_post_responses_200_application-json_input_tokens\}

###### object \{#operation-count_input_tokens_v1_responses_input_tokens_post_responses_200_application-json_object\}
