# Structured Outputs

Source: /inference/conversations/structured-output

> Get model outputs in a structured format, with built-in JSON mode or custom structured outputs based on a schema.

Agents, pipelines, and APIs read model outputs best when every answer has the same shape. JSON is the standard format for this.

> **Tip:**
>
> New to the API? Read [Chat Completions](/inference/conversations/chat-completion) first.

Two options are available:

- **JSON mode**: the model outputs JSON in the shape your prompt describes.
- **Custom structured outputs**: the model follows your own schema.

> **Warning:**
>
> For JSON mode, explicitly instruct the model in your prompt to output JSON and describe the format.
>
> Custom structured outputs are more reliable: use them whenever possible. Use JSON mode when you need a looser JSON structure.

### Structured Outputs Available
