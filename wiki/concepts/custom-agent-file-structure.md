---
title: "Custom Agent File Structure"
type: concept
created: 2026-04-08
last_verified: 2026-11-29
source_hash: "0b4ca1a6668a37f0034808e00b1b05c0b3c1e2f03f82902ed4971e8256ec3179"
sources:
  - raw/2026-04-07-custom-agents-in-vs-code.md
quality_score: 73
concepts:
  - custom-agent-file-structure
related:
  - "[[concepts/custom-agents-in-vs-code]]"
  - "[[sources/custom-agents-in-vs-code]]"
tier: hot
tags: [agent, vs-code, file-format, yaml, markdown]
---

# Custom Agent File Structure

A workspace agent can be shared as a Markdown file in `.github/agents/` with the suffix `.agent.md`. Its body describes the task and the result the agent should return. An optional YAML header supplies configuration. [[concepts/custom-agents-in-vs-code|Custom Agents in VS Code]] covers how to try it in chat.

## Example

```markdown
---
name: Reviewer
description: Review a change for missing error handling
tools: ['read', 'search']
---
Trace each changed error path to its caller. Report the file, the failure
a user would see, and any missing test. Leave the files unchanged.
```

Here `name` identifies the agent in the picker, `description` explains its purpose, and `tools` requests read and search capabilities. Check the tool names and field support for the selected harness. In the Local harness, the header can also declare [[Agent Handoffs in VS Code]]. [Microsoft’s agent guide](https://code.visualstudio.com/docs/agent-customization/custom-agents)

## Sources

- [[sources/custom-agents-in-vs-code|Microsoft guide captured in April 2026]]
