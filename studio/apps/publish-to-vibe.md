# Publish to Vibe

Source: /studio/apps/publish-to-vibe

> Make a deployed app available in Vibe.

`mistral apps publish` adds a deployed app alias to the Vibe catalog. `mistral apps unpublish` removes its catalog entry without stopping the app.

> **Info:**
>
> Both commands appear after you sign in with `mistral login`, and they need that browser sign-in. An API key doesn't work for them.

### Publish a deployed app

First [deploy the app](/studio/apps/deploy), then run these commands from its project directory:

```bash
mistral login
mistral apps publish
```

The command reads the deployment binding saved in `mistral.json`. It doesn't build or redeploy the app. By default, it publishes the `production` alias. To publish another alias, pass `--alias`.

The entry inherits the app's title, description, and visibility. You must have permission to modify the source app. Users can only open apps that their account and organization allow.

### Find the app in Vibe

Open [Vibe Work](https://chat.mistral.ai/) with the account and organization that have access to the app, then find its published entry in the app catalog. If the app isn't available to the intended users, check its title and visibility in Studio.

The app's deployed URL works whether or not the app is published. To decide between an app and a plugin, see [Apps overview](/studio/apps).

### Unpublish

```bash
mistral apps unpublish
```

Unpublishing removes the catalog entry for the selected alias, not its deployment. You can publish the app again later. You can safely repeat either command for the same alias. If a draft or archived entry blocks publication, the CLI reports the conflict and prints the `unpublish` command that removes it.

### Automation

Both commands accept `--json` and return a nonzero exit code on failure. For flags, see the [CLI reference](/studio/mistral-cli/cli-reference#mistral-apps-publish).
