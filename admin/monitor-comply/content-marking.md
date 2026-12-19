# Content marking

Source: /admin/monitor-comply/content-marking

> Learn about the Organization content-marking setting, who can change it, and how to enable it for Studio.

Content marking marks speech generated in the Studio text-to-speech playground as AI-generated with an audio watermark and Content Credentials ([C2PA](https://c2pa.org/about/)). This explains what the setting does and how to enable it for your Organization.

To understand how Mistral marks outputs across all its products, see [Output marking and detection](/resources/ai-act-output-marking).

> **Info:**
>
> **Content marking is available on Serverless deployments (hosted by Mistral) from 2 December 2026.** For self-hosted and Private Cloud deployments, see [Deployment types](#deployment-types).

### Understand the content-marking setting

A single setting enables content marking for your Organization. The setting has these properties:

- **Off by default.** Studio marks nothing until an Organization admin enables it.
- **Organization admins only.** Only Organization admins can change it.
- **Applies to everyone.** When the setting is enabled, Studio marks every clip generated in the Organization's text-to-speech playground.
- **No member override.** Members can't disable it for their own clips.

To understand what Studio marks and what happens when a clip can't be marked, see [Content marking in Studio](/studio/governance/content-marking).

### Understand what the setting doesn't do

| Product                                | How marking works                                                                                                                                                                                            |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| API and SDKs                           | Outputs are marked only when their originating request sets `watermarking` to `true`. This is true regardless of the content-marking setting. See [Mark outputs and check content](/inference/watermarking). |
| Code from **Export as code** in Studio | The exported request doesn't ask for marking. To mark the audio it generates, set `watermarking` to `true` in the request.                                                                                   |
| Vibe                                   | No user, workspace, or Organization setting controls Content Credentials in Vibe. See [Content Credentials in Vibe](/vibe/work/web/content-credentials).                                                     |

### Enable content marking

1. Open the Admin console as an **Organization admin**.
2. Under **Studio**, select [**Content marking**](https://admin.mistral.ai/studio/watermarking).
3. Enable **Mark generated content**.

After you enable it, the setting applies to everyone in the Organization the next time they open or reload the playground.

To turn off content marking, disable **Mark generated content**. Again, the setting applies to everyone in the Organization the next time they open or reload the playground.

### Deployment types

- **Serverless (hosted by Mistral):** Mistral manages signing and the signing certificate.
- **Self-hosted:** signing uses a certificate from your Organization's certificate authority. Your administrators install the certificate and enable content marking. See the on-premises administrator guide.
- **Private Cloud:** contact your Mistral account team.

### Related resources

- [Output marking and detection](/resources/ai-act-output-marking)
- [Content marking in Studio](/studio/governance/content-marking)
- [Mark outputs and check content](/inference/watermarking)
- [Content Credentials in Vibe](/vibe/work/web/content-credentials)
