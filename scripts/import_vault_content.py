import os
import re
import shutil
import urllib.parse

SRC_DIR = r"C:\Users\Cory\Vault\1.active_projects\TrustIDGuide\content"
DEST_DIR = r"C:\Users\Cory\antigravity_apps\trustidguide-site\src\content\docs"

if os.path.exists(DEST_DIR):
    shutil.rmtree(DEST_DIR)
os.makedirs(DEST_DIR, exist_ok=True)

HEX_ID_RE = re.compile(r'\s+[0-9a-f]{32}$', re.IGNORECASE)

def slugify(name: str) -> str:
    name = HEX_ID_RE.sub('', name)
    name = name.lower().strip()
    name = re.sub(r'[^a-z0-9]+', '-', name)
    return name.strip('-') or 'page'

# Build map: old relative path (forward slashes) -> clean URL path (/a/b/)
path_to_url = {}
path_to_dest = {}

for root, _, files in os.walk(SRC_DIR):
    for f in files:
        if not f.endswith(".md"):
            continue
        full = os.path.join(root, f)
        rel = os.path.relpath(full, SRC_DIR).replace("\\", "/")
        parts = rel.split("/")
        stem = parts[-1][:-3]
        clean_dirs = [slugify(d) for d in parts[:-1]]
        clean_stem = slugify(stem)
        dest_rel = "/".join(clean_dirs + [clean_stem + ".md"])
        url_path = "/" + "/".join(clean_dirs + [clean_stem]) + "/"
        path_to_url[rel] = url_path
        path_to_dest[rel] = os.path.join(DEST_DIR, *clean_dirs, clean_stem + ".md")

def rewrite_links(text: str, src_full: str) -> str:
    out = []
    i = 0
    n = len(text)
    while i < n:
        if text[i] == '[':
            close_b = text.find(']', i + 1)
            if close_b != -1 and close_b + 1 < n and text[close_b + 1] == '(':
                depth = 1
                j = close_b + 2
                while j < n and depth > 0:
                    if text[j] == '(':
                        depth += 1
                    elif text[j] == ')':
                        depth -= 1
                    j += 1
                if depth == 0:
                    target = text[close_b + 2:j - 1].strip()
                    if not target.startswith(('http://', 'https://', 'mailto:', '#')):
                        part, _, anchor = target.partition('#')
                        decoded = urllib.parse.unquote(part)
                        resolved = os.path.normpath(os.path.join(os.path.dirname(src_full), decoded))
                        rel_res = os.path.relpath(resolved, SRC_DIR).replace("\\", "/")
                        if rel_res in path_to_url:
                            new_target = path_to_url[rel_res] + (f"#{anchor}" if anchor else "")
                            out.append(text[i:close_b + 2] + new_target + ')')
                            i = j
                            continue
                    out.append(text[i:j])
                    i = j
                    continue
        out.append(text[i])
        i += 1
    return ''.join(out)

count = 0
for rel, dest in path_to_dest.items():
    src_full = os.path.join(SRC_DIR, rel.replace("/", "\\"))
    raw = open(src_full, "r", encoding="utf-8", errors="replace").read()
    lines = raw.splitlines()
    title = HEX_ID_RE.sub('', os.path.splitext(os.path.basename(rel))[0])
    if lines and lines[0].startswith("# "):
        title = lines[0][2:].strip()
    is_draft = bool(re.search(r'^Status:\s*Draft', raw, re.MULTILINE | re.IGNORECASE))
    cleaned = rewrite_links(raw, src_full)
    # Escape quotes in title for YAML
    yaml_title = title.replace('"', '\\"')
    section = rel.split("/")[0] if "/" in rel else "Root"
    frontmatter = f'---\ntitle: "{yaml_title}"\nsection: "{section}"\ndraft: {str(is_draft).lower()}\n---\n\n'
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(frontmatter + cleaned)
    count += 1

print(f"Imported and slugified {count} Markdown pages into Astro.")
