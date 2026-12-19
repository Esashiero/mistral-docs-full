# Glossary

Source: /resources/glossary

> Definitions of key terms used across the Mistral documentation, from agents and embeddings to RAG, OCR, and streaming.

This glossary defines the key terms used throughout our documentation: models, API concepts, deployment options, and platform features. Terms are listed in alphabetical order.

#### Agent

An AI assistant configured with specific instructions, tools, and an optional knowledge base. Agents behave consistently across conversations and can be shared across a team. In Vibe, the equivalent feature in Work is called a Skill. The legacy Chat tab is gone for most users, so use Skills in Work instead. Agents can also be built programmatically via the Agents API in Studio.

#### C2PA

(Coalition for Content Provenance and Authenticity) An open industry standard for signed metadata attached to a file that records the content's origin. Mistral uses it for Content Credentials. See also: [Content Credentials](#content-credentials), [About C2PA](https://c2pa.org/about/).

#### Content Credentials

Signed metadata attached to a file, following the C2PA standard. One of the two layers of output marking. Mistral's Content Credentials state that the content was created with AI, who signed it, and when. Anyone can read them with a tool that supports C2PA. Plain text and streamed audio can't carry them. See also: [Output marking](#output-marking), [Output marking and detection](/resources/ai-act-output-marking).

#### Context window

The maximum number of tokens a model can process in a single request, including input (prompt and files) plus output combined. Earlier content is dropped when the limit is exceeded. See also: [Token](#token).

#### Embeddings

Numerical vector representations of text that encode semantic meaning. Similar text produces similar vectors, enabling similarity search, clustering, and classification. Mistral Embed produces 1024-dimensional vectors. Used in: RAG, search, recommendations.

#### FIM

(fill-in-the-middle) A code generation mode where the model generates text based on both preceding (prefix) and following (suffix) context. Used for mid-function completion in IDEs. Available in Codestral.

#### Free mode

Default Mistral access mode. No credit card required. Includes a monthly allowance for Vibe usage, with rate limits suitable for evaluation and prototyping. Using the API needs pay-as-you-go. Only the personal Organization created at sign-up can use Free mode: other Organizations need a paid plan or pay-as-you-go. See also: [Pay-as-you-go](#pay-as-you-go).

#### Function calling

(tool use) A capability that lets the model request execution of external functions or APIs mid-conversation. Your application executes the function and returns the result, allowing the model to incorporate real-world data into its response.

#### Guardrailing

Policies applied at the system level to restrict or shape model output, enforcing content policies, defining permitted output formats, and setting behavioral constraints without modifying the underlying model.

#### Inference

Running a trained model to generate a response. Calling the API is running inference, as distinct from training, which modifies model weights.

#### OCR

(optical character recognition) Extracting structured text and images from document files. Mistral OCR processes PDFs and scanned documents, preserving reading order and layout structure.

#### Output marking

Marking AI-generated content in a machine-readable way so that it can be detected as AI-generated, as required by applicable AI regulations, including Article 50(2) of the EU AI Act. Mistral uses two independent layers, both machine-readable: Content Credentials and a watermark. See also: [Content Credentials](#content-credentials), [Watermark](#watermark), [Output marking and detection](/resources/ai-act-output-marking).

#### Pay-as-you-go

Optional usage billing beyond included monthly usage. Billed by token with no monthly commitment. Suitable for workloads above Free mode limits. See also: [Free mode](#free-mode).

#### RAG

(retrieval-augmented generation) A technique that improves factual accuracy by retrieving relevant documents from an external knowledge base and including them in the prompt context. Reduces hallucinations and enables models to answer from proprietary or up-to-date data. Used with: Embeddings, Agents.

#### Streaming

A response delivery mode where tokens are sent as they are generated rather than as a single complete response. Reduces perceived latency in interactive applications such as chat interfaces.

#### Studio

Mistral AI's SaaS API and developer platform at console.mistral.ai. Provides API access, the Studio developer console, and model management tools.

#### System prompt

An instruction at the start of a conversation that shapes model behavior throughout the session. Defines persona, output format, constraints, and context. Not shown to end users, but consumes tokens toward the context window limit.

#### Temperature

A parameter (0.0 - 1.0) that controls output randomness. Lower values (0.2) produce focused, deterministic output. Higher values (0.8) produce more varied and creative output. Set to 0 for tasks where consistency and reproducibility are critical.

#### Token

The basic unit of text models process: subword fragments, not full words. Roughly 1 token ≈ 0.75 English words ≈ 4 characters. Token count determines API pricing and context window consumption.

#### Vibe

Mistral's unified agent. Runs in two modes: Work (the unified chat and work experience in the web and mobile apps at chat.mistral.ai) and Code (CLI, VS Code extension, or remote web sessions at code.mistral.ai). Legacy Chat features such as Agents and Memories have equivalents in Work, and the legacy Chat tab remains available only to some Enterprise organizations during the migration window.

#### Watermark

An imperceptible change to the content itself, such as the choice of words in generated text or the sound in generated audio. One of the two layers of output marking. Mistral's detection API can find it. A watermark is statistical: short text, low `temperature`, and heavy edits make it harder to detect. See also: [Output marking](#output-marking), [Output marking and detection](/resources/ai-act-output-marking).

#### Workspace

An isolated environment within a Mistral organization. Each workspace has its own API keys, usage metrics, and optional spending limits. Billing is per Organization, not per workspace. Use workspaces to separate development and production, or to track usage and cap spending by team or project.
