# apps/api/tests/test_dax_reference.py
"""DAX summary of Intermediate Power BI: names for everyone, code only for Premium."""

from __future__ import annotations

from typing import Any

from .test_access import plan  # noqa: F401  (fixture)


def _formulas(body: dict[str, Any]) -> list[dict[str, Any]]:
    return [f for s in body["sections"] for f in s["formulas"]]


def test_free_learner_sees_names_only(client: Any) -> None:
    r = client.get("/api/reference/dax")
    assert r.status_code == 200 and "no-store" in r.headers["cache-control"]
    body = r.json()
    assert body["access"] == "locked" and body["count"] == len(_formulas(body)) >= 30
    assert all(f["code"] == "" and f["note"] == "" and f["name"] and f["use"] for f in _formulas(body))


def test_guest_is_locked(anon: Any) -> None:
    anon.cookies.clear()
    assert anon.get("/api/reference/dax").json()["access"] == "locked"


def test_premium_sees_the_code_in_both_languages(client: Any, plan: Any) -> None:  # noqa: F811
    plan("premium")
    en = client.get("/api/reference/dax", headers={"Accept-Language": "en"}).json()
    vi = client.get("/api/reference/dax", headers={"Accept-Language": "vi"}).json()
    assert en["access"] == vi["access"] == "full"
    assert all(f["code"] for f in _formulas(en))
    assert [f["code"] for f in _formulas(en)] == [f["code"] for f in _formulas(vi)]
    assert en["sections"][0]["title"] == "Advanced Data Modeling"
    assert _formulas(vi)[0]["name"] == "Thực tế so với chỉ tiêu"
    assert en["sections"][0]["has_lesson"] is False  # the test database has no Power BI topic
