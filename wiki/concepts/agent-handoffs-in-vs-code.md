---
title: "Agent Handoffs in VS Code"
type: concept
created: 2026-04-08
last_verified: 2026-11-29
source_hash: "0b4ca1a6668a37f0034808e00b1b05c0b3c1e2f03f82902ed4971e8256ec3179"
sources:
  - raw/2026-04-07-custom-agents-in-vs-code.md
quality_score: 73
concepts:
  - agent-handoffs-in-vs-code
related:
  - "[[concepts/custom-agents-in-vs-code]]"
  - "[[sources/custom-agents-in-vs-code]]"
tier: hot
tags: [workflow, ai, vs-code, handoff, automation]
---

# Agent Handoffs in VS Code

A handoff lets someone continue a conversation with another custom agent after reviewing the previous response. For example, a planning agent can offer to pass its plan to an implementation agent. Microsoft documents the `handoffs` field for the Local harness. [Microsoft’s handoff guide](https://code.visualstudio.com/docs/agent-customization/custom-agents#_handoffs)

## Configuring the transition

Add a `handoffs` list to the YAML header of the first agent’s file. The following entry assumes that the workspace defines a target agent called `implementation`.

```yaml
handoffs:
  - label: Implement plan
    agent: implementation
    prompt: Implement the reviewed plan.
    send: false
```

After the planning agent responds, the user can select **Implement plan**. The target agent receives the conversation context and a prefilled prompt. With `send: false`, the user can edit the prompt before submitting it. Setting `send: true` submits it when the user selects the handoff.

## Sources

- [[concepts/custom-agents-in-vs-code|Custom Agents in VS Code]] describes how to define the two agents.
- [[sources/custom-agents-in-vs-code|Microsoft guide captured in April 2026]]
