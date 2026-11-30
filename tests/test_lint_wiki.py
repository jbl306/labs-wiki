from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from compile_index import compile_index, iter_catalog_rows
import lint_wiki  # noqa: E402  # pyright: ignore[reportMissingImports]


class WikiLinkParsingTests(unittest.TestCase):
    def test_fenced_toml_array_header_is_not_a_wikilink(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "example.md"
            page.write_text(
                "See [[Actual Page]].\n\n"
                "```toml\n[[tool.mypy.overrides]]\nmodule = ['example']\n```\n"
            )

            self.assertEqual(lint_wiki.find_wikilinks(page), ["Actual Page"])

    def test_recursive_index_and_contained_raw_provenance(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            raw = root / "raw"
            raw.mkdir()
            (raw / "real.md").write_text("raw source")
            (root / "outside.md").write_text("outside")
            (raw / "alias.md").symlink_to(root / "outside.md")
            page = root / "wiki" / "sources" / "_archive" / "example.md"
            page.parent.mkdir(parents=True)
            header = "---\ntype: source\ntitle: Example\ncreated: 2026-01-01\nsources: "
            page.write_text(header + "[raw/real.md]\n---\n# Example\n")
            index = root / "wiki" / "index.md"
            index.write_text(compile_index(str(root)))
            errors, warnings, _ = lint_wiki.lint_wiki(str(root))
            self.assertFalse(errors)
            self.assertIn("- [[sources/_archive/example|Example]] — Description unavailable.", index.read_text())
            self.assertFalse(any("orphan" in item for item in warnings))
            index.write_text("- [[Example Expanded]]\n")
            page.write_text(header + "[raw/missing.md, raw/../outside.md, raw/alias.md]\n---\n# Example\n")
            errors, warnings, _ = lint_wiki.lint_wiki(str(root))
            self.assertEqual(len(errors), 3)
            self.assertTrue(any("does not exist" in err and "missing.md" in err for err in errors))
            self.assertTrue(any("contained" in err and "outside.md" in err for err in errors))
            self.assertTrue(any("contained" in err and "alias.md" in err for err in errors))
            self.assertTrue(any("orphan" in item for item in warnings))

    def test_catalog_rows_select_grounded_prose_and_identify_pages_by_path(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "raw").mkdir()
            (root / "raw/source.md").write_text("evidence")
            pages = {
                "concepts/nested/first": ("concept", "## Overview\nA **deployed** tool uses `data_files`."),
                "entities/second": ("entity", "The [local reader](https://example.org) reads [[Topic|facts]]."),
                "synthesis/third": ("synthesis", "## Question\nHow does it work?\n\n## Summary\nThe comparison uses measured data."),
                "sources/fourth": ("source", "## Summary\n```text\nsecret fenced example\n```\n\nA folded\nsource summary."),
            }
            title = "Shared [topic] | details & more"
            for target, (kind, body) in pages.items():
                page = root / f"wiki/{target}.md"
                page.parent.mkdir(parents=True)
                page.write_text(f"---\ntitle: '{title}'\ntype: {kind}\ncreated: 2026-01-01\n"
                                "sources: [raw/source.md]\ntier: established\nquality_score: 0\n---\n"
                                f"# {title}\n\n{body}\n")
            (root / "wiki/sources/escaped.md").symlink_to(root / "wiki/entities/second.md")
            (root / "wiki/entities/elsewhere").symlink_to(root / "raw", target_is_directory=True)
            index = root / "wiki/index.md"
            index.write_text(compile_index(str(root)))
            rows = list(iter_catalog_rows(index.read_text().splitlines()))
            self.assertEqual({row.path for row in rows}, {f"{target}.md" for target in pages})
            self.assertEqual({row.title for row in rows}, {title})
            self.assertEqual({row.tier for row in rows}, {"established"})
            self.assertEqual({row.score for row in rows}, {0})
            self.assertEqual({row.description for row in rows}, {
                "A deployed tool uses data_files.", "The local reader reads facts.",
                "The comparison uses measured data.", "A folded source summary.",
            })
            index.write_text("\n".join(line for line in index.read_text().splitlines() if "sources/fourth|" not in line))
            _, warnings, _ = lint_wiki.lint_wiki(str(root))
            self.assertEqual([w for w in warnings if "orphan" in w], ["wiki/sources/fourth.md: orphan page (not found in index.md)"])

    def test_reader_requires_a_canonical_target_in_the_matching_section(self) -> None:
        lines = ["- [[concepts/first|No section]]", "## Concepts", "- [[Legacy title]]",
                 "- [[entities/second|Wrong section]]", "- [[concepts/../escape|Traversal]]",
                 "- [[concepts//next|Extra slash]]", "- [[concepts/./next|Dot]]",
                 "- [[concepts/last|Good]] — Grounded summary. (score: 75)"]
        rows = list(iter_catalog_rows(lines))
        self.assertEqual([(row.path, row.description, row.score) for row in rows],
                         [("concepts/last.md", "Grounded summary.", 75)])


if __name__ == "__main__":
    unittest.main()