# Quickstart

Source: /studio/agents/getting-started/quickstart

> Create an agent project, run its agent in your own process, chat with it, and give it a second tool.

An agent runs in your own Python process: only its model calls go to Mistral. You can later deploy it with Studio (self-hosted or Mistral-managed): see [Run modes](/studio/agents/learn/where-it-runs). To add the SDK to an existing project, see [Manual installation](#manual-installation).

### Before you start

- [**uv**](https://docs.astral.sh/uv/getting-started/installation/): the Mistral CLI runs the SDK with it.
- The [**Mistral CLI**](/studio/mistral-cli#install), `mistral`:

```bash
curl -fsSL https://mistral.ai/cli/install.sh | bash
```

- Permission to create a **Mistral API key** in your workspace. `mistral agents init` opens the [API keys](https://console.mistral.ai/api-keys) page of Mistral Studio and writes the key to the project's `.env` as `MISTRAL_API_KEY`.

### 1. Create the project

Run `mistral agents init` to create an agent project in a new folder named after the agent.

```bash
mistral agents init hello-agent
cd hello-agent
```

Output:

```txt
✓ Created hello-agent/
  pyproject.toml, .python-version, main.py, .gitignore, README.md, Dockerfile
✓ Locked the dependencies in uv.lock
```

The `Next steps` box it prints uses `uv run --env-file .env agents …`, which does the same as `mistral agents …`.

Then it asks for your API key: it opens the API keys page of Mistral Studio so you can create one, or takes a key you paste, and writes it to `.env`. `.gitignore` keeps `.env` out of git. Last, it offers to create a git repository and commit the project. Pass `--yes` to skip the questions: it commits at once (unless the folder is inside another git repository) and leaves the `MISTRAL_API_KEY` line of `.env` commented out, so put your key there before step 2. The CLI then adds `mistral.json`, which marks the folder as an agent project, and commits it on its own.

`pyproject.toml` pins `mistralai-agents` to the version that ran `init`, with its extras. In Python, you import it as `from mistralai import agents`. The agent is in `main.py`. It has one tool, `get_weather`, which returns fixed text:

```python title="main.py"
from mistralai import agents

@agents.tool
async def get_weather(city: str) -> dict[str, str]:
    """Weather for a city."""
    return {"weather": f"sunny in {city}"}

agent = agents.Agent(
    model="mistral-large-latest",
    name="hello-agent",
    instructions="You are a friendly agent. Tell us the weather in a city.",
    tools=[get_weather],
)
```

The model reads the tool's name, its docstring and its typed parameters to decide when to call it. `mistral agents` looks for `agent` in `main.py`. Add the agent's own dependencies with `uv add`.

### 2. Run the agent from Python

Replace `main.py` with this version. It adds the highlighted lines: `import asyncio` and a `main()` function that sends one message and prints the answer:

```python title="main.py" {1,20-26}
import asyncio

from mistralai import agents

@agents.tool
async def get_weather(city: str) -> dict[str, str]:
    """Weather for a city."""
    return {"weather": f"sunny in {city}"}

agent = agents.Agent(
    model="mistral-large-latest",
    name="hello-agent",
    instructions="You are a friendly agent. Tell us the weather in a city.",
    tools=[get_weather],
)

async def main() -> None:
    result = await agent.run("What's the weather in Paris?")
    print(result.text)

if __name__ == "__main__":
    asyncio.run(main())
```

Run it. `--env-file .env` reads the key that `mistral agents init` wrote:

```bash
uv run --env-file .env python main.py
```

Output:

```txt
The weather in **Paris** is currently **sunny** ☀️ — a beautiful day to be out and about!
```

[`agent.run`](/studio/agents/reference/agent#agent-run) starts a session, sends the message, and returns the turn's result when the agent has answered. The model called `get_weather`, then wrote the answer from its result. To keep working with the agent across messages, see [Sessions](/studio/agents/learn/sessions).

### 3. Chat with the agent

`mistral agents chat` loads the same `main.py` and opens a chat in your terminal. It reads your key from `MISTRAL_API_KEY` in your shell, the project's `.env`, or `mistral login --api-key`.

```bash
mistral agents chat
```

Output:

```txt
Talking to the agent in this process (session 558d56e6-ec26-438f-af55-45e3b70e9df8). Ctrl+D or /exit to quit.
> Tell me about the weather in Paris
→ get_weather {"city": "Paris"}
← get_weather done
Here's the current weather in **Paris**: ☀️ **Sunny!**

It's a bright, sunny day in the City of Light — perfect weather for a stroll along the Seine or sitting at a café terrace. Enjoy! 🇫🇷
```

The answer streams as the model writes it, and each tool call shows as it runs. The chat keeps every message, so the agent remembers your earlier messages. Ctrl+C interrupts a turn; Ctrl+D or `/exit` ends the chat. To send one message and exit, pass `-m`.

### 4. Add a tool

A tool is a Python function, sync or async, with the [`@agents.tool`](/studio/agents/reference/tools#agents-tool) decorator. Add a forecast tool to `main.py`, above the agent, and add it to the agent's `tools`. Keep `get_weather` and `main()`:

```python title="main.py (part)"
@agents.tool
async def get_forecast(city: str, days: int) -> list[str]:
    """Weather forecast for a city, one line per day."""
    return [f"day {day}: rain in {city}" for day in range(1, days + 1)]

agent = agents.Agent(
    model="mistral-large-latest",
    name="hello-agent",
    instructions="You are a friendly agent. Tell us the weather in a city.",
    tools=[get_weather, get_forecast],
)
```

Ask a question that needs the new tool:

```bash
mistral agents chat -m "Will it rain in Paris in the next 3 days?"
```

Output:

```txt
→ get_forecast {"city": "Paris", "days": 3}
← get_forecast done
Yes — according to the forecast, **it will rain in Paris on all of the next 3 days**:

- **Day 1:** Rain 🌧️
- **Day 2:** Rain 🌧️
- **Day 3:** Rain 🌧️

Looks like a wet stretch ahead — don't forget your umbrella! ☔
```

The model filled both parameters from the question, `days` as an integer. Edit `main.py` and chat again: this is the fastest loop while you write the agent.

### Manual installation

In addition to [Before you start](#before-you-start), you need Python 3.12, 3.13 or 3.14, the standard build (not the free-threaded 3.14t). The package name is `mistralai-agents`.

Create a project, add the SDK, and set your key:

```bash
uv init --python 3.12 my_agent && cd my_agent
uv add "mistralai-agents>=1.2.1,<1.3"
export MISTRAL_API_KEY="<your-key>"
```

To check that it works, print the SDK's version:

```bash
mistral agents --version
```

Output, where the patch version can differ:

```txt
mistralai-agents 1.2.1
```

`mistral agents --help` lists the SDK's commands.

An agent needs an [environment](/studio/agents/learn/environment) to run shell commands and edit files. How you install sandbox support depends on how you created the project:

- With `mistral agents init`, the project already includes the `bashkit` and `cloud` extras.
- With a manual installation, add the extra for your sandbox. For the [Mistral sandbox](/studio/agents/learn/environment/mistral-sandbox#requirements), run `uv add "mistralai-agents[cloud]>=1.2.1,<1.3"`.

In either case, the identity that creates a Mistral sandbox needs the `cloud_user` workspace role. The console lists it as **Mistral Cloud User**.

### Next: deploy your agent

[Deploy your agent](/studio/agents/getting-started/deploy-it) deploys the same project with Studio (Mistral-managed), using `mistral agents deploy`, and calls it from your app by name.

The agent can also run elsewhere, with the same `main.py`:

- **On your own servers**, for example when its tools must run inside your network: [Self-hosted: `mistral agents serve`](/studio/agents/learn/where-it-runs/serve).
- **Each mode side by side**: [Run modes](/studio/agents/learn/where-it-runs).

To go further:

- **Step through a turn**: `agent.run` returns where the turn stopped, with its answer or the approval it waits for. When a tool call waits for an approval, [Step through a session](/studio/agents/learn/runs/run-stepper) answers it and lets the turn continue.
- **Watch and steer a turn**: [Build a session app](/studio/agents/learn/runs/channel#steer-a-turn-while-you-follow-it) shows the turn's events as they come while you send the agent messages.
- **See what happened**: `mistral agents chat` prints each tool call, its arguments, and whether it succeeded, as the turn runs. Once the agent is deployed, each turn is also a trace in Mistral Studio, with one span per model call and tool call.
- **See a finished project**: the [Telegram weather bot](/studio/agents/examples/telegram-weather-bot) puts a chat interface in front of the same kind of agent.
- **Give the agent more to work with**: [Tools](/studio/agents/learn/agent/tools), [Environment](/studio/agents/learn/environment) and [Connectors and MCP](/studio/agents/learn/agent/connectors).
- **Understand the agent**: [What an agent is](/studio/agents/learn/agent).
