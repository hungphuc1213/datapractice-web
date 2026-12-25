# apps/api/tests/test_learning.py
"""Theory lessons, quizzes (answer key never sent before grading), lesson comments, solve timer."""

from __future__ import annotations

import datetime as dt
from collections.abc import Iterator
from typing import Any

import psycopg
import pytest

from app.core.config import libpq_url

from .conftest import PASSWORD


@pytest.fixture
def plan(database_url: str) -> Iterator[Any]:
    """Set the student's plan; restored to free afterwards."""
    with psycopg.connect(libpq_url(database_url), autocommit=True) as conn:

        def set_plan(name: str, until: dt.datetime | None = None) -> None:
            conn.execute(
                "UPDATE users SET plan = %s, premium_until = %s WHERE email = 'student@example.com'", (name, until)
            )

        yield set_plan
        set_plan("free")


PREMIUM_LESSON = "# CTEs\n\nIntro paragraph.\n\n" + "\n\n".join(f"Section {i} body." for i in range(1, 9)) + "\n\nSECRET-TAIL"


@pytest.fixture
def premium_lesson(database_url: str) -> Iterator[str]:
    """Give the Premium topic (subqueries-and-ctes) a lesson for the access tests; removed afterwards."""
    with psycopg.connect(libpq_url(database_url), autocommit=True) as conn:
        conn.execute("UPDATE topics SET lesson_md = %s WHERE slug = 'subqueries-and-ctes'", (PREMIUM_LESSON,))
        yield PREMIUM_LESSON
        conn.execute("UPDATE topics SET lesson_md = '' WHERE slug = 'subqueries-and-ctes'")


def _shown(client: Any, quiz: str) -> list[list[str]]:
    return [q["options"] for q in client.get(f"/api/quizzes/{quiz}").json()["questions"]]


@pytest.fixture
def admin_client(app: Any) -> Iterator[Any]:
    from fastapi.testclient import TestClient

    with TestClient(app) as c:
        assert c.post("/api/auth/login", json={"email": "admin@example.com", "password": PASSWORD}).status_code == 200
        yield c


def test_guest_can_read_the_lesson_in_both_languages(anon: Any) -> None:
    en = anon.get("/api/topics/joins-and-unions/lesson").json()
    assert en["lesson_md"].startswith("# Joins\n") and en["learned"] is False
    assert en["quizzes"] == [
        {"slug": "joins-basics", "title": "Join basics", "question_count": 2, "best_score": None, "attempts": 0}
    ]
    vi = anon.get("/api/topics/joins-and-unions/lesson", headers={"Accept-Language": "vi"}).json()
    assert vi["lesson_md"].startswith("# Joins (VI)") and vi["quizzes"][0]["title"] == "Join cơ bản"
    assert anon.get("/api/topics/nope/lesson").status_code == 404


def test_mark_lesson_as_learned_and_undo(client: Any, anon: Any) -> None:
    assert anon.put("/api/topics/joins-and-unions/lesson/learned").status_code == 401
    assert client.put("/api/topics/joins-and-unions/lesson/learned").json() == {"learned": True}
    assert client.put("/api/topics/joins-and-unions/lesson/learned").json() == {"learned": True}  # idempotent
    body = client.get("/api/topics/joins-and-unions/lesson").json()
    assert body["learned"] is True and body["learned_at"]
    assert client.delete("/api/topics/joins-and-unions/lesson/learned").json() == {"learned": False}
    assert client.get("/api/topics/joins-and-unions/lesson").json()["learned"] is False


def test_quiz_questions_never_carry_the_answer_key(client: Any) -> None:
    r = client.get("/api/quizzes/joins-basics")
    assert r.status_code == 200
    body = r.json()
    # Options are shuffled per learner (audit A3) but stable between two loads.
    assert [sorted(q["options"]) for q in body["questions"]] == [["INNER", "LEFT"], ["No", "Yes"]]
    assert _shown(client, "joins-basics") == [q["options"] for q in body["questions"]]
    raw = r.text
    for leaked in ("answer", "explanation", "keeps every left row", "de-duplicates"):
        assert leaked not in raw


def test_quiz_attempt_is_graded_server_side_and_keeps_the_best_score(client: Any) -> None:
    q1, q2 = _shown(client, "joins-basics")
    left, inner, yes, no = q1.index("LEFT"), q1.index("INNER"), q2.index("Yes"), q2.index("No")
    r = client.post("/api/quizzes/joins-basics/attempts", json={"answers": [left, no]})
    assert r.status_code == 200, r.text
    first = r.json()
    assert (first["score"], first["correct_count"], first["total"]) == (50, 1, 2)
    assert [x["correct"] for x in first["results"]] == [True, False]
    assert first["results"][1] == {
        "correct": False,
        "chosen": no,
        "answer": yes,  # index in the learner's shown order
        "answer_indents": None,
        "explanation": "UNION de-duplicates, UNION ALL does not.",
    }
    second = client.post(
        "/api/quizzes/joins-basics/attempts", json={"answers": [left, yes]}, headers={"Accept-Language": "vi"}
    ).json()
    assert second["score"] == 100 and second["results"][0]["explanation"] == "LEFT JOIN giữ mọi dòng bên trái."
    third = client.post("/api/quizzes/joins-basics/attempts", json={"answers": [inner]}).json()
    assert third["score"] == 0 and third["best_score"] == 100 and third["attempts"] >= 3
    # Skipped question: no answer key, no explanation (audit A3).
    assert third["results"][1] == {"correct": False, "chosen": None, "answer": None, "answer_indents": None, "explanation": ""}
    summary = client.get("/api/topics/joins-and-unions/lesson").json()["quizzes"][0]
    assert summary["best_score"] == 100


def test_choice_permutation_is_stable_per_learner_and_a_permutation() -> None:
    from app.services.learning import choice_permutation

    a = choice_permutation("q", 0, 4, "user-a")
    assert sorted(a) == [0, 1, 2, 3] and a == choice_permutation("q", 0, 4, "user-a")
    assert any(choice_permutation("q", 0, 4, f"user-{i}") != a for i in range(20))


def test_quiz_in_premium_topic_needs_premium(client: Any, anon: Any, plan: Any) -> None:
    # Audit A1 (2026-12-03): a Premium topic's quizzes are Premium too; guests still need an account first.
    assert anon.get("/api/quizzes/joins-basics").status_code == 401
    assert anon.post("/api/quizzes/cte-basics/attempts", json={"answers": [0]}).status_code == 401
    r = client.get("/api/quizzes/cte-basics")
    assert r.status_code == 403 and r.json()["code"] == "premium_required"
    assert client.post("/api/quizzes/cte-basics/attempts", json={"answers": [0]}).status_code == 403
    plan("premium", dt.datetime.now(dt.UTC) + dt.timedelta(days=30))
    quiz = client.get("/api/quizzes/cte-basics")
    assert quiz.status_code == 200 and quiz.json()["slug"] == "cte-basics"
    attempt = client.post("/api/quizzes/cte-basics/attempts", json={"answers": [0]})
    assert attempt.status_code == 200 and "score" in attempt.json()
    assert client.get("/api/quizzes/nope").status_code == 404


def test_premium_lesson_is_locked_for_guests_and_free_learners(
    anon: Any, client: Any, plan: Any, premium_lesson: str, app: Any
) -> None:
    from fastapi.testclient import TestClient

    anon.cookies.clear()
    for who in (anon, client):  # guest, Free learner
        r = who.get("/api/topics/subqueries-and-ctes/lesson")
        assert r.status_code == 200
        assert r.headers["cache-control"] == "private, no-store"
        body = r.json()
        assert body["access"] == "locked" and body["lesson_md"] == "" and body["comments"] == []
        assert "CTEs" not in body["lesson_md"] and "SECRET-TAIL" not in r.text
    plan("premium", dt.datetime.now(dt.UTC) + dt.timedelta(days=30))
    full = client.get("/api/topics/subqueries-and-ctes/lesson").json()
    assert full["access"] == "full" and full["lesson_md"] == premium_lesson
    plan("premium", dt.datetime.now(dt.UTC) - dt.timedelta(days=1))  # expired
    assert client.get("/api/topics/subqueries-and-ctes/lesson").json()["access"] == "locked"
    with TestClient(app) as admin:
        admin.post("/api/auth/login", json={"email": "admin@example.com", "password": PASSWORD})
        assert admin.get("/api/topics/subqueries-and-ctes/lesson").json()["access"] == "full"
    # Free topics stay fully readable, guests included.
    free = anon.get("/api/topics/joins-and-unions/lesson")
    assert free.json()["access"] == "full" and free.headers["cache-control"] == "private, no-store"


def test_topic_detail_is_never_shared_cached(anon: Any) -> None:
    assert anon.get("/api/topics/joins-and-unions").headers["cache-control"] == "private, no-store"


def test_lesson_comments_author_can_delete_others_cannot(client: Any, admin_client: Any) -> None:
    r = client.post("/api/topics/joins-and-unions/lesson/comments", json={"body": "  Great lesson!  "})
    assert r.status_code == 201
    mine = [c for c in r.json()["comments"] if c["body"] == "Great lesson!"][-1]
    assert mine["can_delete"] is True and mine["author"]["name"] == "Student"
    assert client.post("/api/topics/joins-and-unions/lesson/comments", json={"body": "   "}).status_code == 422
    admin_view = admin_client.get("/api/topics/joins-and-unions/lesson").json()
    assert any(c["id"] == mine["id"] and c["can_delete"] for c in admin_view["comments"])
    other = admin_client.post("/api/topics/joins-and-unions/lesson/comments", json={"body": "Admin note"}).json()
    admins = [c for c in other["comments"] if c["body"] == "Admin note"][-1]
    assert client.delete(f"/api/lesson-comments/{admins['id']}").status_code == 403
    assert client.delete(f"/api/lesson-comments/{mine['id']}").status_code == 204
    assert client.delete(f"/api/lesson-comments/{mine['id']}").status_code == 404
    assert admin_client.delete(f"/api/lesson-comments/{admins['id']}").status_code == 204


def test_solve_timer_accumulates_and_is_capped(client: Any) -> None:
    detail = client.get("/api/problems/sql-002-anti-join").json()
    start = detail["timer"]["active_ms"]
    assert detail["timer"]["solve_ms"] is None
    first = client.post("/api/problems/sql-002-anti-join/timer", json={"elapsed_ms": 4000}).json()
    assert first["active_ms"] == start + 4000  # within the 5 s slack, so never capped
    # Right after the previous beat only a few seconds really passed: a huge beat is capped by wall clock.
    second = client.post("/api/problems/sql-002-anti-join/timer", json={"elapsed_ms": 100000}).json()
    assert second["active_ms"] - first["active_ms"] <= 6000
    assert client.post("/api/problems/sql-002-anti-join/timer", json={"elapsed_ms": 0}).json() == second
    assert client.post("/api/problems/sql-002-anti-join/timer", json={"elapsed_ms": -5}).status_code == 422
    assert client.post("/api/problems/nope/timer", json={"elapsed_ms": 10}).status_code == 404


def test_topic_list_shows_lesson_and_quiz_counts(client: Any) -> None:
    topics = {t["slug"]: t for t in client.get("/api/topics").json()}
    assert topics["joins-and-unions"]["has_lesson"] is True and topics["joins-and-unions"]["quiz_count"] == 1
    assert topics["subqueries-and-ctes"]["has_lesson"] is False


def test_order_question_is_shuffled_without_indentation_and_graded(client: Any, database_url: str) -> None:
    import json

    import psycopg

    from app.core.config import libpq_url
    from app.services.learning import order_permutation

    items = ["def total(xs):", "    s = 0", "    for x in xs:", "        s += x", "    return s"]
    question = {"kind": "order", "prompt": "Order the lines", "items": items, "code": True, "explanation": "Loop."}
    with psycopg.connect(libpq_url(database_url), autocommit=True) as conn:
        conn.execute(
            "INSERT INTO quizzes (slug, topic_id, ord, title, questions) "
            "SELECT 'order-demo', id, 9, 'Order', %s::jsonb FROM topics WHERE slug = 'joins-and-unions'",
            (json.dumps([question]),),
        )
        try:
            body = client.get("/api/quizzes/order-demo").json()
            q = body["questions"][0]
            perm = order_permutation("order-demo", 0, 5)
            assert q["kind"] == "order" and q["code"] is True
            assert q["options"] == [items[j].strip() for j in perm]  # shuffled, indentation removed
            right = [perm.index(j) for j in range(5)]
            ok = client.post(
                "/api/quizzes/order-demo/attempts", json={"answers": [{"order": right, "indents": [0, 1, 1, 2, 1]}]}
            ).json()
            assert ok["score"] == 100 and ok["results"][0]["answer"] == right
            assert ok["results"][0]["answer_indents"] == [0, 1, 1, 2, 1]
            flat = client.post(
                "/api/quizzes/order-demo/attempts", json={"answers": [{"order": right, "indents": [0, 0, 0, 0, 0]}]}
            ).json()
            assert flat["score"] == 0
            wrong = client.post("/api/quizzes/order-demo/attempts", json={"answers": [2]}).json()
            assert wrong["score"] == 0 and wrong["results"][0]["chosen"] is None
        finally:
            conn.execute("DELETE FROM quiz_attempts WHERE quiz_id IN (SELECT id FROM quizzes WHERE slug = 'order-demo')")
            conn.execute("DELETE FROM quizzes WHERE slug = 'order-demo'")


def test_lesson_comment_replies_stickers_and_reactions(client: Any, admin_client: Any) -> None:
    url = "/api/topics/joins-and-unions/lesson/comments"
    first = max(client.post(url, json={"body": "Question"}).json()["comments"], key=lambda c: c["id"])
    r = admin_client.post(url, json={"attachment": "sticker/great", "parent_id": first["id"]})
    assert r.status_code == 201
    reply = max(r.json()["comments"], key=lambda c: c["id"])
    assert (reply["parent_id"], reply["body"], reply["attachment"]) == (first["id"], "", "sticker/great")
    item = client.get("/api/notifications").json()["items"][0]
    assert item["kind"] == "reply" and item["link"] == f"/lessons/joins-and-unions#comment-{reply['id']}"
    assert client.post(url, json={"body": "x", "parent_id": 999_999}).status_code == 404
    reacted = client.put(f"/api/lesson-comments/{reply['id']}/reaction", json={"kind": "haha"}).json()
    assert reacted["counts"] == {"haha": 1} and reacted["mine"] == "haha"
    assert client.put("/api/lesson-comments/999999/reaction", json={"kind": "like"}).status_code == 404
    assert client.delete(f"/api/lesson-comments/{first['id']}").status_code == 204  # the reply goes with it
    left = client.get("/api/topics/joins-and-unions/lesson").json()["comments"]
    assert not {first["id"], reply["id"]} & {c["id"] for c in left}


def test_question_with_a_picture(client: Any, database_url: str) -> None:
    import json

    import psycopg

    from app.core.config import libpq_url

    questions = [
        {"prompt": "Pick", "image": "/pbi/model.webp", "image_alt": "Model", "image_alt_vi": "Mô hình",
         "options": ["a", "b", "c", "d"], "answer": 1, "explanation": "B."},
    ]  # fmt: skip
    with psycopg.connect(libpq_url(database_url), autocommit=True) as conn:
        conn.execute(
            "INSERT INTO quizzes (slug, topic_id, ord, title, questions) "
            "SELECT 'picture-demo', id, 9, 'Picture', %s::jsonb FROM topics WHERE slug = 'joins-and-unions'",
            (json.dumps(questions),),
        )
        try:
            shown = client.get("/api/quizzes/picture-demo", headers={"Accept-Language": "vi"}).json()["questions"][0]
            assert (shown["kind"], shown["image"], shown["image_alt"]) == ("choice", "/pbi/model.webp", "Mô hình")
            assert "answer" not in shown and "explanation" not in shown  # the key stays on the server
            right = shown["options"].index("b")
            done = client.post("/api/quizzes/picture-demo/attempts", json={"answers": [right]}).json()
            assert done["score"] == 100 and done["results"][0]["explanation"] == "B."
        finally:
            conn.execute("DELETE FROM quiz_attempts WHERE quiz_id IN (SELECT id FROM quizzes WHERE slug = 'picture-demo')")
            conn.execute("DELETE FROM quizzes WHERE slug = 'picture-demo'")
