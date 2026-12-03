# apps/api/tests/test_i18n_courses.py
"""Vietnamese content (Accept-Language / ?lang) with English fallback, and the course filter."""

from __future__ import annotations

from collections.abc import Iterator
from typing import Any

import psycopg
import pytest

from app.api.deps import get_lang
from app.core.config import libpq_url


@pytest.fixture
def db(database_url: str) -> Iterator[Any]:
    with psycopg.connect(libpq_url(database_url), autocommit=True) as conn:
        conn.execute("UPDATE topics SET title_vi = 'Nối bảng', description_vi = 'JOIN và UNION' WHERE slug = 'joins-and-unions'")
        conn.execute(
            "UPDATE problems SET title_vi = 'Doanh thu theo nhóm', statement_md_vi = '# Đề tiếng Việt', "
            "editorial_md_vi = 'Lời giải' , editorial_md = 'Solution' WHERE slug = 'sql-001-revenue'"
        )
        yield conn
        conn.execute("UPDATE topics SET title_vi = '', description_vi = '', course = 'sql'")
        conn.execute("UPDATE problems SET title_vi = '', statement_md_vi = '', editorial_md_vi = '', editorial_md = ''")


def test_lang_header_and_query() -> None:
    class Req:
        def __init__(self, q: dict[str, str], h: dict[str, str]) -> None:
            self.query_params, self.headers = q, h

    assert get_lang(Req({}, {"accept-language": "vi-VN,vi;q=0.9"})) == "vi"  # type: ignore[arg-type]
    assert get_lang(Req({"lang": "en"}, {"accept-language": "vi"})) == "en"  # type: ignore[arg-type]
    assert get_lang(Req({}, {})) == "en"  # type: ignore[arg-type]


def test_topics_and_problems_follow_language(client: Any, db: Any) -> None:
    vi = {"Accept-Language": "vi"}
    topics = {t["slug"]: t for t in client.get("/api/topics", headers=vi).json()}
    assert topics["joins-and-unions"]["title"] == "Nối bảng"
    assert topics["subqueries-and-ctes"]["title"] == "Subqueries & CTEs"  # no translation -> English
    en = {t["slug"]: t for t in client.get("/api/topics").json()}
    assert en["joins-and-unions"]["title"] == "Joins & Unions"

    detail = client.get("/api/problems/sql-001-revenue", headers=vi).json()
    assert detail["title"] == "Doanh thu theo nhóm" and detail["statement_md"] == "# Đề tiếng Việt"
    assert detail["topic"]["title"] == "Nối bảng" and detail["topic"]["course"] == "sql"
    assert client.get("/api/problems/sql-001-revenue?lang=en").json()["statement_md"] == "# sql-001-revenue"
    assert client.get("/api/problems/sql-001-revenue/editorial", headers=vi).json()["editorial_md"] == "Lời giải"
    listed = {p["slug"]: p["title"] for p in client.get("/api/problems", headers=vi).json()}
    assert listed["sql-001-revenue"] == "Doanh thu theo nhóm"


def test_course_filter(client: Any, db: Any) -> None:
    db.execute("UPDATE topics SET course = 'python' WHERE slug = 'subqueries-and-ctes'")
    sql = [t["slug"] for t in client.get("/api/topics?course=sql").json()]
    py = client.get("/api/topics?course=python").json()
    assert "subqueries-and-ctes" not in sql and [t["slug"] for t in py] == ["subqueries-and-ctes"]
    assert py[0]["course"] == "python"
    assert {p["topic_slug"] for p in client.get("/api/problems?course=python").json()} == {"subqueries-and-ctes"}


def test_foundations_topic_without_problems_is_listed_and_free(client: Any, db: Any) -> None:
    db.execute(
        "INSERT INTO topics (slug, title, description, ord, course, lesson_md) "
        "VALUES ('fnd-demo', 'Data & data-driven', '', 301, 'foundations', '# Lesson') ON CONFLICT DO NOTHING"
    )
    db.execute(
        "INSERT INTO topics (slug, title, description, ord, course) "
        "VALUES ('fnd-empty', 'No lesson yet', '', 302, 'foundations') ON CONFLICT DO NOTHING"
    )
    try:
        topics = client.get("/api/topics?course=foundations").json()
        assert [t["slug"] for t in topics] == ["fnd-demo"]  # no problems, but has a lesson
        assert topics[0]["problem_count"] == 0 and topics[0]["access"] == "free" and topics[0]["has_lesson"]
        assert "fnd-demo" not in [t["slug"] for t in client.get("/api/topics?course=sql").json()]
    finally:
        db.execute("DELETE FROM topics WHERE slug IN ('fnd-demo', 'fnd-empty')")


def test_stats_course_filter(client: Any, db: Any) -> None:
    db.execute("UPDATE topics SET course = 'stats' WHERE slug = 'subqueries-and-ctes'")
    stats = [t["slug"] for t in client.get("/api/topics?course=stats").json()]
    assert stats == ["subqueries-and-ctes"]
    assert client.get("/api/problems?course=stats").status_code == 200


def test_viz_and_ct_theory_topics_are_listed(client: Any, db: Any) -> None:
    db.execute(
        "INSERT INTO topics (slug, title, description, ord, course, lesson_md) VALUES "
        "('viz-demo', 'Viz', '', 501, 'viz', '# L'), ('ct-demo', 'CT', '', 601, 'ct', '# L') ON CONFLICT DO NOTHING"
    )
    try:
        assert [t["slug"] for t in client.get("/api/topics?course=viz").json()] == ["viz-demo"]
        assert [t["slug"] for t in client.get("/api/topics?course=ct").json()] == ["ct-demo"]
    finally:
        db.execute("DELETE FROM topics WHERE slug IN ('viz-demo', 'ct-demo')")


def test_new_courses_and_lesson_only_kpi_topic(client: Any, db: Any) -> None:
    db.execute(
        "INSERT INTO topics (slug, title, description, ord, course, lesson_md) VALUES "
        "('kpi-demo', 'KPI', '', 901, 'kpi', '# L'), ('pyb-demo', 'Py', '', 701, 'pyb', '# L') ON CONFLICT DO NOTHING"
    )
    try:
        assert [t["slug"] for t in client.get("/api/topics?course=kpi").json()] == ["kpi-demo"]
        # pyb topics need problems (no lesson-only topics in the python courses)
        assert client.get("/api/topics?course=pyb").json() == []
    finally:
        db.execute("DELETE FROM topics WHERE slug IN ('kpi-demo', 'pyb-demo')")


def test_checker_function_public_whitelist(client: Any, db: Any) -> None:
    import json

    fn = {"entry": "total", "args": {"orders": "records"}, "harness": "SECRET", "catch": ["ValueError"]}
    db.execute(
        "UPDATE problems SET checker_config = checker_config || jsonb_build_object('function', %s::jsonb) "
        "WHERE slug = 'sql-001-revenue'",
        (json.dumps(fn),),
    )
    try:
        r = client.get("/api/problems/sql-001-revenue")
        assert r.json()["checker_public"]["function"] == {"entry": "total", "args": {"orders": "records"}}
        assert "SECRET" not in r.text and "ValueError" not in r.text
    finally:
        db.execute("UPDATE problems SET checker_config = checker_config - 'function' WHERE slug = 'sql-001-revenue'")
