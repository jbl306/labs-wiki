import asyncio
import hashlib
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import httpx

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import wiki_mcp_server as server  # noqa: E402


class WikiReadTests(unittest.TestCase):

    def test_read_continuations_preserve_every_character(self):
        import re

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            wiki = root / "wiki"
            wiki.mkdir()
            text = "# Alpha\n" + ("abcé " * 580) + "\n\nlast line\n"
            (wiki / "alpha.md").write_text(text)
            parts = []
            cursor = {"start_line": 1, "start_column": 1}
            with patch.object(server, "WIKI_ROOT", root), patch.object(server, "WIKI_DIR", wiki):
                while True:
                    reply = server.wiki_read("wiki/alpha.md", max_chars=600, **cursor)
                    self.assertLessEqual(len(reply), 600)
                    content = reply.split("Content:\n", 1)[1]
                    marker = re.search(r"\n\n\[content truncated; continue with start_line=(\d+), start_column=(\d+)\]$", content)
                    if marker is None:
                        parts.append(content)
                        break
                    parts.append(content[:marker.start()])
                    new_cursor = dict(zip(("start_line", "start_column"), map(int, marker.groups())))
                    self.assertGreater(tuple(new_cursor.values()), tuple(cursor.values()))
                    cursor = new_cursor
            self.assertEqual("".join(parts), text)

    def test_section_read_cites_raw_bytes_and_skips_fenced_headings(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            wiki = root / "wiki"
            wiki.mkdir()
            page = wiki / "example.md"
            raw = (
                b"# Example\r\n## Setup\r\n```sh\r\n# Example comment\r\n"
                b"## Fake heading\r\n```\r\nreal instructions\r\n"
                b"~~~~\r\n## Another fake heading\r\n~~~~\r\n## Next\r\n"
            )
            page.write_bytes(raw)
            with patch.object(server, "WIKI_ROOT", root), patch.object(server, "WIKI_DIR", wiki):
                result = server.wiki_read("example", section="Setup")
                self.assertIn("#L2-L10 ", result)
                self.assertIn("real instructions", result)
                self.assertNotIn("## Next", result)
                self.assertIn("revision=sha256:" + hashlib.sha256(raw).hexdigest(), result)
                self.assertIn("not found", server.wiki_read("example", section="Fake heading"))
                self.assertIn("Invalid line range", server.wiki_read("example", start_line=12))
                self.assertIn("Invalid line range", server.wiki_read("example", section="Setup", start_line=11))
                page.write_bytes(b"")
                self.assertIn("empty", server.wiki_read("example", start_line=1))

    def test_typed_reads_disambiguate_shared_filenames_and_titles(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            wiki = root / "wiki"
            for directory, page_type in (("concepts", "concept"), ("entities", "entity")):
                path = wiki / directory / "shared.md"
                path.parent.mkdir(parents=True)
                path.write_text(f"---\ntype: {page_type}\ntitle: Shared Display Name\n---\n{page_type} body")
            with patch.object(server, "WIKI_ROOT", root), patch.object(server, "WIKI_DIR", wiki):
                for lookup in ("shared", "Shared Display Name"):
                    with self.subTest(lookup=lookup):
                        result = server.wiki_read(lookup, page_type="entity")
                        self.assertIn("entity body", result)
                        self.assertNotIn("concept body", result)
                self.assertIn("not found", server.wiki_read("shared", page_type="source"))

    def test_direct_page_reads_skip_the_corpus_scan_and_preserve_title_lookup(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            wiki = root / 'wiki'
            page = wiki / 'concepts' / 'sample.md'
            page.parent.mkdir(parents=True)
            page.write_text('---\ntitle: A Different Title\ntype: concept\n---\nPublic content')
            with patch.object(server, 'WIKI_ROOT', root), patch.object(server, 'WIKI_DIR', wiki):
                with patch.object(server, '_find_pages', side_effect=AssertionError('unnecessary scan')):
                    for name in ('wiki/concepts/sample.md', 'concepts/sample.md', 'sample'):
                        self.assertIn('Public content', server.wiki_read(name))
                self.assertIn('Public content', server.wiki_read('A Different Title'))

    def test_local_tools_do_not_read_outside_wiki_or_non_markdown_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            wiki = root / 'wiki'
            wiki.mkdir()
            secret = root / 'private.md'
            secret.write_text('---\ntitle: secret-marker\n---\nsecret-marker')
            (wiki / 'linked.md').symlink_to(secret)
            (wiki / 'linked-dir').symlink_to(root, target_is_directory=True)
            (wiki / 'private.txt').write_text('secret-marker')
            with patch.object(server, 'WIKI_ROOT', root), patch.object(server, 'WIKI_DIR', wiki):
                for name in ('private.md', '../private.md', str(secret), 'wiki/linked.md', 'wiki/linked-dir/private.md', 'wiki/private.txt'):
                    with self.subTest(name=name):
                        self.assertNotIn('secret-marker', server.wiki_read(name))
                self.assertEqual(server._find_pages(), [])
                self.assertNotIn('secret-marker', server.wiki_list())
                self.assertNotIn('secret-marker', server.wiki_search('secret'))

    def test_symlink_loops_do_not_break_local_tools(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            wiki = root / 'wiki'
            wiki.mkdir()
            (wiki / 'loop.md').symlink_to(wiki / 'loop.md')
            with patch.object(server, 'WIKI_ROOT', root), patch.object(server, 'WIKI_DIR', wiki):
                self.assertEqual(server._find_pages(), [])
                self.assertIn('not found', server.wiki_read('wiki/loop.md'))

    def test_search_is_filtered_cited_and_stably_paginated(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            wiki = root / 'wiki'
            (wiki / 'concepts').mkdir(parents=True)
            for name in ('alpha', 'beta'):
                (wiki / 'concepts' / f'{name}.md').write_text(
                    f'---\ntitle: {name.title()}\ntype: concept\n---\n\nneedle {name}\n'
                )
            (wiki / 'hot.md').write_text('needle generated\n')
            with patch.object(server, 'WIKI_ROOT', root), patch.object(server, 'WIKI_DIR', wiki):
                first = server.wiki_search('needle', page_type='concept', limit=1)
                second = server.wiki_search('needle', page_type='concept', limit=1, cursor='1')
                self.assertIn('Alpha', first)
                self.assertIn('cursor=1', first)
                self.assertIn('Beta', second)
                self.assertNotIn('generated', first + second)
                self.assertIn('stable_id', first.replace('Stable ID', 'stable_id'))
                self.assertIn('revision=sha256:', first)
                self.assertIn('Citation:', first)

    def test_read_supports_sections_ranges_and_explicit_generated_view(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            wiki = root / 'wiki'
            (wiki / 'concepts').mkdir(parents=True)
            page = wiki / 'concepts' / 'sample.md'
            page.write_text(
                '---\ntitle: Sample\ntype: concept\n---\n'
                '# Sample\n\n## Summary\nsummary text\n\n'
                '## Details\ndetail text\n'
            )
            (wiki / 'hot.md').write_text('generated cache\n')
            with patch.object(server, 'WIKI_ROOT', root), patch.object(server, 'WIKI_DIR', wiki):
                details = server.wiki_read('concepts/sample.md', section='Details')
                ranged = server.wiki_read('concepts/sample.md', start_line=11, end_line=11)
                listing = server.wiki_list()
                generated = server.wiki_read('hot')
            self.assertIn('detail text', details)
            self.assertNotIn('summary text', details)
            self.assertIn('Citation:', details)
            self.assertIn('detail text', ranged)
            self.assertNotIn('generated cache', listing)
            self.assertIn('generated cache', generated)

    def test_response_budget_and_revision_are_deterministic(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            wiki = root / 'wiki' / 'concepts'
            wiki.mkdir(parents=True)
            page = wiki / 'sample.md'
            page.write_text('---\ntitle: Sample\ntype: concept\n---\n\n' + ('needle ' * 500))
            with patch.object(server, 'WIKI_ROOT', root), patch.object(server, 'WIKI_DIR', root / 'wiki'):
                first = server.wiki_read('sample', max_chars=600)
                first_id = first.split('Stable ID: ', 1)[1].splitlines()[0]
                first_revision = first.split('Revision: ', 1)[1].splitlines()[0]
                page.write_text(page.read_text() + 'changed\n')
                second = server.wiki_read('sample', max_chars=600)
            self.assertLessEqual(len(first), 600)
            self.assertIn('continue with start_line=', first)
            self.assertEqual(first_id, second.split('Stable ID: ', 1)[1].splitlines()[0])
            self.assertNotEqual(first_revision, second.split('Revision: ', 1)[1].splitlines()[0])

    def test_explicit_stable_id_survives_a_page_rename(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            wiki = root / 'wiki' / 'concepts'
            wiki.mkdir(parents=True)
            page = wiki / 'before.md'
            page.write_text('---\ntitle: Before\ntype: concept\nstable_id: record-1\n---\nbody')
            with patch.object(server, 'WIKI_ROOT', root), patch.object(server, 'WIKI_DIR', root / 'wiki'):
                before = server.wiki_read('before')
                page.rename(wiki / 'after.md')
                after = server.wiki_read('after')
            self.assertIn('Stable ID: record-1', before)
            self.assertIn('Stable ID: record-1', after)
            self.assertIn('labs-wiki:wiki/concepts/after.md#', after)


class WikiCatalogDiscoveryTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.wiki = self.root / "wiki"
        self.wiki.mkdir()
        self.enterContext(patch.object(server, "WIKI_ROOT", self.root))
        self.enterContext(patch.object(server, "WIKI_DIR", self.wiki))

    def page(self, path, title, description, body=""):
        page = self.wiki / path
        kind = {"entities": "entity", "sources": "source", "concepts": "concept"}[page.parent.name]
        page.parent.mkdir(exist_ok=True)
        page.write_text(f"---\ntitle: {title}\ntype: {kind}\n---\n## Summary\n{description}\n\n{body}")
        return page

    def compile(self):
        from compile_index import compile_index
        (self.wiki / "index.md").write_text(compile_index(self.root))

    def test_catalog_ranking_hydration_and_matching_current_revision(self):
        book = self.page("entities/reader.md", "BookNavigator", "Search chapters inside an ebook.", "Hidden observatory.")
        self.page("concepts/design.md", "EBound", "BookNavigator provides chapter navigation.")
        self.page("sources/study.md", ">-\n  Machine Learning\n  Algorithms", "Empirical studies compare tree ensembles.")
        self.page("sources/other.md", "Tool Study", "A learning algorithm.")
        self.page("concepts/other.md", "Book repair", "This book was carried by a navigator.")
        self.compile()
        self.assertNotIn("Book repair", server.wiki_search("BookNavigator", mode="full_text"))
        with patch.object(server, "_find_pages", side_effect=AssertionError("catalog search scanned corpus")), patch.object(
            server, "_read_page_bytes", wraps=server._read_page_bytes
        ) as reads:
            exact = server.wiki_search("BookNavigator", limit=1)
            reads.assert_called_once_with(book)
            self.assertIn("catalog match", exact)
            self.assertIn("Catalog summary: Search chapters", exact)
            self.assertIn("revision=sha256:" + hashlib.sha256(book.read_bytes()).hexdigest(), exact)
            self.assertNotIn("Hidden observatory", exact)
            self.assertIn("cursor=1", exact)
            self.assertIn("EBound", server.wiki_search("BookNavigator", limit=1, cursor="1"))
            self.assertIn("BookNavigator", server.wiki_search("how do I navigate a book", limit=1, page_type="entity"))
            broad = server.wiki_search("machine learning algorithms and studies", limit=1)
            self.assertIn("**Machine Learning Algorithms**", broad)
            self.assertNotIn("stale", broad)
            self.assertIn("Hidden observatory", server.wiki_read("BookNavigator"))
            self.assertIn("No exact catalog title", server.wiki_search("what is it"))

    def test_fallback_buried_details_unindexed_and_stale_records(self):
        updated = self.page("entities/book.md", "Reader", "A catalog of telescopes.")
        self.page("sources/notes.md", "Field notes", "Instrument maintenance.", "The observatory calibrated its telescopes.")
        self.compile()
        unindexed = self.page("sources/new.md", "New arrival", "Only this page mentions the astrolabe.")
        self.assertNotIn("Field notes", server.wiki_search("telescopes"))
        self.assertIn("Field notes", server.wiki_search("telescopes", mode="full_text"))
        self.assertIn("full-text match", server.wiki_search("observatory"))
        self.assertIn("New arrival", server.wiki_search("astrolabe"))
        self.assertIn(unindexed.name, server.wiki_list(page_type="source"))
        updated.write_text(updated.read_text().replace("A catalog of telescopes.", "A new reading guide."))
        stale = server.wiki_search("telescopes")
        self.assertIn("Catalog entry is stale. Current summary: A new reading guide.", stale)
        self.assertNotIn("A catalog of telescopes.", stale)
        updated.unlink()
        after_delete = server.wiki_search("telescopes")
        self.assertIn("full-text match", after_delete)
        self.assertNotIn("wiki/entities/book.md", after_delete)
        (self.wiki / "index.md").write_text("## Sources\n- [[New arrival]] — obsolete format")
        self.assertIn("full-text match", server.wiki_search("astrolabe"))

    def test_untrusted_catalog_targets_and_symlinked_index_do_not_escape(self):
        public = self.page("concepts/public.md", "Public", "Safe telescope guide.")
        (self.wiki / "hot.md").write_text("generated-marker")
        outside = self.root / "outside.md"
        outside.write_text("---\ntitle: private-marker\ntype: concept\n---\nprivate-marker")
        (public.parent / "outside.md").symlink_to(outside)
        (public.parent / "generated.md").symlink_to(self.wiki / "hot.md")
        index = self.wiki / "index.md"
        index.write_text("## Concepts\n" + "".join(
            f"- [[{target}|Untrusted]] — telescope marker-description\n"
            for target in ("concepts/outside", "concepts/../outside", "concepts/generated", "concepts/missing")
        ))
        reply = server.wiki_search("telescope")
        self.assertIn("Public", reply)
        self.assertNotIn("marker", reply)
        external_index = self.root / "index.md"
        external_index.write_text("## Concepts\n- [[concepts/public|Public]] — confidential-summary")
        index.unlink()
        index.symlink_to(external_index)
        self.assertIn("full-text match", server.wiki_search("telescope"))
        self.assertNotIn("confidential-summary", server.wiki_list())
        self.wiki.rename(self.root / "private-tree")
        self.wiki.symlink_to(self.root / "private-tree", target_is_directory=True)
        self.assertNotIn("Safe telescope guide", server.wiki_read("concepts/public.md"))
        self.assertNotIn("Safe telescope guide", server.wiki_search("telescope"))


class WikiCaptureTests(unittest.TestCase):
    def setUp(self):
        self.config = {
            "WIKI_INGEST_API_BASE_URL": "https://wiki.example.test/",
            "WIKI_INGEST_API_TOKEN": "test-token-do-not-disclose",
        }

    @staticmethod
    def client(handler):
        return httpx.Client(transport=httpx.MockTransport(handler))

    @staticmethod
    def ok(request, path="raw/2026-08-25-capture.md"):
        return httpx.Response(200, json={"status": "ok", "path": path})

    def capture_with_handler(self, handler, *args, config=None, **kwargs):
        client = self.client(handler)
        with patch.dict(os.environ, config or self.config, clear=True), patch.object(
            server.httpx, "Client", return_value=client
        ) as client_factory:
            result = server.wiki_capture(*args, **kwargs)
        client_factory.assert_called_once_with(timeout=server.CAPTURE_API_TIMEOUT)
        return result

    def test_success_forwards_json_and_bearer_auth_without_disclosure(self):
        requests = []

        def handler(request):
            requests.append(request)
            return self.ok(request)

        result = self.capture_with_handler(
            handler,
            "text",
            "A useful capture",
            title="Useful title",
            tags=["one", "two"],
            source="codex-mcp",
        )

        self.assertEqual(result, "wiki capture succeeded: raw/2026-08-25-capture.md")
        self.assertNotIn(self.config["WIKI_INGEST_API_TOKEN"], result)
        self.assertEqual(len(requests), 1)
        request = requests[0]
        self.assertEqual(str(request.url), "https://wiki.example.test/api/ingest")
        self.assertEqual(request.headers["Authorization"], "Bearer test-token-do-not-disclose")
        self.assertEqual(request.headers["Content-Type"], "application/json")
        self.assertEqual(
            json.loads(request.content),
            {
                "type": "text",
                "content": "A useful capture",
                "title": "Useful title",
                "tags": ["one", "two"],
                "source": "codex-mcp",
            },
        )

    def test_url_and_note_payloads_are_forwarded_without_reinterpretation(self):
        cases = [
            ("url", "https://example.com/article", "Article"),
            ("note", "Remember this exactly", None),
        ]
        for capture_type, content, title in cases:
            requests = []

            def handler(request):
                requests.append(request)
                return self.ok(request)

            with self.subTest(capture_type=capture_type):
                result = self.capture_with_handler(
                    handler,
                    capture_type,
                    content,
                    title=title,
                    tags=["contract"],
                )

            self.assertIn("succeeded", result)
            payload = json.loads(requests[0].content)
            self.assertEqual(payload["type"], capture_type)
            self.assertEqual(payload["content"], content)
            self.assertEqual(payload["tags"], ["contract"])
            if title is None:
                self.assertNotIn("title", payload)
            else:
                self.assertEqual(payload["title"], title)

    def test_missing_malformed_or_cleartext_remote_configuration_fails_closed(self):
        cases = [
            ({"WIKI_INGEST_API_TOKEN": "token"}, "WIKI_INGEST_API_BASE_URL"),
            ({"WIKI_INGEST_API_BASE_URL": "https://wiki.example.test"}, "WIKI_INGEST_API_TOKEN"),
            ({**self.config, "WIKI_INGEST_API_BASE_URL": "ftp://wiki.example.test"}, "base URL"),
            ({**self.config, "WIKI_INGEST_API_BASE_URL": "https://user:pass@wiki.example.test"}, "base URL"),
            ({**self.config, "WIKI_INGEST_API_TOKEN": "Bearer token with spaces"}, "token"),
            ({**self.config, "WIKI_INGEST_API_BASE_URL": "http://wiki.internal:8000"}, "HTTPS"),
            ({**self.config, "WIKI_INGEST_API_BASE_URL": "http://192.168.1.20:8000"}, "HTTPS"),
            ({**self.config, "WIKI_INGEST_API_BASE_URL": "http://example.com"}, "HTTPS"),
        ]
        for environment, expected in cases:
            with self.subTest(expected=expected), patch.dict(
                os.environ, environment, clear=True
            ), patch.object(server.httpx, "Client") as client_factory:
                result = server.wiki_capture("note", "capture")

            self.assertIn(expected, result)
            client_factory.assert_not_called()
            self.assertNotIn(self.config["WIKI_INGEST_API_TOKEN"], result)

    def test_cleartext_loopback_configuration_is_allowed(self):
        for base_url in (
            "http://localhost:8000",
            "http://127.0.0.9:8000",
            "http://[::1]:8000",
        ):
            with self.subTest(base_url=base_url):
                config = {**self.config, "WIKI_INGEST_API_BASE_URL": base_url}
                client = self.client(self.ok)
                with patch.dict(os.environ, config, clear=True), patch.object(
                    server.httpx, "Client", return_value=client
                ):
                    result = server.wiki_capture("note", "capture")
                self.assertIn("succeeded", result)

    def test_invalid_type_and_input_bounds_have_no_side_effect(self):
        invalid_calls = [
            {"type": "file", "content": "capture"},
            {"type": [], "content": "capture"},
            {"type": "url", "content": "x" * (server.CAPTURE_MAX_CONTENT + 1)},
            {"type": "text", "content": "capture", "title": "x" * (server.CAPTURE_MAX_TITLE + 1)},
            {"type": "text", "content": "capture", "tags": ["x"] * (server.CAPTURE_MAX_TAGS + 1)},
            {"type": "text", "content": "capture", "source": "x" * (server.CAPTURE_MAX_SOURCE + 1)},
        ]
        with patch.dict(os.environ, self.config, clear=True), patch.object(
            server.httpx, "Client"
        ) as client_factory:
            for arguments in invalid_calls:
                with self.subTest(arguments=list(arguments)):
                    result = server.wiki_capture(**arguments)
                    self.assertIn("invalid", result.lower())

        client_factory.assert_not_called()

    def test_http_auth_failures_do_not_return_secret_or_upstream_body(self):
        for status_code in (401, 403):
            def handler(request, status_code=status_code):
                return httpx.Response(
                    status_code,
                    json={"detail": "upstream body contains test-token-do-not-disclose"},
                )

            with self.subTest(status_code=status_code):
                result = self.capture_with_handler(handler, "note", "capture")

            self.assertIn(f"HTTP {status_code}", result)
            self.assertNotIn("test-token-do-not-disclose", result)
            self.assertNotIn("upstream body", result)

    def test_http_failure_does_not_return_secret_or_upstream_body(self):
        def handler(request):
            return httpx.Response(
                502,
                json={"detail": "upstream body contains test-token-do-not-disclose"},
            )

        result = self.capture_with_handler(handler, "note", "capture")

        self.assertIn("HTTP 502", result)
        self.assertNotIn("test-token-do-not-disclose", result)
        self.assertNotIn("upstream body", result)

    def test_network_failure_is_not_retried_and_is_redacted(self):
        calls = 0

        def handler(request):
            nonlocal calls
            calls += 1
            raise httpx.ReadTimeout(
                "failed with test-token-do-not-disclose",
                request=request,
            )

        result = self.capture_with_handler(handler, "note", "capture")

        self.assertEqual(calls, 1)
        self.assertIn("network", result.lower())
        self.assertNotIn("test-token-do-not-disclose", result)

    def test_only_normalized_relative_raw_markdown_response_paths_are_disclosed(self):
        malicious_paths = [
            "/etc/passwd",
            "../outside.md",
            "https://evil.example/leak.md",
            r"raw\outside.md",
            "raw/../outside.md",
            "raw//outside.md",
            "raw/not-markdown.txt",
        ]
        for path in malicious_paths:
            def handler(request, path=path):
                return self.ok(request, path)

            with self.subTest(path=path):
                result = self.capture_with_handler(handler, "note", "capture")

            self.assertEqual(result, "wiki capture failed: invalid response from ingest API")
            self.assertNotIn(self.config["WIKI_INGEST_API_TOKEN"], result)

    def test_valid_paths_containing_the_token_return_generic_success(self):
        secret_token = self.config["WIKI_INGEST_API_TOKEN"]
        cases = [
            ("raw", "raw/2026-08-25-note.md"),
            ("capture", "raw/2026-08-25-capture.md"),
            (secret_token, f"raw/2026-08-25-{secret_token}.md"),
        ]
        for token, path in cases:
            def handler(request, path=path):
                return self.ok(request, path)

            config = {**self.config, "WIKI_INGEST_API_TOKEN": token}
            with self.subTest(token=token):
                result = self.capture_with_handler(
                    handler, "note", "capture", config=config
                )

            self.assertEqual(result, "wiki ingest succeeded")
            self.assertLessEqual(len(result), server.CAPTURE_MAX_OUTPUT)
            self.assertNotIn(path, result)
            self.assertNotIn(token, result)

    def test_response_shape_is_validated_and_bounded(self):
        payloads = [
            {},
            [],
            {"status": "ok"},
            {"status": "error", "path": "raw/failure.md"},
            {"status": "ok", "path": 42},
            {"status": "ok", "path": "x" * (server.CAPTURE_MAX_OUTPUT + 1)},
        ]
        for payload in payloads:
            def handler(request, payload=payload):
                return httpx.Response(200, json=payload)

            with self.subTest(payload=payload):
                result = self.capture_with_handler(handler, "note", "capture")

            self.assertIn("invalid response", result.lower())
            self.assertLessEqual(len(result), server.CAPTURE_MAX_OUTPUT)

    def test_invalid_response_json_is_reported_without_body(self):
        def handler(request):
            return httpx.Response(200, content=b"secret body", request=request)

        result = self.capture_with_handler(handler, "note", "capture")

        self.assertIn("invalid response", result.lower())
        self.assertNotIn("secret body", result)


class FastMCPContractTests(unittest.TestCase):
    @staticmethod
    def tools():
        return asyncio.run(server.mcp.list_tools())

    def test_capture_type_schema_is_the_supported_enum(self):
        tools = {tool.name: tool for tool in self.tools()}
        self.assertEqual(
            tools["wiki_capture"].inputSchema["properties"]["type"]["enum"],
            ["url", "text", "note"],
        )

    def test_existing_tool_inventory_is_preserved(self):
        self.assertEqual(
            {tool.name for tool in self.tools()},
            {
                "wiki_capture",
                "wiki_list",
                "wiki_search",
                "wiki_read",
                "wiki_graph_neighbors",
                "wiki_graph_shortest_path",
                "wiki_graph_communities",
                "wiki_graph_god_nodes",
                "wiki_graph_surprises",
                "wiki_graph_query",
            },
        )


if __name__ == "__main__":
    unittest.main()
