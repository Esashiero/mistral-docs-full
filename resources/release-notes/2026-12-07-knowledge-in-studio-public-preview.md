# Knowledge in Studio

Source: /resources/release-notes/2026-12-07-knowledge-in-studio-public-preview

> 2026-12-07 · What's new · Major release, Studio

*Public Preview · Mistral-Hosted*

Knowledge in Studio lets you build named knowledge bases of cited, up-to-date facts from your connected sources. Instead of searching from scratch on every question, people and agents start from precomputed topic pages that stay current on a schedule or on demand.

## Key capabilities

- **Topic-based pages with citations:** define the topics that matter (such as runbooks, projects, or accounts) and a built-in knowledge agent writes one page per topic under a root `KNOWLEDGE.md`, linking every fact back to its source.
- **9+ connected sources:** reads from Slack, GitHub, Gmail, Google Drive, BigQuery (metadata only), Outlook, SharePoint, Linear, Notion, and more.
- **Read-only guardrails:** enforced outside the model on every run — only allowlisted read tools can run, BigQuery reads metadata only, and Slack direct messages are never cited.
- **Safe refreshes:** refreshes write drafts and verify them before publishing; if one topic fails, it keeps its last good page while others update.
- **Workspace sharing and MCP access:** browse in Studio, share read-only with your workspace, publish to Vibe Work, or manage and query via the [Mistral MCP server](/resources/mcp).

## Get started

Create your first knowledge base in the [Knowledge documentation](/studio/search/knowledge).
