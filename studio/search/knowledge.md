# Knowledge

Source: /studio/search/knowledge

> Build knowledge bases of cited, current facts from your connected sources, so people and agents start from what your team already knows.

A knowledge base captures what you, your team or your organization knows, built from the sources you pick. You name the topics that matter, such as an on-call runbook, a customer account, a project, or who is working on what, and describe what belongs in each. A built-in knowledge agent reads your connected sources and writes one page per topic. Every fact cites the source it came from, so people and agents can check it.

It is read-only on your connected sources: the agent can't send, post or edit anything in your tools. The knowledge base stays current on its own, and agents start from it instead of searching from scratch. It plugs natively into Vibe Work, and any MCP client can use it.

> **Note:**
>
> Knowledge is in public preview.

### Knowledge bases and Agentic Search

Agentic Search goes to the sources at query time. A knowledge base is precomputed, cited facts over the same sources, kept current.

| | Agentic Search | Knowledge base |
|---|---|---|
| Reads your sources | When a question is asked | Ahead of time, on a schedule or on demand |
| Gives the agent | Search results to sift through | Pages of cited facts, organized by topic |
| Reach for it for | New questions | Context people and agents need every day |

### How it works

1. **You define it.** Give the knowledge base a name, pick its sources, and add topics, each with instructions that say what belongs in it.
2. **The knowledge agent writes it.** It reads your sources, read-only, and writes one page per topic, under a root `KNOWLEDGE.md` that leads to them. Each fact links to where it came from, for example "The team owns the ingestion pipeline and its on-call rota." with a link to the Notion page that says so.
3. **It stays current.** It refreshes on a schedule you set, or whenever you run it. Each refresh writes every topic as a draft, and a draft is checked before it publishes, so readers never see a half-written page. If one topic fails, it keeps its last good page while the others update.
4. **People and agents read it.** Browse it in Studio, share it with your workspace, publish it to Vibe Work, or read it from any MCP client.

### Key concepts

| Concept | What it is |
|---|---|
| Knowledge base | A named set of pages built from your sources, owned by the user who created it. |
| Topic | One subject the knowledge base covers, with instructions that tell the agent what belongs in it. Each topic has its own page. |
| Source | A connector the knowledge base reads from, such as Notion or Slack. The knowledge agent only reads it. |
| Knowledge agent | The built-in agent that reads your sources and writes the pages. |
| Run | One refresh of the pages from the sources, on a schedule or on demand. Each knowledge base shows when it was last refreshed. |

### Sources

A knowledge base reads from 9+ connectors: Slack, GitHub, Google Mail, Drive and BigQuery (metadata only), Outlook, SharePoint, Linear, Notion and more.

Connect them from [Connectors](https://console.mistral.ai/connectors) in Studio, or right from the form when you create a knowledge base. The agent reads each source with its owner's connections, so a knowledge base covers what its owner can see.

### Read-only guardrails

The knowledge agent never writes to your sources. Hard guardrails enforce this on every run, outside the model, so no prompt or source content can lift them:

- **Read tools only.** Every connector call is checked against an allowlist of read tools before it runs. Everything else is blocked, including sending mail, posting messages, editing pages and merging pull requests.
- **BigQuery metadata only.** Only dataset and table metadata is read, such as descriptions and schemas: no queries, read-only SQL included, and no table data.
- **No Slack DM citations.** Facts are never cited to Slack direct messages.

Readers get it read-only too: anyone it is shared with and Vibe Work can read a knowledge base, and only its owner can change it.

### Build a knowledge base in Studio

Open [Knowledge](https://console.mistral.ai/knowledge), under **Context** in the Studio sidebar, and click **New knowledge base**.

1. **Name** it, in lowercase letters, numbers, hyphens and underscores, for example `platform-team`.
2. **Pick its sources.** Connect any that aren't connected yet, right from the form.
3. **Add topics.** Give each topic a name, such as `release-process`, and instructions, such as "How we plan, cut and ship releases, and who owns each step."
4. **Set a schedule**, daily or weekly at a time you pick, or leave it off to run on demand.
5. Check **Run now** to build it as soon as it's created, then click **Create**.

#### Run and manage it

- **Run now** rebuilds every topic from its sources, and **Cancel run** stops a run in progress.
- While a run is in progress, the knowledge base's page shows live progress: sources being discovered, topics done, topics being linked, and the agent's live sessions.
- After a run that didn't finish, **Resume** reruns only what it didn't complete.
- **Edit** changes its sources, topics and schedule. **Delete** removes the knowledge base, its pages and its schedule. Only the owner can edit or delete it.

#### Browse it

Open a knowledge base to read one page per topic under **Topics**. Every fact cites its source, so you can check any line. Pages are rebuilt from your sources on each run and aren't yet editable by hand: to change what a page covers, edit its topic instructions or sources.

### Sharing and access

A knowledge base is private to its owner until you share it. Click **Share** on its page to share it with your workspace, read-only: readers can find and browse it, and only the owner can change, run or delete it. Unshare it to make it private again.

Two knowledge bases shared with the same workspace can't have the same name.

> **Note:**
>
> During the preview, runs read sources using the owner's connections, so choose sources and topics with what readers should see in mind. Service accounts, coming soon, will let shared knowledge bases run under credentials your organization controls instead.

### Use it in Vibe Work

On the knowledge base's page, the owner clicks **Publish to Vibe**. Vibe Work then lists it in [Knowledge](/vibe/work/web/knowledge) for everyone who can read it, marked read-only, next to their own knowledge, and follows each later refresh (publish once). Vibe reads it as files, starting from `KNOWLEDGE.md` and moving to the topic pages it needs, alongside its own tools, so it answers from your knowledge base in chats.

**Open in Vibe** takes you to it. **Unpublish from Vibe** removes it from everyone's Vibe Work, and keeps its pages and shares.

### Use it from any MCP client

Connect any client to the [Mistral MCP server](/resources/mcp), such as the Vibe Code CLI, Claude Code, Codex or your own agent, and manage knowledge bases in plain language. Ask your client for its tool list (`tools/list`) to see the tools available to your key; the Knowledge capability exposes:

| Tool | What it does |
|---|---|
| `create_knowledge_base` | Creates a knowledge base that the agent fills from your connected sources: one page per topic, following each topic's instructions. Takes a name, an optional description, topics, the connectors to read, and an optional schedule that refreshes it on a timer: a five-field cron expression with a timezone, at most daily. Creating a knowledge base doesn't run it. |
| `list_knowledge_bases` | Lists your knowledge bases, with their topics and when each was last refreshed. Results are paginated with a cursor. |
| `get_knowledge_base` | Returns one knowledge base's topics, connectors, schedule, run state, when it was last refreshed, and whether it is published to Vibe Work. |
| `update_knowledge_base` | Replaces a knowledge base's topics or connectors, or changes or removes its schedule, keeping its content and shares. |
| `run_knowledge_base` | Runs the agent now: it reads the connectors, read-only, as the owner and rewrites each topic's page. Returns as soon as the run starts. After a run that failed partway, `resume` reruns only the topics that didn't complete. |
| `cancel_knowledge_base_run` | Stops a run in progress; topics already published stay, and `run_knowledge_base` with `resume` reruns the rest. |
| `read_knowledge_base` | Reads the content: the root `KNOWLEDGE.md` and every file path, or one file by its path. |
| `share_knowledge_base` | Shares the knowledge base read-only with the whole workspace. |
| `unshare_knowledge_base` | Makes the knowledge base private again. |
| `publish_knowledge_base` | Lists the knowledge base, read-only, in the Vibe Work of everyone who can read it; Work follows each later refresh, so publish once. |
| `unpublish_knowledge_base` | Removes the knowledge base from the Vibe Work of everyone who can read it, keeping its content and shares. |
| `list_knowledge_base_shares` | Says whether the knowledge base is private or shared with the workspace, and at which level. |
| `delete_knowledge_base` | Permanently deletes the knowledge base and its content, after asking you to confirm. |

A typical flow:

1. **Create.** "Create a knowledge base for the platform team, with topics for people, projects and a glossary, from Notion, Slack and GitHub, refreshed every weekday." The client calls `create_knowledge_base`.
2. **Run.** "Run the platform team knowledge base." The client calls `run_knowledge_base`.
3. **Follow the run.** The client calls `get_knowledge_base` until its state is no longer `running`.
4. **Read.** "What does the platform team knowledge base say about the Q4 roadmap?" The client calls `read_knowledge_base`.
5. **Share or publish.** "Share it with the workspace." The client calls `share_knowledge_base`. "Publish it to Vibe." The client calls `publish_knowledge_base` (or [publish it from Studio](#use-it-in-vibe-work)).

### Cost

Runs use model inference to read your sources and write the pages, so cost grows with how much your sources hold, how many topics you have and how often it runs.

### Next steps

- [Connect your sources](/studio/connectors) in Studio.
- [Connect a client to the Mistral MCP server](/resources/mcp).
- [Agentic Search](/studio/search/agentic-search): let agents search, open and navigate your documents at query time.
