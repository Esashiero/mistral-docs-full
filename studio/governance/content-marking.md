# Content marking in Studio

Source: /studio/governance/content-marking

> Understand how Studio uses output marking to identify AI-generated speech, what the Content Credentials contain, and how to check a file.

Studio can mark the speech that you generate in the text-to-speech playground as AI-generated. This page explains what Studio marks, what the Content Credentials contain, how to check a file, and what Studio doesn't mark.

To understand how Mistral marks outputs across all its products, see [Output marking and detection](/resources/ai-act-output-marking).

> **Info:**
>
> Content marking is available on Serverless deployments of Studio (hosted by Mistral) from 2 December 2026. For self-hosted and Private Cloud deployments, see [Deployment types](#deployment-types).

### Understand content marking in Studio

Content marking adds two layers of output marking to Studio-generated speech to enable users to comply with the EU AI Act:

- **Audio watermark**: an imperceptible change to the sound itself. People can't hear it. Mistral's detection API can find it.
- **Content Credentials**: signed metadata attached to an audio file. They follow [C2PA](https://c2pa.org/about/), and state that an AI model created the audio, and when. Anyone can read them with a tool that supports C2PA.

Mistral uses output marking to create two machine-readable layers. Neither is a visible AI label.

Content marking is off by default. An Organization admin enables it for the whole organization. When it's on, Studio marks every clip that members of the organization generate in the text-to-speech playground. Members can't disable it for their own clips.

To enable content marking, an Organization admin opens the Admin console, then selects **Studio** > **Content marking** > **Mark generated content**. See [Content marking setting](/admin/monitor-comply/content-marking).

### Understand how Studio marks outputs

Studio applies output marks to speech differently depending on how the speech is generated.

| How you generate                                                               | Audio watermark | Content Credentials                                                             |
| ------------------------------------------------------------------------------ | --------------- | ------------------------------------------------------------------------------- |
| **Realtime** off: Studio generates the whole clip, then plays it.              | Yes             | Yes. The download button saves the same WAV file, with its Content Credentials. |
| **Realtime** on (Voxtral 3 models only): the audio plays while it's generated. | Yes             | No. Audio streamed while it's generated can't carry Content Credentials.        |

This includes speech generated with a voice clone, which is marked like any other clip.

The marks are in the audio and in the file that you download. When content marking is disabled, Studio marks nothing.

### Understand Content Credentials

Content Credentials contain no user name, no organization name, no model name, no voice, no prompt, and no input text. They have no title and no thumbnail.

Mistral signs the action as its own statement in the claim's `created_assertions` as required by C2PA 2.4.

| Field                   | Value                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------- |
| Action                  | Created (`c2pa.created`)                                                                    |
| Source of the content   | Created by an AI model (`trainedAlgorithmicMedia`)                                          |
| Application and AI tool | "Mistral AI"                                                                                |
| Date and time           | When the model finished generating the audio, in UTC                                        |
| Signed by               | Mistral's signing certificate. On self-hosted deployments: your organization's certificate. |

### Check a file

1. Open a tool that supports C2PA, for example [contentcredentials.org/verify](https://contentcredentials.org/verify).
2. Upload the file that you downloaded from Studio.
3. Read the signer, the action, the source of the content, and the date.

Developers can use the open-source `c2patool` command-line tool, for example `c2patool audio.wav`.

Mistral's detection API checks both layers. For a WAV file downloaded from Studio, it returns `watermarked: "true"` for the audio watermark, and `metadata_valid: "true"` with "Signed by Mistral AI and declared as AI-generated" for the Content Credentials. See [Mark outputs and check content](/inference/watermarking).

> **Note:**
>
> - Converting the file to another format can remove its Content Credentials. Editing the audio makes its Content Credentials show as invalid. A file without Content Credentials isn't proof that a person created it.
> - A generic C2PA tool may show Mistral Content Credentials as "untrusted". These tools check the signer against the C2PA trust list, a list of signers that the C2PA has reviewed and approved. When a signer isn't on that list, the tool shows its Content Credentials as "untrusted". This doesn't mean the Content Credentials are invalid: the tool can still confirm that the file hasn't changed since Mistral signed it. Mistral's detection API trusts Mistral signatures.

### What happens when a clip can't be marked

When content marking is on, Studio never delivers a clip without its Content Credentials. If Mistral can't sign the audio, Studio shows no clip and you aren't charged. The error "Failed to generate audio" appears, with this message:

"Your organization marks all its audio as AI-generated, and this audio couldn't be marked, so it wasn't delivered and you weren't charged. Please try again in a moment."

Wait a moment, then try again. If the error continues, contact support.

### What Studio doesn't mark

| Output                                                                          | Why                                                                                                                                                              |
| ------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| API request code from **Export as code**                                           | The exported code doesn't ask for marking. Set `watermarking` to `true` to enable output marking. See [Mark outputs and check content](/inference/watermarking). |
| Speech-to-text transcriptions                                                   | Mistral doesn't mark speech-to-text output.                                                                                                                      |
| OCR results, including annotations                                              | Mistral doesn't mark OCR output.                                                                                                                                 |
| Audio that you upload, such as the voice sample for a voice clone or files to transcribe | Mistral didn't generate it. |
| **Voice Agents** conversations, in Studio and through the API | Mistral doesn't mark these outputs at this time, for technical reasons. |

### Deployment types

- **Serverless (hosted by Mistral):** Mistral manages signing and the signing certificate.
- **Self-hosted:** signing uses a certificate from your organization's certificate authority. Your administrators install the certificate and enable content marking. See the on-premises administrator guide.
- **Private Cloud:** contact your Mistral account team.

### Related resources

- [Output marking and detection](/resources/ai-act-output-marking)
- [Content marking setting](/admin/monitor-comply/content-marking)
- [Mark outputs and check content](/inference/watermarking)
- [Governance](/studio/governance)
