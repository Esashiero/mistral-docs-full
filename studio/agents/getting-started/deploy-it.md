# Deploy your agent

Source: /studio/agents/getting-started/deploy-it

> Deploy the Quickstart's agent, Mistral-managed with mistral agents deploy, chat with it, and call it from your app.

`mistral agents deploy` deploys the [Quickstart](/studio/agents/getting-started/quickstart)'s project with Studio (Mistral-managed), so you keep nothing running. Mistral stores each session, and any program with your API key calls the agent by name.

### Before you start

- The `hello-agent` project from the [Quickstart](/studio/agents/getting-started/quickstart).
- A GitHub repository for the project, and the GitHub connector connected on your account in [Mistral Studio](https://console.mistral.ai/build/connectors). A private or internal repository must also be readable by the GitHub account you connected, and visible to the connector's GitHub App: the app is installed on the repository's owner, with the repository in its **Repository access** list. See [Reviewing and modifying installed GitHub Apps](https://docs.github.com/en/apps/using-github-apps/reviewing-and-modifying-installed-github-apps). `mistral agents deploy` builds the commit you pushed, not your working copy.
- A key whose user has a workspace role with Workflows access, such as Developer or Workspace Contributor. A workspace admin assigns it in the [admin console](https://admin.mistral.ai): **Organization** > **Workspaces** > your workspace > **Members**. See [Mistral-managed: `mistral agents deploy`](/studio/agents/learn/where-it-runs/deploy).

### 1. Push the project

Commit your changes from the Quickstart and push the project:

```bash
git add --all && git commit -m "Add get_forecast"
git remote add origin <repository-url>
git push -u origin HEAD
```

These commands assume `mistral agents init` created the repository. If it did not:

- You answered no, passed `--no-git`, or git was missing: run `git init` first. The commit then takes every file, `uv.lock` included.
- The project is inside a repository you already have, such as a monorepo: commit and push there, and skip `git remote add`.

The `Next steps` box at the end of the `mistral agents init` output lists the git commands for your case.

### 2. Deploy the agent

```bash
mistral agents deploy
```

A deploy builds the `Dockerfile` that `mistral agents init` wrote. It uses the `name=` of your `Agent`, `hello-agent`. `--name` overrides it. The name is unique per workspace, so a later deploy of the same name [replaces the agent](/studio/agents/learn/where-it-runs/agent-lifecycle#update-a-deployed-agent). The deploy waits until the agent runs, then prints `Agent hello-agent is live after` and the time it took, and under `Try the agent:`, a link to chat with it and one to the Session API docs.

`mistral agents deploy` deploys the pushed commit, so commit and push your changes first: it refuses unpushed commits or a branch with no upstream. Changes you did not commit do not reach the deployment: the deploy names them in a warning and deploys the commit without them. To build another Dockerfile, see [Bring your own Dockerfile](/studio/agents/learn/where-it-runs/deploy#bring-your-own-dockerfile).

### 3. Chat with the deployed agent

Chat with the deployed agent by name. The session runs on Mistral, not in the `mistral agents chat` process:

```bash
mistral agents chat hello-agent
```

Read the deployed agent's logs with `mistral agents logs`; `--follow` keeps printing new lines:

```bash
mistral agents logs hello-agent --follow
```

`mistral agents list` shows the agents of your workspace and whether each one is running. See [Agent lifecycle](/studio/agents/learn/where-it-runs/agent-lifecycle) for everything `mistral agents chat`, `mistral agents list` and `mistral agents logs` can do.

### 4. Call the deployed agent from your app

In your app, load the deployed agent by name with [`Agent.load_from`](/studio/agents/reference/agent#agent-load_from). The rest of the code stays the same. To try it, save it as `app.py` in the project folder:

```python title="app.py"
import asyncio

from mistralai import agents

async def main() -> None:
    agent = agents.Agent.load_from(agent_name="hello-agent")
    result = await agent.run("What's the weather in Lyon?")
    print(result.text)

if __name__ == "__main__":
    asyncio.run(main())
```

```bash
uv run --env-file .env python app.py
```

Output:

```txt
Here's the weather in **Lyon**:

**Right now:** ☀️ Sunny in Lyon

**5-day forecast:**
- Day 1: 🌧️ Rain
- Day 2: 🌧️ Rain
- Day 3: 🌧️ Rain
- Day 4: 🌧️ Rain
- Day 5: 🌧️ Rain

Looks like it's a beautiful sunny day today, but rain is expected to move in over the coming days — so enjoy the sunshine while it lasts! 🌤️
```

The turn runs on Mistral, not in your app. To let your app exit while a turn runs, start it with [`start_session`](/studio/agents/reference/agent#agent-start_session) and [`send_message`](/studio/agents/reference/session-and-turn#session-send_message) and keep the session and turn ids: your app reads the result later from the stored ids. See [Run in the background](/studio/agents/getting-started/feature-highlights#run-in-the-background) and [Open a session by its id](/studio/agents/learn/where-it-runs/session-lifecycle#open-a-session-by-its-id).

### Self-host it instead

`mistral agents serve` runs the same project on your own machine or servers, self-hosted, for example when the agent's tools must run inside your network. Mistral still stores the sessions:

```bash
mistral agents serve
```

The name `hello-agent` belongs to the agent you deployed: shut it down first with `mistral agents shutdown hello-agent`, or serve under another name with `mistral agents serve --name hello-agent-dev` and chat with `mistral agents chat hello-agent-dev`.

While it runs, `mistral agents chat hello-agent` and `Agent.load_from(agent_name="hello-agent")` reach it as they reach a deployed agent. See [Self-hosted: `mistral agents serve`](/studio/agents/learn/where-it-runs/serve).

### Next

- **Choose where it runs**: [Run modes](/studio/agents/learn/where-it-runs).
- **Pass secrets and trace the deployed agent**: [Mistral-managed: `mistral agents deploy`](/studio/agents/learn/where-it-runs/deploy).
- **Replace the agent, or shut it down**: [Agent lifecycle](/studio/agents/learn/where-it-runs/agent-lifecycle).
- **Answer its approvals, then let the turn continue**: [Step through a session](/studio/agents/learn/runs/run-stepper).
- **Watch its turns and steer them**: [Build a session app](/studio/agents/learn/runs/channel).
