# Present, export, and share

Source: /vibe/work/web/slides/present-export-share

> Present a deck full screen, download it as PowerPoint or PDF, open it in Google Slides, or share a view-only link.

> **Note:**
>
> Slides are available on paid plans only.

When your presentation is ready, you can present it full screen from Canvas, download it as a PowerPoint or PDF file, open it in Google Slides, or share a view-only link. The size limits for presentations are listed at the end.

To create or edit a presentation, see [Slides](/vibe/work/web/slides) and [Edit slides](/vibe/work/web/slides/edit-slides).

### Present the deck

To present, click `Present` (the play icon) in the editor toolbar. The deck opens full screen in presentation mode, starting from the first slide.

Use the following keys to move through the deck:

| Action | Keys |
|--------|------|
| Next slide | `Right arrow`, `Down arrow`, `Space`, `Page Down`, or click |
| Previous slide | `Left arrow`, `Up arrow`, or `Page Up` |
| First slide | `Home` |
| Last slide | `End` |
| Leave presentation mode | `Escape` |

To work on the deck on a larger screen without presenting it, use `Fullscreen` in the Canvas toolbar instead.

### Download as PowerPoint or PDF

To download the presentation:

1. Click the download icon (`Export as`) in the Canvas toolbar.
2. Select a format:
   - `PowerPoint`: a `.pptx` file that opens in PowerPoint, Keynote, Google Slides, or any compatible application. It keeps native text, shapes, tables, and charts that you can edit.
   - `PDF`: a fixed copy of the slides to read or print.

Slides downloads don't carry Content Credentials. Your browser builds the PDF, so it doesn't pass through Vibe's signing. PowerPoint files don't carry them either, because the C2PA library that Vibe uses doesn't support this format yet. See [Content Credentials in Vibe](/vibe/work/web/content-credentials).

### Open in Google Slides

To continue working in Google Slides:

1. Click `Open in Google Slides` in the Canvas toolbar.
2. If Google Drive isn't connected, click `Connect` and sign in to your Google account.
3. When the `Google Slides file created` message appears, click `Open`.

Work saves a copy of the presentation to your Google Drive, which you then open in Google Slides. Changes you make in Google Slides don't sync back to the Canvas version.

### Share a link

To share the presentation as a view-only link:

1. Click `Share` in the Canvas toolbar.
2. Turn on `Link accessible to organization members`.
3. Click `Copy link`.

Any organization member with the link can view the presentation. Your chat messages aren't shared.

If your organization allows public sharing, the option reads `Link accessible to anyone` instead, and you can also share the link by email or on social networks. Admins control this with the `Allow public sharing of chats content` setting in [Admin Panel › Vibe › Preferences](https://admin.mistral.ai/vibe/preferences).

If you edit the deck after sharing it, the link still shows the earlier version. To share your latest changes, open the `Share` dialog and click `Update link`.

To stop sharing, open the `Share` dialog and turn off the link toggle.

### Use presentations on mobile

On mobile, you can't open the slide editor. Download the PowerPoint file to view or share it.

### Limits

| Limit | Value |
|-------|-------|
| Slides per presentation | Up to 100 |
| Image inserted in the editor | Up to 20 MB, in PNG, JPEG, GIF, or WebP format |
| Presentation you can view and edit | Up to 50 MB. Larger presentations are download-only. |

When a presentation is over a limit, the Canvas shows one of these messages:

- `This presentation is too large to edit. You can still view and download it.`
- `Presentation too large to preview. Download it to open it.`
- `This image would make the presentation too large to edit. Remove some images or use a smaller one.`
