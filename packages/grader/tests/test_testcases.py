# packages/grader/tests/test_testcases.py
"""grader.testcases: each test case gets a different rule + its own traps, never test data."""

from __future__ import annotations

from grader.testcases import plan_test_cases, requirement_bullets

STATEMENT = """# T

## Requirements

- Keep `category == 'Espresso'`.
- `price < 4.50` (4.50 is **not** included).
  Second line of the same bullet.
- Return `item_id`, `price`.

## Output
"""


def test_requirement_bullets() -> None:
    assert requirement_bullets(STATEMENT) == [
        "Keep `category == 'Espresso'`.",
        "`price < 4.50` (4.50 is **not** included). Second line of the same bullet.",
        "Return `item_id`, `price`.",
    ]
    assert requirement_bullets(STATEMENT, "vi") == []
    assert requirement_bullets("## Yêu cầu\n\n1. Lọc\n2. Sắp xếp\n", "vi") == ["Lọc", "Sắp xếp"]


def test_plan_spreads_traps_and_rules() -> None:
    tests = [
        {"test_id": "visible", "hidden": False, "catches": ["a", "b", "c"]},
        {"test_id": "sample_2", "hidden": False, "catches": ["a", "b", "c"]},
        {"test_id": "sample_3", "hidden": False, "catches": ["b"]},
    ]
    notes = {"a": ("A en", "A vi"), "b": ("B en", "B vi"), "c": ("C en", "C vi")}
    plan = plan_test_cases(tests, notes, ["r1", "r2", "r3"], ["q1", "q2", "q3"])
    traps = [[c["en"] for c in p["checks"] if c["kind"] == "trap"] for p in plan]
    rules = [[c["en"] for c in p["checks"] if c["kind"] == "rule"] for p in plan]
    assert sorted(r[0] for r in rules) == ["r1", "r2", "r3"]  # a different rule per test
    assert traps == [["A en"], ["C en"], ["B en"]]  # every trap once, on a test that catches it
    assert all(len({tuple(map(str, p["checks"])) for p in plan}) == 3 for _ in [0])


def test_plan_ignores_traps_nobody_catches_and_unnoted() -> None:
    tests = [{"test_id": "visible", "hidden": False, "catches": ["x"]}]
    plan = plan_test_cases(tests, {"y": ("Y", "Y vi")}, [], [])
    assert plan == [{"test_id": "visible", "hidden": False, "checks": []}]


def test_rule_follows_the_trap() -> None:
    tests = [
        {"test_id": "visible", "hidden": False, "catches": ["size"]},
        {"test_id": "sample_2", "hidden": False, "catches": ["tea"]},
    ]
    notes = {"size": ("Forgets the size filter", "Quên lọc cỡ"), "tea": ("Keeps only Tea, forgets Cold Brew", "Chỉ giữ Tea")}
    rules = ["Return `item_id`, `price`.", "`category` is `'Tea'` or `'Cold Brew'`.", "`size == 'Large'`."]
    plan = plan_test_cases(tests, notes, rules, ["vi0", "vi1", "vi2"])
    assert plan[0]["checks"][0] == {"kind": "rule", "en": rules[2], "vi": "vi2"}
    assert plan[1]["checks"][0] == {"kind": "rule", "en": rules[1], "vi": "vi1"}


def test_statement_rules_adds_notes_when_few_requirements() -> None:
    from grader.testcases import statement_rules

    md = "## Requirements\n\n- A\n- B\n\n## Notes\n\n- Ties: keep both.\n\n## Output\n"
    assert statement_rules(md) == ["A", "B", "Ties: keep both."]


def test_hidden_check_gets_the_hardcode_rule_and_no_traps_when_a_public_test_catches() -> None:
    from grader.testcases import HIDDEN_RULE

    tests = [
        {"test_id": "visible", "hidden": False, "catches": ["a"]},
        {"test_id": "sample_2", "hidden": False, "catches": ["b"]},
        {"test_id": "hidden_1", "hidden": True, "catches": ["a", "b", "c"]},
    ]
    notes = {"a": ("A", "A vi"), "b": ("B", "B vi"), "c": ("C", "C vi")}
    plan = plan_test_cases(tests, notes, ["r1", "r2"], ["q1", "q2"])
    assert plan[2]["checks"][0] == {"kind": "rule", **HIDDEN_RULE}
    # a and b are caught by public tests, so the hidden check only keeps c (nobody else catches it)
    assert [c["en"] for c in plan[2]["checks"] if c["kind"] == "trap"] == ["C"]


def test_explicit_focus_gives_one_rule_and_its_traps_per_test() -> None:
    tests = [
        {"test_id": "visible", "hidden": False, "catches": ["a", "b", "c"]},
        {"test_id": "sample_2", "hidden": False, "catches": ["a", "b", "c"]},
        {"test_id": "sample_3", "hidden": False, "catches": ["a", "c"]},
    ]
    notes = {"a": ("A en", "A vi"), "b": ("B en", "B vi"), "c": ("C en", "C vi")}
    out = plan_test_cases(tests, notes, ["r1", "r2", "r3"], ["v1", "v2", "v3"], [(3, ["c"]), (1, ["a"]), (2, ["b"])])
    got = [[(c["kind"], c["en"]) for c in t["checks"]] for t in out]
    assert got == [
        [("rule", "r3"), ("trap", "C en")],
        [("rule", "r1"), ("trap", "A en")],
        [("rule", "r2"), ("trap", "B en")],
    ]
    assert out[1]["checks"][0]["vi"] == "v1"


def test_explicit_focus_on_some_tests_only() -> None:
    tests = [
        {"test_id": "visible", "hidden": False, "catches": ["a", "b"]},
        {"test_id": "sample_2", "hidden": False, "catches": ["a", "b"]},
    ]
    notes = {"a": ("A", "A"), "b": ("B", "B")}
    out = plan_test_cases(tests, notes, ["r1", "r2"], ["v1", "v2"], [(2, ["a"]), (None, [])])
    assert [c["en"] for c in out[0]["checks"]] == ["r2", "A"]
    assert [c["en"] for c in out[1]["checks"]] == ["r1", "B"]  # the free test gets the remaining rule and trap
