# packages/grader/tests/test_foundations.py
"""Theory-only course (Data Foundations): topics hold lesson + quizzes, never problems."""

from __future__ import annotations

from pathlib import Path

from grader.loader import discover_topics, layout_errors
from grader.spec import TopicSpec

QUIZ = """slug: fnd-demo-quiz
title: Demo
questions:
  - prompt: "Data or insight?"
    options: [data, insight]
    answer: 1
    explanation: An insight explains what the numbers mean.
"""


def _topic(root: Path, *, lesson: bool = True, quiz: bool = True, problem: bool = False) -> Path:
    topic = root / "fnd-demo"
    topic.mkdir(parents=True)
    (topic / "topic.yaml").write_text(
        "slug: fnd-demo\ntitle: Demo\norder: 301\ncourse: foundations\n", encoding="utf-8"
    )
    if lesson:
        (topic / "lesson.md").write_text("# Lesson\n", encoding="utf-8")
    if quiz:
        (topic / "quizzes").mkdir()
        (topic / "quizzes" / "fnd-demo-quiz.yaml").write_text(QUIZ, encoding="utf-8")
    if problem:
        (topic / "sql-901-demo").mkdir()
        (topic / "sql-901-demo" / "problem.yaml").write_text("slug: sql-901-demo\n", encoding="utf-8")
    return topic


def test_course_accepts_foundations() -> None:
    assert TopicSpec(slug="fnd-demo", title="Demo", order=301, course="foundations").course == "foundations"


def test_theory_only_topic_without_problems_is_valid(tmp_path: Path) -> None:
    _topic(tmp_path)
    assert layout_errors(tmp_path) == []
    [topic] = discover_topics(tmp_path)
    assert topic.spec.course == "foundations" and topic.problem_dirs == ()


def test_theory_only_topic_needs_lesson_and_quiz(tmp_path: Path) -> None:
    _topic(tmp_path, lesson=False, quiz=False)
    errors = layout_errors(tmp_path)
    assert any("needs lesson.md" in e for e in errors)
    assert any("needs at least one quiz" in e for e in errors)
    assert not any("has no problems yet" in e for e in errors)


def test_theory_only_topic_rejects_problems(tmp_path: Path) -> None:
    _topic(tmp_path, problem=True)
    assert any("theory-only" in e for e in layout_errors(tmp_path))


def test_problem_topic_still_needs_problems(tmp_path: Path) -> None:
    topic = tmp_path / "xl-demo"
    topic.mkdir()
    (topic / "topic.yaml").write_text("slug: xl-demo\ntitle: Demo\norder: 1\ncourse: excel\n", encoding="utf-8")
    assert any("has no problems yet" in e for e in layout_errors(tmp_path))


def test_viz_and_ct_are_theory_only(tmp_path: Path) -> None:
    from grader.loader import THEORY_ONLY_COURSES

    assert {"viz", "ct"} <= THEORY_ONLY_COURSES
    topic = tmp_path / "viz-demo"
    (topic / "quizzes").mkdir(parents=True)
    (topic / "topic.yaml").write_text("slug: viz-demo\ntitle: Demo\norder: 501\ncourse: viz\n", encoding="utf-8")
    (topic / "lesson.md").write_text("# Lesson\n", encoding="utf-8")
    (topic / "quizzes" / "fnd-demo-quiz.yaml").write_text(QUIZ, encoding="utf-8")
    assert layout_errors(tmp_path) == []
