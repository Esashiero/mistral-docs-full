# Your first Vibe Work task

Source: /vibe/work/web

> Turn meeting notes into a one-page brief in Vibe Work, check the decisions against the source, and revise the draft in Canvas.

Turn a set of meeting notes into a one-page brief your team can use. You'll give Vibe Work a document, ask it to extract decisions and action items, and check the draft against the notes. You'll need a Mistral account and a PDF, Word document, or text file that you're allowed to upload. The free plan is enough for this task; you don't need to connect an app or create a Skill.

### Open Work

1. Open [Vibe › Work](https://chat.mistral.ai/work).
2. If the sidebar is closed, use the drawer icon or press `Cmd+Shift+B` on macOS or `Ctrl+Shift+B` on Windows and Linux.
3. Start a task in **Work**. Vibe remembers your last mode, so if it opened in **Code**, select **Work** in the sidebar's mode selector first.

If your task involves a codebase rather than a document, see [Choose Work or Code](/vibe/choose-chat-work-code).

### Give Work the right context

Drag your meeting notes into the chat, or choose **+ → Upload Files**. Pick notes that record at least one decision and next step. They don't need to name an owner or a deadline: part of the task is to spot what's missing.

For this brief, the uploaded file is the only source. If your notes live in a connected app or Library instead, see [Choose sources for a task](/vibe/work/web/context).

### Start a task

Ask for the outcome, name the source and audience, and specify the format and constraints. Replace `meeting-notes.pdf` with your filename:

```text
Turn meeting-notes.pdf into a one-page brief for my team. Use only that file.
Summarize the meeting, list confirmed decisions, and put action items, owners,
and deadlines in a table. List open questions separately.
Cite the page or section for each decision and action item. If an owner or
deadline is missing, write "Not specified". Keep the brief under 500 words.
Create a draft only. Don't send or share it.
```

### Follow the todos and progress

For a longer task, Work may show a list of todos on the right. A short task may go straight to the draft. Check that Work reads your file rather than searching elsewhere. If it asks which meeting you meant, name the file. If it asks to send a message, decline: drafting this brief doesn't require sending it.

[Follow and inspect work](/vibe/work/web/follow-work) explains how to inspect a tool call, answer an approval request, or stop and redirect a task.

### Review the result before using it

Open the notes beside the draft. Pick a decision and follow its reference: did the team agree to it, or did someone only propose it? Check the other decisions, owners, and deadlines the same way. If a date is missing from the notes, the table should say **Not specified**.

Ask for a correction in the same chat, for example: *“Move the proposed launch date to open questions. Keep the action table and its references.”* Once the facts match, ask Work to open the brief in Canvas to edit or copy it. If you export it, open the file and check the table and references before sharing. See [Review and use the result](/vibe/work/web/review-result) for delivery options.

### Make repeated work easier

For another meeting, you can [save the briefing method as a Skill or keep the team's sources in a Project](/vibe/work/web/reuse). If you need a brief at a regular time, [compare Workflows and scheduled tasks](/vibe/work/web/automation) after testing the prompt.

> **Note:**
>
> Coming from legacy Chat? Set the **fast/think toggle** to **fast** for a quick conversation. For reusable guidance like [Agents](/vibe/chat-legacy/agents) or for Deep Research, see [Skills](/vibe/work/web/skills). [Knowledge](/vibe/work/web/knowledge) is the successor to [Memories](/vibe/chat-legacy/memories). For data analysis on paid plans, use [Code Interpreter](/vibe/work/web/code-interpreter).
