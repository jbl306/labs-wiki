// Minimal, safe markdown -> HTML renderer for the in-graph wiki popup.
// Goals:
//   - HTML-escape everything by default (the wiki body is trusted but we
//     still don't want stray <script> from an LLM-synthesised page to fire).
//   - Support: headings (#..######), bold (**), italic (*), inline code (`),
//     fenced code blocks (```), bullet/ordered lists, blockquotes,
//     horizontal rules, pipe tables, links [t](u), wikilinks [[Page]], paragraphs.
//   - Strip the YAML frontmatter block if present.
//   - Emit wikilinks as <a class="wikilink" data-target="..."> so the
//     caller can intercept clicks for in-graph navigation.

export function renderMarkdown(src) {
  if (!src) return "";
  let body = String(src).replace(/\u0000/g, "\ufffd");

  // Strip frontmatter if present.
  if (body.startsWith("---\n")) {
    const end = body.indexOf("\n---", 4);
    if (end !== -1) body = body.slice(end + 4).replace(/^\s*\n/, "");
  }

  // Pull fenced code blocks out first so their content isn't mangled.
  const codeBlocks = [];
  body = body.replace(/```([a-zA-Z0-9_-]*)\n([\s\S]*?)```/g, (_, lang, code) => {
    const idx = codeBlocks.push({ lang, code }) - 1;
    return `\u0000CODEBLOCK${idx}\u0000`;
  });

  const lines = body.split("\n");
  const out = [];
  let i = 0;

  function escapeHTML(s) {
    return s.replace(/[&<>"']/g, (c) => ({
      "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
    }[c]));
  }

  function inline(s) {
    function emphasis(text) {
      return text.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
        .replace(/(^|[^*])\*([^*\n]+)\*(?!\*)/g, "$1<em>$2</em>");
    }
    function formatLabel(label) {
      return label.split(/(`[^`]+`)/g).map((part, index) =>
        index % 2 ? `<code>${part.slice(1, -1)}</code>` : emphasis(part)
      ).join("");
    }
    // Protect generated tags from later Markdown substitutions, especially
    // link destinations containing Markdown punctuation.
    const spans = [];
    const text = escapeHTML(s).replace(/`([^`]+)`|\[\[([^\[\]\n]+)\]\]|\[([^\]\n]+)\]\(([^)\s]+)\)/g,
      (_, code, wiki, label, url) => {
        let html;
        if (code !== undefined) {
          html = `<code>${code}</code>`;
        } else if (wiki !== undefined) {
          const target = wiki.trim().replace(/\\\|/g, "|");
          const label = target.split("|").at(-1).trim() || target;
          html = `<a class="wikilink" data-target="${target}" href="#">${formatLabel(label)}</a>`;
        } else {
          const safeUrl = /^(https?:\/\/|\/|#|mailto:)/.test(url) ? url : "#";
          html = `<a href="${safeUrl}" target="_blank" rel="noopener noreferrer">${formatLabel(label)}</a>`;
        }
        return `\u0000${spans.push(html) - 1}\u0000`;
      });
    return emphasis(text).replace(/\u0000(\d+)\u0000/g, (_, index) => spans[index]);
  }

  function tableRow(line) {
    // An alias, code span or escaped pipe belongs to its cell. Only bare
    // pipes separate cells. Leading and trailing separators are optional.
    const row = line.trim();
    const cells = [];
    let start = 0;
    for (const match of row.matchAll(/\\.|\[\[[^\[\]]+\]\]|`[^`]+`|\|/g)) {
      if (match[0] !== "|") continue;
      if (match.index > 0) cells.push(row.slice(start, match.index));
      start = match.index + 1;
    }
    if (!start) return null;
    if (start < row.length) cells.push(row.slice(start));
    return cells.map(cell => cell.trim().replace(/\\\|/g, "|"));
  }

  function tableHeaderAt(index) {
    const divider = lines[index + 1];
    if (!divider?.includes("|")) return null;
    const columns = tableRow(divider);
    if (!columns?.length || !columns.every(cell => /^:?-+:?$/.test(cell))) return null;
    const headings = tableRow(lines[index]);
    if (headings?.length !== columns.length) return null;
    const alignment = columns.map(col => {
      if (col.startsWith(":")) return col.endsWith(":") ? ' class="align-center"' : "";
      return col.endsWith(":") ? ' class="align-right"' : "";
    });
    return { headings, alignment };
  }

  while (i < lines.length) {
    const line = lines[i];

    // Codeblock placeholder
    const cbm = line.match(/^\u0000CODEBLOCK(\d+)\u0000$/);
    if (cbm) {
      const { lang, code } = codeBlocks[+cbm[1]];
      out.push(`<pre><code class="lang-${escapeHTML(lang)}">${escapeHTML(code)}</code></pre>`);
      i++; continue;
    }

    // Heading
    const h = line.match(/^(#{1,6})\s+(.*)$/);
    if (h) {
      const lvl = h[1].length;
      out.push(`<h${lvl}>${inline(h[2].trim())}</h${lvl}>`);
      i++; continue;
    }

    // Horizontal rule
    if (/^\s*(?:---|\*\*\*|___)\s*$/.test(line)) {
      out.push("<hr/>"); i++; continue;
    }

    // Blockquote (group consecutive)
    if (/^>\s?/.test(line)) {
      const buf = [];
      while (i < lines.length && /^>\s?/.test(lines[i])) {
        buf.push(lines[i].replace(/^>\s?/, ""));
        i++;
      }
      out.push(`<blockquote>${inline(buf.join(" "))}</blockquote>`);
      continue;
    }

    // Unordered list
    if (/^\s*[-*+]\s+/.test(line)) {
      const buf = [];
      while (i < lines.length && /^\s*[-*+]\s+/.test(lines[i])) {
        buf.push(`<li>${inline(lines[i].replace(/^\s*[-*+]\s+/, ""))}</li>`);
        i++;
      }
      out.push(`<ul>${buf.join("")}</ul>`);
      continue;
    }

    // Ordered list
    if (/^\s*\d+\.\s+/.test(line)) {
      const buf = [];
      while (i < lines.length && /^\s*\d+\.\s+/.test(lines[i])) {
        buf.push(`<li>${inline(lines[i].replace(/^\s*\d+\.\s+/, ""))}</li>`);
        i++;
      }
      out.push(`<ol>${buf.join("")}</ol>`);
      continue;
    }

    // Blank line
    if (!line.trim()) { i++; continue; }

    const table = tableHeaderAt(i);
    if (table) {
      const { headings, alignment } = table;
      const header = headings.map((cell, col) => `<th scope="col"${alignment[col]}>${inline(cell)}</th>`);
      out.push(`<div class="table-scroll" tabindex="0" role="region" aria-label="Scrollable table"><table><thead><tr>${header.join("")}</tr></thead><tbody>`);
      i += 2;
      while (i < lines.length && !/^(?:#{1,6}\s|>\s?|\s*(?:[-*+]|\d+\.)\s)/.test(lines[i])) {
        const cells = tableRow(lines[i]);
        if (!cells || tableHeaderAt(i)) break;
        const values = alignment.map((align, col) => `<td${align}>${inline(cells[col] || "")}</td>`);
        out.push(`<tr>${values.join("")}</tr>`);
        i++;
      }
      out.push("</tbody></table></div>");
      continue;
    }

    // Paragraph (collect until blank line, list, heading, or code)
    const buf = [line];
    i++;
    while (i < lines.length) {
      const ln = lines[i];
      if (!ln.trim()) break;
      if (/^(#{1,6})\s+/.test(ln)) break;
      if (/^\s*[-*+]\s+/.test(ln)) break;
      if (/^\s*\d+\.\s+/.test(ln)) break;
      if (/^>\s?/.test(ln)) break;
      if (/^\u0000CODEBLOCK\d+\u0000$/.test(ln)) break;
      if (tableHeaderAt(i)) break;
      buf.push(ln);
      i++;
    }
    out.push(`<p>${inline(buf.join(" "))}</p>`);
  }

  return out.join("\n");
}
