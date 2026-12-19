# Create a skill in Studio

Use <AppLink href="https://console.mistral.ai/build/skills" app="studio">Skills</AppLink> to package a reusable method, checklist, or procedure that an AI assistant can apply when a task matches.

A skill is different from a saved prompt. A prompt stores reusable text or instructions. A skill stores when to use a method, the method itself, and optional files such as examples, templates, or reference material.

By the end, you have a skill with a clear description, instructions, visibility settings, and a test plan.

**Time to complete:** ~10 minutes

## Prerequisites

- An active Studio account.
- A repeatable task you want to standardize. Good first candidates are review checklists, report formats, or domain-specific analysis steps.

## Step 1: Open Skills

1. Open <AppLink href="https://console.mistral.ai/build/skills" app="studio">Skills</AppLink> in Studio.
2. Click `New Skill`.

## Step 2: Define when the skill applies

Fill in the skill details. The description is the most important field because it determines when the assistant loads the skill.

| Field | Example |
|---|---|
| `Title` | `contract-risk-review` |
| `Description` | `Use when reviewing customer contracts for renewal, liability, or termination risk.` |

Write the description as a condition:

- **Vague**: *"Helps with contracts."*
- **Specific**: *"Use when reviewing customer contracts to identify renewal dates, termination clauses, liability caps, and missing approvals."*

## Step 3: Write the instructions

In the instructions field, write the procedure the skill follows:

> When given a customer contract:
> 1. Extract renewal date, notice period, termination rights, and liability cap.
> 2. Flag missing approvals or unusual commercial terms.
> 3. Return a summary table with **Risk**, **Evidence**, and **Recommended action**.
>
> Do not invent missing terms. Mark unknown values as `Not found`.

Keep the skill focused on one job. If you need several unrelated procedures, create separate skills with separate descriptions.

## Step 4: Add files

Attach files when the skill needs examples or reference material:

- A checklist in `checklist.md`.
- A preferred output template in `template.md`.
- A sample reviewed contract with comments.

Supporting files are subject to a file-count limit. If you need more material, split the method into smaller skills or use focused reference files that the instructions call out explicitly. For guidance, see [Structure large skills with progressive disclosure](https://agentskills.io/skill-creation/best-practices#structure-large-skills-with-progressive-disclosure).

## Step 5: Save the skill

1. Click `Create Skill`.
2. Open the saved skill from the `Skills` list.
3. Confirm the details page shows the title, description, instructions, attached files, and first version.

## Step 6: Choose visibility and Vibe availability

From the skill details page, control where the skill is available:

1. Click `Share`.
2. Choose whether to keep the skill private or share it with the entire workspace.
3. To use the skill in Vibe, click `Publish to Vibe`.

A private skill is visible only to you. Members of the workspace can find and use a workspace skill.

:::info
Sharing and Vibe availability are separate controls. `Share` controls who can use the skill in Studio, and `Publish to Vibe` makes the skill available in Vibe.
:::

## Step 7: Test the skill

1. Open the surface where you want to use the skill.
2. Run a realistic task that matches the description.
3. Compare the output with your expected format.

If you clicked `Publish to Vibe`, open Vibe Work and run the test there.

## Step 8: Create a new version

Create a new version when you want to change the skill without overwriting the version that assistants or workflows already use. Studio creates the new version after you save changes.

1. Open the skill from the `Skills` list.
2. Update the instructions or attached files.
3. Add version notes that explain what changed, such as `Adds liability cap checks` or `Updates the summary table format`.
4. Click `Save`.
5. Confirm the version history shows the new version.

Older versions stay available for review and rollback. Test the new version before you promote it. To promote a version with an alias, see [Versions and aliases](/studio/prompts-and-skills/versions-and-aliases).

## Verify

Your skill is ready if:

- It appears in the `Skills` list.
- The description explains exactly when the skill applies.
- The output follows the procedure, format, and constraints you wrote.
- Attached files are relevant and referenced by the instructions.
- Its visibility is correct: private to you or shared with the workspace.
- It is published to Vibe if you need to use it in Vibe Work.
- The version history shows your original version and the updated version.

## What's next

<UsefullLinkContainer>
  <LinkCard href="/studio/prompts-and-skills/create-a-prompt" title="Create a prompt in Studio" />
  <LinkCard href="/studio/agents/overview" title="Agents overview" />
  <LinkCard href="/vibe/work/web/skills" title="Skills in Vibe Work" />
</UsefullLinkContainer>
