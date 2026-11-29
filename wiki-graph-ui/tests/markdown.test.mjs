import assert from "node:assert/strict";
import test from "node:test";
import { renderMarkdown } from "../markdown.js";

test("page tables preserve cell boundaries, navigation and inline formatting", () => {
  const html = renderMarkdown([
    "Intro", "Field | Value", ":--- | ---:",
    "| **Related** | [[BookNavigator|Browse]] |",
    "| Command | `one|two` and a\\|b |",
    "| Literal | <img src=x> and [link](javascript:bad) |",
    "| Missing |", "## Next | section",
  ].join("\n"));
  assert.match(html, /^<p>Intro<\/p>\n<div/);
  assert.match(html, /<thead><tr><th scope="col">Field<\/th><th scope="col" class="align-right">Value<\/th>/);
  assert.match(html, /<td><strong>Related<\/strong><\/td><td class="align-right"><a class="wikilink" data-target="BookNavigator\|Browse" href="#">Browse<\/a>/);
  assert.match(html, /<code>one\|two<\/code> and a\|b/);
  assert.match(html, /&lt;img src=x&gt; and <a href="#"/);
  assert.match(html, /<td>Missing<\/td><td class="align-right"><\/td>/);
  assert.match(html, /<\/table><\/div>\n<h2>Next \| section<\/h2>$/);
});

test("only a matching header and delimiter open a table", () => {
  for (const body of ["A | B\n--- | --- | ---", "A | B\n--- | example", "```\nA | B\n--- | ---\n```", "A \\| B\n--- | ---"]) {
    assert.doesNotMatch(renderMarkdown(body), /<table>/);
  }
});
