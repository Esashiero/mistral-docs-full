# Review a project with the Vibe security plugin

Source: /vibe/code/desktop/security-plugin

> Use the Vibe security plugin in a local Code session to review changes, scan a repository, or check infrastructure files without connecting to your cloud accounts.

If Vibe Desktop offers to enable the Vibe security plugin, that prompt comes from Mistral AI. The plugin is off by default. Use it in a local Code session to review a project you own or have permission to review.

### Enable the Vibe security plugin

1. Enable the plugin from the prompt, or open **Settings → Local Coding** and turn on **Enable Vibe security plugin**.
2. Start a new local Code session in the project you want to review.

To turn the plugin off, return to the same setting.

### Run a security review

Tell Vibe what to review. Name the changes, folder, or infrastructure files you want it to inspect. For example:

| Task                         | Example prompt                                                       |
| ---------------------------- | -------------------------------------------------------------------- |
| Review uncommitted changes   | Review my uncommitted changes for security issues.                   |
| Scan a folder                | Run a quick security scan of the `api` folder.                       |
| Map application entry points | Map the routes in this application and show who can call each one.   |
| Review infrastructure files  | Review the Terraform files in `infra` for overly broad permissions.  |
| Map infrastructure exposure  | Show which resources my Kubernetes manifests expose to the internet. |

### Interpret the findings

For a code review or repository scan, open `report.md` under `.sunfire/` in your repository. For an infrastructure review, read the findings in the conversation.

Use the cited file and line to check each finding before applying a suggested fix. A report with no findings doesn't establish that the project is secure.

### Limitations

The plugin reads project files. It doesn't run your application or connect to your cloud accounts. For example, it can review a serverless function's source code, but it can't verify permissions set only in your cloud console.

Infrastructure reviews cover Terraform files for Amazon Web Services, Google Cloud, and Kubernetes, plus plain Kubernetes manifests. The plugin reads those files without running `terraform`, `kubectl`, or cloud CLIs. You don't need those tools for the review.

### Related pages

- [Code on Desktop](/vibe/code/desktop)
- [Review changes and pull requests](/vibe/code/desktop/review-changes)
