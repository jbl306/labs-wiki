---
title: ReasoningBank
type: entity
created: 2026-04-21
last_verified: 2026-11-29
source_hash: "7f458fbc43eb12081bf7c60e701ae04d31444abb737269de9bdf8000325a15a5"
sources:
  - raw/2026-04-22-reasoningbank-enabling-agents-to-learn-from-experience.md
  - raw/2026-04-22-250925140v2pdf.md
quality_score: 81
concepts:
  - agent-memory-frameworks
  - test-time-scaling
related:
  - "[[Agent Memory]]"
  - "[[Google Research]]"
  - "[[Memory-Aware Test-Time Scaling]]"
tier: hot
tags: [agent-memory, reasoning, framework, google-research, iclr-2026]
---

# ReasoningBank

ReasoningBank lets an agent retain strategies from previous tasks. After a run, a model judges its outcome and extracts a memory with a title, description, and explanation of what to try or avoid. The agent retrieves relevant items before later tasks. The paper compares this approach with trajectory retrieval ([[Synapse]]) and learning workflows from successful attempts ([[Agent Workflow Memory]]).

## Key Facts

| Field | Value |
| --- | --- |
| First public paper | September 29, 2025 |
| Authors | Siru Ouyang and colleagues at the University of Illinois Urbana-Champaign, Google, and Yale |
| Venue | ICLR 2026 |
| Code | [Research repository](https://github.com/google-research/reasoning-bank) |

## Evaluation

With Gemini 2.5 Flash, ReasoningBank improved success on WebArena by 8.3 percentage points over a memory-free agent. On SWE-bench Verified, the resolve rate increased from 34.2% to 38.8%, and mean execution steps fell from 30.3 to 27.5. These comparisons used the memory framework without extra scaling. [Paper, Tables 1 and 2](https://arxiv.org/html/2509.25140v2)

[[Memory-Aware Test-Time Scaling]] extends the framework by running additional trajectories or refining a single attempt. The authors measured this extension on WebArena. [Google Research’s account](https://research.google/blog/reasoningbank-enabling-agents-to-learn-from-experience/)

## Sources

- [[ReasoningBank: Scaling Agent Self-Evolving with Reasoning Memory]]
- [[ReasoningBank: Enabling agents to learn from experience]]
