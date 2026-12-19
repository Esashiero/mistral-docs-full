# Change report — mirror rebuilt against the 2026-12 export format

Generated 2026-12-19 by comparing the archived build
(commit `757aeed`, the last HTML-scraped mirror) with the rebuild from the
site's new `llms-full.txt`.

## Why everything changed

The site replaced its export. Before, `llms-full.txt` was 4.5 MB of 560 pages
and carried no `/api` reference. Now it is 11.3 MB, 834 pages, and every page
is emitted as:

```
# Page Title

Source: /relative/path

> one-line description

...body...

---
```

Consequences:

- every file gained a `Source:` line and a description blockquote, so no file
  is byte-identical to the old mirror;
- the 56 `/api` pages plus the `/api` index are now canonical markdown instead
  of Firecrawl HTML scrapes (the scraper is no longer needed);
- the three pages that previously needed scraping (`/resources/ambassadors`,
  `/studio/agents/learn/sessions/history-entries`,
  `/studio/search/search-toolkit/changelog`) are now in the export;
- release notes moved from `/resources/release-note/*` to
  `/resources/release-notes/*`; the old sitemap entries 404, the mirror follows
  the live paths.

## Totals

| | old (757aeed) | new |
|---|---|---|
| pages | 619 | 833 |
| markdown lines | 150157 | 228357 |
| unchanged content (ignoring the new header) | — | 2 |
| content changed | — | 516 |
| added | — | 315 |
| removed | — | 101 |

Coverage against the live sitemap: **833 of 833 mirrorable URLs**; 144 sitemap
entries are excluded by design (`/` landing page, `/robots`, 142
`/resources/cookbooks/**` notebook listings).

## Added

- resources: 143
- studio: 95
- inference: 23
- vibe: 17
- admin: 13
- models: 10
- api: 7
- getting-started: 5
- (root): 2

  - `admin/admin-api.md`
  - `admin/billing-usage.md`
  - `admin/billing-usage/limits.md`
  - `admin/billing-usage/studio-pricing.md`
  - `admin/identity-access.md`
  - `admin/identity-access/api-key-policy.md`
  - `admin/identity-access/scim.md`
  - `admin/monitor-comply.md`
  - `admin/monitor-comply/audit-logs.md`
  - `admin/monitor-comply/content-marking.md`
  - `admin/set-up-organization.md`
  - `admin/set-up-organization/sign-in-method.md`
  - `admin/workspaces.md`
  - `api.md`
  - `api/endpoint/agents.md`
  - `api/endpoint/audio/agents.md`
  - `api/endpoint/audio/sessions.md`
  - `api/endpoint/beta/billing.md`
  - `api/endpoint/beta/triggers.md`
  - `api/endpoint/beta/webhooks.md`
  - `api/endpoint/watermarking.md`
  - `getting-started.md`
  - `getting-started/quickstarts.md`
  - `getting-started/quickstarts/admin.md`
  - `getting-started/quickstarts/studio.md`
  - `getting-started/quickstarts/vibe-code.md`
  - `getting-started/quickstarts/vibe-work.md`
  - `inference/conversations.md`
  - `inference/conversations/advanced.md`
  - `inference/conversations/structured-output/json-mode.md`
  - `inference/deployment.md`
  - `inference/deployment/cloud-deployments.md`
  - `inference/deployment/cloud-deployments/amazon-bedrock.md`
  - `inference/deployment/cloud-deployments/azure.md`
  - `inference/deployment/cloud-deployments/ibm-watsonx.md`
  - `inference/deployment/cloud-deployments/outscale.md`
  - `inference/deployment/cloud-deployments/sfcortex.md`
  - `inference/deployment/cloud-deployments/vertex.md`
  - `inference/deployment/local-deployment.md`
  - `inference/deployment/local-deployment/cerebrium.md`
  - `inference/deployment/local-deployment/cloudflare.md`
  - `inference/deployment/local-deployment/skypilot.md`
  - `inference/deployment/local-deployment/tgi.md`
  - `inference/deployment/local-deployment/trt.md`
  - `inference/deployment/local-deployment/vllm.md`
  - `inference/embeddings/code-embeddings.md`
  - `inference/embeddings/text-embeddings.md`
  - `inference/model-selection.md`
  - `inference/quickstarts.md`
  - `inference/watermarking.md`
  - `models/magistral-medium.md`
  - `models/magistral-small.md`
  - `models/ministral-3.md`
  - `models/mistral-5-flash.md`
  - `models/mistral-5-nano.md`
  - `models/mistral-7b.md`
  - `models/mistral-crash-dynamics-0-1.md`
  - `models/mistral-multimodal-embed.md`
  - `models/timestral.md`
  - `models/zai-glm-5-4.md`
  - `resources/ai-act-output-marking.md`
  - `resources/deprecated.md`
  - `resources/deprecated/finetuning/classifier-factory.md`
  - `resources/deprecated/finetuning/text-vision-finetuning.md`
  - `resources/deprecated/guardrailing.md`
  - `resources/deprecated/guardrailing/mistral-moderation-2411.md`
  - `resources/deprecated/guardrailing/safe-prompt.md`
  - `resources/faq.md`
  - `resources/release-notes/2024-01-11-guardrailing-safe-prompt-documentation-fix.md`
  - `resources/release-notes/2024-01-11-strict-api-parameter-validation.md`
  - `resources/release-notes/2024-01-16-token-usage-in-streaming-requests.md`
  - `resources/release-notes/2024-02-26-function-calling-and-json-mode.md`
  - `resources/release-notes/2024-02-26-la-plateforme-multi-currency-and-enterprise-admin.md`
  - `resources/release-notes/2024-02-26-le-chat-launch.md`
  - `resources/release-notes/2024-02-26-mistral-large-and-mistral-small-api-endpoints.md`
  - `resources/release-notes/2024-03-28-json-mode-available-for-all-models.md`
  - `resources/release-notes/2024-04-17-mistral-common-tokenizers-release.md`
  - `resources/release-notes/2024-04-17-mixtral-8x22b-release.md`
  - `resources/release-notes/2024-05-23-mandatory-tool-call-id-in-function-calling.md`
  - `resources/release-notes/2024-05-29-codestral-2405-release.md`
  - `resources/release-notes/2024-06-05-fine-tuning-api-release.md`
  - `resources/release-notes/2024-07-16-codestral-mamba-and-mathstral-release.md`
  - `resources/release-notes/2024-07-18-mistral-nemo-release.md`
  - `resources/release-notes/2024-07-24-fine-tuning-expanded-model-support.md`
  - `resources/release-notes/2024-07-24-mistral-large-2-release.md`
  - `resources/release-notes/2024-07-29-agents-api-release.md`
  - `resources/release-notes/2024-07-29-python-and-js-sdks-v1.md`
  - `resources/release-notes/2024-09-13-le-chat-prompt-exfiltration-mitigation.md`
  - `resources/release-notes/2024-09-17-mistral-large-2-price-reduction-and-free-api-tier.md`
  - `resources/release-notes/2024-09-17-pixtral-12b-and-mistral-small-2409-release.md`
  - `resources/release-notes/2024-10-09-ministral-3b-and-8b-release.md`
  - `resources/release-notes/2024-11-06-moderation-api-and-batch-api-release.md`
  - `resources/release-notes/2024-11-06-new-sampling-parameters-and-temperature-scaling.md`
  - `resources/release-notes/2024-11-18-le-chat-web-search-canvas-and-image-generation.md`
  - `resources/release-notes/2024-11-18-mistral-large-2-1-and-pixtral-large-release.md`
  - `resources/release-notes/2025-01-13-codestral-2501-release.md`
  - `resources/release-notes/2025-01-28-custom-structured-outputs-for-all-models.md`
  - `resources/release-notes/2025-01-30-mistral-small-3-release.md`
  - `resources/release-notes/2025-02-17-mistral-saba-release.md`
  - `resources/release-notes/2025-03-06-mistral-ocr-and-document-understanding.md`
  - `resources/release-notes/2025-03-17-mistral-small-3-1-release.md`
  - `resources/release-notes/2025-04-16-classifier-factory-release.md`
  - `resources/release-notes/2025-05-07-mistral-medium-3-release.md`
  - `resources/release-notes/2025-05-21-devstral-small-release.md`
  - `resources/release-notes/2025-05-22-mistral-ocr-2-and-annotations.md`
  - `resources/release-notes/2025-05-27-new-agents-api-release.md`
  - `resources/release-notes/2025-05-28-codestral-embed-release.md`
  - `resources/release-notes/2025-06-10-magistral-medium-and-small-release.md`
  - `resources/release-notes/2025-06-20-mistral-small-3-2-release.md`
  - `resources/release-notes/2025-06-23-mistral-small-3-2-api-available.md`
  - `resources/release-notes/2025-07-10-devstral-small-1-1-and-devstral-medium-release.md`
  - `resources/release-notes/2025-07-15-voxtral-audio-models-and-transcription-api.md`
  - `resources/release-notes/2025-07-24-document-library-api-and-audio-sdk-support.md`
  - `resources/release-notes/2025-07-24-magistral-1-1-release.md`
  - `resources/release-notes/2025-07-30-codestral-2508-release.md`
  - `resources/release-notes/2025-08-12-mistral-medium-3-1-release.md`
  - `resources/release-notes/2025-08-27-streaming-padding-parameter-security-fix.md`
  - `resources/release-notes/2025-09-17-magistral-1-2-multimodal-reasoning-release.md`
  - `resources/release-notes/2025-12-02-mistral-large-3-and-ministral-3-release.md`
  - `resources/release-notes/2025-12-09-devstral-2-and-devstral-small-2-release.md`
  - `resources/release-notes/2025-12-09-mistral-vibe-release.md`
  - `resources/release-notes/2025-12-16-mistral-small-creative-release.md`
  - `resources/release-notes/2025-12-18-ocr-3-and-ocr-api-enhancements.md`
  - `resources/release-notes/2026-01-19-inline-batching-api.md`
  - `resources/release-notes/2026-01-27-document-annotations-8-page-limit-removed.md`
  - `resources/release-notes/2026-01-27-vibe-2-0-and-devstral-2-paid-api.md`
  - `resources/release-notes/2026-02-04-voxtral-mini-transcribe-2-and-realtime.md`
  - `resources/release-notes/2026-03-12-custom-guardrails-for-agents-and-conversations.md`
  - `resources/release-notes/2026-03-12-mistral-moderation-2603-release.md`
  - `resources/release-notes/2026-03-16-leanstral-release.md`
  - `resources/release-notes/2026-03-16-mistral-small-4-release.md`
  - `resources/release-notes/2026-03-23-voxtral-tts-release.md`
  - `resources/release-notes/2026-04-28-mistral-medium-3-5-release.md`
  - `resources/release-notes/2026-05-28-documentation-restructured-vibe-paths.md`
  - `resources/release-notes/2026-05-28-vibe-unified-agent-launch.md`
  - `resources/release-notes/2026-06-23-ocr-4-and-block-extraction-api.md`
  - `resources/release-notes/2026-06-30-leanstral-1-5-release.md`
  - `resources/release-notes/2026-07-16-ocr-4-1-release.md`
  - `resources/release-notes/2026-07-16-ocr-api-block-confidence-scores.md`
  - `resources/release-notes/2026-07-31-enhanced-search-and-filtering-for-workflows.md`
  - `resources/release-notes/2026-08-20-api-key-expiration-policies-and-notifications.md`
  - `resources/release-notes/2026-08-31-ocr-4-1-general-availability.md`
  - `resources/release-notes/2026-09-10-user-and-permissions-management-in-the-admin-panel.md`
  - `resources/release-notes/2026-09-22-a-simpler-vibe-experience.md`
  - `resources/release-notes/2026-09-22-agentic-knowledge-base.md`
  - `resources/release-notes/2026-09-22-mini-app-canvas.md`
  - `resources/release-notes/2026-09-22-spreadsheets-in-vibe-work.md`
  - `resources/release-notes/2026-09-28-zai-glm-5-3-general-availability.md`
  - `resources/release-notes/2026-09-29-leanstral-1-5-deprecation.md`
  - `resources/release-notes/2026-09-29-ocr-4-0-deprecation.md`
  - `resources/release-notes/2026-09-29-zai-glm-5-2-deprecation.md`
  - `resources/release-notes/2026-10-06-mistral-large-4-public-preview.md`
  - `resources/release-notes/2026-10-09-managed-deployments-public-preview.md`
  - `resources/release-notes/2026-10-14-secrets-manager-store-and-inject-secrets-in-studio.md`
  - `resources/release-notes/2026-10-14-workflow-visualizer.md`
  - `resources/release-notes/2026-10-20-voice-agents-release.md`
  - `resources/release-notes/2026-10-20-voxtral-3-audio-family-release.md`
  - `resources/release-notes/2026-10-22-zai-glm-5-3-flash-release.md`
  - `resources/release-notes/2026-10-29-mistral-large-4-reasoning-effort-update.md`
  - `resources/release-notes/2026-10-30-managed-search-index-a-managed-vector-index-for-agents-and-workflows.md`
  - `resources/release-notes/2026-11-05-build-datasets-from-production-telemetry.md`
  - `resources/release-notes/2026-11-05-http-api-connectors-connect-any-web-api.md`
  - `resources/release-notes/2026-11-05-managed-agents-write-an-agent-once-run-it-anywhere.md`
  - `resources/release-notes/2026-11-05-managed-datasets-for-evaluations.md`
  - `resources/release-notes/2026-11-05-mistral-apps-cli-scaffold-develop-and-deploy-studio-apps.md`
  - `resources/release-notes/2026-11-05-offline-evaluations-with-the-evaluation-sdk.md`
  - `resources/release-notes/2026-11-05-online-evaluations-catch-regressions-on-live-traffic.md`
  - `resources/release-notes/2026-11-05-studio-apps-in-vibe-code-web.md`
  - `resources/release-notes/2026-11-05-tracing-for-managed-agents.md`
  - `resources/release-notes/2026-11-05-webhooks-and-triggers-react-to-events-in-your-tools.md`
  - `resources/release-notes/2026-11-05-workflow-builder-describe-your-automation-in-natural-language.md`
  - `resources/release-notes/2026-11-12-spending-limits-in-admin-panel.md`
  - `resources/release-notes/2026-11-13-responses-api-public-preview.md`
  - `resources/release-notes/2026-11-17-unified-search-in-vibe-work.md`
  - `resources/release-notes/2026-11-17-vibe-desktop.md`
  - `resources/release-notes/2026-11-30-datasync-private-preview.md`
  - `resources/release-notes/2026-11-30-mistral-multimodal-embed-clipstral-release.md`
  - `resources/release-notes/2026-12-02-output-marking-and-content-credentials.md`
  - `resources/release-notes/2026-12-02-zai-glm-5-4-release.md`
  - `resources/release-notes/2026-12-03-mistral-crash-dynamics-crashtral-early-preview.md`
  - `resources/release-notes/2026-12-03-workflows-sdk-v4.md`
  - `resources/release-notes/2026-12-07-knowledge-in-studio-public-preview.md`
  - `resources/release-notes/2026-12-07-vibe-cli-3-2-updates.md`
  - `resources/release-notes/2026-12-08-search-toolkit-workflow-ingestion.md`
  - `resources/release-notes/2026-12-09-agents-sdk-v1-2.md`
  - `resources/release-notes/2026-12-10-vibe-desktop-on-linux.md`
  - `resources/release-notes/2026-12-14-connectors-workspace-scoping-and-marketplace.md`
  - `resources/release-notes/2026-12-15-vibe-security-plugin-for-vibe-desktop.md`
  - `resources/release-notes/2026-12-16-evaluation-sdk-0-12-0.md`
  - `resources/release-notes/2026-12-16-triggers-signaling-and-activation.md`
  - `resources/release-notes/2026-12-17-mistral-5-nano-and-flash-public-preview.md`
  - `resources/release-notes/mai-2026-001-mistral-ai-studio-api-files-input-filtering.md`
  - `resources/release-notes/mai-2026-002-tanstack-supply-chain-attack-mistral-sdk.md`
  - `resources/release-notes/mai-2026-003-mistral-vibe-shell-permission-vulnerabilities.md`
  - `resources/release-notes/vibe-slides-public-preview.md`
  - `resources/release-notes/workflows-ga.md`
  - `resources/troubleshoot.md`
  - `resources/troubleshoot/admin.md`
  - `resources/troubleshoot/studio-agents.md`
  - `resources/troubleshoot/studio-audio-ocr.md`
  - `resources/troubleshoot/studio-evaluations.md`
  - `resources/troubleshoot/studio-workflows.md`
  - `resources/troubleshoot/vibe.md`
  - `studio/agents.md`
  - `studio/agents/agent-tools/code-interpreter.md`
  - `studio/agents/agent-tools/image-generation.md`
  - `studio/agents/deprecated.md`
  - `studio/agents/examples/cookbooks.md`
  - `studio/agents/examples/cookbooks/usage-metering.md`
  - `studio/agents/examples/cookbooks/web-tools.md`
  - `studio/agents/getting-started.md`
  - `studio/agents/getting-started/migrate-1-1-to-1-2.md`
  - `studio/agents/learn.md`
  - `studio/agents/learn/agent.md`
  - `studio/agents/learn/environment.md`
  - `studio/agents/learn/multiagent.md`
  - `studio/agents/learn/runs.md`
  - `studio/agents/learn/sessions.md`
  - `studio/agents/learn/where-it-runs.md`
  - `studio/agents/reference/agent-settings.md`
  - `studio/agents/reference/compatibility.md`
  - `studio/apps.md`
  - `studio/apps/capabilities.md`
  - `studio/audio.md`
  - `studio/audio/concepts.md`
  - `studio/audio/deprecated.md`
  - `studio/audio/deprecated/speech-to-text.md`
  - `studio/audio/deprecated/speech-to-text/offline-transcription.md`
  - `studio/audio/deprecated/speech-to-text/realtime-transcription.md`
  - `studio/audio/deprecated/speech-to-text/realtime-transcription/client-auth.md`
  - `studio/audio/deprecated/text-to-speech.md`
  - `studio/audio/deprecated/text-to-speech/speech.md`
  - `studio/audio/deprecated/text-to-speech/voices.md`
  - `studio/audio/specs-and-limits.md`
  - `studio/audio/speech-to-text.md`
  - `studio/audio/speech-to-text/quickstarts.md`
  - `studio/audio/text-to-speech.md`
  - `studio/audio/text-to-speech/quickstarts.md`
  - `studio/audio/voice-agents.md`
  - `studio/audio/voice-agents/quickstarts.md`
  - `studio/connectors.md`
  - `studio/connectors/providers.md`
  - `studio/connectors/required-changes.md`
  - `studio/connectors/required-changes/workspace-scoping.md`
  - `studio/connectors/tool-calling.md`
  - `studio/deployments/managed.md`
  - `studio/deployments/self-hosted.md`
  - `studio/document-processing.md`
  - `studio/document-processing/document-qna.md`
  - `studio/document-processing/process-documents.md`
  - `studio/governance/content-marking.md`
  - `studio/observability/evaluations/advanced-guides.md`
  - `studio/observability/evaluations/advanced-guides/callbacks.md`
  - `studio/observability/evaluations/advanced-guides/comparing-runs.md`
  - `studio/observability/evaluations/advanced-guides/display-format.md`
  - `studio/observability/evaluations/advanced-guides/read-results.md`
  - `studio/observability/evaluations/workflows-plugin/comparing-runs.md`
  - `studio/prompts-and-skills.md`
  - `studio/safety-moderation/quickstarts.md`
  - `studio/search.md`
  - `studio/search/search-index.md`
  - `studio/search/search-index/quickstarts.md`
  - `studio/search/search-toolkit.md`
  - `studio/search/search-toolkit/concepts.md`
  - `studio/search/search-toolkit/ingestion/workflows.md`
  - `studio/workflows.md`
  - `studio/workflows/building-workflows.md`
  - `studio/workflows/building-workflows/activities/local-activities.md`
  - `studio/workflows/building-workflows/activities/sticky-worker-sessions.md`
  - `studio/workflows/building-workflows/consuming-events.md`
  - `studio/workflows/building-workflows/continue-as-new.md`
  - `studio/workflows/building-workflows/dependency-injection.md`
  - `studio/workflows/building-workflows/durable-agents.md`
  - `studio/workflows/building-workflows/mistral-client.md`
  - `studio/workflows/building-workflows/on-behalf-of.md`
  - `studio/workflows/building-workflows/payload-offloading.md`
  - `studio/workflows/building-workflows/search-keys.md`
  - `studio/workflows/building-workflows/signaling-with-triggers.md`
  - `studio/workflows/building-workflows/sub-workflows.md`
  - `studio/workflows/building-workflows/waiting-for-conditions.md`
  - `studio/workflows/building-workflows/workflow-exception.md`
  - `studio/workflows/building-workflows/workflow-tags.md`
  - `studio/workflows/concepts.md`
  - `studio/workflows/interacting-with-workflows.md`
  - `studio/workflows/interacting-with-workflows/conversational-workflows.md`
  - `studio/workflows/interacting-with-workflows/conversational-workflows/canvas.md`
  - `studio/workflows/interacting-with-workflows/conversational-workflows/forms-and-confirmations.md`
  - `studio/workflows/interacting-with-workflows/conversational-workflows/progress-tracking.md`
  - `studio/workflows/interacting-with-workflows/conversational-workflows/publish-in-vibe.md`
  - `studio/workflows/interacting-with-workflows/conversational-workflows/tool-ui.md`
  - `studio/workflows/managing-workflows-in-production.md`
  - `studio/workflows/managing-workflows-in-production/error-codes.md`
  - `studio/workflows/managing-workflows-in-production/execution-context.md`
  - `studio/workflows/managing-workflows-in-production/limits.md`
  - `studio/workflows/managing-workflows-in-production/rate-limiting.md`
  - `studio/workflows/managing-workflows-in-production/reset-workflow.md`
  - `studio/workflows/migrate-v3-to-v4.md`
  - `studio/workflows/quickstarts.md`
  - `vibe/chat-legacy.md`
  - `vibe/code.md`
  - `vibe/code/cli.md`
  - `vibe/code/desktop.md`
  - `vibe/code/desktop/linux.md`
  - `vibe/code/desktop/security-plugin.md`
  - `vibe/code/vs-code-extension.md`
  - `vibe/code/web.md`
  - `vibe/work.md`
  - `vibe/work/web.md`
  - `vibe/work/web/automation.md`
  - `vibe/work/web/content-credentials.md`
  - `vibe/work/web/context.md`
  - `vibe/work/web/follow-work.md`
  - `vibe/work/web/reuse.md`
  - `vibe/work/web/review-result.md`
  - `vibe/work/web/slides.md`

## Removed

- studio: 68
- resources: 9
- api: 7
- vibe: 7
- admin: 5
- inference: 4
- getting-started: 1

  - `admin/admin-api/overview.md`
  - `admin/identity-access/scim/overview.md`
  - `admin/monitor-comply/audit-logs/overview.md`
  - `admin/overview.md`
  - `admin/workspaces/your-first-workspace.md`
  - `api/endpoint/beta/observability/evaluations/optimizations.md`
  - `api/endpoint/beta/observability/evaluations/projects.md`
  - `api/endpoint/beta/observability/evaluations/records.md`
  - `api/endpoint/beta/observability/evaluations/runs.md`
  - `api/endpoint/beta/rag/search_indexes.md`
  - `api/endpoint/deprecated/agents.md`
  - `api/index.md`
  - `getting-started/clients.md`
  - `inference/conversations/structured-output/json_mode.md`
  - `inference/embeddings/code_embeddings.md`
  - `inference/embeddings/text_embeddings.md`
  - `inference/model-selection-guide.md`
  - `resources/changelogs.md`
  - `resources/deprecated/finetuning/classifier_factory.md`
  - `resources/deprecated/finetuning/text_vision_finetuning.md`
  - `resources/deprecated/guardrailing/mistral_moderation_2411.md`
  - `resources/deprecated/guardrailing/safe_prompt.md`
  - `resources/security-advisories.md`
  - `resources/security-advisories/MAI-2026-001.md`
  - `resources/security-advisories/MAI-2026-002.md`
  - `resources/security-advisories/MAI-2026-003.md`
  - `studio/agents/agent-tools/code_interpreter.md`
  - `studio/agents/agent-tools/image_generation.md`
  - `studio/agents/deprecated/overview.md`
  - `studio/agents/learn/agent/agent.md`
  - `studio/agents/learn/environment/environment.md`
  - `studio/agents/learn/multiagent/subagents.md`
  - `studio/agents/learn/sessions/sessions.md`
  - `studio/agents/learn/where-it-runs/run-modes.md`
  - `studio/agents/overview.md`
  - `studio/apps/capabilities/available-capabilities.md`
  - `studio/apps/overview.md`
  - `studio/audio/deprecated/overview.md`
  - `studio/audio/deprecated/speech_to_text.md`
  - `studio/audio/deprecated/speech_to_text/offline_transcription.md`
  - `studio/audio/deprecated/speech_to_text/realtime_transcription.md`
  - `studio/audio/deprecated/speech_to_text/realtime_transcription/client_auth.md`
  - `studio/audio/deprecated/text_to_speech.md`
  - `studio/audio/deprecated/text_to_speech/speech.md`
  - `studio/audio/deprecated/text_to_speech/voices.md`
  - `studio/audio/overview.md`
  - `studio/audio/speech-to-text/overview.md`
  - `studio/audio/speech-to-text/troubleshooting.md`
  - `studio/audio/text-to-speech/overview.md`
  - `studio/audio/text-to-speech/quickstarts/generate-speech.md`
  - `studio/audio/text-to-speech/troubleshooting.md`
  - `studio/audio/voice-agents/overview.md`
  - `studio/audio/voice-agents/quickstarts/build-a-voice-agent.md`
  - `studio/connectors/overview.md`
  - `studio/connectors/tool_calling.md`
  - `studio/deployments/managed/introduction.md`
  - `studio/deployments/managed/workflows/troubleshooting.md`
  - `studio/deployments/self-hosted/introduction.md`
  - `studio/document-processing/basic_ocr.md`
  - `studio/document-processing/document_qna.md`
  - `studio/document-processing/overview.md`
  - `studio/mistral-cli/overview.md`
  - `studio/prompts-and-skills/overview.md`
  - `studio/safety-moderation/quickstarts/moderate-an-input.md`
  - `studio/search/search-index/overview.md`
  - `studio/search/search-index/quickstarts/create-and-query-an-index.md`
  - `studio/search/search-toolkit/overview.md`
  - `studio/workflows/building-workflows/activities/local_activities.md`
  - `studio/workflows/building-workflows/activities/sticky_worker_sessions.md`
  - `studio/workflows/building-workflows/consuming_events.md`
  - `studio/workflows/building-workflows/continue_as_new.md`
  - `studio/workflows/building-workflows/dependency_injection.md`
  - `studio/workflows/building-workflows/durable_agents.md`
  - `studio/workflows/building-workflows/mistral_client.md`
  - `studio/workflows/building-workflows/on_behalf_of.md`
  - `studio/workflows/building-workflows/payload_offloading.md`
  - `studio/workflows/building-workflows/search_keys.md`
  - `studio/workflows/building-workflows/sub_workflows.md`
  - `studio/workflows/building-workflows/waiting_for_conditions.md`
  - `studio/workflows/building-workflows/workflow_exception.md`
  - `studio/workflows/building-workflows/workflow_tags.md`
  - `studio/workflows/concepts/overview.md`
  - `studio/workflows/interacting-with-workflows/conversational_workflows.md`
  - `studio/workflows/interacting-with-workflows/conversational_workflows/canvas.md`
  - `studio/workflows/interacting-with-workflows/conversational_workflows/forms_and_confirmations.md`
  - `studio/workflows/interacting-with-workflows/conversational_workflows/progress_tracking.md`
  - `studio/workflows/interacting-with-workflows/conversational_workflows/publish_in_vibe.md`
  - `studio/workflows/interacting-with-workflows/conversational_workflows/tool_ui.md`
  - `studio/workflows/managing-workflows-in-production/error_codes.md`
  - `studio/workflows/managing-workflows-in-production/execution_context.md`
  - `studio/workflows/managing-workflows-in-production/rate_limiting.md`
  - `studio/workflows/managing-workflows-in-production/reset_workflow.md`
  - `studio/workflows/overview.md`
  - `studio/workflows/quickstarts/your-first-workflow.md`
  - `vibe/code/cli/install-setup.md`
  - `vibe/code/desktop/overview.md`
  - `vibe/code/overview.md`
  - `vibe/code/vs-code-extension/install-authenticate.md`
  - `vibe/code/web/get-started.md`
  - `vibe/work/web/get-started.md`
  - `vibe/work/web/slides/overview.md`

## Content changes

- studio: 240
- models: 77
- vibe: 61
- api: 49
- admin: 32
- inference: 26
- resources: 13
- getting-started: 12
- (root): 6

Largest rewrites (similarity of old vs new body, lower = more rewritten):

- 0.6% — `api/endpoint/beta/observability/evaluations/scorers.md`
- 1.0% — `api/endpoint/responses.md`
- 1.6% — `api/endpoint/beta/context/search_indexes.md`
- 1.9% — `api/endpoint/chat.md`
- 2.0% — `admin.md`
- 2.0% — `resources/release-notes.md`
- 2.2% — `api/endpoint/events.md`
- 2.3% — `api/endpoint/workflows/events.md`
- 2.3% — `api/endpoint/beta/connectors.md`
- 2.6% — `resources.md`
- 2.6% — `api/endpoint/beta/conversations.md`
- 2.9% — `studio/document-processing/annotations.md`
- 3.1% — `models/codestral-25-01.md`
- 3.3% — `api/endpoint/beta/admin/billing.md`
- 3.5% — `api/endpoint/beta/admin/users.md`

Nearly untouched:

- 99.9% — `studio/observability/evaluations/workflows-plugin/task-modes.md`
- 99.9% — `studio/observability/online-evaluations/live-evals.md`
- 99.9% — `studio/observability/online-evaluations/quickstart.md`
- 99.9% — `studio/observability/evaluations/workflows-plugin/building-blocks.md`
- 99.9% — `studio/observability/online-evaluations/api.md`
- 99.9% — `studio/search/search-toolkit/search-index/vespa/operations.md`
- 100.0% — `admin/monitor-comply/audit-logs/reference.md`
- 100.0% — `studio/search/search-toolkit/retrieval.md`
