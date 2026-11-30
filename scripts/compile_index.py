#!/usr/bin/env python3
"""Compile and read the Markdown catalog of canonical wiki pages."""

import argparse
import html
import re
import stat
import tempfile
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from pathlib import Path

from wiki_links import strip_fenced_code, wiki_markdown_pages


PAGE_TYPES = {"concepts": "concept", "entities": "entity", "sources": "source", "synthesis": "synthesis"}
_ROW = re.compile(
    r"^- \[\[([^|\[\]]+)\|([^\[\]]+)\]\](?: — (.+?))?"
    r"(?: \((?:T:([^(),]+)(?:, score: ([0-9]{1,3}))?|score: ([0-9]{1,3}))\))?$"
)
_TITLE_ESCAPES = str.maketrans({
    "&": "&amp;", "[": "&#91;", "]": "&#93;", "|": "&#124;", "<": "&lt;", ">": "&gt;",
})
_DESCRIPTION_LIMIT = 220


@dataclass(frozen=True)
class CatalogRow:
    path: str
    title: str
    description: str
    tier: str
    score: int | None
    page_type: str


def iter_catalog_rows(lines: Iterable[str]) -> Iterator[CatalogRow]:
    """Read path-qualified rows under their matching headings; never resolve a title."""
    category = ""
    for raw_line in lines:
        line = raw_line.rstrip("\r\n")
        if line.startswith("#"):
            category = line[3:].lower() if line.startswith("## ") else ""
            continue
        if category not in PAGE_TYPES or not (match := _ROW.fullmatch(line)):
            continue
        target, alias, description, tier, tier_score, standalone_score = match.groups()
        parts = target.split("/")
        if (
            len(parts) < 2 or parts[0] != category or target.endswith(".md")
            or any(part in {"", ".", ".."} for part in parts)
            or any(ch in target for ch in "#\\\x00")
        ):
            continue
        score = tier_score or standalone_score
        yield CatalogRow(
            path=target + ".md", title=html.unescape(alias), description=description or "",
            tier=tier or "", score=int(score) if score else None, page_type=PAGE_TYPES[category],
        )


def _plain_excerpt(text: str) -> str:
    """Convert an existing paragraph to a bounded, single-line catalog description."""
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[\[([^\[\]]+)\]\]", lambda m: m[1].split("|", 1)[-1], text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"(`+)(.+?)\1", r"\2", text)
    text = re.sub(r"(\*\*|__|\*)(\S(?:.*?\S)?)\1", r"\2", text)
    text = " ".join(text.split())
    # A checkpoint may open with a host login before describing the actual work.
    # Keep the subsequent account of the work when the page supplies it.
    opener = re.match(r"^(.+?[.!?])\s+(?=[A-Z])(.+)$", text)
    if opener and re.search(r"[\w.-]+@(?:\d{1,3}\.){3}\d{1,3}\b", opener[1]):
        text = opener[2]
    if len(text) <= _DESCRIPTION_LIMIT:
        return text
    prefix = text[:_DESCRIPTION_LIMIT]
    # Prefer complete sentences; a long first sentence gets a marked word-boundary cut.
    sentences = list(re.finditer(r"[.!?][’'\"”]?(?=\s+[A-Z]|$)", prefix))
    if sentences and sentences[-1].end() >= 90:
        return prefix[:sentences[-1].end()]
    words, space, _ = prefix.rpartition(" ")
    return (words.rstrip(",;:") if space else prefix[:-1]) + "…"


def page_description(fm: dict, body: str) -> str:
    candidates = [fm.get("description"), fm.get("summary")]
    visible = re.sub(r"<!--.*?(?:-->|$)", "", strip_fenced_code(body), flags=re.DOTALL)
    # Source, entity and concept templates use Summary or Overview. Synthesis
    # pages begin with a Question before Summary; older repos use What it is.
    sections = re.split(r"(?m)^#{1,6}\s+(.+?)\s*$", visible)
    preferred = [
        content for heading, content in zip(sections[1::2], sections[2::2])
        if heading.casefold() in {"summary", "overview", "what it is"}
    ]
    for section in [*preferred, *sections[::2]]:
        for paragraph in re.split(r"\n\s*\n", section.strip()):
            if paragraph and not re.match(r"(?:[|<>!]|[-*+]\s|\d+[.)]\s|---|\[\^[^\]]+\]:)", paragraph):
                candidates.append(paragraph)
    title = " ".join(str(fm.get("title", "")).split()).casefold()
    for candidate in candidates:
        if isinstance(candidate, str):
            excerpt = _plain_excerpt(candidate)
            if excerpt and excerpt.casefold() != title:
                return excerpt
    return "Description unavailable."


def compile_index(wiki_dir: str = ".") -> str:
    """Generate index.md content from all contained canonical pages."""
    from wiki_schema import parse_page_text

    wiki_path = Path(wiki_dir) / "wiki"
    if wiki_path.is_symlink():
        raise ValueError("wiki/ must not be a symlink")
    lines = [
        "# Wiki Index", "",
        "> Auto-generated catalog of all wiki pages. Do not edit manually.",
        "> Rebuild with `python3 scripts/compile_index.py`.", "",
    ]
    has_pages = False
    for category in PAGE_TYPES:
        cat_dir = wiki_path / category
        if not cat_dir.is_dir() or cat_dir.is_symlink():
            continue
        rows = []
        for page in wiki_markdown_pages(cat_dir):
            if page.is_symlink() or not page.is_file() or page.name == "hot-snapshot.md":
                continue
            fm, body, error = parse_page_text(page.read_text(encoding="utf-8"))
            if error:
                continue
            target = page.relative_to(wiki_path).with_suffix("").as_posix()
            title = " ".join(str(fm.get("title") or page.stem.replace("-", " ").title()).split())
            tier = fm.get("tier")
            score = fm.get("quality_score")
            meta = [f"T:{tier}"] if tier else []
            if score is not None:
                meta.append(f"score: {score}")
            suffix = f" ({', '.join(meta)})" if meta else ""
            row = f"- [[{target}|{title.translate(_TITLE_ESCAPES)}]] — {page_description(fm, body)}{suffix}"
            rows.append((title, row))
        if rows:
            has_pages = True
            lines.extend([f"## {category.title()}", "", *(row for _, row in sorted(rows)), ""])
    if not has_pages:
        lines.append("*No pages yet. Add a source to `raw/` for ingest.*")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Compile wiki index from pages")
    parser.add_argument("--wiki-dir", default=".", help="Root directory of the wiki (default: current directory)")
    args = parser.parse_args()
    content = compile_index(args.wiki_dir)
    index_path = Path(args.wiki_dir) / "wiki" / "index.md"
    if index_path.is_symlink():
        parser.error("wiki/index.md must not be a symlink")
    # Queries can open the catalog while a manual rebuild is publishing it.
    with tempfile.TemporaryDirectory(prefix=".index-", dir=index_path.parent) as directory:
        staged = Path(directory) / "catalog.tmp"
        staged.write_text(content, encoding="utf-8")
        if index_path.exists():
            staged.chmod(stat.S_IMODE(index_path.stat().st_mode))
        staged.replace(index_path)
    page_count = content.count("- [[")
    print(f"✅ Rebuilt wiki/index.md with {page_count} entries")


if __name__ == "__main__":
    main()
