# labs-wiki

A personal LLM-powered knowledge wiki based on [Karpathy's LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) pattern, enhanced with best-of-breed features from top community implementations.

## How It Works

```mermaid
graph LR
    subgraph "Capture"
        P[📱 Phone] --> API[Ingest API]
        B[💻 Browser] --> API
        T[⌨️ Terminal] --> API
    end

    subgraph "Auto-Ingest"
        API --> RAW[raw/]
        RAW --> W[File Watcher]
        W --> LLM[Codex CLI Compilation]
    end

    subgraph "Wiki"
        LLM --> S[wiki/sources/]
        LLM --> C[wiki/concepts/]
        LLM --> E[wiki/entities/]
    end

    style RAW fill:#e1f5fe
    style S fill:#f3e5f5
    style C fill:#f3e5f5
    style E fill:#f3e5f5
    style API fill:#e8f5e9
```

**Sources** are captured from any device via the Ingest API → written to `raw/` → **automatically processed** by the auto-ingest service through Codex CLI → wiki pages created with cross-references. Twitter/X and GitHub repo URLs get specialized deterministic fetch/extraction before compilation. **AGENTS.md** defines the schema that all AI tools follow.

## Architecture

```
labs-wiki/
├── raw/                    # Layer 1: Source documents + durable URL snapshots
│   └── assets/             # Binary files (images, PDFs)
├── wiki/                   # Layer 2: LLM-compiled knowledge
│   ├── sources/            # Source summaries (1:1 with raw/)
│   ├── concepts/           # Concept deep-dives
│   ├── entities/           # Named entities (tools, people, orgs)
│   ├── synthesis/          # Cross-cutting analysis
│   ├── index.md            # Auto-generated topic-clustered catalog
│   └── log.md              # Structured audit log
├── templates/              # Page templates with frontmatter
├── scripts/                # Python utilities (scaffold, lint, index, auto-ingest)
├── wiki-ingest-api/        # FastAPI capture service
├── Dockerfile.auto-ingest  # Auto-ingest watcher service
├── docs/                   # Documentation
├── agents/                 # Domain personas
└── AGENTS.md               # Universal schema (Layer 3)
```

## Quick Start

```bash
# Clone the repo
git clone https://github.com/jbl306/labs-wiki.git
cd labs-wiki

# Run setup (validates structure)
./setup.sh

# Add a source (auto-processed by the watcher service within seconds)
cat > raw/2025-07-17-interesting-paper.md << 'EOF'
---
title: "Interesting Paper"
type: file
captured: 2025-07-17T10:00:00Z
source: manual
tags: [ml, research]
status: pending
---

See `raw/assets/interesting-paper.pdf`
EOF

# Sources with status: pending are auto-ingested by the wiki-auto-ingest
# Docker service. Supported document assets (PDF/DOCX/PPTX/XLSX/XLS and
# similar text-like formats) are converted to markdown and persisted back
# into raw/ before wiki compilation. Or process manually:
python3 scripts/auto_ingest.py raw/2025-07-17-interesting-paper.md
```

## Capture Sources

Add sources from anywhere — they're automatically processed into wiki pages:

| Channel | How | Processing |
|---------|-----|------------|
| 📱 Phone | iOS Shortcut / Android Share Sheet → ingest API | ⚡ Auto |
| 💻 Browser | Bookmarklet → ingest API | ⚡ Auto |
| ⌨️ Terminal | `wa url https://...` or `waf paper.pdf` | ⚡ Auto |
| 🔗 GitHub | Create issue with `ingest` label | ⚡ Auto |
| 📝 Manual | Create `.md` file in `raw/` | ⚡ Auto |
| 🐦 Twitter/X | Share tweet URL → fxtwitter API extracts text + images | ⚡ Auto |
| 🐙 GitHub Repo | Share repo URL → REST API fetches README + metadata | ⚡ Auto |

The `wiki-auto-ingest` Docker service watches `raw/` and processes new pending sources through the `codex-cli` backend by default. It preserves **source-aware routing** for priority, source class, and reasoning effort: checkpoint exports and MemPalace bridge exports use the lighter path, standard URLs/repos use the default path, and document-heavy sources such as PDFs receive higher reasoning effort. Twitter/X and GitHub repo URLs are handled by specialized deterministic extractors. For `type: url` sources, the normalized fetched body is persisted back into a deterministic fetched-content block in `raw/` so later re-ingest can reuse the durable snapshot without a fresh network round-trip. For `type: file` sources that reference `raw/assets/...`, supported document formats are converted through MarkItDown and persisted back into a deterministic extracted-content block before wiki compilation.

For targeted reruns:

```bash
# Reprocess one raw file even if it is already marked ingested
python3 scripts/auto_ingest.py raw/2025-07-17-interesting-article.md --project-root . --force

# Re-fetch the live URL and replace the persisted fetched-content block
python3 scripts/auto_ingest.py raw/2025-07-17-interesting-article.md --project-root . --force --refresh-fetch

# Validation rerun: update raw snapshot and pages without polluting wiki/log.md or sending notifications
python3 scripts/auto_ingest.py raw/2025-07-17-interesting-article.md --project-root . --force --refresh-fetch --validation-run

# Rebuild Copilot checkpoint source pages from durable raw summaries without
# calling the Codex/GitHub Models compile path
python3 scripts/reprocess_checkpoint_raws.py --only-pending

# Audit every synthesis page, or strictly validate one newly created page
python3 scripts/audit_synthesis.py --json-out reports/synthesis-audit.json
python3 scripts/audit_synthesis.py --page wiki/synthesis/example.md --strict
```

`--validation-run --force` republishes accepted changes for a single raw file. For an isolated extraction check, use a disposable checkout and isolate external services. See the [validation-run behavior](docs/workflows.md#validation-run-policy).

See [docs/capture-sources.md](docs/capture-sources.md) for setup instructions.

## Wiki operations

Run commands from the repository root. The [workflow guide](docs/workflows.md) covers targeted ingest, audits, and page updates.

| Task | Entry point |
|------|-------------|
| Initialize missing directories and seed files | `python3 scripts/scaffold.py` |
| Process one source | `python3 scripts/auto_ingest.py raw/example.md` |
| Search and read wiki pages | Wiki MCP tools `wiki_search` and `wiki_read` |
| Check wiki health | `python3 scripts/lint_wiki.py` |
| Revise a page | [Wiki Update persona](agents/wiki-update.agent.md) |
| Coordinate maintenance | [Wiki Orchestrate persona](agents/wiki-orchestrate.agent.md) |

## Services

| Service | Purpose |
|---------|---------|
| `wiki-ingest-api` | FastAPI — receives sources from all capture channels |
| `wiki-auto-ingest` | File watcher — auto-processes pending sources via Codex CLI |

## Toolchain

Global `/home/jbl/.codex/AGENTS.md` owns shared policy. Codex CLI uses the repository schema for unattended processing:

| Tool | Config |
|------|--------|
| Codex CLI | `AGENTS.md` + `scripts/prompts/wiki_ingest_proposal_prompt.md` |

## Memory Model

- **Provenance:** every wiki page traces to sources via `sources:` frontmatter
- **Staleness:** pages not verified in 90+ days are flagged
- **Quality:** 0–100 score derived from links, sources, body length, verification date, knowledge state, and specific claims
- **Synthesis evidence:** new synthesis pages declare within- vs cross-source
  scope and include a claim-level Evidence Map; `scripts/audit_synthesis.py`
  evaluates provenance, grounding, depth, and title quality
- **Tiers:** hot → established → core → workflow (consolidation over time)
- **Checkpoint policy:** Copilot `project-progress` checkpoints are compressed into archived source pages; planning-only checkpoints keep the summary but do not mint standalone concept/entity pages, and checkpoint source pages carry `knowledge_state: planned|executed|validated` separately from structural quality
- **Codex session memory:** native Stop and PreCompact hooks save selected, evidence-backed Labs Wiki checkpoints to MemPalace. Execution state stays explicit; these checkpoints do not automatically publish wiki sources or pages. See [Codex durable session memory](docs/codex-durable-memory.md) for the adapter, scope, and checks.

See [docs/memory-model.md](docs/memory-model.md) for details.

## Knowledge Graph

The knowledge graph links all wiki pages by wikilinks and tier co-occurrence, runs community detection, and identifies checkpoint health.

The [graph explorer](https://graph.jbl-lab.com/) groups pages into constellations. Colors identify communities, larger stars have more links, and lines show actual connections. The layout adapts to the screen, so use **Path** to check how pages connect. **Health** switches colors to checkpoint classes and shows disagreements in the page reader.

- Open **Explore** to filter by community. Select the same community again to clear it. Press `/` to search by title or tag, then Enter to read a page. **Ask the graph** takes a question.
- On a phone, drag to pan and pinch to zoom, including over a label. Tap a star or label to read the page. Expand the reader for more space or close it to return to the map.

```bash
# Build the graph and generate the checkpoint tracker report
python3 wiki-graph-api/graph_builder.py \
  --wiki wiki \
  --cache wiki-graph-api/.cache \
  --out wiki/graph/graph.json
```

This writes `wiki/graph/graph.json` and auto-generates `reports/checkpoint-graph-tracker.md`.

### Checkpoint graph tracker

`reports/checkpoint-graph-tracker.md` is a **report-only** file written on every graph build. It compares the graph-derived recommendation (`keep` / `compress` / `merge` / `archive`) against the heuristic baseline from each checkpoint's frontmatter (`checkpoint_class` + `retention_mode`). It does **not** rewrite any wiki page or retention setting. Use it to evaluate whether the graph and heuristic layers agree before deciding on policy changes.

See [docs/workflows.md](docs/workflows.md) for the full graph build workflow.

## Inspiration

Built on research from:
- [Karpathy's LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) — three-layer architecture
- [rohitg00/agentmemory](https://github.com/rohitg00/agentmemory) — provenance, staleness, quality scoring
- [NicholasSpisak/second-brain](https://github.com/NicholasSpisak/second-brain) — idempotent setup, sub-organization
- [NicholasSpisak/claude-code-subagents](https://github.com/NicholasSpisak/claude-code-subagents) — agent personas

## License

[MIT](LICENSE)
