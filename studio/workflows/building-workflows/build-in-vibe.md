# Build in Vibe

You don't need to set anything up locally to ship a workflow. In [Vibe Code Web](/vibe/code/web/get-started), describe the workflow you want in a prompt, and the agent takes it all the way to a deployed workflow. The workflow graph appears beside the conversation, so you watch the automation take shape as you describe it.

The workflow builder is for domain experts who can now own an automation without writing code, and for developers who want to skip the scaffolding and refine the generated code.

## How it works

The [Mistral MCP server](/resources/mcp) gives the agent tools to deploy, execute, and debug workflows in your workspace. Vibe Code Web sessions get these tools without any setup; from any other MCP client, connect it to the Mistral MCP server first.

The generated workflow is code-based, not a black box: Vibe writes it, tests it, and deploys it, and you can inspect and edit the code at every step.

## Build a workflow from a description

1. Open [Vibe Code Web](/vibe/code/web/get-started) and describe the process you want, in plain language.
2. Follow the agent as it plans the workflow: the graph shows the steps it proposes, and you correct it in the conversation.
3. Ask the agent to adjust anything that is not right. The workflow code stays editable at each step.
4. Let the agent deploy the workflow to your workspace when you are happy with it.

## In production

A workflow built in Vibe deploys as a managed deployment: Mistral builds and runs the worker, and the code lives in your Git repository. See [Managed deployments](/studio/deployments/managed/workflows) for quotas, secrets, and the deployment lifecycle.

To take over the code and develop it locally instead, see [Your first workflow](/studio/workflows/quickstarts/your-first-workflow). Both paths run the same code.

## Going further

<UsefullLinkContainer>
  <LinkCard href="/studio/workflows/quickstarts/your-first-workflow" title="Your first workflow" />
  <LinkCard href="/resources/mcp" title="Mistral MCP" />
</UsefullLinkContainer>
