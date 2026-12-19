# Batch Processing

Source: /inference/batch-processing

> Run asynchronous inference on large workloads at a 50% discount: prepare and upload a batch, create a job, and retrieve its results.

Batching allows you to run asynchronous inference on large inputs in parallel, reducing compute costs while running large workloads at a 50% discount.

### Prepare Batch

#### Prepare and Upload your Batch

A batch is composed of a list of API requests. The structure of an individual request includes:

- A unique `custom_id` for identifying each request and referencing results after completion
- A `body` object with the raw request you would have when calling the original endpoint without batching

Here's an example of how to structure a batch request:

```jsonl
{"custom_id": "0", "body": {"model": "mistral-small-latest", "max_tokens": 100, "messages": [{"role": "user", "content": "What is the best French cheese?"}]}}
{"custom_id": "1", "body": {"model": "mistral-small-latest", "max_tokens": 100, "messages": [{"role": "user", "content": "What is the best French wine?"}]}}
```

> **Tip:**
>
> Each line must be a valid JSON object. Don't add line breaks within a JSON object. The `model` field inside `body` is optional when you specify the model at job creation time.

A batch `body` object can be any **valid request body for the endpoint** you are using. Below are examples of batches for different endpoints, they have their `body` match the endpoint's request body.

**Chat Completion**

A batch file for chat completions, with `v1/chat/completions` as the Endpoint and `ministral-3b-latest` as the Model, would look like the following:

**Batch File**

```bash
{"custom_id": "0", "body": {"max_tokens": 128, "messages": [{"role": "user", "content": "What is the best French cheese?"}]}}
{"custom_id": "1", "body": {"max_tokens": 512, "temperature": 0.2, "messages": [{"role": "user", "content": "What is the best French wine?"}]}}
{"custom_id": "2", "body": {"max_tokens": 256, "temperature": 0.8, "messages": [{"role": "user", "content": "What is the best French pastry?"}]}}
```

**Result File**

```bash
{"id":"batch-cd0da3ab-1-377e2e82-7cbb-4f72-bc67-533512f70955","custom_id":"0","response":{"status_code":200,"body":{"id":"85bcfa450e5643f2a2aed46472d97ffd","object":"chat.completion","model":"ministral-3b-latest","usage":{"prompt_tokens":10,"completion_tokens":128,"total_tokens":138},"created":1761577934,"choices":[{"index":0,"finish_reason":"length","message":{"role":"assistant","content":"Choosing the \"best\" French cheese can be quite subjective as it depends on personal preferences, but here are a few highly regarded French cheeses that are often considered among the best:\n\n1. **Camembert de Normandie**: This is a soft, creamy cheese with a pungent aroma. It's known for its rich, buttery flavor and is often served as a table cheese.\n\n2. **Roquefort**: This is a blue cheese made from sheep's milk. It has a strong, salty flavor and a crumbly texture. It's often used in salads and as a topping for bread.\n\n","tool_calls":null}}]}},"error":null}
{"id":"batch-cd0da3ab-2-a2b7dcce-43ad-4d44-ac8c-d8d037848b24","custom_id":"1","response":{"status_code":200,"body":{"id":"628f9e211fb94641a170856f93740410","object":"chat.completion","model":"ministral-3b-latest","usage":{"prompt_tokens":10,"completion_tokens":458,"total_tokens":468},"created":1761577934,"choices":[{"index":0,"finish_reason":"stop","message":{"role":"assistant","content":"Choosing the \"best\" French wine can be quite subjective as it depends on personal preferences, such as the type of wine you enjoy (red, white, rosé, sparkling, etc.), the region you prefer, and the occasion for which you're drinking. However, here are a few highly regarded French wines that are often considered among the best:\n\n1. **Château Lafite Rothschild (Bordeaux, France)**: This is a first growth (Premier Cru) wine from the Médoc region, known for its complexity and longevity.\n\n2. **Château Margaux (Bordeaux, France)**: Another first growth wine, Margaux is renowned for its elegance and balance.\n\n3. **Château Latour (Bordeaux, France)**: This is a first growth wine from the Médoc region, known for its power and depth.\n\n4. **Château Mouton Rothschild (Bordeaux, France)**: A first growth wine, Mouton Rothschild is celebrated for its finesse and elegance.\n\n5. **Château d'Yquem (Sauternes, France)**: A sweet white wine from the Sauternes region, known for its rich, honeyed flavors.\n\n6. **Champagne Dom Pérignon (Champagne, France)**: A highly sought-after sparkling wine, Dom Pérignon is known for its complexity and elegance.\n\n7. **Château Montrose (Bordeaux, France)**: A second growth wine from the Médoc region, known for its power and depth.\n\n8. **Château Le Pin (Bordeaux, France)**: A rare and highly sought-after wine, Le Pin is known for its exceptional quality and complexity.\n\n9. **Château de Beaucastel (Châteauneuf-du-Pape, France)**: A red wine from the Rhône region, known for its rich, full-bodied character.\n\n10. **Château de Beaucastel (Châteauneuf-du-Pape, France)**: A white wine from the Rhône region, known for its complexity and elegance.\n\nThese wines are highly regarded and can be found in many wine shops and restaurants. However, it's always a good idea to try different wines to find what you enjoy the most.","tool_calls":null}}]}},"error":null}
{"id":"batch-cd0da3ab-3-a7015699-b9f8-4bdf-928d-c4a29fc0c306","custom_id":"2","response":{"status_code":200,"body":{"id":"505471545c4245eeb82dce5409eff9e8","object":"chat.completion","model":"ministral-3b-latest","usage":{"prompt_tokens":11,"completion_tokens":256,"total_tokens":267},"created":1761577934,"choices":[{"index":0,"finish_reason":"length","message":{"role":"assistant","content":"Choosing the \"best\" French pastry can be quite subjective as it depends on personal preferences. However, here are a few that are often considered among the best:\n\n1. **Croissant**: A buttery, flaky pastry with a crispy exterior and soft, doughy interior. It's often enjoyed for breakfast or as a snack.\n\n2. **Macaron**: A meringue-based confection with a ganache or buttercream filling. They come in various flavors and are known for their delicate texture and vibrant colors.\n\n3. **Éclairs**: Long, thin pastries filled with cream and topped with chocolate icing. They are often enjoyed as a dessert or snack.\n\n4. **Tarte Tatin**: A caramelized apple tart, which is often served upside down with a scoop of ice cream.\n\n5. **Pain au Chocolat**: Similar to a croissant, but filled with chocolate. It's a popular breakfast pastry.\n\n6. **Madeleine**: Small, sponge-like cakes with a distinctive shell-like shape. They are often filled with jam or cream.\n\n7. **Chouquette**: A small, round pastry filled with cream and topped with sugar. It's a popular breakfast pastry.\n\n8.","tool_calls":null}}]}},"error":null}
```

In a JSON Lines (JSONL) file, each line holds one request to the endpoint and model.

#### Explanation

The body request will follow the same format as the endpoint you want to run your batching, except the model id that will be provided only during the job creation to start the batch run. Below we provide an example of row with chat completions:

**Sample Example**

```python
{
    "custom_id": "2", # An ID as metadata that will be returned in the output file to identify the request
    "body": { # The body of the request
        "max_tokens": 256, # Max tokens corresponding to the max generated tokens for chat completions
        "temperature": 0.8, # The temperature to use for sampling
        "messages": [ # The messages to generate chat completions for
            {
                "role": "user", # The role of the messages author
                "content": "What is the best French pastry?" # The content of the message
            }
        ]
    }
}
```

**Sample Result**

```python
{
  "id": "batch-cd0da3ab-3-a7015699-b9f8-4bdf-928d-c4a29fc0c306", # The ID of the request
  "custom_id": "2", # The custom ID metadata provided in the input file
  "response": { # The response body of the request
    "status_code": 200,
    "body": {
      "id": "505471545c4245eeb82dce5409eff9e8",
      "object": "chat.completion",
      "model": "ministral-3b-latest",
      "usage": {
        "prompt_tokens": 11,
        "completion_tokens": 256,
        "total_tokens": 267
      },
      "created": 1761577934,
      "choices": [
        {
          "index": 0,
          "finish_reason": "length",
          "message": {
            "role": "assistant",
            "content": "Choosing the \"best\" French pastry can be quite subjective as it depends on personal preferences. However, here are a few that are often considered among the best:\n\n1. **Croissant**: A buttery, flaky pastry with a crispy exterior and soft, doughy interior. It's often enjoyed for breakfast or as a snack.\n\n2. **Macaron**: A meringue-based confection with a ganache or buttercream filling. They come in various flavors and are known for their delicate texture and vibrant colors.\n\n3. **Éclairs**: Long, thin pastries filled with cream and topped with chocolate icing. They are often enjoyed as a dessert or snack.\n\n4. **Tarte Tatin**: A caramelized apple tart, which is often served upside down with a scoop of ice cream.\n\n5. **Pain au Chocolat**: Similar to a croissant, but filled with chocolate. It's a popular breakfast pastry.\n\n6. **Madeleine**: Small, sponge-like cakes with a distinctive shell-like shape. They are often filled with jam or cream.\n\n7. **Chouquette**: A small, round pastry filled with cream and topped with sugar. It's a popular breakfast pastry.\n\n8.",
            "tool_calls": null
          }
        }
      ]
    }
  },
  "error": null
}
```

For more information regarding completions, visit the [Chat Completions](/inference/conversations/chat-completion) docs and the corresponding [API Spec](../api/endpoint/chat#operation-chat_completion_v1_chat_completions_post).

**Structured Outputs**

A batch file for structured outputs, with `v1/chat/completions` as the Endpoint and `ministral-3b-latest` as the Model, would look like the following:

**Batch File**

```bash
{"custom_id": "0", "body": {"messages": [{"role": "user", "content": "What's 1+1?"}],"response_format": {"type": "json_schema","json_schema": {"schema": {"properties": {"result": {"title": "Result","type": "integer"}},"required": ["result"],"title": "Math","type": "object","additionalProperties": false},"name": "math","strict": true}},"max_tokens": 256,"temperature": 0}}
{"custom_id": "1", "body": {"messages": [{"role": "user", "content": "What is the best French wine?"}],"response_format": {"type": "json_schema","json_schema": {"schema": {"properties": {"name": {"title": "Name","type": "string"},"region": {"title": "Region","type": "string"},"year": {"title": "Year","type": "integer"}},"required": ["name", "region", "year"],"title": "Wine","type": "object","additionalProperties": false},"name": "wine","strict": true}},"max_tokens": 256,"temperature": 0}}
{"custom_id": "2", "body": {"messages": [{"role": "system","content": "Extract the books information."},{"role": "user","content": "I recently read To Kill a Mockingbird by Harper Lee."}],"response_format": {"type": "json_schema","json_schema": {"schema": {"properties": {"name": {"title": "Name","type": "string"},"authors": {"items": {"type": "string"},"title": "Authors","type": "array"}},"required": ["name", "authors"],"title": "Book","type": "object","additionalProperties": false},"name": "book","strict": true}},"max_tokens": 256,"temperature": 0}}
```

**Result File**

```bash
{"id":"batch-987bdeb0-1-b0a976ba-2a4f-4584-a4fa-9b140abdcd52","custom_id":"0","response":{"status_code":200,"body":{"id":"bf1b188307c2437587de243f5f715663","object":"chat.completion","model":"ministral-3b-latest","usage":{"prompt_tokens":10,"completion_tokens":7,"total_tokens":17},"created":1761577783,"choices":[{"index":0,"finish_reason":"stop","message":{"role":"assistant","content":"{\"result\": 2}","tool_calls":null}}]}},"error":null}
{"id":"batch-987bdeb0-2-6bc67f66-34be-4db3-a9ea-a437d882dce0","custom_id":"1","response":{"status_code":200,"body":{"id":"afd9bc37072a4d3e8a01999e8822984a","object":"chat.completion","model":"ministral-3b-latest","usage":{"prompt_tokens":10,"completion_tokens":28,"total_tokens":38},"created":1761577783,"choices":[{"index":0,"finish_reason":"stop","message":{"role":"assistant","content":"{\"name\": \"Château Lafite Rothschild\", \"region\": \"Bordeaux\", \"year\": 2018}","tool_calls":null}}]}},"error":null}
{"id":"batch-987bdeb0-3-f8edcc0f-728f-49e7-9cd8-c8c18422ed02","custom_id":"2","response":{"status_code":200,"body":{"id":"01d5ee676f2c4c389e1f2346a2c5f934","object":"chat.completion","model":"ministral-3b-latest","usage":{"prompt_tokens":21,"completion_tokens":24,"total_tokens":45},"created":1761577783,"choices":[{"index":0,"finish_reason":"stop","message":{"role":"assistant","content":"{\n  \"name\": \"To Kill a Mockingbird\",\n  \"authors\": [\"Harper Lee\"]\n}","tool_calls":null}}]}},"error":null}
```

As a JSONL file, each line represents a request to the API Endpoint and Model.

#### Explanation

The body request will follow the same format as the endpoint you want to run your batching, except the model id that will be provided only during the job creation to start the batch run. Below we provide an example of row with structured outputs:

**Sample Example**

```python
{
    "custom_id": "2", # An ID as metadata that will be returned in the output file to identify the request
    "body": { # The body of the request
        "max_tokens": 256, # Max tokens corresponding to the max generated tokens for chat completions
        "temperature": 0, # The temperature to use for sampling
        "messages": [ # The messages to generate chat completions for with structured outputs
            {
                "role": "system", # The role of the messages author
                "content": "Extract the books information." # The content of the message
            },
            {
                "role": "user", # The role of the messages author
                "content": "I recently read To Kill a Mockingbird by Harper Lee." # The content of the message, here we want to extract the book information
            }
        ],
        "response_format": { # The response format to use for the chat completion
            "type": "json_schema", # Set the type to json_schema to use custom structured outputs, "json_mode" if you want to use the default json only mode
            "json_schema": { # The json schema to use for the structured outputs
                "schema": { # The corresponding schema
                    "properties": { # The properties of the schema
                        "name": { # The name of the book
                            "title": "Name",
                            "type": "string"
                        },
                        "authors": { # The authors of the book
                            "items": {
                                "type": "string"
                            },
                            "title": "Authors",
                            "type": "array"
                        }
                    },
                    "required": [ # The required properties
                        "name", 
                        "authors"
                    ],
                    "title": "Book", # The title of the schema
                    "type": "object", # The type of the schema
                    "additionalProperties": false # Whether to allow additional properties
                },
                "name": "book", # The name of the schema
                "strict": true # Whether to use strict mode, always recommended to set as true for structured outputs
            }
        }
    }
}
```

**Sample Result**

```python
{
  "id": "batch-987bdeb0-3-f8edcc0f-728f-49e7-9cd8-c8c18422ed02", # The ID of the request
  "custom_id": "2", # The custom ID metadata provided in the input file
  "response": { # The response body of the request
    "status_code": 200,
    "body": {
      "id": "01d5ee676f2c4c389e1f2346a2c5f934",
      "object": "chat.completion",
      "model": "ministral-3b-latest",
      "usage": {
        "prompt_tokens": 21,
        "completion_tokens": 24,
        "total_tokens": 45
      },
      "created": 1761577783,
      "choices": [
        {
          "index": 0,
          "finish_reason": "stop",
          "message": {
            "role": "assistant",
            "content": "{\n  \"name\": \"To Kill a Mockingbird\",\n  \"authors\": [\"Harper Lee\"]\n}",
            "tool_calls": null
          }
        }
      ]
    }
  },
  "error": null
}
```

For more information regarding structured outputs, visit the [Structured Outputs](/inference/conversations/structured-output) docs and the corresponding chat completions [API Spec](../api/endpoint/chat#operation-chat_completion_v1_chat_completions_post).

**Embeddings**

A batch file for embeddings, with `v1/embeddings` as the Endpoint and `mistral-embed` as the Model, would look like the following:

**Batch File**

```bash
{"custom_id": "0", "body": {"input": ["The quick brown fox jumps over the lazy dog.", "To be or not to be, that is the question."]}}
{"custom_id": "1", "body": {"input": "Success is not final, failure is not fatal: It is the courage to continue that counts."}}
{"custom_id": "2", "body": {"input": ["The only way to do great work is to love what you do.", "In the middle of every difficulty lies opportunity.", "Knowledge is power, but enthusiasm pulls the switch."]}}
```

**Result File**

```bash
{"id":"batch-089b0faa-1-d4475954-11af-4b2b-a819-091cf96a33d1","custom_id":"0","response":{"status_code":200,"body":{"id":"9e9bc2cc688a4dfb8cf4088c1d687392","object":"list","model":"mistral-embed","usage":{"prompt_tokens":28,"completion_tokens":0,"total_tokens":28,"prompt_audio_seconds":null,"prompt_token_details":null,"request_count":null},"data":[{"object":"embedding","embedding":[-0.013092041015625,0.034088134765625,0.03546142578125,0.00879669189453125,0.0399169921875,0.0236968994140625,0.0245208740234375...862884521484375,-0.034759521484375,-0.0118560791015625,-0.006099700927734375,-0.002819061279296875,0.054779052734375,0.0007371902465820312,0.04718017578125,-0.01219940185546875,0.010009765625,-0.052490234375,0.0004892349243164062,-0.0157623291015625,-0.01214599609375,0.0223236083984375,-0.017730712890625,-0.03912353515625,0.0423583984375,0.03546142578125,0.04052734375,-0.006244659423828125,0.0545654296875,0.02001953125,-0.034515380859375,-0.00839996337890625,-0.0088043212890625],"index":1}]}},"error":null}
{"id":"batch-089b0faa-2-b9d5c3ce-433c-46f1-a13f-e0e4a763b52f","custom_id":"1","response":{"status_code":200,"body":{"id":"a67f9a3b35a845999e6ae30af5b79cd4","object":"list","model":"mistral-embed","usage":{"prompt_tokens":21,"completion_tokens":0,"total_tokens":21,"prompt_audio_seconds":null,"prompt_token_details":null,"request_count":null},"data":[{"object":"embedding","embedding":[-0.0202789306640625,0.045196533203125,0.0191192626953125,0.0228118896484375,0.0267181396484375,0.037811279296875,0.036315917968...8515625,-0.01129913330078125,-0.01177215576171875,-0.0006928443908691406,-0.026824951171875,0.0352783203125,-0.0063629150390625,0.040985107421875,0.0025482177734375,0.018798828125,-0.07769775390625,-0.0225982666015625,-0.0212249755859375,-0.0194244384765625,0.029998779296875,-0.046478271484375,-0.053863525390625,0.0173187255859375,0.0439453125,0.00844573974609375,-0.0065460205078125,0.03948974609375,0.0216522216796875,-0.01267242431640625,0.013519287109375,-0.004276275634765625],"index":0}]}},"error":null}
{"id":"batch-089b0faa-3-9b701be0-78c3-4066-9b9c-8746db3d5fee","custom_id":"2","response":{"status_code":200,"body":{"id":"4bb65979fcd143fca01a559837577dfe","object":"list","model":"mistral-embed","usage":{"prompt_tokens":40,"completion_tokens":0,"total_tokens":40,"prompt_audio_seconds":null,"prompt_token_details":null,"request_count":null},"data":[{"object":"embedding","embedding":[-0.0277099609375,0.0562744140625,-0.0008287429809570312,0.0001367330551147461,-0.0126190185546875,-0.0201873779296875,0.0575561...41796875,0.02294921875,-0.019439697265625,0.026611328125,0.004222869873046875,0.063720703125,-0.0037841796875,0.0011205673217773438,0.021514892578125,0.004978179931640625,-0.08990478515625,0.0164947509765625,0.01020050048828125,0.01171112060546875,0.00856781005859375,-0.0011301040649414062,-0.03155517578125,0.033294677734375,0.033477783203125,0.023590087890625,-0.014739990234375,0.04718017578125,0.020721435546875,-0.0180816650390625,-0.002002716064453125,-0.00010335445404052734],"index":2}]}},"error":null}
```

As a JSONL file, each line represents a request to the API Endpoint and Model.

#### Explanation

The body request will follow the same format as the endpoint you want to run your batching, except the model id that will be provided only during the job creation to start the batch run. Below we provide an example of row with embeddings:

**Sample Example**

```python
{
    "custom_id": "2", # An ID as metadata that will be returned in the output file to identify the request
    "body": { # The body of the request
        "input": [ # The input text to embed, can be a string or an array of strings
            "The only way to do great work is to love what you do.", 
            "In the middle of every difficulty lies opportunity.", 
            "Knowledge is power, but enthusiasm pulls the switch."
        ]
    }
}
```

**Sample Result**

```python
{
  "id": "batch-089b0faa-3-9b701be0-78c3-4066-9b9c-8746db3d5fee", # The ID of the request
  "custom_id": "2", # The custom ID metadata provided in the input file
  "response": { # The response body of the request
    "status_code": 200,
    "body": {
      "id": "4bb65979fcd143fca01a559837577dfe",
      "object": "list",
      "model": "mistral-embed",
      "usage": {
        "prompt_tokens": 40,
        "completion_tokens": 0,
        "total_tokens": 40,
        "prompt_audio_seconds": null,
        "prompt_token_details": null,
        "request_count": null
      },
      "data": [
        {
          "object": "embedding",
          "embedding": [
            -0.0277099609375,
            0.0562744140625,
            -0.0008287429809570312,
            0.0001367330551147461,
            -0.0126190185546875,
            -0.0201873779296875,
            0.0575561...
          ],
          "index": 0
        },
        ...
        {
            "object": "embedding",
            "embedding": [
            ...41796875,
            0.02294921875,
            -0.019439697265625,
            0.026611328125,
            0.004222869873046875,
            0.063720703125,
            -0.0037841796875,
            0.0011205673217773438,
            0.021514892578125,
            0.004978179931640625,
            -0.08990478515625,
            0.0164947509765625,
            0.01020050048828125,
            0.01171112060546875,
            0.00856781005859375,
            -0.0011301040649414062,
            -0.03155517578125,
            0.033294677734375,
            0.033477783203125,
            0.023590087890625,
            -0.014739990234375,
            0.04718017578125,
            0.020721435546875,
            -0.0180816650390625,
            -0.002002716064453125,
            -0.00010335445404052734
          ],
          "index": 2
        }
      ]
    }
  },
  "error": null
}
```

For more information regarding embeddings, visit the [Embeddings](embeddings) docs and the corresponding [API Spec](../api/endpoint/embeddings#operation-embeddings_v1_embeddings_post).

**OCR**

To run optical character recognition (OCR) on many documents with Mistral OCR, write a batch file in JSONL format with one OCR request on each line. Each `body` takes the same fields as a synchronous request to `POST /v1/ocr`, without `model`.

Set the endpoint and the model when you [create the batch job](#create-a-new-batch-job): `endpoint` is `/v1/ocr`, and `model` is an OCR model, such as `mistral-ocr-latest`.

The following batch file processes a PDF from a public URL, an image from a public URL, and a local image sent as Base64:

```jsonl
{"custom_id": "0", "body": {"document": {"type": "document_url", "document_url": "https://arxiv.org/pdf/2410.07073"}}}
{"custom_id": "1", "body": {"document": {"type": "image_url", "image_url": "https://raw.githubusercontent.com/mistralai/cookbook/refs/heads/main/mistral/ocr/receipt.png"}}}
{"custom_id": "2", "body": {"document": {"type": "image_url", "image_url": "data:image/jpeg;base64,<base64_image>"}}}
```

Each line of the job's output file holds the result of one request. For example, the result of request `1`, shortened and formatted for reading:

```json
{
  "id": "batch-1a2b3c4d-5e6f7a8b-119",
  "custom_id": "1",
  "response": {
    "status_code": 200,
    "body": {
      "pages": [
        {
          "index": 0,
          "markdown": "# PLACE FACE UP ON DASH\nCITY OF PALO ALTO\n\nNOT VALID FOR\nONSTREET PARKING\n\n…",
          "dimensions": {
            "dpi": 200,
            "height": 3210,
            "width": 1806
          }
        }
      ],
      "model": "mistral-ocr-latest",
      "usage_info": {
        "pages_processed": 1,
        "doc_size_bytes": 3110191
      },
      "document_annotation": null
    }
  },
  "error": null
}
```

Pass each document as in a synchronous request. Use `document_url` for a PDF and `image_url` for an image. Each field takes a public URL or a Base64 data URI. For the format of each input, refer to [Send a document to Mistral OCR](/studio/document-processing/process-documents#send-a-document-to-mistral-ocr). Other request fields, such as `pages` or `table_format`, go in `body` next to `document`.

To keep the batch small, reference each document by URL instead of a Base64 data URI. A Base64 data URI holds the whole document, which makes the batch file larger. For inline batching, the data URI makes the job request larger. To reference a document by URL:

1. Upload the document to the Files API with `purpose` set to `ocr`. The response includes the file `id`.
2. [Get a signed URL for the file](/studio/document-processing/process-documents#get-a-signed-url-for-an-uploaded-file).
3. Pass the signed URL in `document_url` or `image_url`.

The job fetches each document when it processes the request, so a signed URL must still be valid at that point.

For the size limits of batch files, refer to [Batch processing limits](/resources/known-limitations#batch-processing). For the size and page limits of each document, refer to [Mistral OCR document size and page limits](/resources/known-limitations#mistral-ocr-document-size-and-page-limits).

To read the results, refer to [Read Mistral OCR batch results](#read-mistral-ocr-batch-results).

For a notebook that runs OCR on a set of images with inline and file batching, refer to the [Batch OCR cookbook](/resources/cookbooks/mistral-ocr-batch_ocr).

**OCR Annotations**

Annotations extract structured data from the documents of an OCR batch. Add the annotation fields to each request `body`, as in a synchronous Mistral OCR request:

| Field                        | Type   | Description                                                                                      |
| ---------------------------- | ------ | ------------------------------------------------------------------------------------------------ |
| `document_annotation_format` | Object | A JSON schema for data about the whole document                                                  |
| `bbox_annotation_format`     | Object | A JSON schema for data about each image that Mistral OCR extracts from the document              |
| `document_annotation_prompt` | String | Optional instructions that guide the document annotation (requires `document_annotation_format`) |

Both format fields accept only the `json_schema` type. To write the schemas, refer to [Extract structured data with Mistral OCR annotations](/studio/document-processing/annotations). The endpoint, the model, and the `document` field work as in the OCR tab of [Prepare and upload your batch](#prepare-and-upload-your-batch).

The following batch file has three requests:

- `0`: image annotations on a PDF from a public URL
- `1`: a document annotation on an image from a public URL
- `2`: image and document annotations on the first eight pages of a local PDF, sent as a Base64 data URI

```jsonl
{"custom_id": "0", "body": {"document": {"type": "document_url", "document_url": "https://arxiv.org/pdf/2410.07073"}, "bbox_annotation_format": {"type": "json_schema","json_schema": {"schema": {"properties": {"document_type": {"title": "Document_Type","type": "string"},"short_description": {"title": "Short_Description","type": "string"},"summary": {"title": "Summary","type": "string"}},"required": ["document_type","short_description","summary"],"title": "BBOXAnnotation","type": "object","additionalProperties": false},"name": "document_annotation","strict": true}}}}
{"custom_id": "1", "body": {"document": {"type": "image_url", "image_url": "https://raw.githubusercontent.com/mistralai/cookbook/refs/heads/main/mistral/ocr/receipt.png"}, "document_annotation_format": {"type": "json_schema","json_schema": {"schema": {"properties": {"language": {"title": "Language","type": "string"},"urls": {"title": "urls","type": "string"}},"required": ["language","urls"],"title": "DocumentAnnotation","type": "object","additionalProperties": false},"name": "document_annotation","strict": true}}}}
{"custom_id": "2", "body": {"document": {"type": "document_url", "document_url": "data:application/pdf;base64,<base64_pdf>"}, "bbox_annotation_format": {"type": "json_schema","json_schema": {"schema": {"properties": {"document_type": {"title": "Document_Type","type": "string"},"short_description": {"title": "Short_Description","type": "string"},"summary": {"title": "Summary","type": "string"}},"required": ["document_type","short_description","summary"],"title": "BBOXAnnotation","type": "object","additionalProperties": false},"name": "document_annotation","strict": true}}, "document_annotation_format": {"type": "json_schema","json_schema": {"schema": {"properties": {"language": {"title": "Language","type": "string"},"urls": {"title": "urls","type": "string"}},"required": ["language","urls"],"title": "DocumentAnnotation","type": "object","additionalProperties": false},"name": "document_annotation","strict": true}}, "pages": [0,1,2,3,4,5,6,7]}}
```

Each line of the job's output file holds the result of one request. For example, the result of request `1`, shortened and formatted for reading, with its document annotation as a JSON string:

```json
{
  "id": "batch-1a2b3c4d-5e6f7a8b-586",
  "custom_id": "1",
  "response": {
    "status_code": 200,
    "body": {
      "pages": [
        {
          "index": 0,
          "markdown": "# PLACE FACE UP ON DASH\nCITY OF PALO ALTO\n\nNOT VALID FOR\nONSTREET PARKING\n\n…",
          "dimensions": {
            "dpi": 200,
            "height": 3210,
            "width": 1806
          }
        }
      ],
      "model": "mistral-ocr-latest",
      "usage_info": {
        "pages_processed": 1,
        "doc_size_bytes": 3110191
      },
      "document_annotation": "{\"language\": \"English\", \"urls\": \"\"}"
    }
  },
  "error": null
}
```

To read the results, refer to [Read Mistral OCR batch results](#read-mistral-ocr-batch-results).

For a complete Python script, refer to the [OCR batch annotation example](https://github.com/mistralai/client-python/blob/main/examples/mistral/jobs/async_jobs_ocr_batch_annotation.py) in the `client-python` repository. The script uploads a batch file with a document annotation format, creates the job, waits for it to finish, and parses the annotations. For the Python setup, refer to the [prerequisites for the Mistral OCR examples](/studio/document-processing/process-documents#prerequisites).

**Transcriptions**

A batch file for transcriptions, with `v1/audio/transcriptions` as the Endpoint and `voxtral-mini-latest` as the Model, would look like the following:

**Batch File**

```bash
{"custom_id": "0", "body": {"file_url":"https://docs.mistral.ai/audio/obama.mp3"}}
{"custom_id": "1", "body": {"file_url":"https://docs.mistral.ai/audio/bcn_weather.mp3"}}
{"custom_id": "2", "body": {"file_url":"https://docs.mistral.ai/audio/chat.wav"}}
```

**Result File**

```bash
{"id":"batch-40c6b8da-1-3b5e4359-2290-4749-b575-ec06e9cb8dfb","custom_id":"0","response":{"status_code":200,"body":{"model":"voxtral-mini-latest","text":"This week, I traveled to Chicago to deliver my final farewell address to the nation, following in the tradition of presidents before me. It was an opportunity to say thank you. Whether we've seen eye to eye or rarely agreed at all, my conversations with you, the American people, in living rooms, in schools, at farms and on factory floors, at diners and on distant military outposts, All these conversations are what have kept me honest, kept me inspired, and kept me going. Every day, I learned from you. You made me a better president, and you made me a better man. Over the course of these eight years, I've seen the goodness, the resilience, and the hope of the American people. I've seen neighbors looking out for each other as we rescued our economy from the worst crisis of our lifetimes. I've hugged cancer survivors who finally know the security of affordable health care. I've seen communities like Joplin rebuild from disaster, and cities like Boston show the world that no terrorist will ever break the American spirit. I've seen the hopeful faces of young graduates and our newest military officers. I've mourned with grieving families searching for answers. And I found grace in a Charleston church. I've seen our scientists help a paralyzed man regain his sense of touch and our wounded warriors walk again. I've seen our doctors and volunteers rebuild after earthquakes and stop pandemics in their tracks. I've learned from students who are building robots and curing diseases, and who will change the world in ways we can't even imagine. I've seen the youngest of children remind us of our obligations to care for our refugees, to work in peace, and above all, to look out for each other. That's what's possible when we come together in the slow, hard, sometimes frustrating, but always vital work of self-government. But we can't take our democracy for granted. All of us, regardless of party, should throw ourselves into the work of citizenship. Not just when there's an election. Not just when our own narrow interest is at stake, but over the full span of a lifetime. If you're tired of arguing with strangers on the Internet, try to talk with one in real life. If something needs fixing, lace up your shoes and do some organizing. If you're disappointed by your elected officials, then grab a clipboard, get some signatures, and run for office yourself. Our success depends on our participation, regardless of which way the pendulum of power swings. It falls on each of us to be guardians of our democracy. to embrace the joyous task we've been given to continually try to improve this great nation of ours. Because for all our outward differences, we all share the same proud title, citizen. It has been the honor of my life to serve you as President. Eight years later, I am even more optimistic about our country's promise, and I look forward to working along your side as a citizen for all my days that remain. Thanks, everybody. God bless you, and God bless the United States of America.","usage":{"prompt_tokens":4,"completion_tokens":634,"total_tokens":3263,"prompt_audio_seconds":203},"language":"en","segments":[],"finish_reason":null}},"error":null}
{"id":"batch-40c6b8da-2-d1e5dbfc-7fb2-4bba-9512-b45d4607e342","custom_id":"1","response":{"status_code":200,"body":{"model":"voxtral-mini-latest","text":"Yesterday it was 35 degrees in Barcelona, but today the temperature will go down to minus 20 degrees.","usage":{"prompt_tokens":4,"completion_tokens":29,"total_tokens":408,"prompt_audio_seconds":11},"language":"en","segments":[],"finish_reason":null}},"error":null}
{"id":"batch-40c6b8da-3-ec4261ea-84a1-43f8-a692-7ef177b549b9","custom_id":"2","response":{"status_code":200,"body":{"model":"voxtral-mini-latest","text":"Transcribe what I'm about to say. Today, on July 15th, 2025, Mistral AI is announcing the new VoxDroll models. Okay, and the transcription there, and then write code to give the first n digits of the Fibonacci sequence.","usage":{"prompt_tokens":4,"completion_tokens":64,"total_tokens":443,"prompt_audio_seconds":20},"language":"en","segments":[],"finish_reason":null}},"error":null}
```

As a JSONL file, each line represents a request to the API Endpoint and Model.

#### Explanation

The body request will follow the same format as the endpoint you want to run your batching, except the model id that will be provided only during the job creation to start the batch run. Below we provide an example of row with transcriptions:

**Sample Example**

```python
{
    "custom_id": "2", # An ID as metadata that will be returned in the output file to identify the request
    "body": { # The body of the request
        "file_url": "https://docs.mistral.ai/audio/chat.wav" # The file to transcribe you can provide a file_id instead
    }
}
```

**Sample Result**

```python
{
  "id": "batch-40c6b8da-3-ec4261ea-84a1-43f8-a692-7ef177b549b9", # The ID of the request
  "custom_id": "2", # The custom ID metadata provided in the input file
  "response": { # The response body of the request
    "status_code": 200,
    "body": {
      "model": "voxtral-mini-latest",
      "text": "Transcribe what I'm about to say. Today, on July 15th, 2025, Mistral AI is announcing the new VoxDroll models. Okay, and the transcription there, and then write code to give the first n digits of the Fibonacci sequence.",
      "usage": {
        "prompt_tokens": 4,
        "completion_tokens": 64,
        "total_tokens": 443,
        "prompt_audio_seconds": 20
      },
      "language": "en",
      "segments": [],
      "finish_reason": null
    }
  },
  "error": null
}
```

For more information regarding transcriptions, visit the [Transcriptions](/studio/audio) docs and the corresponding [API Spec](../api/endpoint/audio/transcriptions#operation-audio_api_v1_transcriptions_post).

For large batches of up to 1M requests, you would create a .jsonl file with the above data. Once saved, you can upload your batch input file to ensure it is correctly referenced when initiating batch processes.

> **Tip:**
>
> For batches with less than 10k requests, we support [inline batching](#inline-batching).

There are 2 main methods of uploading a batch file:

**A.** Via Studio:
  - Upload your files in [Studio › Files](https://console.mistral.ai/build/files).
    - Upload the file in the format described previously.
    - Set `purpose` to Batch Processing.
  - Start and manage your batches in [Studio › Batches](https://console.mistral.ai/build/batches).
    - Create and start a job by providing the `files`, `endpoint` and `model`.
You won't need to use the API to upload your files or create batching jobs.

**B.** Via the API, explained below:

To upload your batch file, you need to use the `files` endpoint.

**python**

**V1**

```python
from mistralai import Mistral
import os

api_key = os.environ["MISTRAL_API_KEY"]

client = Mistral(api_key=api_key)

batch_data = client.files.upload(
    file={
        "file_name": "test.jsonl",
        "content": open("test.jsonl", "rb")
    },
    purpose = "batch"
)
```

**V2**

```python
from mistralai.client import Mistral
import os

api_key = os.environ["MISTRAL_API_KEY"]

client = Mistral(api_key=api_key)

batch_data = client.files.upload(
    file={
        "file_name": "test.jsonl",
        "content": open("test.jsonl", "rb")
    },
    purpose = "batch"
)
```

**typescript**

```typescript
import { Mistral } from '@mistralai/mistralai';
import fs from 'fs';

const apiKey = process.env.MISTRAL_API_KEY;

const client = new Mistral({apiKey: apiKey});

const batchFile = fs.readFileSync('batch_input_file.jsonl');
const batchData = await client.files.upload({
    file: {
        fileName: "batch_input_file.jsonl",
        content: batchFile,
    },
    purpose: "batch"
});
```

**curl**

```bash
curl https://api.mistral.ai/v1/files \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -F purpose="batch" \
  -F file="@batch_input_file.jsonl"
```

### Batch Creation

#### Create a new Batch Job

Create a new batch job, it will be queued for processing.

- Requests Data: The data for the requests to be batched. There are two options:
  - `input_files`: a list of the batch input file IDs, see how to use [file-batching](#file-batching).
  - `requests`: a list of the requests to be batched, see how to use [inline batching](#inline-batching).
- `model`: you can only use one model (e.g., `codestral-latest`) per batch. However, you can run multiple batches on the same files with different models if you want to compare outputs.
- `endpoint`: we currently support `/v1/embeddings`, `/v1/chat/completions`, `/v1/fim/completions`, `/v1/moderations`, `/v1/chat/moderations`, `/v1/ocr`, `/v1/classifications`, `/v1/conversations`, `/v1/audio/transcriptions`.
- `metadata`: optional custom metadata for the batch.

#### File Batching

The standard batching approach relies on batch files containing all the requests to be processed. We support up to 1 million requests in a single batch, enabling efficient handling of large volumes of requests at a reduced cost. This is ideal for tasks with high throughput requirements but low latency sensitivity or priority.

**python**

```python
created_job = client.batch.jobs.create(
    input_files=[batch_data.id],
    model="mistral-small-latest",
    endpoint="/v1/chat/completions",
    metadata={"job_type": "testing"}
)
```

**typescript**

```typescript
const createdJob = await client.batch.jobs.create({
    inputFiles: [batchData.id],
    model: "mistral-small-latest",
    endpoint: "/v1/chat/completions",
    metadata: {job_type: "testing"}
});
```

**curl**

```bash
curl --location "https://api.mistral.ai/v1/batch/jobs" \
--header "Authorization: Bearer $MISTRAL_API_KEY" \
--header "Content-Type: application/json" \
--header "Accept: application/json" \
--data '{
    "model": "mistral-small-latest",
    "input_files": [
        "<uuid>"
    ],
    "endpoint": "/v1/chat/completions",
    "metadata": {
        "job_type": "testing"
    }
}'
```

#### Inline-Batching

For batches of fewer than 10,000 requests, we support inline batching. Instead of creating and uploading a `.jsonl` file with all the request data, you can include the request body directly in the job creation request. This is convenient for smaller-scale or less bulk-intensive tasks.

**python**

**V1**

```python
# Not available in the V1 SDK (mistralai 1.x).
# This feature requires the V2 SDK: pip install "mistralai>=2", then use the V2 tab.
# Migration guide: https://docs.mistral.ai/resources/migration-guides
```

**V2**

```python
from mistralai.client import Mistral
import os

api_key = os.environ["MISTRAL_API_KEY"]

client = Mistral(api_key=api_key)

inline_batch_data = [
    {
        "custom_id": "0",
        "body": {
            "max_tokens": 128,
            "messages": [{"role": "user", "content": "What is the best French cheese?"}]
        }
    },
    {
        "custom_id": "1",
        "body": {
            "max_tokens": 512,
            "temperature": 0.2,
            "messages": [{"role": "user", "content": "What is the best French wine?"}]
        }
    },
    {
        "custom_id": "2",
        "body": {
            "max_tokens": 256,
            "temperature": 0.8,
            "messages": [{"role": "user", "content": "What is the best French pastry?"}]
        }
    },
]

created_job = client.batch.jobs.create(
    requests=inline_batch_data,
    model="mistral-small-latest",
    endpoint="/v1/chat/completions",
    metadata={"job_type": "testing"}
)
```

**typescript**

```typescript
import { Mistral } from '@mistralai/mistralai';

const apiKey = process.env.MISTRAL_API_KEY;

const client = new Mistral({apiKey: apiKey});

const inlineBatchData = [
    {
        customId: "0", 
        "body": {
            "max_tokens": 128, 
            "messages": [{"role": "user", "content": "What is the best French cheese?"}]
        }
    },
    {
        customId: "1", 
        "body": {
            "max_tokens": 512, 
            "temperature": 0.2, 
            "messages": [{"role": "user", "content": "What is the best French wine?"}]
        }
    },
    {
        customId: "2", 
        "body": {
            "max_tokens": 256, 
            "temperature": 0.8, 
            "messages": [{"role": "user", "content": "What is the best French pastry?"}]
        }
    },
]

const createdJob = await client.batch.jobs.create({
    requests: inlineBatchData,
    model: "mistral-small-latest",
    endpoint: "/v1/chat/completions",
    metadata: {job_type: "testing"}
});
```

**curl**

```bash
curl --location "https://api.mistral.ai/v1/batch/jobs" \
--header "Authorization: Bearer $MISTRAL_API_KEY" \
--header "Content-Type: application/json" \
--header "Accept: application/json" \
--data '{
    "model": "mistral-small-latest",
    "requests": [
      {"custom_id": "0", "body": {"max_tokens": 128, "messages": [{"role": "user", "content": "What is the best French cheese?"}]}},
      {"custom_id": "1", "body": {"max_tokens": 512, "temperature": 0.2, "messages": [{"role": "user", "content": "What is the best French wine?"}]}},
      {"custom_id": "2", "body": {"max_tokens": 256, "temperature": 0.8, "messages": [{"role": "user", "content": "What is the best French pastry?"}]}}
    ],
    "endpoint": "/v1/chat/completions",
    "metadata": {
        "job_type": "testing"
    }
}'
```

### Get/Retrieve

#### Retrieve your Batch Job

Once batch sent, you will want to retrieve a lot of information such as:
- The status of the batch job
- The results of the batch job
- The list of batch jobs

#### Get a batch job's details

You can retrieve the details of a batch job by its ID.

**python**

```python
retrieved_job = client.batch.jobs.get(job_id=created_job.id)
```

**typescript**

```typescript
const retrievedJob = await client.batch.jobs.get({ jobId: createdJob.id});
```

**curl**

```bash
curl https://api.mistral.ai/v1/batch/jobs/<jobid> \
--header "Authorization: Bearer $MISTRAL_API_KEY"
```

#### Get batch job results

Once the batch job is completed, download the results.

**python**

```python
output_file_stream = client.files.download(file_id=retrieved_job.output_file)

# Write and save the file
with open('batch_results.jsonl', 'wb') as f:
    f.write(output_file_stream.read())
```

**typescript**

```typescript
import fs from 'fs';

const outputFileStream = await client.files.download({ fileId: retrievedJob.outputFile });

// Write the stream to a file
const writeStream = fs.createWriteStream('batch_results.jsonl');
outputFileStream.pipeTo(new WritableStream({
    write(chunk) {
      writeStream.write(chunk);
    },
    close() {
      writeStream.end();
    }
}));
```

**curl**

```bash
curl 'https://api.mistral.ai/v1/files/<uuid>/content' \
--header "Authorization: Bearer $MISTRAL_API_KEY" \
```

#### Read Mistral OCR batch results

Each line of the output file of a Mistral OCR batch job holds the result of one successful request, with these fields:

- `id`: the ID of this result, different on every line
- `custom_id`: the ID of the request in the batch file
- `response.status_code`: the HTTP status code of the request
- `response.body`: the OCR response, with the Markdown of each page in `pages[].markdown`
- `error`: `null`

For every response field, refer to the [OCR API reference](/api/endpoint/ocr).

The output file can list the results in a different order from the batch file. Match each result to its request by `custom_id`. Requests that failed are in the job's `error_file` instead, with the same fields: `response.status_code` holds the error status, such as `400`, and `response.body` holds the error as a JSON string.

Annotations in OCR batch results are JSON strings: parse them before you use their fields. The `response.body` of each result holds these annotations:

- `document_annotation`: the document annotation, or `null` when the request has no `document_annotation_format`
- `image_annotation`, in each entry of `pages[].images`: the annotation of that image, or `null` when the request has no `bbox_annotation_format`

**python**

The following Python code reads `batch_results.jsonl` and prints the document annotation of each successful request:

```python
import json

with open("batch_results.jsonl", encoding="utf-8") as f:
    for line in f:
        if not line.strip():
            continue
        result = json.loads(line)

        # Skip requests that failed within the batch
        if result.get("error"):
            continue

        # document_annotation is a JSON string: parse it
        annotation_data = result["response"]["body"].get("document_annotation")
        if annotation_data:
            annotation = json.loads(annotation_data)
            print(result["custom_id"], annotation)
```

With the batch file in the **OCR Annotations** tab, the output is:

```text
1 {'language': 'English', 'urls': ''}
2 {'language': 'en', 'urls': 'https://github.com/…'}
```

**typescript**

The following TypeScript code reads `batch_results.jsonl` and prints the document annotation of each successful request:

```typescript
import { readFileSync } from 'node:fs'

const lines = readFileSync('batch_results.jsonl', 'utf-8').split('\n')

for (const line of lines) {
  if (!line.trim()) continue
  const result = JSON.parse(line)

  // Skip requests that failed within the batch
  if (result.error) continue

  // document_annotation is a JSON string: parse it
  const annotationData = result.response.body.document_annotation
  if (annotationData) {
    const annotation = JSON.parse(annotationData)
    console.log(result.custom_id, annotation)
  }
}
```

With the batch file in the **OCR Annotations** tab, the output is:

```text
1 { language: 'English', urls: '' }
2 { language: 'en', urls: 'https://github.com/…' }
```

#### List batch jobs

You can view a list of your batch jobs and filter them by various criteria, including:

- Status: `QUEUED`,
`RUNNING`, `SUCCESS`, `FAILED`, `TIMEOUT_EXCEEDED`, `CANCELLATION_REQUESTED` and `CANCELLED`
- Metadata: custom metadata key and value for the batch

**python**

```python
list_job = client.batch.jobs.list(
    status=["RUNNING"],
    metadata={"job_type": "testing"}
)
```

**typescript**

```typescript
const listJob = await client.batch.jobs.list({
    status: ["RUNNING"],
    metadata: {
        job_type: "testing"
    }
});
```

**curl**

```bash
curl 'https://api.mistral.ai/v1/batch/jobs?status=RUNNING' \
--header "Authorization: Bearer $MISTRAL_API_KEY"
```

### Request Cancellation

#### Cancel any Job

If you want to cancel a batch job, you can do so by sending a cancellation request.

**python**

```python
canceled_job = client.batch.jobs.cancel(job_id=created_job.id)
```

**typescript**

```typescript
const canceledJob = await mistral.batch.jobs.cancel({
  jobId: createdJob.id,
});
```

**curl**

```bash
curl -X POST https://api.mistral.ai/v1/batch/jobs/<jobid>/cancel \
--header "Authorization: Bearer $MISTRAL_API_KEY"
```

### An end-to-end example

Below is an end-to-end example of how to use the batch API from start to finish.

**End-to-End Example**

A dense example of how to use the Mistral API to run a batch job with random data. From:
- Creating a client
- Generating random input data
- Creating an input file
- Running a batch job
- Downloading the results

**V1**

```python
import argparse
import json
import os
import random
import time
from io import BytesIO

import httpx
from mistralai import File, Mistral

def create_client():
    """
    Create a Mistral client using the API key from environment variables.

    Returns:
        Mistral: An instance of the Mistral client.
    """
    return Mistral(api_key=os.environ["MISTRAL_API_KEY"])

def generate_random_string(start, end):
    """
    Generate a random string of variable length.

    Args:
        start (int): Minimum length of the string.
        end (int): Maximum length of the string.

    Returns:
        str: A randomly generated string.
    """
    length = random.randrange(start, end)
    return ' '.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=length))

def print_stats(batch_job):
    """
    Print the statistics of the batch job.

    Args:
        batch_job: The batch job object containing job statistics.
    """
    print(f"Total requests: {batch_job.total_requests}")
    print(f"Failed requests: {batch_job.failed_requests}")
    print(f"Successful requests: {batch_job.succeeded_requests}")
    print(
        f"Percent done: {round((batch_job.succeeded_requests + batch_job.failed_requests) / batch_job.total_requests, 4) * 100}")

def create_input_file(client, num_samples):
    """
    Create an input file for the batch job.

    Args:
        client (Mistral): The Mistral client instance.
        num_samples (int): Number of samples to generate.

    Returns:
        File: The uploaded input file object.
    """
    buffer = BytesIO()
    for idx in range(num_samples):
        request = {
            "custom_id": str(idx),
            "body": {
                "max_tokens": random.randint(10, 1000),
                "messages": [{"role": "user", "content": generate_random_string(100, 5000)}]
            }
        }
        buffer.write(json.dumps(request).encode("utf-8"))
        buffer.write("\n".encode("utf-8"))
    return client.files.upload(file=File(file_name="file.jsonl", content=buffer.getvalue()), purpose="batch")

def run_batch_job(client, input_file, model):
    """
    Run a batch job using the provided input file and model.

    Args:
        client (Mistral): The Mistral client instance.
        input_file (File): The input file object.
        model (str): The model to use for the batch job.

    Returns:
        BatchJob: The completed batch job object.
    """
    batch_job = client.batch.jobs.create(
        input_files=[input_file.id],
        model=model,
        endpoint="/v1/chat/completions",
        metadata={"job_type": "testing"}
    )

    while batch_job.status in ["QUEUED", "RUNNING"]:
        batch_job = client.batch.jobs.get(job_id=batch_job.id)
        print_stats(batch_job)
        time.sleep(1)

    print(f"Batch job {batch_job.id} completed with status: {batch_job.status}")
    return batch_job

def download_file(client, file_id, output_path):
    """
    Download a file from the Mistral server.

    Args:
        client (Mistral): The Mistral client instance.
        file_id (str): The ID of the file to download.
        output_path (str): The path where the file will be saved.
    """
    if file_id is not None:
        print(f"Downloading file to {output_path}")
        output_file = client.files.download(file_id=file_id)
        with open(output_path, "w") as f:
            for chunk in output_file.stream:
                f.write(chunk.decode("utf-8"))
        print(f"Downloaded file to {output_path}")

def main(num_samples, success_path, error_path, model):
    """
    Main function to run the batch job.

    Args:
        num_samples (int): Number of samples to process.
        success_path (str): Path to save successful outputs.
        error_path (str): Path to save error outputs.
        model (str): Model name to use.
    """
    client = create_client()
    input_file = create_input_file(client, num_samples)
    print(f"Created input file {input_file}")

    batch_job = run_batch_job(client, input_file, model)
    print(f"Job duration: {batch_job.completed_at - batch_job.created_at} seconds")
    download_file(client, batch_job.error_file, error_path)
    download_file(client, batch_job.output_file, success_path)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run Mistral AI batch job")
    parser.add_argument("--num_samples", type=int, default=100, help="Number of samples to process")
    parser.add_argument("--success_path", type=str, default="output.jsonl", help="Path to save successful outputs")
    parser.add_argument("--error_path", type=str, default="error.jsonl", help="Path to save error outputs")
    parser.add_argument("--model", type=str, default="codestral-latest", help="Model name to use")

    args = parser.parse_args()

    main(args.num_samples, args.success_path, args.error_path, args.model)
```

**V2**

```python
import argparse
import json
import os
import random
import time
from io import BytesIO

import httpx
from mistralai.client import File, Mistral

def create_client():
    """
    Create a Mistral client using the API key from environment variables.

    Returns:
        Mistral: An instance of the Mistral client.
    """
    return Mistral(api_key=os.environ["MISTRAL_API_KEY"])

def generate_random_string(start, end):
    """
    Generate a random string of variable length.

    Args:
        start (int): Minimum length of the string.
        end (int): Maximum length of the string.

    Returns:
        str: A randomly generated string.
    """
    length = random.randrange(start, end)
    return ' '.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=length))

def print_stats(batch_job):
    """
    Print the statistics of the batch job.

    Args:
        batch_job: The batch job object containing job statistics.
    """
    print(f"Total requests: {batch_job.total_requests}")
    print(f"Failed requests: {batch_job.failed_requests}")
    print(f"Successful requests: {batch_job.succeeded_requests}")
    print(
        f"Percent done: {round((batch_job.succeeded_requests + batch_job.failed_requests) / batch_job.total_requests, 4) * 100}")

def create_input_file(client, num_samples):
    """
    Create an input file for the batch job.

    Args:
        client (Mistral): The Mistral client instance.
        num_samples (int): Number of samples to generate.

    Returns:
        File: The uploaded input file object.
    """
    buffer = BytesIO()
    for idx in range(num_samples):
        request = {
            "custom_id": str(idx),
            "body": {
                "max_tokens": random.randint(10, 1000),
                "messages": [{"role": "user", "content": generate_random_string(100, 5000)}]
            }
        }
        buffer.write(json.dumps(request).encode("utf-8"))
        buffer.write("\n".encode("utf-8"))
    return client.files.upload(file=File(file_name="file.jsonl", content=buffer.getvalue()), purpose="batch")

def run_batch_job(client, input_file, model):
    """
    Run a batch job using the provided input file and model.

    Args:
        client (Mistral): The Mistral client instance.
        input_file (File): The input file object.
        model (str): The model to use for the batch job.

    Returns:
        BatchJob: The completed batch job object.
    """
    batch_job = client.batch.jobs.create(
        input_files=[input_file.id],
        model=model,
        endpoint="/v1/chat/completions",
        metadata={"job_type": "testing"}
    )

    while batch_job.status in ["QUEUED", "RUNNING"]:
        batch_job = client.batch.jobs.get(job_id=batch_job.id)
        print_stats(batch_job)
        time.sleep(1)

    print(f"Batch job {batch_job.id} completed with status: {batch_job.status}")
    return batch_job

def download_file(client, file_id, output_path):
    """
    Download a file from the Mistral server.

    Args:
        client (Mistral): The Mistral client instance.
        file_id (str): The ID of the file to download.
        output_path (str): The path where the file will be saved.
    """
    if file_id is not None:
        print(f"Downloading file to {output_path}")
        output_file = client.files.download(file_id=file_id)
        with open(output_path, "w") as f:
            for chunk in output_file.stream:
                f.write(chunk.decode("utf-8"))
        print(f"Downloaded file to {output_path}")

def main(num_samples, success_path, error_path, model):
    """
    Main function to run the batch job.

    Args:
        num_samples (int): Number of samples to process.
        success_path (str): Path to save successful outputs.
        error_path (str): Path to save error outputs.
        model (str): Model name to use.
    """
    client = create_client()
    input_file = create_input_file(client, num_samples)
    print(f"Created input file {input_file}")

    batch_job = run_batch_job(client, input_file, model)
    print(f"Job duration: {batch_job.completed_at - batch_job.created_at} seconds")
    download_file(client, batch_job.error_file, error_path)
    download_file(client, batch_job.output_file, success_path)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run Mistral AI batch job")
    parser.add_argument("--num_samples", type=int, default=100, help="Number of samples to process")
    parser.add_argument("--success_path", type=str, default="output.jsonl", help="Path to save successful outputs")
    parser.add_argument("--error_path", type=str, default="error.jsonl", help="Path to save error outputs")
    parser.add_argument("--model", type=str, default="codestral-latest", help="Model name to use")

    args = parser.parse_args()

    main(args.num_samples, args.success_path, args.error_path, args.model)
```
