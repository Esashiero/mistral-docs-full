# Platform overview

Source: /getting-started/platform-overview

> Three products to use Mistral AI: Vibe for daily work and coding, Studio for the API and Playground, Admin for organization-level control.

Mistral AI has three products. Pick the one that matches what you want to do.

- **Vibe**: the unified agent for productivity and coding. Chat with it on the web or mobile, or run it in your terminal and editor.
- **Studio**: the developer console and Mistral API. Generate keys, prototype in the Playground, build durable workflows, and call text, audio, and OCR models from a single SDK.
- **Admin**: the control plane for organization setup, billing, SSO, workspaces, and access policies.

> **Tip:**
>
> For a side-by-side feature and plan comparison across products, see the [pricing page](https://mistral.ai/pricing).

### Vibe

Vibe is Mistral's unified agent. It runs in two modes, each shaped for a different kind of task:

- **Work**: the unified experience in the Vibe web, mobile, and desktop apps. Ask a quick question or describe an outcome; Work picks the tools, runs the steps, and shows live todos. A **fast/think toggle** switches between quick conversational responses and deeper, agentic workflows. Use Work for conversations, research, document analysis, data exploration, and scheduled tasks.
- **Code**: developer mode as a CLI, a VS Code extension, the Vibe Desktop app for macOS and Windows, or remote Vibe Code Web sessions. Vibe Code reads your files, edits code, runs commands, and opens pull requests under your supervision.

The separate **Chat** tab is being removed progressively, starting with self-serve plans, so there's one surface and no more choosing between tabs; Enterprise organizations may still see it during a six-month migration window. See the [Vibe overview](/vibe) for details.

Open Vibe Work

### Studio

Studio is the developer console. Generate API keys, test prompts in the Playground, build and deploy agents, run evaluations, and monitor usage. Everything you need to ship AI applications on the Mistral API.

Open Studio

### Admin

Admin is the control plane for IT, security, and finance teams. Manage your organization's account, members, roles, Workspaces, billing, SSO, and security policies.

Open Admin

### Common questions

**What's the difference between Vibe and Studio?**

Vibe is the end-user product. You use it to get things done, in the chat UI, in your editor, or in your terminal. Studio is the developer console. You use it to generate API keys, test prompts, run evaluations, and ship applications built on the Mistral API. Most organizations use both: knowledge workers in Vibe, developers in Studio.

**What's the difference between Vibe Work and Vibe Code?**

Vibe Work runs in the Vibe web, mobile, and desktop apps with a chat interface. Use it for productivity tasks: research, document analysis, scheduled tasks, Connectors, Skills, Projects.

Vibe Code runs as a CLI, a VS Code extension, in the Vibe Desktop app, or as a remote web session. Use it for tasks that depend on a codebase: reading files, editing code, running commands, opening pull requests.

Both are modes of the same agent. See [Choose Work or Code](/vibe/choose-chat-work-code) for a side-by-side comparison.

**I was using Le Chat. What changes for me?**

Le Chat is now Vibe. Your account, plan, history, and settings carry over, and [chat.mistral.ai](https://chat.mistral.ai) remains the entry point. The separate Chat tab is being removed progressively, starting with self-serve plans: quick conversations now happen in **Work**, the unified experience, with a **fast/think toggle** to switch between quick responses and deeper agentic workflows — one surface for everything, and no more guessing which tab a task belongs to. If you relied on Agents, use [Skills](/vibe/work/web/skills) instead — invoke them with `@`. Enterprise organizations may still see the Chat tab during a six-month migration window. See the [Vibe overview](/vibe) for details.

**Who should have the Billing role?**

Only the person responsible for financial operations, typically a finance team member or office manager. The Billing role grants access to subscriptions, invoices, and payment methods without exposing organization settings or user management. Most team members should be Admins or Members.

**Are Chat agents and Vibe Work Skills the same thing?**

[Chat Agents](/vibe/chat-legacy/agents) were the legacy equivalent of [Skills](/vibe/work/web/skills): reusable methods you package once and apply across tasks. For anything you did with Agents, use Skills — invoke them with `@` in the unified experience. The legacy Chat tab remains available only to some Enterprise organizations during the six-month migration window.
