"""Count the words of a Markdown draft the brief's way, per section.

Usage:
  python3 output/tools/wordcount.py draft/<file>.md [--start "Introduction"] [--end "References"]
                                    [--exclude "Abbreviations,Glossary,Table of Contents,Appendix"]
                                    [--no-tables] [--no-captions]

What it counts (the usual rule; change the flags if the brief differs):
  * headings and prose, at any heading level (#, ##, ###; reports with "# Task 1"-style headings work too);
  * table cells (pipe tables), table captions ("Table: ..." or "**Table 1: ...**") and table notes ("*Note:* ...");
  * figure captions written as Markdown images: ![Figure 1: caption](file.png).
What it never counts: HTML comments (<!-- ... -->), banners such as "**DRAFT v3 ... NOT FOR SUBMISSION**",
  table separator rows, and any section whose heading starts with an --exclude entry (case-insensitive).
--start and --end match a heading by its text (case-insensitive prefix); counting runs from --start up to, not
including, --end. Without --start, counting begins at the first heading. Word usually reads 1-3 words higher.
"""
import argparse
import re
import sys


def words(s: str) -> int:
    s = s.replace("|", " ").replace("**", "").replace("*", " ")
    return len([x for x in re.split(r"\s+", s) if x and not re.fullmatch(r"[-:–—]+", x)])


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--start", default=None)
    ap.add_argument("--end", default="References")
    ap.add_argument("--exclude", default="Abbreviations,Glossary,Table of Contents,Contents,Appendix,References")
    ap.add_argument("--no-tables", action="store_true", help="the brief excludes table cells")
    ap.add_argument("--no-captions", action="store_true", help="the brief excludes captions and notes")
    a = ap.parse_args()

    text = open(a.file, encoding="utf-8").read()
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    excl = [e.strip().lower() for e in a.exclude.split(",") if e.strip()]
    on = a.start is None
    skip = False
    sec = "(before first heading)"
    counts: dict[str, dict[str, int]] = {}

    def bucket(name):
        return counts.setdefault(name, {"prose": 0, "tables": 0, "captions": 0})

    for line in text.split("\n"):
        s = line.strip()
        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            h = m.group(2).strip()
            hl = h.lower()
            if a.start and hl.startswith(a.start.lower()):
                on = True
            if a.end and hl.startswith(a.end.lower()):
                on = False
            skip = any(hl.startswith(e) for e in excl)
            if on and not skip:
                sec = h
                bucket(sec)["prose"] += words(h)
            continue
        if not on or skip or not s:
            continue
        if re.match(r"^\*\*DRAFT v\d+", s):
            continue
        if s.startswith("|"):
            if re.fullmatch(r"[|\-: ]+", s) or a.no_tables:
                continue
            bucket(sec)["tables"] += words(s)
        elif s.startswith("!["):
            cap = re.match(r"!\[([^\]]*)\]", s)
            if cap and not a.no_captions:
                bucket(sec)["captions"] += words(cap.group(1))
        elif re.match(r"^(Table:\s|\*\*(Appendix )?(Table|Figure) )", s) or re.match(r"^\*(Note|Source)s?:?\*", s):
            if not a.no_captions:
                bucket(sec)["captions"] += words(re.sub(r"^Table:\s*", "", s))
        else:
            bucket(sec)["prose"] += words(s)

    total = {"prose": 0, "tables": 0, "captions": 0}
    for name, v in counts.items():
        print(f"{sum(v.values()):6d}  {name[:60]:60s}  prose {v['prose']}, tables {v['tables']}, captions/notes {v['captions']}")
        for k in total:
            total[k] += v[k]
    print(f"{sum(total.values()):6d}  TOTAL  prose {total['prose']}, tables {total['tables']}, captions/notes {total['captions']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
