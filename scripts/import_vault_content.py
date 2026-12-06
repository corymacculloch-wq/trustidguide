"""Import the Notion Markdown export (kept in the vault) into src/content/docs.

Usage:  py scripts/import_vault_content.py [DEST_DIR]

What it does to each page:
  * slugifies folder and file names (drops Notion's 32-hex ids),
  * rewrites links between exported pages to clean site URLs,
  * turns links to Notion database CSVs ("..._all.csv") into `#db/<prefix>`
    markers, which the `remark-section-index` plugin renders as a page list,
  * turns Notion page mentions and relation properties, which export as
    "Name (path.md)", into real links,
  * drops links that still point into Notion (they die with the subscription),
  * writes frontmatter: title, description (from "Short Definition:"),
    section and draft.
"""
import json
import os
import re
import shutil
import sys
import urllib.parse

SRC_DIR = r"C:\Users\Cory\Vault\1.active_projects\TrustIDGuide\content"
DEST_DIR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src", "content", "docs")

HEX_ID_RE = re.compile(r'\s+[0-9a-f]{32}$', re.IGNORECASE)
CSV_SUFFIX_RE = re.compile(r'\s+[0-9a-f]{32}(_all)?\.csv$', re.IGNORECASE)
NOTION_HOST_RE = re.compile(r'https?://([a-z0-9-]+\.)?notion\.(so|site|com)/', re.IGNORECASE)
# A link target: no whitespace (Notion URL-encodes spaces), ending in .md or .csv,
# optionally followed by an #anchor. Notion truncates long names, which can leave
# an unbalanced "(" inside the target, so brackets are not counted here.
FILE_TARGET_RE = re.compile(r'(\S+?\.(?:md|csv))(#[^\s)]*)?\)')
# A relation entry pointing into Notion, e.g. ", Untitled (https://app.notion.com/p/...)".
NOTION_MENTION_RE = re.compile(
    r'(, )?[^,\n()\[\]]+ \((https?://([a-z0-9-]+\.)?notion\.(so|site|com)/\S*?)\)', re.IGNORECASE)

unresolved = []
notion_links = []


def slugify(name: str) -> str:
    name = HEX_ID_RE.sub('', name)
    name = name.lower().strip()
    name = re.sub(r'[^a-z0-9]+', '-', name)
    return name.strip('-') or 'page'


# Map: old relative path (forward slashes) -> clean URL path (/a/b/)
path_to_url = {}
path_to_dest = {}

for root, _, files in os.walk(SRC_DIR):
    for f in files:
        if not f.endswith(".md"):
            continue
        full = os.path.join(root, f)
        rel = os.path.relpath(full, SRC_DIR).replace("\\", "/")
        parts = rel.split("/")
        clean_dirs = [slugify(d) for d in parts[:-1]]
        clean_stem = slugify(parts[-1][:-3])
        path_to_url[rel] = "/" + "/".join(clean_dirs + [clean_stem]) + "/"
        path_to_dest[rel] = os.path.join(DEST_DIR, *clean_dirs, clean_stem + ".md")


def resolve(target: str, src_full: str):
    """Return the vault-relative path a relative link target points at."""
    decoded = urllib.parse.unquote(target)
    resolved = os.path.normpath(os.path.join(os.path.dirname(src_full), decoded))
    return os.path.relpath(resolved, SRC_DIR).replace("\\", "/")


def map_target(target: str, anchor: str, src_full: str, rel_src: str):
    """Map a relative .md/.csv target to a site URL, or None if it cannot be mapped."""
    rel_res = resolve(target, src_full)
    if rel_res.lower().endswith(".csv"):
        folder = CSV_SUFFIX_RE.sub('', rel_res)
        prefix = "/".join(slugify(p) for p in folder.split("/"))
        return f"#db/{prefix}"
    if rel_res in path_to_url:
        return path_to_url[rel_res] + (anchor or "")
    unresolved.append((rel_src, urllib.parse.unquote(target)))
    return None


def rewrite_links(text: str, src_full: str, rel_src: str) -> str:
    out = []
    i = 0
    n = len(text)
    while i < n:
        if text[i] == '[':
            close_b = text.find(']', i + 1)
            if close_b != -1 and close_b + 1 < n and text[close_b + 1] == '(':
                label = text[i + 1:close_b]
                k = close_b + 2
                m = FILE_TARGET_RE.match(text, k)
                if m and '](' not in m.group(1) and not m.group(1).startswith(('http://', 'https://')):
                    new = map_target(m.group(1), m.group(2), src_full, rel_src)
                    out.append(f"[{label}]({new})" if new else label)
                    i = m.end()
                    continue
                # Ordinary link: find the matching ")" by counting brackets.
                depth, j = 1, k
                while j < n and depth > 0:
                    if text[j] == '(':
                        depth += 1
                    elif text[j] == ')':
                        depth -= 1
                    j += 1
                if depth == 0:
                    target = text[k:j - 1].strip()
                    if NOTION_HOST_RE.match(target):
                        notion_links.append((rel_src, target))
                        out.append(label)
                    else:
                        out.append(text[i:j])
                    i = j
                    continue
        out.append(text[i])
        i += 1
    return ''.join(out)


# ' (path.md)' that is not part of a Markdown link: the path has no whitespace or
# "]"; brackets inside it are balanced, e.g. "(AES%20or%20AdES)", or a lone "("
# left by Notion truncating a long filename.
MENTION_RE = re.compile(
    r'(?<!\]) \(([^\s()\[\]](?:[^\s()\[\]]|\([^\s()\[\]]*\)?)*?\.md)\)')


def mention_title(target: str) -> str:
    return HEX_ID_RE.sub('', os.path.basename(urllib.parse.unquote(target))[:-3])


def rewrite_mentions(text: str, src_full: str, rel_src: str, as_links: bool = True) -> str:
    """Notion page mentions inside property values export as 'Title (path.md)'.

    Link the title, or with as_links=False just drop the path (for frontmatter)."""
    if not as_links:
        return MENTION_RE.sub("", text)
    out, pos = [], 0
    for m in MENTION_RE.finditer(text):
        seg = text[pos:m.start()]
        title = mention_title(m.group(1))
        url = map_target(m.group(1), None, src_full, rel_src)
        if seg.endswith(title):
            cut = len(seg) - len(title)
        else:
            # Notion truncates long filenames: anchor on the title's first word.
            idx = seg.rfind(title.split(" ")[0])
            cut = idx if idx != -1 else len(seg)
        name = seg[cut:]
        out.append(seg[:cut] + (f"[{name}]({url})" if url and name else name))
        pos = m.end()
    out.append(text[pos:])
    return "".join(out)


def yaml_str(s: str) -> str:
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'


if os.path.exists(DEST_DIR):
    shutil.rmtree(DEST_DIR)
os.makedirs(DEST_DIR, exist_ok=True)

count = 0
for rel, dest in path_to_dest.items():
    src_full = os.path.join(SRC_DIR, *rel.split("/"))
    raw = open(src_full, "r", encoding="utf-8", errors="replace").read()
    lines = raw.splitlines()
    title = HEX_ID_RE.sub('', os.path.splitext(os.path.basename(rel))[0])
    if lines and lines[0].startswith("# "):
        title = lines[0][2:].strip()
    is_draft = bool(re.search(r'^Status:\s*Draft', raw, re.MULTILINE | re.IGNORECASE))
    desc_m = re.search(r'^Short Definition:\s*(.+)$', raw, re.MULTILINE)
    def drop_notion(m):
        notion_links.append((rel, m.group(2)))
        return ""
    cleaned = NOTION_MENTION_RE.sub(drop_notion, raw)
    cleaned = rewrite_mentions(cleaned, src_full, rel)
    cleaned = rewrite_links(cleaned, src_full, rel)
    section = rel.split("/")[0] if "/" in rel else "Root"
    fm = ["---", f"title: {yaml_str(title)}"]
    if desc_m:
        fm.append(f"description: {yaml_str(rewrite_mentions(desc_m.group(1).strip(), src_full, rel, as_links=False))}")
    fm += [f"section: {yaml_str(section)}", f"draft: {str(is_draft).lower()}", "---", "", ""]
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(fm) + cleaned)
    count += 1

# Old Notion page addresses end in the page's 32-hex id, which is also in the
# export's filenames. src/pages/404.astro uses this map to send visitors on old
# links to the new page.
if len(sys.argv) <= 1:
    id_re = re.compile(r'([0-9a-f]{32})$', re.IGNORECASE)
    redirects = {}
    for rel, url in path_to_url.items():
        m = id_re.search(os.path.basename(rel)[:-3])
        if m:
            redirects[m.group(1).lower()] = url
    data_dir = os.path.join(os.path.dirname(os.path.dirname(DEST_DIR)), "data")
    os.makedirs(data_dir, exist_ok=True)
    with open(os.path.join(data_dir, "notion-redirects.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(dict(sorted(redirects.items())), fh, indent=1)
        fh.write("\n")
    print(f"Wrote {len(redirects)} old Notion addresses to src/data/notion-redirects.json.")

print(f"Imported and slugified {count} Markdown pages into {DEST_DIR}.")
if notion_links:
    print(f"Dropped {len(notion_links)} link(s) into Notion:")
    for src, t in notion_links:
        print(f"  {src}: {t}")
if unresolved:
    print(f"{len(unresolved)} link(s) to pages missing from the export (kept as plain text):")
    for src, t in sorted(set(unresolved)):
        print(f"  {src}: {t}")
