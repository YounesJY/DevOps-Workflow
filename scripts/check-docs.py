#!/usr/bin/env python3
"""Check a Markdown documentation tree.

Errors (exit 1):
  - relative link points at a missing file
  - [[wikilink]] syntax
  - > [!callout] syntax
  - more than one H1
  - session document without a required frontmatter key
  - session document without "## 📌 Summary"
  - session section numbers that do not ascend

Warnings:
  - unquoted session range
  - emoji outside the two allowed anchors

Usage: python3 scripts/check-docs.py [root]
"""

import os
import re
import sys

SKIP_DIRS = {".git", "node_modules", ".obsidian", ".trash", ".venv", "__pycache__"}
REQUIRED_KEYS = ("title", "track", "source", "tags")
ALLOWED_EMOJI = {"\u26a0", "\ufe0f", "\U0001f4cc"}

FENCE_RE = re.compile(r"^(```|````).*?^\1", re.S | re.M)
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
WIKILINK_RE = re.compile(r"\[\[[^\]]+\]\]")
CALLOUT_RE = re.compile(r"^>\s*\[!", re.M)
H1_RE = re.compile(r"^# (.+)$", re.M)
H2_NUM_RE = re.compile(r"^## (\d+)\.", re.M)
EMOJI_RE = re.compile(
    "[" 
    "\U0001F300-\U0001FAFF"
    "\U00002600-\U000027BF"
    "\U0001F000-\U0001F2FF"
    "]"
)


def strip_code(text):
    """Remove fenced blocks and inline code so structural checks ignore examples.

    Line-based so a four-backtick block can contain three-backtick examples.
    """
    kept = []
    fence = None
    for line in text.splitlines(keepends=True):
        opener = re.match(r"^(`{3,})", line)
        if fence is None:
            if opener:
                fence = opener.group(1)
                continue
            kept.append(line)
        else:
            if opener and opener.group(1) == fence:
                fence = None
    return INLINE_CODE_RE.sub("", "".join(kept))


def parse_frontmatter(text):
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    block = text[3:end]
    keys = {}
    for line in block.splitlines():
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            keys[m.group(1)] = m.group(2).strip()
    return keys


def iter_docs(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for name in sorted(filenames):
            if name.endswith(".md"):
                yield os.path.join(dirpath, name)


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    errors = []
    warnings = []
    count = 0

    for path in iter_docs(root):
        count += 1
        rel = os.path.relpath(path, root)
        with open(path, encoding="utf-8") as handle:
            raw = handle.read()
        body = strip_code(raw)
        fm = parse_frontmatter(raw)

        # links resolve
        for target in LINK_RE.findall(body):
            target = target.strip()
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = target.split("#", 1)[0]
            if not target:
                continue
            resolved = os.path.normpath(os.path.join(os.path.dirname(path), target))
            if not os.path.exists(resolved):
                errors.append(f"{rel}: broken link -> {target}")

        # renderer portability
        if WIKILINK_RE.search(body):
            errors.append(f"{rel}: wikilink syntax breaks GitHub rendering")
        if CALLOUT_RE.search(body):
            errors.append(f"{rel}: callout syntax is Obsidian-only")

        # one H1
        h1s = H1_RE.findall(body)
        if len(h1s) > 1:
            errors.append(f"{rel}: {len(h1s)} H1 headings, expected 1")

        # emoji outside the anchors
        for char in EMOJI_RE.findall(body):
            if char not in ALLOWED_EMOJI:
                warnings.append(f"{rel}: unexpected emoji {char!r}")
                break

        if fm is None:
            continue

        # session documents are the ones with a time range
        is_session = "session" in fm
        if is_session:
            for key in REQUIRED_KEYS:
                if key not in fm:
                    errors.append(f"{rel}: missing frontmatter key '{key}'")
            if "## \U0001f4cc Summary" not in body:
                errors.append(f"{rel}: missing '## \U0001f4cc Summary'")

            numbers = [int(n) for n in H2_NUM_RE.findall(body)]
            if numbers and numbers != sorted(numbers):
                errors.append(f"{rel}: section numbers not ascending {numbers}")
            if numbers and numbers[0] != 1:
                warnings.append(f"{rel}: first section is {numbers[0]}, expected 1")

            value = fm.get("session", "")
            if value and not (value.startswith('"') or value.startswith("'")):
                warnings.append(f"{rel}: quote the session range in frontmatter")

    for line in errors:
        print(f"error   {line}")
    for line in warnings:
        print(f"warning {line}")
    print(f"\nchecked {count} files: {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
