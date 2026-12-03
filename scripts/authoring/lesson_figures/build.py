# scripts/authoring/lesson_figures/build.py
"""Write lesson illustrations and link them from the lessons.

    python scripts/authoring/lesson_figures/build.py --root .

SVGs go to apps/web/public/lessons/<topic>/<name>.svg (served by Next.js as /lessons/...). Each figure is
inserted once into problems/<topic>/lesson.md and lesson.vi.md, after the first paragraph of the section
whose heading starts with the given prefix. Re-running only rewrites the SVG files.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figs_pandas import FIGURES as PANDAS  # noqa: E402
from figs_stats import FIGURES as STATS  # noqa: E402

FIGURES = {**PANDAS, **STATS}


def insert(md: str, prefix: str, image: str) -> str:
    if image.split("](")[1] in md:
        return md  # already linked
    lines = md.split("\n")
    idx = next(i for i, ln in enumerate(lines) if ln.startswith(prefix))
    j = idx + 1
    while j < len(lines) and lines[j].strip() == "":
        j += 1
    while j < len(lines) and lines[j].strip() != "" and not lines[j].startswith("```"):
        j += 1  # end of the first paragraph (stop before a code block)
    lines[j:j] = ["", image] if lines[j - 1].strip() else [image, ""]
    out = "\n".join(lines)
    while f"{image}\n\n\n" in out:
        out = out.replace(f"{image}\n\n\n", f"{image}\n\n")
    return out.replace(f"{image}\n```", f"{image}\n\n```").replace(f"{image}\n|", f"{image}\n\n|")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path("."))
    args = ap.parse_args(argv)
    for topic, figs in FIGURES.items():
        out = args.root / "apps/web/public/lessons" / topic
        out.mkdir(parents=True, exist_ok=True)
        for lang, alt_i in (("lesson.md", 0), ("lesson.vi.md", 1)):
            p = args.root / "problems" / topic / lang
            md = p.read_text(encoding="utf-8")
            for name, fn, prefix, alt_en, alt_vi in figs:
                (out / f"{name}.svg").write_text(fn(), encoding="utf-8")
                alt = (alt_en, alt_vi)[alt_i]
                md = insert(md, prefix, f"![{alt}](/lessons/{topic}/{name}.svg)")
            p.write_text(md, encoding="utf-8")
        print(f"{topic}: {len(figs)} figures")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
