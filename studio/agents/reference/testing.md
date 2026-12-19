# Testing

Source: /studio/agents/reference/testing

> Run an agent against a scripted model in your tests.

Run an agent against a scripted model in your tests: `agents.testing`.

| Name | What it is |
| --- | --- |
| [`testing.ScriptedModel`](#testing-scriptedmodel) | Answer each model call with the next step of the script, in order. |
| [`testing.reply`](#testing-reply) | Script a model call that answers with `text`. |
| [`testing.call`](#testing-call) | Script a model call that asks for the tool `name`, the name the model sees, with `arguments`. |
| [`testing.run_typescript`](#testing-run_typescript) | Script a model call that runs `code` in `run_typescript`. |

### `testing.ScriptedModel`

```python
class ScriptedModel(steps: Sequence[ToolCallStep | ReplyStep])
```

Answer each model call with the next step of the script, in order.

Pass it to [`Agent.override`](/studio/agents/reference/agent#agent-override), as `agent.override(model=model)`, in a test. A model call
past the last step fails with an error that gives the script's length, and a tool call step
fails its model call when that call does not offer the tool. It answers only in the test
process: `mistral agents serve` and `mistral agents deploy` refuse an overridden agent with
[`UnsupportedAgentFeatureError`](/studio/agents/reference/errors#unsupportedagentfeatureerror).

For example, in an async test of an agent with a `get_weather` tool, the model calls the tool
from `run_typescript`, then answers:

```python
model = agents.testing.ScriptedModel([
    agents.testing.run_typescript("return await tools.client.get_weather({city: 'Paris'})"),
    agents.testing.reply("Sunny."),
])
state = await agent.override(model=model).run("Weather in Paris?")
assert state.tool_calls[0].arguments == {"city": "Paris"}
assert state.text == "Sunny."
model.assert_consumed()
```

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="testing.ScriptedModel.steps"></a>`steps` | `Sequence[ToolCallStep \| ReplyStep]` | required | The script, one step per model call: each the step that [`testing.call`](#testing-call), [`testing.run_typescript`](#testing-run_typescript) or [`testing.reply`](#testing-reply) returns. |

#### `testing.ScriptedModel.assert_consumed`

```python
def assert_consumed() -> None
```

Fail if a step of the script was never used.

### `testing.reply`

```python
def testing.reply(text: str) -> ReplyStep
```

Script a model call that answers with `text`.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="testing.reply.text"></a>`text` | `str` | required | The model's answer. |

### `testing.call`

```python
def testing.call(name: str, /, **arguments: JsonValue) -> ToolCallStep
```

Script a model call that asks for the tool `name`, the name the model sees, with `arguments`.

The model must be able to call `name` directly. A tool with the default `model_access` (an
[`agents.ToolModelAccess`](/studio/agents/reference/tools#toolmodelaccess)) is called from `run_typescript`: script it with `run_typescript`.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="testing.call.name"></a>`name` | `str` | required | The tool's name, as the model sees it. |
| <a id="testing.call.arguments"></a>`**arguments` | `JsonValue` | `{}` | The call's arguments. |

### `testing.run_typescript`

```python
def testing.run_typescript(code: str) -> ToolCallStep
```

Script a model call that runs `code` in `run_typescript`.

The program calls a tool as `tools.<namespace>.<name>(...)`, as a real model would.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="testing.run_typescript.code"></a>`code` | `str` | required | The TypeScript program. |
