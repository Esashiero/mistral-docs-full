# Experimental

Source: /studio/agents/reference/experimental

> The names in `mistralai.agents.experimental`.

The names in `mistralai.agents.experimental`. A minor release may change them, with a changelog line that starts "Experimental:"; a patch release does not.

| Name | What it is |
| --- | --- |
| [`experimental.JsonFileSessionJournal`](#experimental-jsonfilesessionjournal) | The JSON file that saves one local root session. |
| [`experimental.upload_file`](#experimental-upload_file) | Upload a file for a message to a deployed agent's sessions. |
| [`experimental.FileUploadError`](#experimental-fileuploaderror) | An upload reservation or byte transfer failed. |
| [`experimental.pattern.tool.analyze_image`](#experimental-pattern-tool-analyze_image) | Experimental: answer a question about a PNG, JPEG, GIF or WebP image in the sandbox, with a vision model. |
| [`experimental.pattern.tool.edit_image`](#experimental-pattern-tool-edit_image) | Experimental: edit an image from its URL and a prompt with Mistral's `image_generation` connector. |
| [`experimental.pattern.tool.generate_image`](#experimental-pattern-tool-generate_image) | Experimental: generate an image from a prompt with Mistral's `image_generation` connector. |
| [`experimental.pattern.tool.ocr_document`](#experimental-pattern-tool-ocr_document) | Experimental: extract the text and images of a PDF or an image in the sandbox with `mistral-ocr-4-1`. |
| [`experimental.pattern.connector.UnifiedSearch`](#experimental-pattern-connector-unifiedsearch) | Experimental: give the agent Mistral's unified search through the `unified_search` connector. |
| [`experimental.SandboxPreparationFailedError`](#experimental-sandboxpreparationfailederror) | Raise it from a sandbox hook to name why a deployed session fails. |
| [`experimental.AgentFailureCode`](#experimental-agentfailurecode) | The failure codes an agent can name itself. |
| [`experimental.GitProviderFailureCode`](#experimental-gitproviderfailurecode) | The user's git provider could not give the sandbox access to a repository. |
| [`experimental.WorkspacePersistenceFailureCode`](#experimental-workspacepersistencefailurecode) | The workspace could not be saved or restored. |
| [`experimental.WorkspaceSetupFailureCode`](#experimental-workspacesetupfailurecode) | A step that prepares a new sandbox for the agent failed. |
| [`experimental.SessionDecryptionError`](#experimental-sessiondecryptionerror) | A sealed value of an encrypted session does not open with the client's encryption key. |
| [`experimental.SessionEncryptionMismatchError`](#experimental-sessionencryptionmismatcherror) | A part of the request is not in the encryption form of its session, and nothing was applied. |
| [`experimental.SessionEncryptionRequiredError`](#experimental-sessionencryptionrequirederror) | This session must be encrypted and is not, and nothing was applied. |

### `experimental.JsonFileSessionJournal`

```python
class JsonFileSessionJournal(path: str | PathLike[str])
```

The JSON file that saves one local root session. Experimental: a minor release may change it.

Pass [`JsonFileSessionJournal.in_directory("./sessions")`](#experimental-jsonfilesessionjournal-in_directory) as `journal_factory=` to
[`agents.local_runtime()`](/studio/agents/reference/listing-and-client#agents-local_runtime), and each root session of the block is saved in
`./sessions/<session id>/`. A later process with the same agent and the same directory
continues it with `agent.session(session_id)`. An `agent.run()` in the block saves its
session too. The factory is fixed when the event loop's runtime starts: entering a block with
another one while the runtime runs raises [`SdkError`](/studio/agents/reference/errors#sdkerror).

The uploads that its messages linked are saved next to the file, in `<file stem>.files`.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="experimental.JsonFileSessionJournal.path"></a>`path` | `str \| PathLike[str]` | required | The JSON file of the session. |

| Attribute | Type | Description |
| --- | --- | --- |
| `path` | `Path` | The JSON file of the session. |

#### `experimental.JsonFileSessionJournal.in_directory`

```python
@classmethod
def in_directory(
    directory: str | PathLike[str],
) -> Callable[[str], experimental.JsonFileSessionJournal]
```

Return the `journal_factory` that saves each session in `directory/<session id>/session.json`.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="experimental.JsonFileSessionJournal.in_directory.directory"></a>`directory` | `str \| PathLike[str]` | required | The folder that holds the saved sessions. |

### File uploads

#### `experimental.upload_file`

```python
async def experimental.upload_file(
    agent: Agent,
    source: str | Path | bytes | AsyncIterator[bytes],
    *,
    name: str | None = None,
    media_type: str | None = None,
) -> ResourceLinkContentBlock
```

Upload a file for a message to a deployed agent's sessions.

Works before any session exists. Returns an `upload://agents/<id>` resource link
to put in a message. The upload belongs to the caller until an accepted message
attaches it to a session; a link no message sends expires after 24 hours.
The link includes its URI, name, MIME type and size.

A path or an async iterator is read in full before the upload starts, so a retry
sends the same bytes even if the source file changes.

Only a deployed agent's sessions take these links. A session in your own process
refuses them: use its Session client's upload_file() to stage a file or embed its
content. Staging applies the same type, size and text rules.

The upload authenticates like the agent's other API calls. No storage credential
reaches your process.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="experimental.upload_file.agent"></a>`agent` | `Agent` | required | A deployed agent, such as one returned by [`Agent.load_from`](/studio/agents/reference/agent#agent-load_from). |
| <a id="experimental.upload_file.source"></a>`source` | `str \| Path \| bytes \| AsyncIterator[bytes]` | required | A path, bytes or an async iterator of bytes, of 1 byte to 100 MiB. |
| <a id="experimental.upload_file.name"></a>`name` | `str \| None` | `None` | The file name shown in the resource link. Defaults to the path's file name; required for bytes and iterators. |
| <a id="experimental.upload_file.media_type"></a>`media_type` | `str \| None` | `None` | The declared media type. Defaults to detection from the name's extension, then the content (UTF-8 text is `text/plain`). |

| Raises | |
| --- | --- |
| `TypeError` | `agent` is not an [`agents.Agent`](/studio/agents/reference/agent#agent). |
| [`UnsupportedSessionProcedureError`](/studio/agents/reference/errors#unsupportedsessionprocedureerror) | The agent has no deployment, raised before reading `source`; or file uploads are not enabled for the workspace. |
| [`SdkError`](/studio/agents/reference/errors#sdkerror) | The file is empty, over 100 MiB, of a type the control plane refuses, or text that is not UTF-8; or the client encrypts sessions (experimental), whose files would be stored in clear. It is a `ValueError`. |
| [`FileUploadError`](#experimental-fileuploaderror) | The Agents API or storage failed the upload after retries, or the content scan refused it. |

#### `experimental.FileUploadError`

```python
class FileUploadError(AgentsError, RuntimeError)
```

An upload reservation or byte transfer failed.

Inspect `code` and `upload_id` when the API provides them. Retrying
`upload_file` starts a new upload; message link refusals use
[`SessionMessageRejectedError`](/studio/agents/reference/errors#sessionmessagerejectederror) on every host.

| Parameters | |
| --- | --- |
| `message` | The human-readable failure reason. |
| `code` | The structured upload failure reason, when provided by the control plane. |
| `upload_id` | The failed upload's id, when known. |

| Attribute | Type | Description |
| --- | --- | --- |
| `code` | `str \| None` | The structured upload failure reason, when supplied by the control plane. |
| `upload_id` | `UUID \| None` | The failed upload's id; absent when reservation failed before an upload existed. |

### Ready-made tools

#### `experimental.pattern.tool.analyze_image`

```python
async def experimental.pattern.tool.analyze_image(
    ctx: ToolCallbackContext,
    /,
    args: AnalyzeImageArgs,
) -> str
```

Experimental: answer a question about a PNG, JPEG, GIF or WebP image in the sandbox, with a vision model.

Give it to the agent in `tools=`: `agents.Agent(environment=agents.MistralSandbox(),
tools=[experimental.pattern.tool.analyze_image])`. It works on a deployed or served agent only:
`agents deploy` and `agents serve` refuse it without a [`MistralSandbox`](/studio/agents/reference/sandboxes#mistralsandbox), and the agent runs on behalf of
the session user, as whom each call asks `mistral-large-4`. A failed call raises [`agents.ToolError`](/studio/agents/reference/tools#toolerror), so the
model reads what to do next, such as calling `ocr_document` for a PDF.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="experimental.pattern.tool.analyze_image.ctx"></a>`ctx` | `ToolCallbackContext` | required | The call's context, whose sandbox the tool reads the file from. |
| <a id="experimental.pattern.tool.analyze_image.args"></a>`args` | `AnalyzeImageArgs` | required | The model's arguments: the image's sandbox `path` and the `question` to answer. |

#### `experimental.pattern.tool.edit_image`

```python
async def experimental.pattern.tool.edit_image(args: EditImageArgs) -> ImageContentBlock
```

Experimental: edit an image from its URL and a prompt with Mistral's `image_generation` connector.

Give it to the agent in `tools=`: [`agents.Agent(tools=[experimental.pattern.tool.edit_image])`](/studio/agents/reference/agent#agent). It
returns one [`ImageContentBlock`](/studio/agents/reference/session-and-turn#imagecontentblock) with the signed URL of the new image. The model reads the URL, not the
image. The URL expires, so download the image before it does. In your process, the tool uses
`MISTRAL_API_KEY` or `MISTRAL_CLIENT_API_KEY`; on a deployed agent, it acts as the session user. A
missing key, a refused call, a connector error (for example, an image it cannot read) or a response
without a valid URL raises [`agents.ToolError`](/studio/agents/reference/tools#toolerror).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="experimental.pattern.tool.edit_image.args"></a>`args` | `EditImageArgs` | required | The model's arguments: `prompt`, the change to make, and `image_url`, the image to edit. |

#### `experimental.pattern.tool.generate_image`

```python
async def experimental.pattern.tool.generate_image(args: GenerateImageArgs) -> ImageContentBlock
```

Experimental: generate an image from a prompt with Mistral's `image_generation` connector.

Give it to the agent in `tools=`: [`agents.Agent(tools=[experimental.pattern.tool.generate_image])`](/studio/agents/reference/agent#agent).
It returns one [`ImageContentBlock`](/studio/agents/reference/session-and-turn#imagecontentblock) with the signed URL of the image. The model reads the URL, not the
image. The URL expires, so download the image before it does. In your process, the tool uses
`MISTRAL_API_KEY` or `MISTRAL_CLIENT_API_KEY`; on a deployed agent, it acts as the session user. A
missing key, a refused call, a connector error or a response without a valid URL raises
[`agents.ToolError`](/studio/agents/reference/tools#toolerror).

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="experimental.pattern.tool.generate_image.args"></a>`args` | `GenerateImageArgs` | required | The model's arguments: `prompt`, the description of the image. |

#### `experimental.pattern.tool.ocr_document`

```python
async def experimental.pattern.tool.ocr_document(
    ctx: ToolCallbackContext,
    /,
    args: OCRDocumentArgs,
) -> str
```

Experimental: extract the text and images of a PDF or an image in the sandbox with `mistral-ocr-4-1`.

Give it to the agent in `tools=`, as [`experimental.pattern.tool.analyze_image`](#experimental-pattern-tool-analyze_image), with the same requirements.
The tool writes the transcript, one Markdown file per page and the extracted images into the sandbox, read-only,
and returns their paths and a preview. The same document again reuses them without a second OCR call.

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| <a id="experimental.pattern.tool.ocr_document.ctx"></a>`ctx` | `ToolCallbackContext` | required | The call's context, whose sandbox the tool reads the file from. |
| <a id="experimental.pattern.tool.ocr_document.args"></a>`args` | `OCRDocumentArgs` | required | The model's arguments: the document's sandbox `path`. |

### Ready-made connectors

#### `experimental.pattern.connector.UnifiedSearch`

```python
class UnifiedSearch(Connector)
```

Experimental: give the agent Mistral's unified search through the `unified_search` connector:

```python
agents.Agent(
    model="mistral-large-4",
    connectors=[
        agents.all_connectors(),
        agents.pattern.connector.WebSearch(),
        agents.experimental.pattern.connector.UnifiedSearch(),
    ],
)
```

Its `search` tool searches the session's connectors in one call and ranks their results together.
Each call names the connectors that are ready in the session, with their tools, and unified search
searches only those: add [`WebSearch()`](/studio/agents/reference/connectors-and-mcp#pattern-connector-websearch) for it to search the web too. Of those, it searches the kinds
of connectors it supports, such as Notion or Gmail, and skips the others.

It calls a connector's tool only when the tool needs no approval: its connector marks it read-only, and
the agent's permission mode and rules run every call to it without asking. A tool the rules deny is left
out, and so is a connector with no tool left. It calls those tools itself,
so the agent's hooks and approvals see one `search` call, not the reads behind it. The connector needs
no sign-in and runs as the session user, so it cannot be combined with `run_as="deployment"`
connectors.

### Session failure codes

#### `experimental.SandboxPreparationFailedError`

```python
class SandboxPreparationFailedError(AgentsError)
```

Raise it from a sandbox hook to name why a deployed session fails.

A deployed session that ends on this error, raised directly or as the cause of another, reports
`code` as its failure code, so a client can show its own text for it. The message stays a
diagnostic for logs. Raise it from a sandbox hook, such as
[`SandboxHook.on_create`](/studio/agents/reference/sandboxes#sandboxhook-on_create): an error raised inside a tool reaches the session without its
class.

| Parameters | |
| --- | --- |
| `message` | The diagnostic message. |
| `code` | Why the session failed: a workspace setup, git provider or workspace persistence code. |

| Raises | |
| --- | --- |
| `TypeError` | `code` is not a member of one of these kinds. |

| Attribute | Type | Description |
| --- | --- | --- |
| `code` | `experimental.AgentFailureCode` | Why the session failed. |

#### `experimental.AgentFailureCode`

```python
type AgentFailureCode = (
    experimental.WorkspaceSetupFailureCode
    | experimental.GitProviderFailureCode
    | experimental.WorkspacePersistenceFailureCode
)
```

The failure codes an agent can name itself. The SDK reports the other kinds from what failed.

#### `experimental.GitProviderFailureCode`

```python
class GitProviderFailureCode(enum.StrEnum)
```

The user's git provider could not give the sandbox access to a repository.

| Attribute | Type | Description |
| --- | --- | --- |
| `GITHUB_AUTHORIZATION_TIMED_OUT` |  | The user did not authorize GitHub in time. Only older sessions report it. |
| `GITHUB_APP_INSTALLATION_MISSING` |  | The GitHub App is not installed on the repository's account. |
| `VCS_GIT_SETUP_FAILED` |  | Configuring git in the sandbox failed. |
| `VCS_GIT_PROXY_SETUP_FAILED` |  | Giving the sandbox its git credentials failed. |
| `VCS_CLONE_FAILED` |  | Cloning the session's repository failed. |
| `VCS_NOT_CONNECTED` |  | The user has not connected the git provider. |
| `VCS_RECONNECT_REQUIRED` |  | The user's git provider connection expired or was revoked. |
| `VCS_GIT_IDENTITY_SETUP_FAILED` |  | Setting the git author identity in the sandbox failed. |

#### `experimental.WorkspacePersistenceFailureCode`

```python
class WorkspacePersistenceFailureCode(enum.StrEnum)
```

The workspace could not be saved or restored.

| Attribute | Type | Description |
| --- | --- | --- |
| `WORKSPACE_SAVE_FAILED` |  | The workspace could not be saved before its sandbox was suspended or deleted. |
| `WORKSPACE_RESTORE_FAILED` |  | The workspace could not be restored from its saved copy. |

#### `experimental.WorkspaceSetupFailureCode`

```python
class WorkspaceSetupFailureCode(enum.StrEnum)
```

A step that prepares a new sandbox for the agent failed.

| Attribute | Type | Description |
| --- | --- | --- |
| `SANDBOX_SETUP_FAILED` |  | Preparing the sandbox failed with no more precise cause. |
| `SANDBOX_SETUP_SCRIPT_FAILED` |  | The sandbox's setup script exited with an error on every new sandbox. |
| `SANDBOX_HOOK_FAILED` |  | A sandbox hook's `on_create` raised an error that gives no failure code. |
| `SANDBOX_WORKSPACE_SETUP_FAILED` |  | Preparing the sandbox's workspace failed with no more precise cause. |
| `SKILL_PROVISIONING_FAILED` |  | The session's skills could not be written to its sandbox. |

### Encrypted sessions

#### `experimental.SessionDecryptionError`

```python
class SessionDecryptionError(AgentsError, RuntimeError)
```

A sealed value of an encrypted session does not open with the client's encryption key.

The key is wrong, or it is not the key, or the previous key, that sealed the value. The SDK never
returns sealed text as content. Experimental: a minor release can change it.

#### `experimental.SessionEncryptionMismatchError`

```python
class SessionEncryptionMismatchError(AgentsError, RuntimeError)
```

A part of the request is not in the encryption form of its session, and nothing was applied.

An encrypted session takes content only in its encrypted form, and a session that is not encrypted
takes it only in plain form. Its message names the part. Send it in the session's form. A client with
an encryption key also raises it, before sending anything, for a session that is not encrypted: read
that session with a client without the key. It is also a `RuntimeError`. Experimental: a minor
release can change it.

#### `experimental.SessionEncryptionRequiredError`

```python
class SessionEncryptionRequiredError(AgentsError, RuntimeError)
```

This session must be encrypted and is not, and nothing was applied.

The installation requires payload encryption, or the agent's worker runs encrypted sessions only, so
start an encrypted session instead. Where the installation requires full encryption, the Agents API
takes no session. It is also a `RuntimeError`. Experimental: a minor release can change it.
