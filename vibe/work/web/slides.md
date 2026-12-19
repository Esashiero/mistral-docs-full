# Slides

Source: /vibe/work/web/slides

> Create PowerPoint decks in Vibe Work from a prompt, your documents, or a template, then refine them and deliver them from Canvas.

> **Note:**
>
> Slides are available on paid plans only, in Vibe Work on the web and desktop apps, and in private cloud deployments. On mobile, you can download a presentation but not edit it.

Vibe Work creates and edits PowerPoint presentations (`.pptx`). You describe the deck in the chat, Work builds it, and the presentation opens in Canvas next to the chat. From there, you refine it with Work or by hand, then present, download, or share it.

The following sections walk through the life of a presentation, from the first draft to the file you send. For the editor tools, see [Edit slides](/vibe/work/web/slides/edit-slides). For presenting, downloading, and sharing, see [Present, export, and share](/vibe/work/web/slides/present-export-share).

### How a presentation comes together

Most presentations follow the same three steps:

1. **Start the deck**: ask Work to generate it from a prompt, your files, or a template, or upload an existing `.pptx`.
2. **Refine it**: ask Work for changes in the chat, leave comments on specific elements, and polish the details yourself in the slide editor.
3. **Deliver it**: present it full screen, download it as a PowerPoint or PDF file, open it in Google Slides, or share a link.

You can go back and forth between steps. For example, generate a first draft, fix a title by hand, ask Work to restructure two slides, then download the result.

### Step 1: Start the deck

#### Generate a deck from a prompt

Ask Work for a presentation in plain language. Give the topic, the audience, the goal, and the number of slides you want. The slide count includes the title slide unless you say otherwise.

Example prompts:

- *"Create a 10-slide deck presenting our Q3 results to the leadership team."*
- *"Build a 5-slide project kickoff deck with an agenda, a timeline, and a team slide."*
- *"Make a 6-slide pitch for a new onboarding program, with a closing slide that lists next steps."*

Work plans the deck, builds it, checks a preview of each slide, and tells you how many slides it created. If a missing detail would change the deck, such as the audience or the length, Work asks you before it starts.

The agent uses native PowerPoint elements, so you can edit the result in the editor or in PowerPoint. These elements include text, shapes, tables, charts, and diagrams such as flows, timelines, and architectures.

#### Generate a deck from your documents and data

To build the deck from your own content, upload files to the chat, such as PDF, Word, or Excel files. You can also point Work to sources from your [Connectors](/vibe/work/web/connectors) or [Libraries](/vibe/work/web/libraries).

- *"Turn the attached report into a 6-slide summary for the sales team."*
- *"Summarize the last quarter's product launches from our Google Drive into an 8-slide review."*

Work takes figures and facts from your sources. If your data can't support a figure you asked for, Work says so instead of estimating it.

To add images, upload them to the chat and ask Work to place them, for example *"Use the attached photos on the team slide."* Work uses only the PNG and JPEG images you upload. It doesn't search the web for images. If you explicitly ask for generated illustrations, Work can create them.

#### Generate a deck from a template

To keep your brand fonts, colors, and logo, base the deck on a PowerPoint template (`.pptx`). Use one of these sources:

- **Attach a template**: add the `.pptx` file to your message and ask Work to use it. For example, *"Use the attached template to create a 6-slide customer update."*
- **Use a template from a Library**: upload the template to one of your [Libraries](/vibe/work/web/libraries), then name it in your prompt. For example, *"Use the Q4 brand template from my Sales library to create a 6-slide customer update."* A template is a regular Library file, so anyone with access to the Library can use it.

Work builds the new slides from the layouts and placeholders of your template, so they inherit its fonts, colors, and positions. It removes the template's sample slides unless you ask to keep them.

You can also give Work a visual reference that isn't a template, such as a website, a screenshot, or a PDF. Work picks up its colors, fonts, and overall style, and tells you what it had to approximate, such as a font it doesn't have. For example: *"Create a 5-slide deck about our product in the style of `https://mistral.ai`."*

#### Import an existing presentation

To work on a deck you already have, upload the `.pptx` file to the chat and describe the changes you want:

- *"Update the figures on slides 4 and 5 with the attached Q4 numbers."*
- *"Translate this deck into French and keep the layout."*
- *"Replace the customer name with Contoso throughout the deck."*

Work changes only what you ask for. The other slides, layouts, fonts, images, and speaker notes stay the same. If a request is ambiguous, such as which of two titles to change, Work asks you to choose.

### Step 2: Refine the deck

The presentation opens in Canvas, with the slide editor and the `Pages` panel that lists your slides. Use the approach that fits the change.

| Change | Best approach |
|--------|---------------|
| Restructure the deck, rewrite content, add slides on a topic | Ask in the chat |
| Change specific elements on one or more slides | Comment on the elements |
| Fix a word, move a shape, change a color, reorder slides | Edit by hand |

#### Ask for changes in the chat

Describe the change in the chat. For example:

- *"Make slide 3 more visual."*
- *"Add a slide comparing our three pricing options after slide 5."*
- *"Shorten the text on every slide to three bullet points at most."*

Work edits only what you target and keeps your existing text. If it can't apply a change exactly, it tells you what it did instead.

#### Comment on slide elements

Comments let you point at the exact elements to change, then let Work handle them. To comment:

1. In the editor toolbar, click `Comment` (the speech bubble icon).
2. Click an element, or drag over several elements, to select what you want to comment on.
3. Type your instruction, for example *"Make this chart a bar chart"*.
4. Send the comment, or add it to a batch.

You have two ways to send comments:

- **Send one comment now**: click `Send comment` (the arrow button), or press `Cmd+Enter` on macOS or `Ctrl+Enter` on Windows and Linux. Work handles it right away.
- **Batch several comments**: press `Enter` or click `Add comment to batch` to keep the comment and move on to the next element. Your comments collect above the message box. Send your message to have Work handle all of them at once.

To edit or remove a comment before you send it, click it on the slide.

#### Edit by hand

For quick fixes, edit the slides directly. You can edit text and fonts, add text boxes, images, shapes, lines, and tables, change backgrounds, and add, duplicate, reorder, or delete slides. Your changes save automatically.

For every tool, see [Edit slides](/vibe/work/web/slides/edit-slides).

### Step 3: Deliver the deck

When the deck is ready, use the Canvas toolbar to:

- **Present** the deck full screen.
- **Download** it as a PowerPoint file (`.pptx`) that opens in PowerPoint, Keynote, or Google Slides, or as a PDF.
- **Open it in Google Slides** to continue there.
- **Share** a view-only link with your organization.

For the steps, see [Present, export, and share](/vibe/work/web/slides/present-export-share).

Treat generated decks as drafts. Before you present or share a deck, check figures, names, and dates against your sources.

### Tips for better decks

- **Give the essentials up front**: audience, goal, number of slides, and tone. Work asks fewer questions and the first draft is closer to what you need.
- **Bring your sources**: upload the data and documents the deck must use. Figures then come from your content, not from general knowledge.
- **Start from your template**: a `.pptx` template keeps your brand consistent without extra instructions. Store it in a Library to reuse it without uploading it again.
- **Iterate in small steps**: ask for one change at a time, or batch comments on specific elements, rather than rewriting the whole request.
