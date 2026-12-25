# apps/api/tests/test_catalog.py
from __future__ import annotations

from typing import Any


def test_topics_in_order_with_progress(client: Any) -> None:
    topics = client.get("/api/topics").json()
    assert [t["slug"] for t in topics] == ["joins-and-unions", "subqueries-and-ctes"]
    joins = topics[0]
    assert joins["title"] == "Joins & Unions"
    assert joins["problem_count"] == 3  # sql-003 is unpublished
    assert joins["solved_count"] == 1
    assert topics[1]["solved_count"] == 0


def test_topic_detail_lists_problems_with_status(client: Any) -> None:
    detail = client.get("/api/topics/joins-and-unions").json()
    assert [p["slug"] for p in detail["problems"]] == ["sql-001-revenue", "sql-002-anti-join", "sql-004-self-join"]
    status = {p["slug"]: p["status"] for p in detail["problems"]}
    assert status == {"sql-001-revenue": "solved", "sql-002-anti-join": "attempted", "sql-004-self-join": "todo"}
    assert detail["problems"][0]["best_score"] == 100.0


def test_topic_filters(client: Any) -> None:
    def slugs(query: str) -> list[str]:
        return [p["slug"] for p in client.get(f"/api/topics/joins-and-unions?{query}").json()["problems"]]

    assert slugs("difficulty=medium") == ["sql-004-self-join"]
    assert slugs("tag=left-join") == ["sql-002-anti-join"]
    assert slugs("status=todo") == ["sql-004-self-join"]
    assert client.get("/api/topics/joins-and-unions?difficulty=impossible").status_code == 422


def test_unknown_topic_404(client: Any) -> None:
    r = client.get("/api/topics/does-not-exist")
    assert r.status_code == 404
    assert r.json() == {"detail": "Topic not found", "code": "not_found"}


def test_problem_list_filters(client: Any) -> None:
    def slugs(query: str = "") -> list[str]:
        return [p["slug"] for p in client.get(f"/api/problems?{query}").json()]

    assert slugs() == ["sql-001-revenue", "sql-002-anti-join", "sql-004-self-join", "sql-008-subquery"]
    assert slugs("topic=subqueries-and-ctes") == ["sql-008-subquery"]
    assert slugs("q=SELF") == ["sql-004-self-join"]
    assert slugs("q=Title%20of%20sql-00") == slugs()
    assert slugs("status=solved") == ["sql-001-revenue"]
    assert slugs("type=python") == []


def test_problem_detail(client: Any) -> None:
    p = client.get("/api/problems/sql-002-anti-join").json()
    assert p["topic"] == {"slug": "joins-and-unions", "title": "Joins & Unions", "course": "sql"}
    assert p["prev_slug"] == "sql-001-revenue"
    assert p["next_slug"] == "sql-004-self-join"  # skips the unpublished sql-003
    assert p["checker_public"] == {
        "order_matters": False,
        "check_column_names": True,
        "function": None,  # python function problems only
        "pbi": None,  # Power BI problems only
    }
    assert p["tables_schema"] == {"t": {"id": "INTEGER", "name": "TEXT"}}
    assert p["status"] == "attempted"
    assert p["starter"] == "SELECT"
    assert p["test_cases"] == [
        {"number": 1, "hidden": False, "checks": [{"kind": "rule", "text": "Keep every row"}]},
        {"number": 2, "hidden": True, "checks": [{"kind": "trap", "text": "Uses INNER JOIN"}]},
    ]
    vi = client.get("/api/problems/sql-002-anti-join", headers={"Accept-Language": "vi"}).json()
    assert vi["test_cases"][0]["checks"][0]["text"] == "Keep every row"  # no Vietnamese: English fallback
    assert vi["test_cases"][1]["checks"] == [{"kind": "trap", "text": "Dùng INNER JOIN"}]
    first = client.get("/api/problems/sql-001-revenue").json()
    assert first["prev_slug"] is None
    last = client.get("/api/problems/sql-004-self-join").json()
    assert last["prev_slug"] == "sql-002-anti-join"
    assert last["next_slug"] is None  # neighbours stay inside the topic (sql-008 is in the next one)


def test_unpublished_problem_is_hidden(client: Any) -> None:
    assert client.get("/api/problems/sql-003-removed").status_code == 404
    assert client.get("/api/problems/sql-003-removed/visible-data").status_code == 404
    assert client.put("/api/problems/sql-003-removed/bookmark").status_code == 404


def test_visible_data(client: Any) -> None:
    data = client.get("/api/problems/sql-001-revenue/visible-data").json()
    table = data["tables"]["t"]
    assert table["columns"] == ["id", "name"]
    assert len(table["rows"]) == 200 and table["truncated"] is True
    assert table["rows"][9] == ["10", None]  # empty cell = NULL
    assert data["expected"] == {
        "columns": ["category", "total"],
        "rows": [["F&B", "10"], ["Books", None]],
        "truncated": False,
    }


def test_visible_data_missing_artifacts_is_503(client: Any) -> None:
    r = client.get("/api/problems/sql-002-anti-join/visible-data")
    assert r.status_code == 503
    assert r.json()["code"] == "data_unavailable"


def test_bookmark_roundtrip(client: Any) -> None:
    assert client.put("/api/problems/sql-004-self-join/bookmark").json() == {"bookmarked": True}
    assert client.put("/api/problems/sql-004-self-join/bookmark").json() == {"bookmarked": True}  # idempotent
    assert client.get("/api/problems/sql-004-self-join").json()["bookmarked"] is True
    listed = {p["slug"]: p["bookmarked"] for p in client.get("/api/problems").json()}
    assert listed["sql-004-self-join"] is True and listed["sql-001-revenue"] is False
    assert client.delete("/api/problems/sql-004-self-join/bookmark").json() == {"bookmarked": False}
    assert client.get("/api/problems/sql-004-self-join").json()["bookmarked"] is False
