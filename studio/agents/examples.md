# Examples

Source: /studio/agents/examples

> Complete programs you can run and adapt, and cookbooks of smaller patterns. Start with Mini Vibe, the QA swarm and the suspicious payment review.

Examples are complete programs that do a real job: run them as they are, then adapt them.
Cookbooks are shorter, each one pattern you can copy into your own program.

### Highlights

#### [Mini Vibe: a coding agent in your terminal and your browser](/studio/agents/examples/mini-vibe)

A minimal Mistral Vibe in about 350 lines. Type a task in your repository; the agent edits files,
runs read-only commands and asks before any other, and takes a line you type mid-run to change course. A browser tab
shows the same session and answers its approvals too.

![Mini Vibe in the browser: the agent's work streams in, and a command waits for approval with Allow and Deny buttons](/images/agents-sdk/mini-vibe-web-approval.png)

#### [QA swarm: 60 agents test jq 1.6 and check each other's bugs](/studio/agents/examples/swarm)

Sixty agents test jq 1.6, each in its own Docker sandbox, and talk only through a message board.
A second member tries to reproduce each bug a member finds, and a coordinator agent runs the rounds until
every part of jq is covered. In our 60-member run, the coordinator's report lists 217 findings that
a second member reproduced.

![The QA swarm's board during a run: the coordinator assigns the slices, then members post findings, highlighted in orange, and reproductions, in green](/images/agents-sdk/qa-swarm-board.webp)

#### [Suspicious payment review: an agent and an analyst](/studio/agents/examples/suspicious-payment-review)

A bank's monitoring flags a payment. An agent reads the alert, the account history, the KYC profile,
sanctions lists and adverse media on its own, then waits for an analyst before it opens a case file.
The analyst then asks follow-ups in the same session.

Output:

```txt
Waiting for an analyst: Allow tools.client.open_case?
  summary: EUR 9,800.00 transfer (2026-10-29) from account FR76 3000 4000 0312 3456 7890 143 (Mr Le Chonk, Lyon) to new beneficiary Northwind Trading FZE (AE07 0331 2345 6789 0123 456, UAE), reference 'INV 2210 consulting'. [...]
Review: Completed: [...]
✅ **Case file opened: `CASE-4711`** with the full evidence package (alert details, account history anomaly, KYC inconsistency, sanctions match, adverse media). [...]
Case files: ['CASE-4711']
```

### Examples

| Example                                                                                      | What it does                                                                                                                               |
| -------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| [Mini Vibe](/studio/agents/examples/mini-vibe)                                               | A coding agent in your terminal and a browser tab, with approvals and steering                                                             |
| [QA swarm](/studio/agents/examples/swarm)                                                    | 60 agents test jq 1.6 in Docker sandboxes, try to reproduce each other's bugs on one message board, and a coordinator decides when to stop |
| [Mission](/studio/agents/examples/mission)                                                   | A planner and its builder subagents build jq from its manual over milestones, each scored on jq's own tests                                |
| [Suspicious payment review](/studio/agents/examples/suspicious-payment-review)               | An agent reviews a monitoring alert and waits for an analyst before it opens a case file                                                   |
| [Majordome](/studio/agents/examples/majordome)                                               | A personal assistant on Telegram or in your terminal that checks your mail and calendar on its own, and writes only on your tap            |
| [PR reviewer as a GitHub Action](/studio/agents/examples/pr-reviewer)                        | A typed review on each pull request; the PR's tests run in a separate workflow, without secrets                                            |
| [Private repository cleanup agent](/studio/agents/examples/private-repository-cleanup-agent) | A coding agent that works in one private GitHub repository and opens a pull request                                                        |
| [Slack feedback triage bot](/studio/agents/examples/slack-feedback-triage-bot)               | A Slack thread kept as one session, with Linear through its MCP server                                                                     |
| [Telegram weather bot](/studio/agents/examples/telegram-weather-bot)                         | A deployed agent behind a Telegram bot                                                                                                     |
| [Used car finder](/studio/agents/examples/used-car-finder)                                   | One call per listing, structured output, and checks in code                                                                                |

### Cookbooks

| Cookbook | The pattern |
| --- | --- |
| [Validate structured output](/studio/agents/examples/cookbooks/structured-output-hook) | A hook that checks the final answer and makes the agent correct it |
| [Several clients on one session](/studio/agents/examples/cookbooks/several-clients) | Live views of one session that race to answer one approval |
| [One approval policy for every subagent](/studio/agents/examples/cookbooks/subagent-approvals) | A policy on the lead's session that answers for its subagents |
| [Private data guard](/studio/agents/examples/cookbooks/private-data-guard) | A stateful hook that refuses web search once the agent reads private data |
| [One shared key for a connector](/studio/agents/examples/cookbooks/deployment-identity-agent) | A connector that uses one API key stored for the workspace |
| [Stop and answer a turn by id](/studio/agents/examples/cookbooks/answer-by-id) | A dependency upgrade in a notebook: a stopped wait, the same turn back from a re-run cell, and the edit approved from another kernel with only its ids |
| [Slack bot: one session per thread](/studio/agents/examples/cookbooks/slack-bot) | A bot that binds each thread's session by id and resumes from a stored cursor after a restart |
| [Stop an agent that repeats itself](/studio/agents/examples/cookbooks/loop-breaker) | A stateful hook that blocks a tool after two calls in a turn, and ends the turn if the model keeps calling it |
| [Live progress](/studio/agents/examples/cookbooks/live-progress) | A hook that pushes each finished step to a progress bar in your app |
| [Issue triage swarm](/studio/agents/examples/cookbooks/issue-triage-swarm) | 300 agents, one per open issue, summarize their issues on one message board and flag the duplicates |
| [Meter tool calls with a credit budget](/studio/agents/examples/cookbooks/usage-metering) | Hooks that charge each tool call in your own credits and refuse it once the session's budget, or the last hour's, is spent |

### Run an example

Each example is a program you can run as it is. Install the SDK once, then follow the **Run** line
at the top of each page.

You need:

- The Agents SDK, installed as the [Quickstart](/studio/agents/getting-started/quickstart#manual-installation) explains.
- A Mistral API key in `MISTRAL_API_KEY`:

```bash
export MISTRAL_API_KEY=...
```

A one-file example, such as the [several clients](/studio/agents/examples/cookbooks/several-clients) cookbook, shows
its whole program on its page. The **Run** line names the program's file. Copy the code blocks titled
with that name into it, in order, then run it:

```bash
python several_clients.py
```

The test on a page runs with a scripted model, so it needs no API key. Put it in a file beside the
program, and run it with `pytest` and `pytest-asyncio` installed:

```bash
pytest -o asyncio_mode=auto test_several_clients.py
```

A project example, such as Mini Vibe or the Slack feedback triage bot, has several files and its own
`pyproject.toml`. Its page lists the files and gives the commands to run it, from the folder its
**Run** line names.
