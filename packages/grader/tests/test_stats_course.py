# packages/grader/tests/test_stats_course.py
"""Statistics course: topics hold python problems (plus lesson + quizzes); other problem types are refused."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

from grader.loader import course_problem_types, layout_errors
from grader.spec import TopicSpec


def test_course_problem_types() -> None:
    assert course_problem_types("stats") == {"python"}
    assert course_problem_types("sql") == {"sql"}
    assert TopicSpec(slug="stats-demo", title="Demo", order=401, course="stats").course == "stats"


def _stats_topic(root: Path) -> Path:
    topic = root / "problems" / "stats-demo"
    topic.mkdir(parents=True)
    (topic / "topic.yaml").write_text("slug: stats-demo\ntitle: Demo\norder: 401\ncourse: stats\n", encoding="utf-8")
    return topic


def test_stats_topic_accepts_python_problem(tmp_path: Path, make_python_problem: Callable[..., Path]) -> None:
    topic = _stats_topic(tmp_path)
    make_python_problem("python-911-demo").rename(topic / "python-911-demo")
    assert layout_errors(tmp_path / "problems") == []


def test_stats_topic_refuses_sql_problem(tmp_path: Path) -> None:
    topic = _stats_topic(tmp_path)
    (topic / "sql-911-demo").mkdir()
    (topic / "sql-911-demo" / "problem.yaml").write_text("slug: sql-911-demo\n", encoding="utf-8")
    assert any("cannot live in a stats course topic" in e for e in layout_errors(tmp_path / "problems"))
