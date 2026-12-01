#!/usr/bin/env python3
"""Patch text changes into a .docx the author has edited by hand, instead of rebuilding it.

Use this once the author has edited the built Word file (table of contents, manual layout, their own wording):
rebuilding would throw those edits away. The changes come from two versions of the Markdown
report (for example draft/<A>_draft_v7.md and draft/<A>_draft_v8.md).

Usage:
  python3 output/tools/patch_docx_md.py --docx output/edited.docx --old draft/<A>_draft_v7.md --new draft/<A>_draft_v8.md \
      --out output/<A>_report_v8.docx [--dry-run]

Use this one when the report is built from Markdown (for example with pandoc). If it was built with build_docx.js from
report_content.json, use patch_docx.py instead.

How it works:
  * Both Markdown files are reduced to plain paragraphs (comments, banners, Markdown marks and image lines removed).
  * Changed paragraphs are paired with difflib. For each pair, the .docx paragraph whose text equals the OLD
    paragraph exactly is rewritten with the NEW text, keeping that paragraph's style and its first run's formatting.
  * Anything it cannot place (a paragraph the author already reworded, a new or deleted paragraph, table cells,
    headings with changed numbering) is listed for a targeted manual edit. Nothing is guessed.
Italic or bold inside a patched paragraph is reduced to the first run's formatting: check those paragraphs in Word.
"""
from __future__ import annotations

import argparse
import difflib
import re
import sys
from pathlib import Path

from docx import Document



def strip_comments(text: str) -> str:
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def md_paragraphs(path: str) -> list[str]:
    text = strip_comments(Path(path).read_text(encoding="utf-8"))
    out = []
    for block in re.split(r"\n\s*\n", text):
        b = block.strip()
        if not b or b.startswith("![") or b.startswith("|") or re.match(r"^\*\*DRAFT v\d+", b):
            continue
        b = re.sub(r"^#{1,6}\s+", "", b)          # heading marks
        b = re.sub(r"^Table:\s*", "", b)           # pandoc table caption
        b = re.sub(r"\*\*|__|\*|_(?=\w)|(?<=\w)_", "", b)  # emphasis marks
        b = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", b)     # links
        b = re.sub(r"\s+", " ", b).strip()
        if b:
            out.append(b)
    return out


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--docx", required=True)
    ap.add_argument("--old", required=True)
    ap.add_argument("--new", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    old, new = md_paragraphs(a.old), md_paragraphs(a.new)
    doc = Document(a.docx)
    index: dict[str, list] = {}
    for p in doc.paragraphs:
        index.setdefault(norm(p.text), []).append(p)

    done, manual = [], []
    sm = difflib.SequenceMatcher(a=old, b=new, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        if op == "replace" and (i2 - i1) == (j2 - j1):
            for o, n in zip(old[i1:i2], new[j1:j2]):
                hits = index.get(norm(o), [])
                if len(hits) != 1:
                    manual.append(("not found" if not hits else f"{len(hits)} matches", o, n))
                    continue
                p = hits[0]
                if not a.dry_run:
                    runs = p.runs
                    if runs:
                        runs[0].text = n
                        for r in runs[1:]:
                            r._r.getparent().remove(r._r)
                    else:
                        p.add_run(n)
                done.append((o, n))
        else:
            for o in old[i1:i2]:
                manual.append(("deleted or merged in new version", o, ""))
            for n in new[j1:j2]:
                manual.append(("new or split paragraph", "", n))

    print(f"Patched {len(done)} paragraph(s){' (dry run)' if a.dry_run else ''}.")
    for o, n in done:
        print(f"  OLD: {o[:90]}\n  NEW: {n[:90]}")
    if manual:
        print(f"\n{len(manual)} change(s) need a manual edit in Word:")
        for why, o, n in manual:
            print(f"  [{why}]\n    old: {o[:110]}\n    new: {n[:110]}")
    print("Tables are not patched: compare them by hand.")
    if not a.dry_run:
        doc.save(a.out)
        print(f"wrote {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
