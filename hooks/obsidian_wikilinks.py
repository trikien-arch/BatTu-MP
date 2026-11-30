"""
Unicode-safe Obsidian [[Wikilinks]] resolver hook for MkDocs.
Supports: [[File]], [[File|Alias]], [[File\|Alias]] (inside tables), [[File#Heading|Alias]], [[dir/index|Alias]].
Skips fenced code blocks and inline code spans so documentation examples stay intact.
"""
import os
import re
from pathlib import Path

CODE_SPLIT_RE = re.compile(r"(```[\s\S]*?```|`[^`\n]+`)")
WIKILINK_RE = re.compile(r"\[\[([^\[\]\n]+?)\]\]")


def _build_index(docs_dir: Path) -> dict[str, str]:
    idx: dict[str, str] = {}
    md_files = sorted(
        (p for p in docs_dir.rglob("*.md") if ".obsidian" not in p.parts),
        key=lambda p: (len(p.parts), p.as_posix()),
    )
    for p in md_files:
        rel = p.relative_to(docs_dir).as_posix()
        idx[rel] = rel
        idx[rel[:-3]] = rel
        idx.setdefault(p.stem, rel)
    return idx


def on_page_markdown(markdown: str, page, config, files):
    docs_dir = Path(config["docs_dir"])
    index = _build_index(docs_dir)
    current_dir = Path(page.file.src_path).parent.as_posix()
    if current_dir == ".":
        current_dir = ""

    def replace_match(m: re.Match) -> str:
        raw = m.group(1).strip()
        if r"\|" in raw:
            target_part, label = raw.split(r"\|", 1)
        elif "|" in raw:
            target_part, label = raw.split("|", 1)
        else:
            target_part, label = raw, None

        target_part = target_part.strip()
        anchor = ""
        if "#" in target_part:
            target_part, anchor = target_part.split("#", 1)
            anchor = "#" + anchor.strip()

        key = target_part[:-3] if target_part.endswith(".md") else target_part
        resolved = index.get(key) or index.get(target_part)
        if not resolved:
            return m.group(0)

        rel_href = os.path.relpath(resolved, current_dir or ".").replace("\\", "/")
        display = label.strip() if label else Path(resolved).stem
        return f"[{display}]({rel_href}{anchor})"

    parts = CODE_SPLIT_RE.split(markdown)
    for i in range(0, len(parts), 2):
        parts[i] = WIKILINK_RE.sub(replace_match, parts[i])
    return "".join(parts)
