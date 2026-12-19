# Watermarking

Source: /api/endpoint/watermarking

> Watermarking API.

## Watermarking Endpoints

Watermarking API.

### <b>POST</b> /v1/watermarking/detect \{#operation-detections_v1_watermarking_detect_post\}

_Detections_

Detect whether content was produced with a Mistral watermark.

Accepts exactly one input: a JSON body (``\{"text": ...\}``) for text, or a multipart ``file`` upload.
Returns the watermark-detector verdict (``watermarked`` + ``watermarked_reason``) and the
content-metadata verdict (``metadata_valid`` + ``metadata_reason``) separately; each flag is ``"true"`` /
``"false"`` / ``null`` (null = not tested, see the matching ``*_reason``).

cURL

```curl
curl https://api.mistral.ai/v1/watermarking/detect \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "text": "ipsum eiusmod"
}'
```

#### Request Example \{#operation-detections_v1_watermarking_detect_post_request-examples\}

```json
{
  "text": "ipsum eiusmod"
}
```

#### Request Body \{#operation-detections_v1_watermarking_detect_post_request\}

JSON body for text watermark detection.

###### text \{#operation-detections_v1_watermarking_detect_post_request_text\}

#### Responses Examples \{#operation-detections_v1_watermarking_detect_post_responses-examples\}

200

```json
{}
```

#### Responses \{#operation-detections_v1_watermarking_detect_post_responses\}

200

Successful Response

###### metadata_reason \{#operation-detections_v1_watermarking_detect_post_responses_200_application-json_metadata_reason\}

The metadata verdict in plain words. With "true", whether the file declares AI generation ("Signed by Mistral AI and declared as AI-generated") or was signed by Mistral with a certificate that has since expired; with null, why there is no verdict (e.g. "No metadata attached to file" for a media upload, "Not file, text watermark detection" for a text body).

###### metadata_valid \{#operation-detections_v1_watermarking_detect_post_responses_200_application-json_metadata_valid\}

Content-metadata verdict (C2PA Content Credentials): "true" when the file carries valid credentials signed by Mistral AI, "false" when its credentials are invalid or signed by someone else; null when the file carries no metadata (see `metadata_reason`).

###### watermarked \{#operation-detections_v1_watermarking_detect_post_responses_200_application-json_watermarked\}

Watermark-detector verdict: "true"/"false"; null when the watermark detector did not run or could not decide (see `watermarked_reason`).

###### watermarked_reason \{#operation-detections_v1_watermarking_detect_post_responses_200_application-json_watermarked_reason\}

Why the watermark detector produced no verdict (e.g. "Text too short to detect watermarking"); set when `watermarked` is null.

### <b>POST</b> /v1/watermarking/detect \{#operation-detections_v1_watermarking_detect_post\}

_Detections_

Detect whether content was produced with a Mistral watermark.

Accepts exactly one input: a JSON body (``\{"text": ...\}``) for text, or a multipart ``file`` upload.
Returns the watermark-detector verdict (``watermarked`` + ``watermarked_reason``) and the
content-metadata verdict (``metadata_valid`` + ``metadata_reason``) separately; each flag is ``"true"`` /
``"false"`` / ``null`` (null = not tested, see the matching ``*_reason``).

cURL

```curl
curl https://api.mistral.ai/v1/watermarking/detect \
 -X POST \
 -H 'Authorization: Bearer YOUR_APIKEY_HERE' \
 -H 'Content-Type: application/json' \
 -d '{
  "file": {
    "content": "ipsum eiusmod",
    "fileName": "consequat do"
  }
}'
```

#### Request Example \{#operation-detections_v1_watermarking_detect_post_request-examples\}

```json
{
  "file": {
    "content": "ipsum eiusmod",
    "fileName": "consequat do"
  }
}
```

#### Request Body \{#operation-detections_v1_watermarking_detect_post_request\}

Multipart body for media watermark detection: exactly one file.

<ExpandableProperty
typeAnnotations={[{"title":"required","variant":"warning"}]}
hasExpandableContent={true}
expandByDefault={false}

###### file \{#operation-detections_v1_watermarking_detect_post_request_file\}

The File object (not file name) to be uploaded.
To upload a file and specify a custom file name you should format your request as such:
```bash
file=@path/to/your/file.jsonl;filename=custom_name.jsonl
```
Otherwise, you can just keep the original file name:
```bash
file=@path/to/your/file.jsonl
```

##### File \{#operation-detections_v1_watermarking_detect_post_request_file_file\}

The File object (not file name) to be uploaded.
To upload a file and specify a custom file name you should format your request as such:
```bash
file=@path/to/your/file.jsonl;filename=custom_name.jsonl
```
Otherwise, you can just keep the original file name:
```bash
file=@path/to/your/file.jsonl
```

###### content \{#operation-detections_v1_watermarking_detect_post_request_file_file_content\}

###### fileName \{#operation-detections_v1_watermarking_detect_post_request_file_file_filename\}

#### Responses Examples \{#operation-detections_v1_watermarking_detect_post_responses-examples\}

200

```json
{}
```

#### Responses \{#operation-detections_v1_watermarking_detect_post_responses\}

200

Successful Response

###### metadata_reason \{#operation-detections_v1_watermarking_detect_post_responses_200_application-json_metadata_reason\}

The metadata verdict in plain words. With "true", whether the file declares AI generation ("Signed by Mistral AI and declared as AI-generated") or was signed by Mistral with a certificate that has since expired; with null, why there is no verdict (e.g. "No metadata attached to file" for a media upload, "Not file, text watermark detection" for a text body).

###### metadata_valid \{#operation-detections_v1_watermarking_detect_post_responses_200_application-json_metadata_valid\}

Content-metadata verdict (C2PA Content Credentials): "true" when the file carries valid credentials signed by Mistral AI, "false" when its credentials are invalid or signed by someone else; null when the file carries no metadata (see `metadata_reason`).

###### watermarked \{#operation-detections_v1_watermarking_detect_post_responses_200_application-json_watermarked\}

Watermark-detector verdict: "true"/"false"; null when the watermark detector did not run or could not decide (see `watermarked_reason`).

###### watermarked_reason \{#operation-detections_v1_watermarking_detect_post_responses_200_application-json_watermarked_reason\}

Why the watermark detector produced no verdict (e.g. "Text too short to detect watermarking"); set when `watermarked` is null.
