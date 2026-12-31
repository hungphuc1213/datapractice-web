# scripts/authoring/lesson_figures/build.py
"""Write lesson illustrations and link them from the lessons.

    python scripts/authoring/lesson_figures/build.py --root .

SVGs go to apps/web/public/lessons/<topic>/<name>.svg (served by Next.js as /lessons/...). Each figure is
inserted once into problems/<topic>/lesson.md and lesson.vi.md, after the first paragraph of the section
whose heading starts with the given prefix: one string for both languages ("## 4. "), or a pair (en, vi) when the
headings differ ("## Part A", "## Phần A"). Re-running only rewrites the SVG files.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figs_ai import FIGURES as AI  # noqa: E402
from figs_domain import FIGURES as DOMAIN  # noqa: E402
from figs_domain import write_exhibits  # noqa: E402
from figs_domain2 import EXHIBITS_2  # noqa: E402
from figs_domain2 import FIGURES as DOMAIN2  # noqa: E402
from figs_domain3 import EXHIBITS_3  # noqa: E402
from figs_domain3 import FIGURES as DOMAIN3  # noqa: E402
from figs_excel import FIGURES as EXCEL  # noqa: E402
from figs_git import FIGURES as GIT  # noqa: E402
from figs_pandas import FIGURES as PANDAS  # noqa: E402
from figs_pbii import FIGURES as PBII  # noqa: E402
from figs_pbii import LABELS as LABELS_PBII  # noqa: E402
from figs_py import FIGURES as PY  # noqa: E402
from figs_sql import FIGURES as SQL  # noqa: E402
from figs_stats import FIGURES as STATS  # noqa: E402
from figs_theory import FIGURES as THEORY  # noqa: E402
from labels_vi import VI as LABELS_VI  # noqa: E402
from svg import LANG, MISSING, VI  # noqa: E402

# Every course with theory lessons (2026-12-03: SQL, Excel, Python Beginner / Intermediate, Git and the theory
# courses joined Statistics and Python for Data Analysis).
FIGURES = {**PANDAS, **STATS, **SQL, **EXCEL, **PY, **GIT, **THEORY, **AI, **DOMAIN, **DOMAIN2, **DOMAIN3, **PBII}


# Courses whose figures also exist in Vietnamese (<name>.vi.svg, labels from labels_vi.py).
BILINGUAL = {**AI, **DOMAIN, **DOMAIN2, **DOMAIN3, **PBII}
VI.update(LABELS_VI)
VI.update(LABELS_PBII)


def insert(md: str, prefix: str, image: str) -> str:
    if image.split("](")[1] in md:
        return md  # already linked
    lines = md.split("\n")
    idx = next((i for i, ln in enumerate(lines) if ln.startswith(prefix)), None)
    if idx is None:
        raise SystemExit(f"heading starting with {prefix!r} not found for {image}")
    j = idx + 1
    while j < len(lines) and lines[j].strip() == "":
        j += 1
    while j < len(lines) and lines[j].strip() != "" and not lines[j].startswith(("```", "#")):
        j += 1  # end of the first paragraph (stop before a code block or a sub-heading)
    lines[j:j] = ["", image] if lines[j - 1].strip() else [image, ""]
    out = "\n".join(lines)
    while f"{image}\n\n\n" in out:
        out = out.replace(f"{image}\n\n\n", f"{image}\n\n")
    return out.replace(f"{image}\n```", f"{image}\n\n```").replace(f"{image}\n|", f"{image}\n\n|")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--missing", action="store_true", help="list the labels without a Vietnamese translation")
    ap.add_argument("--only", default="", help="topic prefixes, comma separated")
    args = ap.parse_args(argv)
    only = tuple(x for x in args.only.split(",") if x)
    for topic, figs in FIGURES.items():
        if only and not topic.startswith(only):
            continue
        out = args.root / "apps/web/public/lessons" / topic
        out.mkdir(parents=True, exist_ok=True)
        for lang, alt_i in (("lesson.md", 0), ("lesson.vi.md", 1)):
            p = args.root / "problems" / topic / lang
            md = p.read_text(encoding="utf-8")
            for name, fn, prefix, alt_en, alt_vi in figs:
                vi = alt_i == 1 and topic in BILINGUAL
                LANG["code"] = "vi" if vi else "en"
                file = f"{name}.vi.svg" if vi else f"{name}.svg"
                (out / file).write_text(fn(), encoding="utf-8", newline="\n")
                LANG["code"] = "en"
                alt = (alt_en, alt_vi)[alt_i]
                pre = prefix if isinstance(prefix, str) else prefix[alt_i]
                md = insert(md, pre, f"![{alt}](/lessons/{topic}/{file})")
            p.write_text(md, encoding="utf-8", newline="\n")
        print(f"{topic}: {len(figs)} figures")
    write_exhibits(args.root)
    write_exhibits(args.root, EXHIBITS_2)
    write_exhibits(args.root, EXHIBITS_3)
    if args.missing:
        print("\n".join(sorted(MISSING)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
