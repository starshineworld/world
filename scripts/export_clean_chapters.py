#!/usr/bin/env python3
"""Экспорт чистых глав «Смотрителя» для вставки на Author.Today: без YAML-шапки и авторских HTML-комментариев."""
import re
import sys
from pathlib import Path

DRAFTS = Path("stories/smotritel/drafts")
OUT = Path("stories/smotritel/publish")

CHAPTERS = [
    "ch01.md", "ch02-v6.md", "ch03-v1.md", "ch04-v2.md", "ch05-v2.md",
    "ch06-v1.md", "ch07-v1.md", "ch08-v1.md", "ch09-v7.md", "ch10-v8.md",
    "ch11-v6.md", "ch12-v2.md", "ch13-v2.md", "ch14-v3.md", "ch15-v1.md",
]

# финальные читательские заголовки (как в smotritel-polny-tekst.md) —
# черновики несут рабочие пометки («рабочее «Один»», «(вес)» и т.п.)
TITLES = [
    "Холодный старт", "Половодье", "Открытие осады", "Память",
    "Околосмертный быт", "Леденец", "Одно ушко", "Воздух",
    "Чужой окислитель", "Похмелье", "Тварь у порога", "Бакен гаснет",
    "Тот час", "По гаснущему", "Целый",
]

HEADING_RE = re.compile(r"\A#[^\n]*\n")

COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
BLANKRUN_RE = re.compile(r"\n{3,}")


def strip_frontmatter(text: str) -> str:
    if not text.startswith("---\n"):
        return text
    end = text.find("\n---\n", 4)
    if end == -1:
        return text
    return text[end + 5:]


def clean(text: str) -> str:
    text = strip_frontmatter(text)
    text = COMMENT_RE.sub("", text)
    text = BLANKRUN_RE.sub("\n\n", text)
    text = text.strip()
    # a trailing "---" that only separated prose from a now-removed
    # author end-notes comment is not a real scene break — drop it
    text = re.sub(r"\n+---$", "", text).strip()
    return text + "\n"


POLNY_TEKST = Path("stories/smotritel/smotritel-polny-tekst.md")
POLNY_TEKST_HEADER = """---
work: книга «Смотритель» (эпик #86)
status: CANON-READY (Этап6 whole-book ROAST закрыт, PR #142 вмержен в main)
updated: 2026-12-02
---

# Смотритель

Собранный полный текст книги — 15 глав, финальные версии после полного двухъярусного ROAST-цикла
(Этапы 0-2 точечных правок + Этап6 whole-book PANEL-GATE). Служебные frontmatter-блоки и авторские
ремарки отдельных глав здесь не повторяются (см. исходники в `drafts/` при необходимости; чистые
главы без шапок — в `publish/`).

## Содержание

"""


def build_polny_tekst(chapters: list[str]) -> str:
    toc = "\n".join(
        f"{i}. [{TITLES[i - 1]}](#глава-{i}-{slugify(TITLES[i - 1])})"
        for i in range(1, len(chapters) + 1)
    )
    bodies = []
    for i, cleaned in enumerate(chapters, start=1):
        h2 = cleaned.replace("# Глава", "## Глава", 1)
        bodies.append(h2)
    return POLNY_TEKST_HEADER + toc + "\n\n---\n\n" + "\n\n---\n\n".join(bodies) + "\n"


def slugify(title: str) -> str:
    return title.lower().replace(" ", "-").replace("«", "").replace("»", "")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    cleaned_chapters = []
    for i, fname in enumerate(CHAPTERS, start=1):
        src = DRAFTS / fname
        text = src.read_text(encoding="utf-8")
        cleaned = clean(text)
        heading = f"# Глава {i}. {TITLES[i - 1]}\n"
        if not HEADING_RE.match(cleaned):
            print(f"WARN: {fname} does not start with a heading", file=sys.stderr)
        cleaned = HEADING_RE.sub(heading, cleaned, count=1)
        if "<!--" in cleaned or "-->" in cleaned:
            print(f"WARN: leftover comment marker in {fname}", file=sys.stderr)
        if re.search(r"^(voice|mechanic|continuity-note|work|part|title|draft|updated|passes|status):", cleaned, re.MULTILINE):
            print(f"WARN: leftover frontmatter-like key in {fname}", file=sys.stderr)
        dst = OUT / f"ch{i:02d}.md"
        dst.write_text(cleaned, encoding="utf-8")
        cleaned_chapters.append(cleaned)
        print(f"{fname} -> {dst.name} ({len(cleaned)} chars)")

    POLNY_TEKST.write_text(build_polny_tekst(cleaned_chapters), encoding="utf-8")
    print(f"rebuilt {POLNY_TEKST}")


if __name__ == "__main__":
    main()
