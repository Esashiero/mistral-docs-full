# SDK and control plane compatibility

Source: /studio/agents/reference/compatibility

> Which Agents SDK versions each Mistral platform supports, and what happens when the SDK is newer than the platform's control plane.

Each Mistral platform supports a range of Agents SDK (`mistralai-agents`) versions. The range covers
the programs that start and read sessions, and the agents you deploy with Studio (self-hosted or
Mistral-managed). The platform's [control plane](/studio/agents/learn/where-it-runs) is the part
that registers your agents and stores their sessions.

| Platform | Agents SDK |
| --- | --- |
| api.mistral.ai | 1.1.0 or later |
| Mistral AI Suite 2026.11 | 1.2.0 or later |
| Mistral AI Suite 2026.8 | 1.1.0 or later, with a newer control plane image, best effort |

Mistral AI Suite 2026.8 ships a control plane that predates Agents SDK 1.1.0.

### When the platform is newer than the SDK

You can keep an SDK version as long as the platform lists it above: agents you deployed and programs
you wrote keep working while the platform updates. Stable names change only in a new major SDK
version; experimental names follow [their own rules](/studio/agents/reference/experimental).

On api.mistral.ai, every release of the current major from 1.1.0 keeps working until a new major
ships. After that, the previous major keeps working until the last Mistral AI Suite release that
supports it reaches its end of support.

A platform refuses `mistral agents deploy` and `mistral agents serve` from an SDK older than its range. The message
names the version to install.

### When the SDK is newer than the control plane

A control plane, such as a Mistral AI Suite install, can be older than your SDK. Your agent still
deploys and runs when it uses only what that control plane supports. When it needs more,
`mistral agents deploy` and `mistral agents serve` stop before the agent registers, and the message says what to
upgrade or remove. See
[When the control plane is older than the SDK](/studio/agents/learn/where-it-runs/deploy#when-the-control-plane-is-older-than-the-sdk).

### Next

- [Run modes](/studio/agents/learn/where-it-runs): where your agent and the control plane run.
