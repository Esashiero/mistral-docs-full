# Think mode

Source: /vibe/chat-legacy/think-mode

> Use Think mode in the legacy Chat tab to have Vibe reason step by step through complex problems, or switch to the fast/think toggle.

> **Warning:**
>
> Think mode is a legacy Chat feature. The Chat tab is being removed progressively — Enterprise organizations may still have access during the six-month migration window.
>
> If you no longer have access, use the equivalent: the **fast/think toggle** in the unified experience switches between quick conversational responses and extended reasoning. See [Get started with Work](/vibe/work/web).

Think mode lets Vibe **reason through complex problems**.

Powered by our [Magistral models](https://mistral.ai/news/magistral/), it breaks your question into smaller steps, works through each one, and gives you a clear answer along with the **full reasoning path**.

> **Note:**
>
> This approach is known as *chain-of-thought* prompting: the model reasons explicitly before answering. For the research behind it, see the [original paper](https://arxiv.org/abs/2201.11903).

### How to use

1. Select the **Chat** tab in the sidebar.
2. Select the `Think` mode at the right of the chat window (`Fast` is the default).
3. Enter your prompt and send it as usual.
4. Vibe begins reasoning and displays its thought process in real time.
5. Once complete, Vibe provides the final answer.

Think mode stays active until you switch to another mode. You can toggle it at any point in an existing chat.

### When to use Think mode

Think mode is ideal for tasks requiring **multi-step logic** or **structured analysis**:

- **Planning and strategy**: break down a product launch, prioritize a roadmap, or evaluate hiring plans.
- **Debugging production issues**: trace through error chains, compare possible root causes, and narrow down fixes.
- **Multi-factor decisions**: weigh options with competing constraints, such as vendor selection or architecture trade-offs.
- **Math and quantitative reasoning**: work through financial models, statistical calculations, or proofs.
- **Complex code review**: reason about logic flows, edge cases, and potential regressions across a codebase.

> **Tip:**
>
> Not every question benefits from step-by-step reasoning. For simple factual lookups, quick text generation, or straightforward tasks, standard chat is faster and equally accurate.

### Tips for better results

- **Be specific in your prompt.** The more context you give, the better the reasoning. Instead of *"What pricing model should we use?"*, try *"Compare freemium vs. usage-based pricing for a B2B SaaS product, considering churn and expansion revenue."*
- **Use the reasoning as documentation.** The chain-of-thought output makes a useful artifact for team discussions. Copy it into a [Canvas](/vibe/work/web/files-and-canvas) or share the conversation to give colleagues visibility into how a decision was reached.
- **Combine with other tools.** Think mode works alongside [web search](/vibe/work/web/web-search-open-url), [file uploads](/vibe/work/web/files-and-canvas), and [Libraries](/vibe/work/web/libraries) for reasoning based on your own data.

### Related features

- **[Deep Research](/vibe/chat-legacy/deep-research)**: for questions that need multi-source web research and a structured report. Now available as a [Skill](/vibe/work/web/skills) in Work.
- **[Files and Canvas](/vibe/work/web/files-and-canvas)**: refine and iterate on outputs from Think mode in an editor.
- **[Code Interpreter](/vibe/chat-legacy/code-interpreter)**: run code and validate quantitative reasoning.
- **[Get started with Work](/vibe/work/web)**: Vibe Work reasons step-by-step automatically when the task calls for it.
