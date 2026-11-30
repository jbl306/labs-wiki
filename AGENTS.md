# labs-wiki — Agent Schema

> Universal schema for all AI agents operating in this repository.
> Shared workflow and testing policy: `/home/jbl/.codex/AGENTS.md`.

## Project Overview

labs-wiki is a personal LLM-powered knowledge wiki based on [Karpathy's LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) pattern. Sources go in, compiled knowledge pages come out. The LLM incrementally builds and maintains a persistent wiki — a structured, interlinked collection of markdown pages that compounds over time.

> "The wiki is a persistent, compounding artifact." — The key difference from RAG: knowledge is compiled once and kept current, not re-derived on every query.

### Three-Layer Architecture

```
raw/       → Layer 1: Source documents + durable URL/file snapshots (inbox)
wiki/      → Layer 2: LLM-compiled knowledge pages (the artifact)
AGENTS.md  → Layer 3: Schema, conventions, and workflows (this file)
```

- **Layer 1** is your source of truth — agents preserve captured content and may only update `status` plus the deterministic fetched-content block for `type: url` sources and deterministic extracted-content block for `type: file` asset-backed sources
- **Layer 2** is LLM-owned — it creates, updates, and maintains everything here
- **Layer 3** is co-evolved — you and the LLM refine the schema as patterns emerge

### How Sources Enter the Wiki

```
Android Share / Browser / CLI / API
        │
        ▼
  wiki-ingest-api (FastAPI, Docker)
        │
        ▼
  raw/YYYY-MM-DD-<slug>.md  (status: pending)
        │
        ▼
  wiki-auto-ingest (Docker sidecar, file watcher)
        ├── Detects new pending file (~5s)
        ├── Smart URL fetch (Twitter/GitHub/HTML+vision)
        ├── LLM compilation via Codex CLI
        ├── Generates wiki pages from templates
        ├── Updates index, log, cross-references
        └── Marks raw source → status: ingested
```

**Primary path:** Fully automated. Drop a source → wiki pages appear.
For one pending source, run `python3 scripts/auto_ingest.py raw/example.md` from the repository root.

### Services

| Service | Container | Purpose |
|---------|-----------|---------|
| `wiki-ingest-api` | Docker | HTTP API for capturing sources into `raw/` |
| `wiki-auto-ingest` | Docker sidecar | Watches `raw/`, auto-processes pending sources via Codex CLI |

---

## Wiki Conventions

### Page Types

| Type | Directory | Purpose |
|------|-----------|---------|
| `source` | `wiki/sources/` | 1:1 summary of a raw document |
| `concept` | `wiki/concepts/` | Deep-dive on a technique or idea |
| `entity` | `wiki/entities/` | Named thing (tool, person, org) |
| `synthesis` | `wiki/synthesis/` | Cross-cutting comparison or analysis |

### Naming Rules

- **Filenames:** `kebab-case.md` (e.g., `positional-encoding.md`)
- **Frontmatter titles:** Title Case (e.g., `"Positional Encoding"`)
- **Wikilinks:** `[[Page Title]]` — Obsidian-compatible
- **Raw sources:** `YYYY-MM-DD-<slug>.md` (e.g., `2025-07-17-rope-paper.md`)
- **Assets:** `raw/assets/<uuid>.<ext>` for binary files

### Wiki Page Frontmatter

Every page in `wiki/` must have this frontmatter:

```yaml
---
title: "Page Title"
type: concept                   # source | concept | entity | synthesis
created: 2025-07-17
last_verified: 2025-07-17       # staleness tracking
source_hash: "a1b2c3d4"        # SHA-256 of source content
sources:                        # provenance chain
  - raw/original-document.md
quality_score: 85               # 0-100 lint score
concepts:                       # extracted concepts for index clustering
  - concept-one
  - concept-two
related:                        # wikilinks for graph view
  - "[[Related Page]]"
tier: established               # hot | established | core | workflow
tags: [topic, subtopic]
# Required on synthesis pages:
evidence_scope: cross-source       # cross-source | within-source
evidence_source_count: 2           # unique raw paths in sources
evidence_origin_family_count: 2    # independent upstream domains/channels
---
```

**Required fields:** `title`, `type`, `created`, `last_verified`, `source_hash`,
`sources`, `concepts`, `related`, `tier`, and `tags`
To persist recalculated `quality_score` values during score maintenance, run `python3 scripts/lint_wiki.py --write-scores`.

Synthesis pages additionally require `evidence_scope`, `evidence_source_count`,
`evidence_origin_family_count`,
and an `## Evidence Map` that maps each key insight to wiki pages, raw
provenance, and confidence/limitations. Run
`python3 scripts/audit_synthesis.py --page <path> --strict` before accepting a
new synthesis page.

### Raw Source Frontmatter

Files in `raw/` have a different schema:

```yaml
---
title: "Source Title"
type: url                       # url | text | note | file
captured: 2025-07-17T03:15:00Z
source: android-share           # capture channel
url: "https://..."              # for url type
content_hash: "sha256:a1b2c3..."
tags: [ml, transformers]
status: pending                 # pending | ingested | failed
---
```

`type: url` sources may also carry a deterministic `fetched-content` block, and
`type: file` sources that reference `raw/assets/...` may carry a deterministic
`extracted-content` block. Those blocks are owned by the automation layer and
hold the durable markdown body used for wiki compilation.

### Consolidation Tiers

| Tier | Meaning | Criteria |
|------|---------|----------|
| `hot` | Recently added, not yet verified | Created within last 7 days |
| `established` | Verified, actively referenced | Has cross-references, verified within 90 days |
| `core` | Foundational knowledge | Referenced by 3+ pages, rarely changes |
| `workflow` | Operational procedures | Setup guides, how-tos, process docs |

---

## Workflows

### Auto-Ingest (Primary Path)

The `wiki-auto-ingest` Docker service handles source processing automatically:

1. File watcher detects new/modified `.md` in `raw/` with `status: pending`
2. **Smart URL fetch** based on URL type:
   - **Twitter/X** (twitter.com, x.com, t.co) → fxtwitter API for tweet text, author, media URLs
   - **GitHub repos** (github.com/owner/repo) → REST API for metadata + README
   - **GitHub gists** → raw content fetch
   - **HTML pages** → fetch + structure-aware normalization + og:image/img extraction
   - **Document binaries** (PDF, DOCX, PPTX, XLSX/XLS, EPUB) → MarkItDown conversion to markdown
3. **Source enrichment** — persists fetched/extracted markdown snapshots, including image URLs when present
4. **LLM compilation** (Codex CLI, source-aware priority + effort routing) → wiki source/concept/entity/synthesis pages
5. **Page generation** from templates → source page + concept pages + entity pages
6. **Cross-referencing** — bidirectional `[[wikilinks]]` between related pages
7. **Validation** — validates every backend result against the shared JSON Schema,
   checks reported paths, contains provenance to existing `raw/*.md` files, and
   enforces exact claim-level Evidence Map coverage for new synthesis
8. **Index gate** — regenerates `wiki/index.md`; failures leave the raw source pending
9. **Orchestrator finalization** — only after deterministic gates, append
   `wiki/log.md`, mark the raw source `ingested`, and notify
10. **Path-limited commit** — commits only the validated manifest paths even if
    unrelated files were already staged

**Backend routing:** default `WIKI_INGEST_BACKEND=codex-cli`; `copilot-cli` and legacy GitHub Models remain compatibility paths.
**Config:** `WIKI_INGEST_BACKEND`, `WIKI_INGEST_MODEL`, `CODEX_MODEL`, `WIKI_INGEST_EFFORT`, `WIKI_INGEST_MODEL_OVERRIDE`, `CODEX_MODEL_OVERRIDE`, `GITHUB_MODELS_TOKEN`/`GITHUB_TOKEN` for token-requiring compatibility backends, `DEBOUNCE_SECONDS`

### Manual Ingest

For targeted re-processing or when auto-ingest is not running:

**Phase 1: EXTRACT**
1. Read source from `raw/`
2. Compute SHA-256 hash — compare with `source_hash` in existing wiki page
3. If hash unchanged → skip (incremental compilation)
4. Extract: concepts, entities, facts, key claims
5. Identify which existing wiki pages are related

**Phase 2: COMPILE**
1. For each extracted concept/entity without a wiki page → create one using `templates/`
2. For existing wiki pages with new information → merge (don't overwrite, append with source attribution)
3. Create `wiki/sources/<slug>.md` — 1:1 summary of the raw source
4. Update `[[wikilinks]]` in all affected pages
5. Append operation to `wiki/log.md`
6. Rebuild `wiki/index.md`

**Deterministic checkpoint refresh:**
- For Copilot checkpoint raws that already contain durable structured summaries,
  prefer `python3 scripts/reprocess_checkpoint_raws.py` when you need to refresh
  `wiki/sources/copilot-session-checkpoint-*.md` without calling the Codex or
  GitHub Models compile path.

**Post-Ingest Entity Enrichment:**

After ingesting new sources, run `python3 scripts/enrich_entity_facts.py` to deterministically backfill null/Unknown values in the Key Facts tables of entity pages. The enricher:
- Parses each `wiki/entities/*.md` and identifies missing values (Created, Creator, URL, Status)
- Scans linked source pages for frontmatter (source_url, publication date, authors)
- Applies heuristics: GitHub URLs → Creator field; arxiv IDs → Created date; Google Research blog → Creator = "Google Research"
- No LLM calls — purely deterministic, stateless enrichment
- Reports stats: `enriched N entities, M fields filled`

This is useful after manual ingest or when sources already have rich metadata that can be extracted deterministically.

**Rules:**
- Never manually rewrite files in `raw/`; the only automated edits are `status` updates plus replacement of the deterministic fetched-content block for `type: url` sources and deterministic extracted-content block for `type: file` asset-backed sources
- Every fact in a wiki page must trace to a source via `sources:` field
- One raw source may produce multiple wiki pages (concepts, entities)
- Always update `wiki/log.md` with timestamp, operation, and targets, **unless running in `--validation-run` mode** (validation reruns suppress the normal completion log and notification)
- The Codex subprocess must not update raw status or `wiki/log.md`; those are
  transaction boundaries owned by the Python orchestrator after output and page
  validation pass

### Synthesis Workflow

Create synthesis only when the source supports a defensible decision,
trade-off, recurring pattern, mechanism, or contradiction. Two extracted
concepts alone are not a synthesis trigger.

1. Search existing synthesis pages before creating another.
2. Build a targeted evidence packet of 2–6 relevant wiki pages.
3. `evidence_scope: cross-source` is allowed only with two or more independent
   origin families (different upstream domains/channels). Multiple files from
   one session/checkpoint family remain `evidence_scope: within-source`.
4. Use a topic- or decision-shaped title under 100 characters.
5. Include 4–6 comparison dimensions, 3–5 grounded insights, and an Evidence
   Map with explicit confidence/limitations.
6. Run `python3 scripts/audit_synthesis.py --page <path> --strict` and fix all
   failures before reporting success.

### Validation-Run Mode

Use `--validation-run --force` (and optionally `--refresh-fetch`) for write-enabled reruns of a single raw
file, such as verifying improved extraction or image ranking after a follow-up pass. Behavior:

- Updates the raw fetched-content block and wiki pages as normal
- **Suppresses** `wiki/log.md` append and ntfy notifications
- The Codex transaction refreshes the index, graph, and tracker and can replay pending knowledge-graph facts. Use a disposable project root with isolated services for extraction checks.

### Query Workflow

1. Use `wiki_search` to rank catalog entries. Start with a small result limit and filter by `page_type` when known. For a detail inside a page, use `mode="full_text"`.
2. Pass a returned page path to `wiki_read` and select the section or lines needed. For local discovery, search `wiki/index.md` for relevant descriptions.
3. Synthesize answer from page content
4. Cite sources using `[[wikilinks]]`
5. If information is insufficient, say so — don't hallucinate
6. **Good answers can be filed back as wiki pages** — comparisons, analyses, and connections should compound in the knowledge base

### Lint Workflow

Check all pages in `wiki/` for:

| Check | Severity | Rule |
|-------|----------|------|
| Missing required frontmatter | Error | `title`, `type`, `created`, `sources` must exist |
| Broken wikilinks | Error | Every `[[Link]]` must resolve to an existing page |
| Orphan pages | Warning | Every page should appear in `index.md` |
| Stale pages | Warning | `last_verified` > 90 days ago |
| Missing provenance | Error | `sources:` must have at least one entry |
| Low quality score | Warning | `quality_score` < 50 flagged for review |

The linter calculates the 0–100 quality score using the [scoring rubric](docs/memory-model.md#quality-scoring).

### Update Workflow

1. Identify the page to update
2. Make changes, preserving the provenance chain
3. Update `source_hash` if the underlying raw source changed
4. Bump `last_verified` to today
5. Update `related:` links if cross-references changed
6. Append operation to `wiki/log.md`

### Orchestrate Workflow

Follow the [Wiki Orchestrate persona](agents/wiki-orchestrate.agent.md) for multi-step work.

- **Audit** — run `python3 scripts/lint_wiki.py` and report findings and proposed fixes.
- **Maintenance** — review stale claims against their sources before updating `last_verified`. Review tier changes with the Wiki Curator and rebuild the index after changes that affect it.
- **Manual ingest** — when the watcher is down, run `python3 scripts/auto_ingest.py raw/example.md` for the selected source.

---

## Index and Log Maintenance

### index.md

Auto-generated catalog of all wiki pages. Format:

```markdown
# Wiki Index

## Concepts
- [[concepts/positional-encoding|Positional Encoding]] — How transformers encode sequence position (T:established, score: 85)
- [[concepts/attention-mechanisms|Attention Mechanisms]] — Multi-head attention deep-dive (T:established, score: 90)

## Entities
- [[entities/pytorch|PyTorch]] — Deep learning framework by Meta (T:established, score: 78)

## Sources
- [[sources/rope-paper|RoPE Paper Summary]] — Summary of arxiv:2104.09864 (T:hot, score: 72)

## Synthesis
- [[synthesis/attention-vs-ssm|Attention vs SSM]] — Comparing attention and state-space models (T:established, score: 88)
```

**Rules:**
- Cluster by page type (concepts, entities, sources, synthesis)
- Include one-line summary, tier, and quality score
- Sort alphabetically within each cluster
- Rebuilt automatically after every ingest operation

### log.md

Structured audit log. Every operation appends an entry:

```yaml
- timestamp: 2025-07-17T14:30:00Z
  operation: ingest
  agent: auto-ingest
  targets:
    - wiki/concepts/positional-encoding.md
    - wiki/sources/rope-paper.md
  source: raw/2025-07-17-rope-paper.md
  status: success
  notes: "Created 2 new pages, updated index"
```

---

## Agent Personas

Domain personas are defined in `agents/`; global AGENTS.md owns workflow and testing policy.

| Agent | File | Primary Role |
|-------|------|-------------|
| wiki-capture | `agents/wiki-capture.agent.md` | Quick-capture URLs/text into `raw/` |
| wiki-ingest | `agents/wiki-ingest.agent.md` | Manual two-phase pipeline fallback |
| wiki-query | `agents/wiki-query.agent.md` | Search and synthesize answers |
| wiki-lint | `agents/wiki-lint.agent.md` | Quality audit, broken links, staleness |
| wiki-update | `agents/wiki-update.agent.md` | Revise pages, preserve provenance |
| wiki-curator | `agents/wiki-curator.agent.md` | Gap analysis, synthesis, consolidation |
| wiki-orchestrate | `agents/wiki-orchestrate.agent.md` | Multi-step maintenance workflows |

---

## Context and session memory

Use scoped MemPalace recall for relevant prior decisions and Wiki search/read for
curated knowledge. Load only results needed for the task and verify mutable facts
live. No fixed startup sequence or unrelated memory search is required.

Codex follows [the selective checkpoint contract](docs/codex-session-memory.md).
This is the single Codex session-memory write path: stage verified milestones and
let Stop/PreCompact save them with duplicate protection. Do not also write a diary,
direct drawer, or wiki source for the same checkpoint. Other clients and publication
workflows require their own authorization. Skill maintenance and lesson-log writes
also require user authorization; finding an improvement does not grant it.

## Context-Engineering Skill Routing

- Agent instructions, prompt templates, and skill packaging → `context-fundamentals`, `tool-design`, `filesystem-context`
- Multi-agent wiki orchestration, memory flows, or hosted automation → `multi-agent-patterns`, `memory-systems`, `hosted-agents`, `project-development`, `latent-briefing`
- Context-debugging, compression, or evaluation loops → `context-degradation`, `context-compression`, `context-optimization`, `evaluation`, `advanced-evaluation`

## Validation Rules

For changes to wiki content, preserve these validation gates:

1. All wiki pages have valid frontmatter with required fields
2. No broken `[[wikilinks]]` — every link resolves to an existing page
3. No orphan pages — every wiki page appears in `index.md`
4. Provenance intact — every wiki page has `sources:` with at least one entry
5. `wiki/log.md` has an entry for the operation, except `--validation-run` reruns.
   For auto-ingest, the Python orchestrator owns this write after validation; the
   Codex subprocess must not write it.
6. `wiki/index.md` reflects all current pages

Run `python3 scripts/lint_wiki.py` for frontmatter, link, score and staleness checks. Verify source provenance, the index, and the operation log against the rules above.

---

## Lessons

When the user authorizes lesson recording, append reusable corrections to
`tasks/lessons.md` using [the lesson format](../.github/context/lesson-format.md).
Preserve existing entries and exclude secrets. Ordinary debugging or instruction
maintenance does not require a separate lesson-log write.
