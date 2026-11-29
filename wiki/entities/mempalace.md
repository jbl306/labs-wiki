---
title: "MemPalace"
type: entity
created: 2026-04-11
last_verified: 2026-11-29
source_hash: "292adb6a15044843688d62e79f812fa01f743df73377c8a2c7f8e61040bf08c3"
sources:
  - raw/2026-04-22-copilot-session-labs-wiki-full-review-report-b585f2e1.md
  - raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-reworking-docs-for-copilot-opencode-4710bc64.md
  - raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-researching-mempalace-for-comparison-doc-50987160.md
  - raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-mempalace-phase-3-4-and-autoagent-research-5bfd2570.md
  - raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-installing-mempalace-beginning-migration-f4a540d2.md
  - raw/backfill-copilot-sessions-2026-04-18/2026-04-18-copilot-session-building-4-copilot-cli-custom-agents-4d3f83bc.md
  - raw/2026-04-18-copilot-session-fixing-mempalace-timeouts-d94dbf3b.md
  - raw/2026-04-18-copilot-session-session-wiki-promotion-405414ae.md
  - raw/2026-04-18-copilot-session-nba-ml-oom-fix-and-docs-cleanup-52d24b9f.md
  - raw/2026-04-18-copilot-session-homepage-overhaul-and-resource-tuning-79cdb38d.md
  - raw/2026-04-11-httpsgithubcommilla-jovovichmempalace.md
quality_score: 95
concepts:
  - mempalace
related:
  - "[[Palace Memory Architecture]]"
  - "[[AAAK Compression Dialect]]"
  - "[[Contradiction Detection Utility]]"
  - "[[milla-jovovich/mempalace]]"
  - "[[ChromaDB]]"
  - "[[MCP (MemPalace Control Protocol)]]"
tier: hot
tags: [ai, memory, tool, open-source]
---

# MemPalace

## Overview

MemPalace stores conversation and project text locally and retrieves it through semantic search. The [[Palace Memory Architecture]] organizes original text in drawers, grouped by topic and project. The project provides a CLI and a Model Context Protocol (MCP) server. Its default search backend is [[ChromaDB]]. [Project repository](https://github.com/MemPalace/mempalace)

## Benchmark

The maintainers report 96.6% recall at five on 500 LongMemEval questions using raw semantic search. This metric asks whether the relevant session appeared among the first five results. Answer generation is evaluated separately. [Upstream benchmark description](https://github.com/MemPalace/mempalace#benchmarks)

## Associated Concepts

- **[[Palace Memory Architecture]]** — Core architectural pattern implemented by MemPalace.
- **[[AAAK Compression Dialect]]** — Experimental compression layer for context injection.
- **[[Contradiction Detection Utility]]** — Fact-checking tool for memory validation.

## Related Entities

- **[[AAAK Compression Dialect]]** — co-mentioned in source (Tool)
- **[[ChromaDB]]** — co-mentioned in source (Tool)
- **[[MCP (MemPalace Control Protocol)|MemPalace MCP integration]]** — exposes memory operations to clients through the Model Context Protocol.

## Sources

- [[milla-jovovich/mempalace]] — where this entity was mentioned
- [[Copilot Session Checkpoint: Homepage Overhaul And Resource Tuning]] — additional source
- [[Copilot Session Checkpoint: NBA ML OOM Fix And Docs Cleanup]] — additional source
- [[Copilot Session Checkpoint: Session Wiki Promotion]] — additional source
- [[Copilot Session Checkpoint: Fixing MemPalace Timeouts]] — additional source
- [[Copilot Session Checkpoint: Building 4 Copilot CLI Custom Agents]] — additional source
- [[Copilot Session Checkpoint: Installing MemPalace, Beginning Migration]] — additional source
- [[Copilot Session Checkpoint: MemPalace Phase 3-4 and AutoAgent Research]] — additional source
- [[Copilot Session Checkpoint: Researching MemPalace for Comparison Doc]] — additional source
- [[Copilot Session Checkpoint: Reworking Docs for Copilot/OpenCode]] — additional source
- [[Copilot Session Checkpoint: labs-wiki full review report]] — additional source
