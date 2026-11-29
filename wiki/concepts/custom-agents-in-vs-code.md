---
title: "Custom Agents in VS Code"
type: concept
created: 2026-04-08
last_verified: 2026-11-29
source_hash: "0b4ca1a6668a37f0034808e00b1b05c0b3c1e2f03f82902ed4971e8256ec3179"
sources:
  - raw/2026-04-07-custom-agents-in-vs-code.md
quality_score: 70
concepts:
  - custom-agents-in-vs-code
related:
  - "[[Custom Agent File Structure]]"
  - "[[Agent Handoffs in VS Code]]"
  - "[[sources/custom-agents-in-vs-code]]"
tier: hot
tags: [ai, vs-code, agent, workflow, security, customization]
---

# Custom Agents in VS Code

A custom agent in [[Visual Studio Code]] gives a recurring task its own instructions and tool choices. For example, a review agent can read code and search for its callers. A separate implementation agent can edit the files named in the review.

## Defining an agent

A project can share an agent in `.github/agents/<name>.agent.md`. The Markdown body tells the agent how to do the work. An optional YAML header sets fields such as `name`, `description`, and `tools`. See [[Custom Agent File Structure]].

## Trying it in a workspace

Select the agent in a new chat, attach a small file, and give it a task that exercises its role. For a read-only reviewer, check both the findings and the tools it used. This distinguishes an agent that appears in the picker from one that behaves as intended.

The Local harness supports [[Agent Handoffs in VS Code]] for workflows such as reviewing a plan before sending it to an implementation agent. The fields an agent can use depend on the selected harness. [Microsoft’s custom agent guide](https://code.visualstudio.com/docs/agent-customization/custom-agents)

## Sources

- [[sources/custom-agents-in-vs-code|Microsoft guide captured in April 2026]]
