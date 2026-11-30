#!/usr/bin/env python3
"""
Wiki MCP Server — exposes labs-wiki as searchable tools for all AI agents.

Provides three local file-system tools, one authenticated ingest proxy, plus
six wiki-graph-api proxies:

  Local (read wiki/ directly):
    - wiki_search:               search the wiki catalog or full page text
    - wiki_read:                 read a specific wiki page by name or path
    - wiki_list:                 list all wiki pages from the index

  Graph (HTTP → wiki-graph-api, base URL via WIKI_GRAPH_API_BASE_URL,
  default http://localhost:8765):
    - wiki_graph_neighbors:      depth-N neighbours of a node
    - wiki_graph_shortest_path:  undirected BFS path between two nodes
    - wiki_graph_communities:    community summary
    - wiki_graph_god_nodes:      top-degree load-bearing nodes
    - wiki_graph_surprises:      cross-community edges
    - wiki_graph_query:          NL semantic query (R14 endpoint)

  Capture (HTTP → wiki-ingest-api, configured with
  WIKI_INGEST_API_BASE_URL and WIKI_INGEST_API_TOKEN):
    - wiki_capture:              authenticated URL/text/note capture

Transport: stdio for MCP clients
"""

from __future__ import annotations

import hashlib
import json
import os
import re
from collections.abc import Iterable
from ipaddress import ip_address
from pathlib import Path, PurePosixPath
from typing import Literal
from urllib.parse import urlsplit

import httpx
from mcp.server.fastmcp import FastMCP

from compile_index import CatalogRow, iter_catalog_rows, page_description
from wiki_schema import parse_page_text

WIKI_ROOT = Path(os.environ.get("WIKI_ROOT", Path(__file__).parent.parent))
WIKI_DIR = WIKI_ROOT / "wiki"

GRAPH_API_BASE = os.environ.get("WIKI_GRAPH_API_BASE_URL", "http://localhost:8765").rstrip("/")
GRAPH_API_TIMEOUT = float(os.environ.get("WIKI_GRAPH_API_TIMEOUT", "10"))
CAPTURE_API_TIMEOUT = 5.0
CAPTURE_MAX_BASE_URL = 2048
CAPTURE_MAX_TOKEN = 4096
CAPTURE_MAX_CONTENT = 20_000
CAPTURE_MAX_TITLE = 200
CAPTURE_MAX_TAGS = 20
CAPTURE_MAX_TAG = 50
CAPTURE_MAX_SOURCE = 100
CAPTURE_MAX_RESPONSE_PATH = 512
CAPTURE_MAX_OUTPUT = 4_096
CAPTURE_TYPES = {"url", "text", "note"}

PAGE_OWNER = os.environ.get("WIKI_PAGE_OWNER", "labs-wiki")
DEFAULT_RESPONSE_CHAR_BUDGET = 12_000
MAX_RESPONSE_CHAR_BUDGET = 100_000
DEFAULT_PAGE_LIMIT = 10
MAX_PAGE_LIMIT = 50
GENERATED_VIEW_NAMES = {"hot.md", "hot-snapshot.md", "history.md", "routing.md"}
GENERATED_VIEW_DIRECTORIES = {"history", "routing"}

mcp = FastMCP("labs-wiki")


def _graph_get(path: str, params: dict[str, object] | None = None) -> dict | list:
    """GET wiki-graph-api endpoint and return parsed JSON or raise."""
    url = f"{GRAPH_API_BASE}{path}"
    with httpx.Client(timeout=GRAPH_API_TIMEOUT) as client:
        resp = client.get(url, params=params)
        resp.raise_for_status()
        return resp.json()


def _graph_post(path: str, body: dict) -> dict | list:
    url = f"{GRAPH_API_BASE}{path}"
    with httpx.Client(timeout=GRAPH_API_TIMEOUT) as client:
        resp = client.post(url, json=body)
        resp.raise_for_status()
        return resp.json()


def _graph_error(action: str, exc: Exception) -> str:
    return f"wiki-graph-api {action} failed against {GRAPH_API_BASE}: {exc}"


def _capture_error(message: str) -> str:
    return f"wiki capture {message}"[:CAPTURE_MAX_OUTPUT]


def _capture_config() -> tuple[str, str] | str:
    base_url = os.environ.get("WIKI_INGEST_API_BASE_URL", "")
    token = os.environ.get("WIKI_INGEST_API_TOKEN", "")

    if not base_url:
        return _capture_error(
            "configuration invalid: WIKI_INGEST_API_BASE_URL is required"
        )
    if not token:
        return _capture_error(
            "configuration invalid: WIKI_INGEST_API_TOKEN is required"
        )
    if (
        len(base_url) > CAPTURE_MAX_BASE_URL
        or base_url != base_url.strip()
        or any(char.isspace() or ord(char) < 32 or ord(char) == 127 for char in base_url)
    ):
        return _capture_error("configuration invalid: base URL is malformed")
    if (
        len(token) > CAPTURE_MAX_TOKEN
        or token != token.strip()
        or any(char.isspace() or ord(char) < 32 or ord(char) == 127 for char in token)
        or token.lower().startswith("bearer ")
    ):
        return _capture_error("configuration invalid: token is malformed")

    try:
        parsed = urlsplit(base_url)
        _ = parsed.port
        hostname = parsed.hostname
    except ValueError:
        return _capture_error("configuration invalid: base URL is malformed")
    if (
        parsed.scheme not in {"http", "https"}
        or not hostname
        or parsed.username is not None
        or parsed.password is not None
        or parsed.query
        or parsed.fragment
    ):
        return _capture_error("configuration invalid: base URL is malformed")
    if parsed.scheme == "http":
        try:
            loopback = hostname.lower() == "localhost" or ip_address(hostname).is_loopback
        except ValueError:
            loopback = hostname.lower() == "localhost"
        if not loopback:
            return _capture_error(
                "configuration invalid: HTTPS is required except for loopback HTTP"
            )

    return base_url.rstrip("/"), token


def _capture_label_valid(value: object, limit: int) -> bool:
    return (
        isinstance(value, str)
        and len(value) <= limit
        and not any(ord(char) < 32 or ord(char) == 127 for char in value)
    )


def _capture_validate(
    capture_type: object,
    content: object,
    title: object,
    tags: object,
    source: object,
) -> str | None:
    if not isinstance(capture_type, str) or capture_type not in CAPTURE_TYPES:
        return _capture_error("invalid input: type must be url, text, or note")
    if not isinstance(content, str) or not content.strip():
        return _capture_error("invalid input: content is required")
    if len(content) > CAPTURE_MAX_CONTENT:
        return _capture_error("invalid input: content exceeds its size limit")
    if title is not None and not _capture_label_valid(title, CAPTURE_MAX_TITLE):
        return _capture_error("invalid input: title exceeds its size limit")
    if not _capture_label_valid(source, CAPTURE_MAX_SOURCE) or not source:
        return _capture_error("invalid input: source is required or malformed")
    if not isinstance(tags, list) or len(tags) > CAPTURE_MAX_TAGS:
        return _capture_error("invalid input: tags exceed their size limit")
    if any(not _capture_label_valid(tag, CAPTURE_MAX_TAG) or not tag for tag in tags):
        return _capture_error("invalid input: tags contain a malformed value")
    return None


def _capture_response_path_valid(value: object) -> bool:
    if (
        not isinstance(value, str)
        or not value
        or len(value) > CAPTURE_MAX_RESPONSE_PATH
        or "\\" in value
        or any(ord(char) < 32 or ord(char) == 127 for char in value)
    ):
        return False
    path = PurePosixPath(value)
    return (
        not path.is_absolute()
        and str(path) == value
        and len(path.parts) == 2
        and path.parts[0] == "raw"
        and ".." not in path.parts
        and path.suffix == ".md"
    )


@mcp.tool()
def wiki_capture(
    type: Literal["url", "text", "note"],
    content: str,
    title: str | None = None,
    tags: list[str] | None = None,
    source: str = "codex-mcp",
) -> str:
    """Capture a URL, text, or note through the authenticated wiki ingest API.

    The client must set ``WIKI_INGEST_API_BASE_URL`` and
    ``WIKI_INGEST_API_TOKEN``. The API client is never contacted until all
    inputs and configuration have passed validation.
    """
    normalized_tags = [] if tags is None else tags
    validation_error = _capture_validate(type, content, title, normalized_tags, source)
    if validation_error:
        return validation_error

    config = _capture_config()
    if isinstance(config, str):
        return config
    base_url, token = config
    payload: dict[str, object] = {
        "type": type,
        "content": content,
        "tags": normalized_tags,
        "source": source,
    }
    if title is not None:
        payload["title"] = title

    try:
        with httpx.Client(timeout=CAPTURE_API_TIMEOUT) as client:
            response = client.post(
                f"{base_url}/api/ingest",
                json=payload,
                headers={
                    "Authorization": f"Bearer {token}",
                    "Content-Type": "application/json",
                },
            )
            response.raise_for_status()
    except httpx.HTTPStatusError as exc:
        status_code = getattr(exc.response, "status_code", "unknown")
        if not isinstance(status_code, int):
            status_code = "unknown"
        return _capture_error(f"failed: ingest API returned HTTP {status_code}")
    except httpx.RequestError:
        return _capture_error("failed: network error contacting ingest API")
    except Exception:
        return _capture_error("failed: request could not be completed")

    try:
        result = response.json()
    except Exception:
        return _capture_error("failed: invalid response from ingest API")
    if (
        not isinstance(result, dict)
        or result.get("status") != "ok"
        or not _capture_response_path_valid(result.get("path"))
    ):
        return _capture_error("failed: invalid response from ingest API")
    if token in result["path"]:
        return "wiki ingest succeeded"

    return _capture_error(f"succeeded: {result['path']}")


def _is_wiki_page(path: Path) -> bool:
    """Only admit Markdown files whose resolved location stays inside wiki/."""
    try:
        resolved = path.resolve()
        return (
            WIKI_DIR.resolve() == WIKI_ROOT.resolve() / "wiki"
            and resolved.is_relative_to(WIKI_DIR.resolve())
            and path.suffix == resolved.suffix == ".md"
            and resolved.is_file()
        )
    except (OSError, RuntimeError, ValueError):
        return False


def _is_generated_view(path: Path) -> bool:
    """Exclude generated views even when reached through an in-wiki alias."""
    try:
        relative = path.resolve().relative_to(WIKI_DIR.resolve())
    except (OSError, RuntimeError, ValueError):
        return False
    return (
        relative.name in {"index.md", "log.md"}
        or (len(relative.parts) == 1 and relative.name in GENERATED_VIEW_NAMES)
        or (relative.parts and relative.parts[0] in GENERATED_VIEW_DIRECTORIES)
        or (relative.parts[:1] == ("meta",) and relative.name == "hot-snapshot.md")
    )


def _find_pages(*, include_generated: bool = False) -> list[Path]:
    """Return discoverable Markdown pages contained by wiki/."""
    if WIKI_DIR.is_symlink() or not WIKI_DIR.is_dir():
        return []
    return sorted(
        p
        for p in WIKI_DIR.rglob("*.md")
        if p.name not in ("index.md", "log.md")
        and (include_generated or not _is_generated_view(p))
        and _is_wiki_page(p)
    )


def _identity_fields(fields: dict) -> dict[str, str]:
    """Normalize the same YAML scalars used for catalog titles and revision citations."""
    return {
        key: " ".join(str(fields[key]).split())
        for key in ("title", "type", "record_id", "stable_id")
        if isinstance(fields.get(key), (str, int)) and fields[key] != ""
    }


def _read_page_bytes(path: Path) -> tuple[bytes, str]:
    """Use one file version for both the byte digest and the displayed text."""
    raw = path.read_bytes()
    text = raw.decode("utf-8", errors="replace").replace("\r\n", "\n").replace("\r", "\n")
    return raw, text


def _page_metadata(
    path: Path, raw: bytes, text: str, frontmatter: dict[str, str] | None = None,
) -> dict[str, object]:
    """Return deterministic identity and revision metadata for a page."""
    relative = path.resolve().relative_to(WIKI_ROOT.resolve()).as_posix()
    if frontmatter is None:
        frontmatter = _identity_fields(parse_page_text(text)[0])
    stable_id = frontmatter.get("stable_id") or frontmatter.get("record_id")
    if not stable_id:
        stable_id = hashlib.sha256(
            f"{PAGE_OWNER}:{relative}".encode("utf-8")
        ).hexdigest()
    revision = f"sha256:{hashlib.sha256(raw).hexdigest()}"
    return {
        "owner": PAGE_OWNER,
        "path": relative,
        "stable_id": stable_id,
        "revision": revision,
        "title": frontmatter.get("title", path.stem.replace("-", " ").title()),
        "type": frontmatter.get("type", "unknown"),
        "line_count": len(text.splitlines()),
    }


def _citation(metadata: dict[str, object], start_line: int = 1, end_line: int | None = None) -> str:
    """Format a stable, revision-pinned citation for tool output."""
    if end_line is None:
        end_line = int(metadata["line_count"])
    locator = f"#L{start_line}-L{end_line}" if end_line else ""
    return (
        f"{metadata['owner']}:{metadata['path']}{locator} "
        f"(stable_id={metadata['stable_id']}; revision={metadata['revision']})"
    )


def _bounded_int(value: int | None, default: int, maximum: int, name: str) -> tuple[int | None, str | None]:
    if value is None:
        return default, None
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        return None, f"Invalid {name}: expected a positive integer."
    return min(value, maximum), None


def _response_budget(value: int | None) -> tuple[int | None, str | None]:
    configured = os.environ.get("WIKI_RESPONSE_CHAR_BUDGET")
    try:
        configured_budget = (
            DEFAULT_RESPONSE_CHAR_BUDGET if configured is None else int(configured)
        )
    except ValueError:
        return None, "Invalid WIKI_RESPONSE_CHAR_BUDGET configuration."
    if not 256 <= configured_budget <= MAX_RESPONSE_CHAR_BUDGET:
        return None, "Invalid WIKI_RESPONSE_CHAR_BUDGET configuration."
    if value is None:
        return configured_budget, None
    if isinstance(value, bool) or not isinstance(value, int) or value < 256:
        return None, "Invalid max_chars: expected an integer of at least 256."
    return min(value, configured_budget), None


def _cursor_offset(cursor: str | None) -> tuple[int | None, str | None]:
    if cursor in (None, ""):
        return 0, None
    if not isinstance(cursor, str) or not cursor.isdecimal() or len(cursor) > 9:
        return None, "Invalid cursor: expected a decimal continuation cursor."
    return int(cursor), None


def _catalog() -> dict[Path, CatalogRow]:
    index = WIKI_DIR / "index.md"
    if index.is_symlink() or not _is_wiki_page(index):
        return {}
    try:
        with index.open(encoding="utf-8") as lines:
            return {WIKI_DIR / row.path: row for row in iter_catalog_rows(lines)}
    except (OSError, UnicodeError):
        return {}


def _filter_error(owner: str | None, page_type: str | None) -> str | None:
    if owner is not None and (not isinstance(owner, str) or not owner.strip()):
        return "Invalid owner filter."
    if page_type is not None and (not isinstance(page_type, str) or not page_type.strip()):
        return "Invalid page_type filter."
    return None


def _paged_output(
    header: str,
    entries: Iterable[str],
    offset: int,
    total: int,
    budget: int,
) -> str:
    """Keep each citation intact and advance the cursor only for displayed entries."""
    output = header
    count = 0
    for entry in entries:
        next_offset = offset + count + 1
        marker = f"\n\n[more results available; cursor={next_offset}]" if next_offset < total else ""
        room = budget - len(output) - len(marker) - 2
        if len(entry) > room:
            if count:
                break
            citation, _, _ = entry.partition("\n\n")
            if len(citation) > room:
                return "max_chars too small for a cited result; increase max_chars."
            entry = entry[:room - 1].rstrip() + "…" if len(citation) < room else citation
        output += "\n\n" + entry
        count += 1
    if offset + count < total:
        output += f"\n\n[more results available; cursor={offset + count}]"
    return output[:budget]


def _discovery_entry(
    path: Path, page_type: str | None, *, row: CatalogRow | None = None, query: _SearchQuery | None = None,
) -> str:
    # Check again before opening: paths can change between discovery and display.
    if not _is_wiki_page(path) or _is_generated_view(path):
        return "Page unavailable since discovery."
    try:
        raw, text = _read_page_bytes(path)
    except OSError:
        return "Page unavailable since discovery."
    fields, body, error = parse_page_text(text)
    metadata = _page_metadata(path, raw, text, _identity_fields(fields))
    if page_type and str(metadata["type"]).casefold() != page_type:
        return "Page type changed since discovery."
    entry = (
        f"- **{metadata['title']}** ({metadata['type']}) — `{metadata['path']}`\n"
        f"  Citation: {_citation(metadata)}"
    )
    if query:
        if not query.rank(str(metadata["title"]), path.stem, text):
            return "Page changed since the full-text search."
        paragraph = max(body.split("\n\n"), key=query.paragraph_rank, default="")
        excerpt = " ".join(paragraph.split())
        if len(excerpt) > 320:
            excerpt = excerpt[:319] + "…"
        return entry + f"\n\n{excerpt}"
    if row:
        if error:
            return entry + "\n\nCatalog entry is stale. Page metadata unavailable."
        description = page_description(fields, body)
        if row.title != metadata["title"] or row.description != description or row.page_type != metadata["type"]:
            return entry + f"\n\nCatalog entry is stale. Current summary: {description}"
        entry += f"\n\nCatalog summary: {description}"
    return entry


def _bounded_message(message: str, budget: int) -> str:
    """Keep diagnostic responses inside the same caller-selected budget."""
    if len(message) <= budget:
        return message
    return message[: max(1, budget - 1)] + "…"


@mcp.tool()
def wiki_list(
    owner: str | None = None,
    page_type: str | None = None,
    limit: int | None = None,
    cursor: str | None = None,
    max_chars: int | None = None,
) -> str:
    """List a bounded page slice for on-demand wiki discovery.

    Returns a cursor-paginated slice with paths, types, and cited revisions.
    Use targeted search/read when the topic or page is known, and use the
    continuation cursor for scoped discovery.
    """
    error = _filter_error(owner, page_type)
    if error:
        return error
    page_limit, error = _bounded_int(limit, DEFAULT_PAGE_LIMIT, MAX_PAGE_LIMIT, "limit")
    if error:
        return error
    offset, error = _cursor_offset(cursor)
    if error:
        return error
    budget, error = _response_budget(max_chars)
    if error:
        return error
    assert page_limit is not None and offset is not None and budget is not None
    if owner is not None and owner != PAGE_OWNER:
        return "No wiki pages found."
    catalog = _catalog()
    wanted_type = page_type.strip().casefold() if page_type else None
    pages = _find_pages()
    if wanted_type is not None:
        # Include pages absent from the catalog (including older wiki layouts).
        pages = [
            path for path in pages
            if (catalog[path].page_type if path in catalog else
                str(parse_page_text(path.read_text(errors="replace"))[0].get("type", "unknown"))
            ).casefold() == wanted_type
        ]
    if not pages:
        return "No wiki pages found."
    entries = (
        _discovery_entry(path, wanted_type, row=catalog.get(path))
        for path in pages[offset:offset + page_limit]
    )
    header = f"# Labs-Wiki — {len(pages)} pages (showing from cursor={offset})"
    return _paged_output(header, entries, offset, len(pages), budget)


_STOP_WORDS = frozenset(
    "a about an and are as at be by can could do does for from how i in into is it me "
    "find information know my of on or our please should tell that the their there these they this to us using what when "
    "where which who why will with would you your".split()
)
_WORDS = re.compile(r"[^\W_]+")
_CAMEL_BOUNDARY = re.compile(r"(?<=[a-z0-9])(?=[A-Z])")


def _terms(text: str) -> list[str]:
    words = _WORDS.findall(_CAMEL_BOUNDARY.sub(" ", text).casefold())
    result = []
    for word in words:
        if word in _STOP_WORDS:
            continue
        # Small inflection families cover queries such as navigate/navigation
        # and study/studies while preserving short technical names.
        if len(word) > 4 and word.endswith("ies"):
            word = word[:-3] + "y"
        else:
            if len(word) > 4 and word.endswith("s") and not word.endswith(("ss", "us", "is")):
                word = word[:-1]
            for suffix in ("ing", "ion", "or", "ed", "e"):
                if word.endswith(suffix) and len(word) - len(suffix) >= 4:
                    word = word[:-len(suffix)]
                    break
        result.append(word)
    return result


class _SearchQuery:
    def __init__(self, query: str):
        self.phrase = " ".join(query.casefold().split())
        self.literal = re.compile(r"(?<!\w)" + re.escape(self.phrase) + r"(?!\w)")
        self.terms = _terms(query)
        self.unique = set(self.terms)
        self.pairs = set(zip(self.terms, self.terms[1:]))
        self.compound = len(self.terms) > 1 and len(_WORDS.findall(query)) == 1
        self.stopwords_only = bool(_WORDS.search(query)) and not self.terms
        # A stem occurs verbatim in its inflections except for study/studies.
        self.prefixes = tuple(term.removesuffix("y") or term for term in self.unique)
        self.minimum = min(len(self.unique), max(2, (len(self.unique) + 1) // 2))

    def paragraph_rank(self, paragraph: str) -> tuple[bool, int]:
        return bool(self.literal.search(paragraph.casefold())), len(self.unique.intersection(_terms(paragraph)))

    def possible_match(self, text: str, slug: str) -> bool:
        lower = text.casefold()
        if self.phrase in lower or self.phrase == slug.casefold():
            return True
        return bool(self.prefixes) and sum(
            prefix in lower or prefix in slug for prefix in self.prefixes
        ) >= self.minimum

    def rank(self, title: str, slug: str, details: str) -> tuple[int, ...]:
        name = " ".join(title.casefold().split())
        exact = self.phrase in (name, slug.casefold(), slug.replace("-", " ").casefold())
        if self.stopwords_only:
            return (1,) if exact else ()
        title_tokens = _terms(title)
        details_tokens = _terms(details)
        title_hits = len(self.unique.intersection(title_tokens))
        coverage = len(self.unique.intersection(title_tokens + details_tokens))
        # Literal matches also support punctuation-heavy identifiers.
        title_phrase = bool(self.literal.search(name))
        detail_phrase = bool(self.literal.search(details.casefold()))
        if self.compound and not (exact or title_phrase or detail_phrase):
            # A single identifier such as BookNavigator can be written "Book
            # Navigator", but words scattered across a page are a different query.
            phrase = " " + " ".join(self.terms) + " "
            if not any(phrase in " " + " ".join(tokens) + " " for tokens in (title_tokens, details_tokens)):
                return ()
        if not (exact or title_phrase or detail_phrase or (coverage and coverage >= self.minimum)):
            return ()
        return (
            exact, title_phrase, coverage,
            len(self.pairs.intersection(zip(title_tokens, title_tokens[1:]))),
            title_hits, detail_phrase,
            len(self.pairs.intersection(zip(details_tokens, details_tokens[1:]))),
        )


def _full_text_paths(pages: list[Path], query: _SearchQuery, wanted_type: str | None) -> list[Path]:
    results = []
    for path in pages:
        try:
            _, text = _read_page_bytes(path)
        except OSError:
            continue
        if not query.possible_match(text, path.stem):
            continue
        fields = _identity_fields(parse_page_text(text)[0])
        kind = fields.get("type", "unknown")
        if wanted_type and kind.casefold() != wanted_type:
            continue
        title = fields.get("title", path.stem.replace("-", " ").title())
        rank = query.rank(title, path.stem, text)
        if rank:
            results.append((rank, path))
    # _find_pages supplies the stable path tiebreaker. Reopen just the selected
    # paths for their current excerpts and byte-revision citations.
    results.sort(key=lambda hit: hit[0], reverse=True)
    return [path for _, path in results]


@mcp.tool()
def wiki_search(
    query: str,
    owner: str | None = None,
    page_type: str | None = None,
    limit: int | None = None,
    cursor: str | None = None,
    max_chars: int | None = None,
    mode: Literal["auto", "full_text"] = "auto",
) -> str:
    """Find pages by topic, title, or question using the generated wiki catalog.

    Catalog hits include short descriptions and a citation to the current page.
    Use mode="full_text" to include matches buried inside page text or frontmatter.
    Auto mode also searches full text if the catalog is unavailable or has no hits.
    Continue with the same query, filters, mode, and returned cursor.
    """
    error = _filter_error(owner, page_type)
    if error:
        return error
    if not isinstance(query, str) or not query.strip():
        return "Invalid query: a non-empty search term is required."
    if mode not in ("auto", "full_text"):
        return "Invalid mode: expected auto or full_text."
    page_limit, error = _bounded_int(limit, DEFAULT_PAGE_LIMIT, MAX_PAGE_LIMIT, "limit")
    if error:
        return error
    offset, error = _cursor_offset(cursor)
    if error:
        return error
    budget, error = _response_budget(max_chars)
    if error:
        return error
    assert page_limit is not None and offset is not None and budget is not None
    if owner is not None and owner != PAGE_OWNER:
        return "No wiki pages found."
    wanted_type = page_type.strip().casefold() if page_type else None
    search = _SearchQuery(query)
    hits = []
    if mode == "auto" or search.stopwords_only:
        for path, row in sorted(_catalog().items()):
            if wanted_type and row.page_type != wanted_type:
                continue
            rank = search.rank(row.title, path.stem, row.description)
            if rank and _is_wiki_page(path) and not _is_generated_view(path):
                hits.append((rank, path, row))
    if hits:
        hits.sort(key=lambda hit: hit[0], reverse=True)
        entries = (
            _discovery_entry(path, wanted_type, row=row)
            for _, path, row in hits[offset:offset + page_limit]
        )
        total = len(hits)
        source = "catalog"
    elif search.stopwords_only:
        return "No exact catalog title matches this query. Include a topic or page name."
    else:
        pages = _find_pages()
        if not pages:
            return "No wiki pages found."
        paths = _full_text_paths(pages, search, wanted_type)
        total = len(paths)
        entries = (_discovery_entry(path, wanted_type, query=search) for path in paths[offset:offset + page_limit])
        source = "full-text"
    if not total:
        return _bounded_message(f'No wiki pages match "{query}". Use wiki_list to see available pages.', budget)
    header = (
        f'# Search: "{query}" — {total} {source} match{"es" if total != 1 else ""} '
        f"(showing from cursor={offset})"
    )
    return _paged_output(header, entries, offset, total, budget)


def _section_bounds(lines: list[str], section: str) -> tuple[int, int] | None:
    wanted = section.strip().lstrip("#").strip().casefold()
    if not wanted:
        return None
    start = None
    level = 0
    delimiter = ""
    for index, line in enumerate(lines):
        fence = re.match(r"^ {0,3}(`{3,}|~{3,})([^\n]*)", line)
        if delimiter:
            if fence and fence[1].startswith(delimiter) and not fence[2].strip():
                delimiter = ""
            continue
        if fence:
            delimiter = fence[1]
            continue
        heading = re.match(r"^ {0,3}(#{1,6})[ \t]+(.+?)\s*$", line)
        if heading is None:
            continue
        heading_level = len(heading[1])
        if start is not None:
            if heading_level <= level:
                return start, index
        elif re.sub(r"[ \t]+#+$", "", heading[2]).strip().casefold() == wanted:
            start, level = index, heading_level
    return (start, len(lines)) if start is not None else None


def _read_lines(
    text: str,
    section: str | None,
    start_line: int | None,
    end_line: int | None,
) -> tuple[str | None, int, int, str | None]:
    lines = text.splitlines(keepends=True)
    lower = 0
    upper = len(lines)
    if section is not None:
        bounds = _section_bounds(lines, section)
        if bounds is None:
            return None, 0, 0, f'Section "{section}" not found.'
        lower, upper = bounds
    if start_line is not None:
        if isinstance(start_line, bool) or not isinstance(start_line, int) or start_line < 1:
            return None, 0, 0, "Invalid start_line: expected a positive integer."
        lower = max(lower, start_line - 1)
    if end_line is not None:
        if isinstance(end_line, bool) or not isinstance(end_line, int) or end_line < 1:
            return None, 0, 0, "Invalid end_line: expected a positive integer."
        upper = min(upper, end_line)
    if not lines:
        return None, 0, 0, "Page is empty."
    if upper <= lower:
        return None, 0, 0, "Invalid line range: no lines in the requested selection."
    selected = "".join(lines[lower:upper])
    return selected, lower + 1, upper, None


def _read_output(
    metadata: dict[str, object],
    text: str,
    section: str | None,
    start_line: int | None,
    end_line: int | None,
    budget: int,
    start_column: int,
) -> str:
    selected, selected_start, selected_end, error = _read_lines(
        text, section, start_line, end_line
    )
    if error:
        return _bounded_message(error, budget)
    assert selected is not None
    if isinstance(start_column, bool) or not isinstance(start_column, int) or start_column < 1:
        return "Invalid start_column: expected a positive integer."
    first_line = selected.partition("\n")[0]
    if start_column - 1 > len(first_line):
        return "Invalid start_column: outside the selected line."
    selected = selected[start_column - 1:]

    def header(last_line: int) -> str:
        return (
            f"# {metadata['path']}\n\n"
            f"Owner: {metadata['owner']}\n"
            f"Stable ID: {metadata['stable_id']}\n"
            f"Revision: {metadata['revision']}\n"
            f"Citation: {_citation(metadata, selected_start, last_line)}\n\n"
            "Content:\n"
        )

    prefix = header(selected_end)
    if len(prefix) + len(selected) <= budget:
        return prefix + selected

    def marker(line: int, column: int) -> str:
        return f"\n\n[content truncated; continue with start_line={line}, start_column={column}]"

    # Reserve enough room for the longest possible cursor before cutting the content.
    room = budget - len(prefix) - len(marker(selected_end + 1, start_column + len(selected)))
    if room < 1:
        return "max_chars too small for a cited read with continuation; increase max_chars."
    chunk = selected[:room]
    line = selected_start + chunk.count("\n")
    column = len(chunk.rsplit("\n", 1)[1]) + 1 if "\n" in chunk else start_column + len(chunk)
    last_line = line - 1 if chunk.endswith("\n") else line
    return header(last_line) + chunk + marker(line, column)


@mcp.tool()
def wiki_read(
    page: str,
    section: str | None = None,
    start_line: int | None = None,
    end_line: int | None = None,
    owner: str | None = None,
    page_type: str | None = None,
    max_chars: int | None = None,
    start_column: int = 1,
) -> str:
    """Read a specific wiki page by name or path.

    Args:
        start_column: One-based character within the starting line for continuation.
        page: Page name (e.g., "attention-mechanisms"), title (e.g., "Attention Mechanisms"),
              or relative path (e.g., "wiki/concepts/attention-mechanisms.md")
    """
    budget, error = _response_budget(max_chars)
    if error:
        return error
    if owner is not None and owner != PAGE_OWNER:
        return _bounded_message(
            f'Page "{page}" not found for owner "{owner}".', budget
        )
    if page_type is not None and (not isinstance(page_type, str) or not page_type.strip()):
        return "Invalid page_type filter."
    assert budget is not None

    wanted_type = page_type.strip().casefold() if page_type is not None else None

    # Try direct path first. Generated cache/history views remain available here
    # when named explicitly, while normal discovery excludes them.
    candidates = [
        WIKI_ROOT / page,
        WIKI_DIR / page,
        WIKI_DIR / f"{page}.md",
    ]

    # Try slug matching across all subdirs
    slug = page.lower().replace(" ", "-").replace("_", "-")
    slug = re.sub(r"[^a-z0-9-]", "", slug)
    for subdir in ["concepts", "entities", "sources", "synthesis"]:
        candidates.append(WIKI_DIR / subdir / f"{slug}.md")

    for candidate in candidates:
        if _is_wiki_page(candidate):
            raw, content = _read_page_bytes(candidate)
            metadata = _page_metadata(candidate, raw, content)
            if wanted_type is not None and str(metadata["type"]).casefold() != wanted_type:
                continue
            return _read_output(metadata, content, section, start_line, end_line, budget, start_column)

    # A catalog title may differ substantially from its filename.
    for path, row in sorted(_catalog().items()):
        if row.title.casefold() != page.casefold() or (wanted_type and row.page_type != wanted_type):
            continue
        if _is_wiki_page(path) and not _is_generated_view(path):
            raw, content = _read_page_bytes(path)
            metadata = _page_metadata(path, raw, content)
            if str(metadata["title"]).casefold() == page.casefold() and (
                wanted_type is None or str(metadata["type"]).casefold() == wanted_type
            ):
                return _read_output(metadata, content, section, start_line, end_line, budget, start_column)

    # Only scan page contents when direct path and slug lookups miss.
    matches = []
    for p in _find_pages():
        raw, text = _read_page_bytes(p)
        fm = _identity_fields(parse_page_text(text)[0])
        if wanted_type is not None and fm.get("type", "unknown").casefold() != wanted_type:
            continue
        if fm.get("title", "").lower() == page.lower() or p.stem == slug:
            metadata = _page_metadata(p, raw, text)
            return _read_output(metadata, text, section, start_line, end_line, budget, start_column)

        if slug in p.stem:
            matches.append(str(p.relative_to(WIKI_ROOT)))

    if matches:
        return _bounded_message(
            f'Page "{page}" not found. Did you mean:\n'
            + "\n".join(f"- {m}" for m in matches),
            budget,
        )

    scope = f' for page_type "{page_type}"' if wanted_type is not None else ""
    return _bounded_message(
        f'Page "{page}" not found{scope}. Use wiki_list to see available pages.', budget
    )


# ---------------------------------------------------------------------------
# R16 — Graph tools (HTTP proxy to wiki-graph-api)
# ---------------------------------------------------------------------------

@mcp.tool()
def wiki_graph_neighbors(node_id: str, depth: int = 1) -> str:
    """Return the depth-N neighbours of a graph node as JSON.

    Uses GET /graph/neighbors/{node_id}?depth=N on wiki-graph-api.
    Args:
        node_id: Full node id, e.g. ``concepts/attention-mechanisms``.
        depth:   Hops to expand (default 1, capped server-side).
    """
    try:
        data = _graph_get(
            f"/graph/neighbors/{node_id}",
            params={"depth": depth},
        )
    except Exception as e:
        return _graph_error("neighbors", e)
    return json.dumps(data, indent=2)


@mcp.tool()
def wiki_graph_shortest_path(a: str, b: str) -> str:
    """Undirected BFS shortest path between two graph nodes.

    Uses GET /graph/shortest_path?a=...&b=... on wiki-graph-api.
    Returns ``{"path": [...], "length": N}`` (length=-1 if unreachable).
    """
    try:
        data = _graph_get("/graph/shortest_path", params={"a": a, "b": b})
    except Exception as e:
        return _graph_error("shortest_path", e)
    return json.dumps(data, indent=2)


@mcp.tool()
def wiki_graph_communities(limit: int = 10) -> str:
    """Top-N detected communities (size-ranked) in the wiki graph.

    Uses GET /graph/communities. ``limit`` truncates client-side.
    """
    try:
        data = _graph_get("/graph/communities")
    except Exception as e:
        return _graph_error("communities", e)
    items = data.get("communities", []) if isinstance(data, dict) else data
    return json.dumps(items[: max(1, limit)], indent=2)


@mcp.tool()
def wiki_graph_god_nodes(limit: int = 10) -> str:
    """Highest-degree 'god nodes' — load-bearing entities/concepts.

    Uses GET /graph/god-nodes. ``limit`` truncates the response client-side.
    """
    try:
        data = _graph_get("/graph/god-nodes")
    except Exception as e:
        return _graph_error("god_nodes", e)
    items = data.get("god_nodes", []) if isinstance(data, dict) else data
    return json.dumps(items[: max(1, limit)], indent=2)


@mcp.tool()
def wiki_graph_surprises(limit: int = 10) -> str:
    """Top cross-community edges — unexpected bridges between clusters.

    Uses GET /graph/surprises. ``limit`` truncates client-side.
    """
    try:
        data = _graph_get("/graph/surprises")
    except Exception as e:
        return _graph_error("surprises", e)
    items = data.get("surprises", []) if isinstance(data, dict) else data
    return json.dumps(items[: max(1, limit)], indent=2)


@mcp.tool()
def wiki_graph_query(q: str, k: int = 10) -> str:
    """Semantic NL query over the wiki graph (R14 endpoint).

    Uses POST /graph/query{q,k}. Returns the top-K matching nodes plus the
    union of their 1-hop neighbourhoods. Embedding backend is reported in
    ``backend`` (one of sentence-transformers, tfidf, none).

    Args:
        q: Natural-language question (e.g. "how do we score checkpoint health?").
        k: Number of top matches to return (default 10).
    """
    try:
        data = _graph_post("/graph/query", {"q": q, "k": k})
    except Exception as e:
        return _graph_error("query", e)
    return json.dumps(data, indent=2)


if __name__ == "__main__":
    mcp.run(transport="stdio")
