# scripts/authoring/theory_quiz_lib.py
"""Tiny helper to write bilingual quizzes (multiple choice + drag-and-drop ordering) for lesson topics.

Each question is a tuple:
    (prompt, prompt_vi, options, options_vi | None, answer_index, explanation, explanation_vi)
options_vi=None means the options are identical in both languages (terms, numbers).
"""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2] / "problems"


def order(prompt: str, prompt_vi: str, items: list[str], explanation: str, explanation_vi: str,
          code: bool = False, items_vi: list[str] | None = None) -> dict:
    """A drag-and-drop ordering question; `items` are given in the CORRECT order (the API shuffles them).
    With code=True the items are code lines indented by 4 spaces per level (Parsons problem)."""
    q = {"kind": "order", "prompt": prompt, "prompt_vi": prompt_vi, "items": items, "code": code,
         "explanation": explanation, "explanation_vi": explanation_vi}
    if items_vi:
        q["items_vi"] = items_vi
    return q


def write_quiz(topic: str, n: int, title: str, title_vi: str, questions: list, root: Path | None = None) -> None:
    slug = f"{topic}-quiz-{n}"
    out = []
    for i, q in enumerate(questions, 1):
        if isinstance(q, dict):  # order question
            assert q["kind"] == "order" and len(q["items"]) >= 3, (slug, i)
            out.append(q)
            continue
        p, pv, opts, opts_vi, ans, ex, exv = q
        opts_vi = opts_vi or opts
        assert len(opts) == len(opts_vi) >= 2, (slug, i)
        assert 0 <= ans < len(opts), (slug, i)
        out.append(
            {
                "prompt": p,
                "prompt_vi": pv,
                "options": opts,
                "options_vi": opts_vi,
                "answer": ans,
                "explanation": ex,
                "explanation_vi": exv,
            }
        )
    path = (root or ROOT) / topic / "quizzes" / f"{slug}.yaml"
    path.parent.mkdir(parents=True, exist_ok=True)
    body = yaml.safe_dump(
        {"slug": slug, "title": title, "title_vi": title_vi, "questions": out},
        allow_unicode=True,
        sort_keys=False,
        width=200,
    )
    path.write_text(f"# problems/{topic}/quizzes/{slug}.yaml\n" + body, encoding="utf-8")
