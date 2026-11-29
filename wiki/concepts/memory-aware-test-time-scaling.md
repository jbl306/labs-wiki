---
title: "Memory-Aware Test-Time Scaling"
type: concept
created: 2026-04-22
last_verified: 2026-11-29
source_hash: "cc019ccc844e500eb6aa81d3c894fe0e9a50548efe03fecb1eee785035e841d1"
sources:
  - raw/2026-04-22-250925140v2pdf.md
quality_score: 66
concepts:
  - test-time-scaling
  - agent-memory-frameworks
related:
  - "[[ReasoningBank]]"
  - "[[ReasoningBank: Scaling Agent Self-Evolving with Reasoning Memory]]"
  - "[[Agent Memory Frameworks]]"
tier: warm
tags: [test-time-scaling, agent-memory, scaling, inference]
---

# Memory-Aware Test-Time Scaling

Memory-aware test-time scaling (MaTTS) uses additional inference time to improve the experiences an agent stores. [[ReasoningBank]] retrieves relevant memories before a task and distills strategies after it. MaTTS gives the memory extractor more evidence to compare.

## Two ways to spend extra compute

- **Parallel scaling** runs several trajectories for the same task. Comparing their outcomes can reveal why a strategy worked or failed.
- **Sequential scaling** gives the agent opportunities to reflect on and refine its own attempt. Intermediate reflections can inform the memory it stores for future tasks.

## What the experiments measured

In the paper’s WebArena Shopping experiment with Gemini 2.5 Flash, increasing the scaling factor from one to five raised the parallel best-of-N success rate from 49.7% to 55.1%. Sequential refinement went from 49.7% to 54.5%. The parallel result counts the selected trajectory from multiple attempts, so the higher rate carries additional inference cost. The paper reports SWE-bench Verified results for the underlying memory framework separately. [ReasoningBank paper, §4.3](https://arxiv.org/html/2509.25140v2#S4.SS3)

## Sources

- [[ReasoningBank: Scaling Agent Self-Evolving with Reasoning Memory]]
