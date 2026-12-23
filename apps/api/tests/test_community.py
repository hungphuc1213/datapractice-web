# apps/api/tests/test_community.py
"""Rankings (points per solved problem, by period) and the Discuss board."""

from __future__ import annotations

import datetime as dt
from collections.abc import Iterator
from typing import Any

import psycopg
import pytest

from app.core.config import libpq_url
from app.services.community import period_start

from .conftest import PASSWORD


@pytest.fixture
def admin(app: Any) -> Iterator[Any]:
    from fastapi.testclient import TestClient

    with TestClient(app) as c:
        assert c.post("/api/auth/login", json={"email": "admin@example.com", "password": PASSWORD}).status_code == 200
        yield c


@pytest.fixture
def board(database_url: str, seeded: dict[str, Any]) -> Iterator[Any]:
    """Two extra learners with solved problems; restores the seeded progress afterwards."""
    with psycopg.connect(libpq_url(database_url), autocommit=True) as conn:
        conn.execute("DELETE FROM discuss_posts")
        made = []
        for email, name in (("ana@example.com", "Ana"), ("binh@example.com", "")):
            made.append(
                conn.execute(
                    "INSERT INTO users (email, password_hash, full_name) VALUES (%s, 'x', %s) RETURNING id",
                    (email, name),
                ).fetchone()[0]
            )
        now = dt.datetime.now(dt.UTC)
        solved = [
            # Ana: hard (30) this week + medium (20) 3 months ago -> week 30, all 50
            (made[0], "sql-008-subquery", now - dt.timedelta(hours=1)),
            (made[0], "sql-004-self-join", now - dt.timedelta(days=90)),
            # Binh: easy (10) this week
            (made[1], "sql-001-revenue", now - dt.timedelta(hours=2)),
        ]
        for uid, slug, at in solved:
            conn.execute(
                "INSERT INTO user_problem_progress (user_id, problem_id, status, best_score, attempts, first_solved_at) "
                "SELECT %s, id, 'solved', 100, 1, %s FROM problems WHERE slug = %s",
                (uid, at, slug),
            )
        # The seeded student solved sql-001 (easy) long ago.
        conn.execute(
            "UPDATE user_problem_progress SET first_solved_at = %s WHERE user_id = %s AND status = 'solved'",
            (now - dt.timedelta(days=200), seeded["student@example.com"]),
        )
        yield conn
        conn.execute("DELETE FROM users WHERE email IN ('ana@example.com', 'binh@example.com')")
        conn.execute("UPDATE user_problem_progress SET first_solved_at = NULL")
        conn.execute("DELETE FROM problem_timers")
        conn.execute("DELETE FROM discuss_posts")


def test_period_start_is_monday_and_first_of_month() -> None:
    now = dt.datetime(2026, 11, 19, 15, 30)  # Thursday
    assert period_start("week", now) == dt.datetime(2026, 11, 16)
    assert period_start("month", now) == dt.datetime(2026, 11, 1)
    assert period_start("all", now) is None


def test_rankings_all_time_sorted_by_points(client: Any, board: Any) -> None:
    body = client.get("/api/rankings", params={"period": "all"}).json()
    entries = body["entries"]
    assert [(e["points"], e["solved"]) for e in entries] == [(50, 2), (10, 1), (10, 1)]
    assert entries[0]["name"] == "Ana" and entries[0]["last_solved_at"]
    names = {e["name"] for e in entries[1:]}
    assert "Student" in names and any(n.startswith("Learner ") for n in names)  # no full name -> never the email
    assert [e["rank"] for e in entries] == [1, 2, 3]  # every learner gets a distinct rank (audit B5)
    # Equal points: fewer submits first, then less solve time.
    assert (entries[1]["submits"], entries[1]["total_ms"] or 0) <= (entries[2]["submits"], entries[2]["total_ms"] or 0)
    assert body["me"]["name"] == "Student" and body["me"]["is_me"]
    assert body["total_learners"] == 3  # active students only: admin + disabled user excluded
    assert body["ranked_learners"] == 3
    assert body["points_rule"] == {"easy": 10, "medium": 20, "hard": 30}
    assert "example.com" not in str(body)


def test_rankings_break_point_ties_by_total_solve_time(client: Any, board: Any) -> None:
    # Student and the unnamed learner both have 10 points; the faster total solve time ranks higher.
    board.execute(
        "INSERT INTO problem_timers (user_id, problem_id, active_ms, solve_ms) "
        "SELECT g.user_id, g.problem_id, CASE WHEN u.full_name = 'Student' THEN 300000 ELSE 60000 END, "
        "       CASE WHEN u.full_name = 'Student' THEN 300000 ELSE 60000 END "
        "FROM user_problem_progress g JOIN users u ON u.id = g.user_id "
        "JOIN problems p ON p.id = g.problem_id WHERE p.slug = 'sql-001-revenue' AND g.status = 'solved'"
    )
    body = client.get("/api/rankings", params={"period": "all"}).json()
    entries = body["entries"]
    assert [e["points"] for e in entries] == [50, 10, 10]
    a, b = entries[1], entries[2]
    if a["submits"] == b["submits"]:  # same number of submits: the faster total solve time ranks higher
        assert a["name"].startswith("Learner ") and a["total_ms"] == 60000
        assert b["name"] == "Student" and b["total_ms"] == 300000
    else:
        assert a["submits"] < b["submits"]
    assert [e["rank"] for e in entries] == [1, 2, 3]
    assert entries[0]["total_ms"] is None  # Ana solved before the timer existed


def test_rankings_this_week_only_counts_recent_solves(client: Any, board: Any) -> None:
    body = client.get("/api/rankings", params={"period": "week", "tz": "Asia/Ho_Chi_Minh"}).json()
    names = [(e["name"], e["points"]) for e in body["entries"]]
    assert names[0] == ("Ana", 30)
    assert len(names) == 2
    assert body["me"] is None  # the student solved nothing this week
    assert body["since"] is not None


def test_rankings_cut_points_when_solution_opened_before_solving(client: Any, board: Any) -> None:
    # Ana opened the solution of her hard problem before solving it: 30 -> 21 (medium stays 20).
    board.execute(
        "INSERT INTO solution_reveals (user_id, problem_id) "
        "SELECT u.id, p.id FROM users u, problems p WHERE u.email = 'ana@example.com' AND p.slug = 'sql-008-subquery'"
    )
    entries = client.get("/api/rankings", params={"period": "all"}).json()["entries"]
    assert (entries[0]["name"], entries[0]["points"]) == ("Ana", 41)
    board.execute("DELETE FROM solution_reveals")


def test_public_names_hide_the_full_name(client: Any, board: Any) -> None:
    board.execute("UPDATE users SET full_name = 'Hứa Lý Thị Ana' WHERE email = 'ana@example.com'")
    try:
        entries = client.get("/api/rankings", params={"period": "all"}).json()["entries"]
        assert entries[0]["name"] == "Ana H."  # given name + family initial, never the full name
        board.execute("UPDATE users SET display_name = 'Ana DA' WHERE email = 'ana@example.com'")
        assert client.get("/api/rankings", params={"period": "all"}).json()["entries"][0]["name"] == "Ana DA"
    finally:
        board.execute("UPDATE users SET full_name = 'Ana', display_name = '' WHERE email = 'ana@example.com'")


def test_public_name_rule() -> None:
    from app.services.names import public_name

    assert public_name("Hứa Lý Thị Thảo") == "Thảo H."
    assert public_name("  Student ") == "Student"
    assert public_name("", "", "abcd1234") == "Learner ABCD"
    assert public_name("Lê Hùng Phúc", "  Phúc   Lê ") == "Phúc Lê"


def test_rankings_rejects_bad_input(client: Any) -> None:
    assert client.get("/api/rankings", params={"tz": "Mars/Base"}).json()["code"] == "invalid_timezone"
    assert client.get("/api/rankings", params={"period": "year"}).status_code == 422


def test_guests_can_view_rankings_and_discuss_but_not_post(anon: Any, board: Any) -> None:
    anon.cookies.clear()
    body = anon.get("/api/rankings", params={"period": "all"}).json()
    assert body["me"] is None and len(body["entries"]) == 3
    assert anon.get("/api/discuss/posts").status_code == 200
    r = anon.post("/api/discuss/posts", json={"category": "idea", "title": "Guest idea", "body": "x"})
    assert r.status_code == 401


def test_discuss_post_comment_and_counts(client: Any, board: Any) -> None:
    r = client.post(
        "/api/discuss/posts",
        json={
            "category": "problem",
            "title": "Hint for sql-001?",
            "body": "Stuck on the join",
            "problem_slug": "sql-001-revenue",
        },
    )
    assert r.status_code == 201, r.text
    post = r.json()
    assert post["author"] == {"name": "Student", "is_admin": False}
    assert post["can_delete"] is True

    r = client.post(f"/api/discuss/posts/{post['id']}/comments", json={"body": "Try LEFT JOIN"})
    assert r.status_code == 201
    assert [c["body"] for c in r.json()["comments"]] == ["Try LEFT JOIN"]

    listing = client.get("/api/discuss/posts").json()
    assert listing["counts"]["all"] == 1 and listing["counts"]["problem"] == 1 and listing["counts"]["bug"] == 0
    assert listing["items"][0]["comment_count"] == 1
    assert client.get("/api/discuss/posts", params={"category": "idea"}).json()["items"] == []
    assert len(client.get("/api/discuss/posts", params={"q": "stuck"}).json()["items"]) == 1


def test_problem_threads_open_only_after_solving(client: Any, admin: Any, anon: Any, board: Any) -> None:
    # The student solved sql-001 but not sql-004 (seed); the admin writes a solution thread for each.
    unsolved = admin.post(
        "/api/discuss/posts",
        json={"category": "problem", "title": "Self join walkthrough", "body": "SPOILER self join", "problem_slug": "sql-004-self-join"},
    ).json()
    solved = admin.post(
        "/api/discuss/posts",
        json={"category": "problem", "title": "Revenue walkthrough", "body": "Join then sum", "problem_slug": "sql-001-revenue"},
    ).json()
    admin.post(f"/api/discuss/posts/{unsolved['id']}/comments", json={"body": "SPOILER comment"})

    locked = client.get(f"/api/discuss/posts/{unsolved['id']}").json()
    assert locked["locked"] is True and locked["body"] == "" and locked["comments"] == []
    assert "SPOILER" not in str(client.get("/api/discuss/posts").json())
    r = client.post(f"/api/discuss/posts/{unsolved['id']}/comments", json={"body": "?"})
    assert r.status_code == 403 and r.json()["code"] == "solve_first"
    open_ = client.get(f"/api/discuss/posts/{solved['id']}").json()
    assert open_["locked"] is False and open_["body"] == "Join then sum"
    anon.cookies.clear()
    assert anon.get(f"/api/discuss/posts/{solved['id']}").json()["locked"] is True  # guests solved nothing
    assert admin.get(f"/api/discuss/posts/{unsolved['id']}").json()["locked"] is False


def test_topic_posts_link_to_the_problem_named_in_the_title(client: Any, admin: Any, board: Any) -> None:
    """The topic picker stores a topic slug: the page linked to it as a problem ("Problem not found") and stayed locked."""
    row = board.execute(
        "SELECT t.slug FROM problems p JOIN topics t ON t.id = p.topic_id WHERE p.slug = 'sql-004-self-join'"
    ).fetchone()
    topic = row[0]

    def post(title: str, slug: str) -> dict[str, Any]:
        made = admin.post(
            "/api/discuss/posts", json={"category": "problem", "title": title, "body": "Why 16?", "problem_slug": slug}
        ).json()
        return client.get(f"/api/discuss/posts/{made['id']}").json()

    named = post("Testcase 02 - SQL-004-self-join", topic)
    assert named["problem"] == {"slug": "sql-004-self-join", "topic_slug": topic} and named["locked"] is True
    assert named["problem_slug"] == topic
    whole_topic = post("A question about this topic", topic)
    assert whole_topic["problem"] is None and whole_topic["locked"] is False and whole_topic["body"] == "Why 16?"
    from_problem = post("Hint?", "sql-004-self-join")
    assert from_problem["problem"] == {"slug": "sql-004-self-join", "topic_slug": topic} and from_problem["locked"] is True
    listed = {i["title"]: i["locked"] for i in client.get("/api/discuss/posts").json()["items"]}
    assert listed == {"Testcase 02 - SQL-004-self-join": True, "A question about this topic": False, "Hint?": True}


def test_only_admins_post_announcements_and_they_are_pinned(client: Any, admin: Any, board: Any) -> None:
    body = {"category": "announcement", "title": "New topic released", "body": "Window functions are live"}
    assert client.post("/api/discuss/posts", json=body).status_code == 403
    client.post("/api/discuss/posts", json={"category": "idea", "title": "Dark mode please", "body": "Thanks"})
    assert admin.post("/api/discuss/posts", json=body).status_code == 201
    client.post("/api/discuss/posts", json={"category": "bug", "title": "Typo in sql-002", "body": "colum"})
    items = client.get("/api/discuss/posts").json()["items"]
    assert items[0]["category"] == "announcement" and items[0]["author"]["is_admin"] is True


def test_delete_rules(client: Any, admin: Any, board: Any) -> None:
    mine = client.post("/api/discuss/posts", json={"category": "idea", "title": "My idea", "body": "x"}).json()
    theirs = admin.post("/api/discuss/posts", json={"category": "bug", "title": "Admin bug", "body": "y"}).json()
    comment = admin.post(f"/api/discuss/posts/{mine['id']}/comments", json={"body": "nice"}).json()["comments"][0]

    assert client.get(f"/api/discuss/posts/{mine['id']}").json()["comments"][0]["can_delete"] is False
    assert client.delete(f"/api/discuss/comments/{comment['id']}").status_code == 403
    assert client.delete(f"/api/discuss/posts/{theirs['id']}").status_code == 403
    assert admin.delete(f"/api/discuss/comments/{comment['id']}").status_code == 204
    assert client.delete(f"/api/discuss/posts/{mine['id']}").status_code == 204
    assert client.get(f"/api/discuss/posts/{mine['id']}").status_code == 404
    assert client.post(f"/api/discuss/posts/{mine['id']}/comments", json={"body": "late"}).status_code == 404


def test_discuss_validation(client: Any) -> None:
    assert client.post("/api/discuss/posts", json={"category": "idea", "title": "ab", "body": "x"}).status_code == 422
    assert client.post("/api/discuss/posts", json={"category": "spam", "title": "abc", "body": "x"}).status_code == 422
    assert client.post("/api/discuss/posts", json={"category": "idea", "title": "   ", "body": "x"}).status_code == 422


def test_seed_discuss_is_idempotent(database_url: str, board: Any, monkeypatch: Any) -> None:
    from app import cli

    monkeypatch.setattr(cli, "_connect", lambda: psycopg.connect(libpq_url(database_url), autocommit=True))
    assert cli.seed_discuss("admin@example.com") == len(cli.SEED_POSTS)
    assert cli.seed_discuss("admin@example.com") == 0  # run again: nothing duplicated
    with pytest.raises(SystemExit):
        cli.seed_discuss("student@example.com")  # not an admin


def _post(c: Any, **extra: Any) -> dict[str, Any]:
    r = c.post("/api/discuss/posts", json={"category": "idea", "title": "Dark mode", "body": "please", **extra})
    assert r.status_code == 201, r.text
    return r.json()


def _comment(c: Any, post_id: int, **body: Any) -> dict[str, Any]:
    r = c.post(f"/api/discuss/posts/{post_id}/comments", json=body)
    assert r.status_code == 201, r.text
    return max(r.json()["comments"], key=lambda x: x["id"])


def test_replies_stay_one_level_deep_and_follow_their_thread(client: Any, admin: Any, board: Any) -> None:
    post, other = _post(client), _post(client)
    first = _comment(client, post["id"], body="First")
    reply = _comment(admin, post["id"], body="Reply", parent_id=first["id"])
    nested = _comment(client, post["id"], body="Reply to the reply", parent_id=reply["id"])
    assert first["parent_id"] is None
    assert reply["parent_id"] == nested["parent_id"] == first["id"]
    # A comment of another post, or none at all, cannot be answered here.
    for parent in (_comment(client, other["id"], body="Elsewhere")["id"], 999_999):
        r = client.post(f"/api/discuss/posts/{post['id']}/comments", json={"body": "x", "parent_id": parent})
        assert r.status_code == 404
    # Deleting the first comment removes its thread.
    assert client.delete(f"/api/discuss/comments/{first['id']}").status_code == 204
    assert client.get(f"/api/discuss/posts/{post['id']}").json()["comments"] == []


def test_reply_notifies_the_answered_person_once(client: Any, admin: Any, board: Any) -> None:
    board.execute("DELETE FROM notifications")
    post = _post(admin)  # the admin owns the post AND the answered comment: one notification, not three
    first = _comment(admin, post["id"], body="Question?")
    reply = _comment(client, post["id"], attachment="sticker/thanks", parent_id=first["id"])
    items = admin.get("/api/notifications").json()["items"]
    assert [(i["kind"], i["body"]) for i in items] == [("reply", "[Nhãn dán]")]
    assert "phản hồi bình luận của bạn" in items[0]["title"]
    assert items[0]["link"] == f"/discuss/{post['id']}#comment-{reply['id']}"
    board.execute("DELETE FROM notifications")


def test_stickers_replace_or_join_the_text(client: Any, board: Any) -> None:
    post = _post(client, attachment="gif/party")
    assert post["attachment"] == "gif/party"
    only = _comment(client, post["id"], attachment="sticker/thanks")
    assert (only["body"], only["attachment"]) == ("", "sticker/thanks")
    url = f"/api/discuss/posts/{post['id']}/comments"
    assert client.post(url, json={"body": "  "}).status_code == 422
    for bad in ("sticker/nope", "https://evil.example/x.gif", "../secret"):
        assert client.post(url, json={"body": "x", "attachment": bad}).status_code == 422


def test_reactions_one_per_person_change_and_remove(client: Any, admin: Any, anon: Any, board: Any) -> None:
    post = _post(client)
    comment = _comment(client, post["id"], body="Hi")
    for url in (f"/api/discuss/posts/{post['id']}/reaction", f"/api/discuss/comments/{comment['id']}/reaction"):
        assert client.put(url, json={"kind": "like"}).json()["counts"] == {"like": 1}
        admin.put(url, json={"kind": "like"})
        changed = client.put(url, json={"kind": "love"}).json()
        assert changed["counts"] == {"like": 1, "love": 1} and changed["total"] == 2 and changed["mine"] == "love"
        assert "Student" in changed["names"] and "example.com" not in str(changed)
        removed = client.put(url, json={"kind": None}).json()
        assert removed["counts"] == {"like": 1} and removed["mine"] is None
        assert client.put(url, json={"kind": "poop"}).status_code == 422
    anon.cookies.clear()
    seen = anon.get(f"/api/discuss/posts/{post['id']}").json()
    assert seen["reactions"]["total"] == 1 and seen["reactions"]["mine"] is None
    assert seen["comments"][0]["reactions"]["counts"] == {"like": 1}
    assert anon.put(f"/api/discuss/posts/{post['id']}/reaction", json={"kind": "like"}).status_code == 401
    listed = client.get("/api/discuss/posts").json()["items"]
    assert next(p for p in listed if p["id"] == post["id"])["reactions"]["total"] == 1
    assert client.put("/api/discuss/posts/999999/reaction", json={"kind": "like"}).status_code == 404
    assert client.put("/api/discuss/comments/999999/reaction", json={"kind": "like"}).status_code == 404


def test_locked_thread_cannot_be_reacted_to(client: Any, admin: Any, board: Any) -> None:
    post = _post(admin, category="problem", problem_slug="sql-008-subquery")  # not solved by the student
    comment = _comment(admin, post["id"], body="Spoiler", attachment="gif/idea")
    seen = client.get(f"/api/discuss/posts/{post['id']}").json()
    assert seen["locked"] and seen["comments"] == []
    for url in (f"/api/discuss/posts/{post['id']}/reaction", f"/api/discuss/comments/{comment['id']}/reaction"):
        assert client.put(url, json={"kind": "like"}).status_code == 403
