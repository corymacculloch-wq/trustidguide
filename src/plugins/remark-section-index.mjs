// Renders a list of pages wherever the content links to `#db/<folder>`.
//
// The Notion export linked each database (Glossary terms, Primary Sources,
// Reference Standards, ...) to a CSV file, which 404s on a static site. The
// import script rewrites those links to `#db/<folder>`; this plugin replaces a
// paragraph that holds only such a link with a list of the pages in
// src/content/docs/<folder>/, and points any other `#db/` link at that list.
import fs from 'node:fs';
import path from 'node:path';

const DOCS_DIR = path.resolve('src/content/docs');
// Pages that exist only as Notion scaffolding, not content.
const HIDDEN = /template|^new blog$/i;
// Lists longer than this get an A–Z jump bar.
const JUMP_BAR_MIN = 15;

function readFrontmatter(file) {
  const text = fs.readFileSync(file, 'utf8');
  const m = text.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  const data = {};
  if (!m) return data;
  for (const line of m[1].split(/\r?\n/)) {
    const kv = line.match(/^(\w+):\s*(.*)$/);
    if (!kv) continue;
    let v = kv[2].trim();
    if (v.startsWith('"') && v.endsWith('"')) v = JSON.parse(v);
    data[kv[1]] = v;
  }
  return data;
}

function pagesIn(prefix) {
  const dir = path.join(DOCS_DIR, ...prefix.split('/'));
  if (!fs.existsSync(dir)) return [];
  return fs
    .readdirSync(dir)
    .filter((f) => f.endsWith('.md'))
    .map((f) => {
      const data = readFrontmatter(path.join(dir, f));
      return {
        title: data.title || f.slice(0, -3),
        description: data.description || '',
        url: `/${prefix}/${f.slice(0, -3)}/`,
      };
    })
    .filter((p) => !HIDDEN.test(p.title))
    .sort((a, b) => a.title.localeCompare(b.title, 'en', { sensitivity: 'base' }));
}

const esc = (s) =>
  s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

const anchorId = (prefix) => `db-${prefix.replace(/\//g, '-')}`;

function renderList(prefix) {
  const pages = pagesIn(prefix);
  const id = anchorId(prefix);
  if (!pages.length) return `<p id="${id}"><em>No pages yet.</em></p>`;

  const letterOf = (t) => (/[a-z]/i.test(t[0]) ? t[0].toUpperCase() : '#');
  const useJump = pages.length >= JUMP_BAR_MIN;
  let html = `<nav class="section-index" id="${id}" aria-label="Pages in this section">`;

  if (useJump) {
    const letters = [...new Set(pages.map((p) => letterOf(p.title)))];
    html += '<p class="az-bar">' +
      letters.map((l) => `<a href="#${id}-${l}">${l}</a>`).join(' ') + '</p>';
  }

  html += '<ul>';
  let current = null;
  for (const p of pages) {
    const letter = letterOf(p.title);
    const letterId = useJump && letter !== current ? ` id="${id}-${letter}"` : '';
    current = letter;
    html += `<li${letterId}><a href="${p.url}">${esc(p.title)}</a>` +
      (p.description ? `<span class="section-index-desc"> — ${esc(p.description)}</span>` : '') +
      '</li>';
  }
  return html + '</ul></nav>';
}

const isBlank = (n) => n.type === 'text' && !n.value.trim();
const dbPrefix = (url) => (url && url.startsWith('#db/') ? url.slice(4).replace(/\/+$/, '') : null);

export default function remarkSectionIndex() {
  return (tree) => {
    const rendered = new Set();

    const walk = (node) => {
      if (!node.children) return;
      node.children = node.children.flatMap((child) => {
        if (child.type === 'paragraph') {
          const parts = child.children.filter((c) => !isBlank(c));
          const prefix = parts.length === 1 && parts[0].type === 'link' && dbPrefix(parts[0].url);
          if (prefix) {
            if (rendered.has(prefix)) return []; // Notion often showed one database twice.
            rendered.add(prefix);
            return [{ type: 'html', value: renderList(prefix) }];
          }
        }
        if (child.type === 'link') {
          const prefix = dbPrefix(child.url);
          if (prefix) child.url = `#${anchorId(prefix)}`;
        }
        walk(child);
        return [child];
      });
    };

    walk(tree);
  };
}
