# packages/grader/grader/testcases.py
"""Learner-facing description of each test case, built from the statement + the author's wrong solutions.

Every test gets (decision 2026-11-17):
  - one **rule** of the statement ("## Requirements" / "## Yêu cầu" bullets), a different one per test
    when the statement has enough bullets: every test checks every rule, the card names the one in focus;
  - the **traps** (author bug notes of wrong solutions) assigned to it. Each wrong solution is assigned
    to exactly one test that really catches it, spreading them so that test cases differ.
Nothing comes from the test data: safe for hidden tests.

Hidden tests (decision 2026-11-18: Test 1-3 public, then a hidden check) get a fixed rule: same
requirements on private data, which catches answers hard-coded from the public expected outputs.
Traps go to public tests whenever one of them catches the wrong solution.

Explicit focus (problem.yaml `tests[].focus` / `tests[].traps`, used by Excel problems): the test gets
exactly that Requirements bullet and those traps; automatic assignment only fills the other tests.

Output: [{"test_id", "hidden", "checks": [{"kind": "rule" | "trap", "en", "vi"}]}] in yaml order.
"""

from __future__ import annotations

import re
from collections.abc import Sequence
from typing import Any

_HEADINGS = {"en": "## Requirements", "vi": "## Yêu cầu"}
_NOTES = {"en": "## Notes", "vi": "## Ghi chú"}
AI_DRAFT = "ai_draft"  # wrong_solutions stem equal to the starter code
MIN_RULES = 3  # one per test case when possible: add the Notes bullets when Requirements are fewer
HIDDEN_RULE = {
    "en": "Hidden check: the same requirements on new, private data. It catches answers hard-coded "
    "from the expected output of Test cases 1-3, so your code must compute the result.",
    "vi": "Kiểm tra ẩn: cùng các yêu cầu trên một bộ dữ liệu mới, được giữ kín. Test này bắt các bài "
    "chép cứng (hardcode) kết quả từ expected output của Test case 1-3, nên code phải thật sự tính ra kết quả.",
}


def statement_rules(statement_md: str, lang: str = "en") -> list[str]:
    """Requirements bullets, completed with the Notes bullets when there are fewer than MIN_RULES."""
    rules = requirement_bullets(statement_md, lang)
    if len(rules) < MIN_RULES:
        rules += requirement_bullets(statement_md, lang, heading=_NOTES[lang])
    return rules


def requirement_bullets(statement_md: str, lang: str = "en", heading: str | None = None) -> list[str]:
    """Top-level bullets / numbered items of the Requirements section, markdown kept, '- ' removed."""
    head = heading or _HEADINGS[lang]
    if head not in statement_md:
        return []
    section = statement_md.split(head, 1)[1]
    section = re.split(r"\n## ", section, maxsplit=1)[0]
    bullets: list[str] = []
    for line in section.splitlines():
        m = re.match(r"^(?:[-*]|\d+\.)\s+(.*\S)", line)
        if m:
            bullets.append(m.group(1))
        elif bullets and line.startswith("  ") and line.strip():
            bullets[-1] += " " + line.strip()  # continuation of the previous bullet
    return bullets


def _words(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9_]{3,}", text.lower())}


def _pick_rule(rules: Sequence[str], traps: Sequence[str], used: set[int]) -> int:
    """The statement bullet closest to this test's traps (word overlap), preferring unused ones and
    rules about logic over the plain "Return these columns" bullet."""
    trap_words = set().union(*(_words(x) for x in traps)) if traps else set()

    def score(j: int) -> tuple[int, float, int]:
        plain = rules[j].lower().startswith(("return ", "show ", "output "))
        return (0 if j in used else 1, len(_words(rules[j]) & trap_words) - (0.5 if plain else 0), -j)

    return max(range(len(rules)), key=score)


def plan_test_cases(
    tests: Sequence[dict[str, Any]],
    notes: dict[str, tuple[str, str]],
    rules_en: Sequence[str],
    rules_vi: Sequence[str],
    focus: Sequence[tuple[int | None, Sequence[str]]] | None = None,
) -> list[dict[str, Any]]:
    """tests: compute_test_checks output; notes: {wrong name: (bug_en, bug_vi)} (names without a note are ignored).

    focus: per test (same order), (1-based Requirements bullet or None, trap names) declared by the author.
    """
    # The draft of an "AI for Data Analyst" exercise is what the learner has to repair: naming its bug gives the answer.
    notes = {name: note for name, note in notes.items() if name != AI_DRAFT}
    n = len(tests)
    focus = list(focus) if focus is not None else [(None, ())] * n
    explicit = [f[0] is not None or bool(f[1]) for f in focus]
    assigned: list[list[str]] = [[n_ for n_ in focus[i][1] if n_ in notes] for i in range(n)]
    taken = {name for names in assigned for name in names}
    catching = {
        name: [i for i, t in enumerate(tests) if name in t["catches"] and not explicit[i]]
        for name in notes
        if name not in taken
    }
    # Most specific traps first (caught by fewer tests), each to the catching test with the fewest traps.
    for name in sorted(catching, key=lambda k: (len(catching[k]) or 99, k)):
        where = catching[name]
        if not where:
            continue
        public = [i for i in where if not tests[i]["hidden"]]
        best = min(public or where, key=lambda i: (len(assigned[i]), i))
        assigned[best].append(name)

    out = []
    used: set[int] = {f[0] - 1 for f in focus if f[0] is not None}
    for i, t in enumerate(tests):
        checks: list[dict[str, str]] = []
        j0 = focus[i][0]
        if j0 is not None and j0 - 1 < len(rules_en):
            vi = rules_vi[j0 - 1] if j0 - 1 < len(rules_vi) else ""
            checks.append({"kind": "rule", "en": rules_en[j0 - 1], "vi": vi})
        elif t["hidden"]:
            checks.append({"kind": "rule", **HIDDEN_RULE})
        elif rules_en:
            j = _pick_rule(rules_en, [notes[name][0] for name in assigned[i]], used)
            used.add(j)
            vi = rules_vi[j] if j < len(rules_vi) else ""
            checks.append({"kind": "rule", "en": rules_en[j], "vi": vi})
        for name in assigned[i]:
            en, vi = notes[name]
            checks.append({"kind": "trap", "en": en, "vi": vi})
        out.append({"test_id": t["test_id"], "hidden": t["hidden"], "checks": checks})
    return out
