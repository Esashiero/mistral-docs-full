# Automate recurring tasks

Source: /vibe/work/web/automation

> Compare Skills, published Workflows, and scheduled prompts, and check permissions before a task runs unattended.

Start by running the task manually and [checking the result against its sources](/vibe/work/web/review-result). Then decide what should repeat: the instructions, a process your team has built, or the time Work starts.

| If you need… | Choose | How it starts |
| --- | --- | --- |
| The same method for different inputs | A [Skill](/vibe/work/web/skills) | Work uses the guidance when the request matches, or you select it. A Skill alone doesn't start a task. |
| A process a developer has published to your workspace | A [Workflow](/vibe/work/web/workflows) | Select **+ → Workflows**, pick the Workflow, then send the prompt. Look for its name and result in the chat. If it's missing, check that it's published to your workspace. |
| A prompt to run at a particular time, once or repeatedly | A [scheduled task](/vibe/work/web/scheduled-tasks) | Ask Work to schedule the prompt and confirm the proposed time. Scheduled tasks are in Public Preview in Work, are time-based rather than event-based, and have plan-dependent limits. |

### Test a scheduled brief

1. Choose a source that will contain the **next** meeting's notes, such as a connected team folder. Confirm that Work can read it. Scheduling a prompt that names only last week's upload won't give it fresh notes.
2. Test a draft-only prompt: *“Use the latest meeting notes in the team folder to draft a brief. Give the meeting date, cite the notes, and flag missing owners. Don't send it.”* Check that the folder, date, and cited passage are right. If the lookup paused for approval, an unattended run needs permission for that read function, not permission to send or edit anything.
3. In the same chat, ask Work to run the prompt every Monday at 9 a.m. Check the proposed schedule before confirming it.
4. Open the result marked with an unread dot in the sidebar. Check its sources as you would for a manual run. From **Scheduled**, you can [edit the prompt or pause future runs](/vibe/work/web/scheduled-tasks#managing-your-schedules) if the source or timing is wrong.

### Keep delivery separate from scheduling

A schedule isn't permission to send an email or change a shared file. Keep the task read-only when all you need is a brief. An unattended write needs the relevant Connector function pre-authorized to finish without you. Review the destination and [per-function Connector permissions](/vibe/work/web/safety-and-approvals#per-function-connector-permissions) before allowing it. If you want to check each brief before it reaches anyone else, leave sending as a separate, manual step.
