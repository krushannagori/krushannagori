#!/usr/bin/env python3
"""Safely append a sanitized Guestbook / AMA / Endorsement entry to README.md."""

from __future__ import annotations

import datetime as dt
import html
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
README_PATH = ROOT / "README.md"
START_MARKER = "<!-- GUESTBOOK:START -->"
END_MARKER = "<!-- GUESTBOOK:END -->"
MAX_ENTRIES = 8


def sanitize(text: str, max_len: int = 120) -> str:
    # Strip markdown links/images, HTML tags, pipe separators, and collapse whitespace
    cleaned = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    cleaned = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", cleaned)
    cleaned = re.sub(r"<[^>]+>", "", cleaned)
    cleaned = re.sub(r"[`*_~|#]", "", cleaned)
    cleaned = " ".join(cleaned.split()).strip()
    cleaned = html.escape(cleaned, quote=True)
    if len(cleaned) > max_len:
        cleaned = cleaned[: max_len - 3].rstrip() + "..."
    return cleaned


def extract_message(body: str, title: str) -> str:
    # Support GitHub Issue Form sections ("### Message\n\n...") or plain text
    lines = [ln.strip() for ln in body.splitlines()]
    collected: list[str] = []
    skip_heading = False
    for ln in lines:
        if ln.startswith("### "):
            skip_heading = True
            continue
        if ln and ln != "_No response_":
            collected.append(ln)
            skip_heading = False
        elif skip_heading:
            continue
    raw = " ".join(collected) if collected else title
    return sanitize(raw, max_len=120)


def main() -> None:
    author = sanitize(os.environ.get("ISSUE_AUTHOR", "visitor"), max_len=39)
    title = os.environ.get("ISSUE_TITLE", "")
    body = os.environ.get("ISSUE_BODY", "")
    lower_title = title.strip().lower()

    if lower_title.startswith("ama:"):
        tag = "💬 AMA"
    elif lower_title.startswith("endorse:"):
        tag = "⭐ Endorse"
    else:
        tag = "✍️ Guestbook"

    message = extract_message(body, re.sub(r"^(guestbook|ama|endorse)\s*:\s*", "", title, flags=re.I))
    if not message:
        message = "Stopped by and said hello!"

    today = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    new_row = f"| [@{author}](https://github.com/{author}) | `{tag}` | {message} | `{today}` |"

    content = README_PATH.read_text(encoding="utf-8")
    pattern = re.compile(rf"({re.escape(START_MARKER)})(.*?)({re.escape(END_MARKER)})", re.DOTALL)
    match = pattern.search(content)
    if not match:
        raise RuntimeError("Guestbook markers not found in README.md")

    existing_lines = [
        ln.strip()
        for ln in match.group(2).splitlines()
        if ln.strip().startswith("| [@")
    ]
    rows = [new_row] + existing_lines[: MAX_ENTRIES - 1]
    table = "\n".join(
        [
            "| Visitor | Type | Note | Date |",
            "| :--- | :---: | :--- | :---: |",
            *rows,
        ]
    )
    updated = pattern.sub(rf"\1\n{table}\n\3", content, count=1)
    README_PATH.write_text(updated, encoding="utf-8")
    print(f"Added {tag} entry from @{author}")


if __name__ == "__main__":
    main()
