# apps/api/app/services/sanity_content.py
"""Lý thuyết, quiz, tên/mô tả chủ đề lấy từ Sanity -> bảng topics / quizzes (architecture.md §12).

Chạy khi: webhook của Sanity (POST /api/internal/sanity/webhook), lệnh `python -m app.cli sync-sanity`,
và sau mỗi lần deploy (scripts/server/deploy.sh, sau sync_problems.py).

Chỉ CẬP NHẬT chủ đề / quiz đã có trong DB (tạo mới vẫn đi qua Git + sync_problems.py). Mọi thứ trong một
transaction; document không hợp lệ bị bỏ qua (giữ nội dung cũ trong DB) và được liệt kê trong báo cáo.
Đổi Sanity -> DB: bản sao của scripts/sanity/content_map.py (topic_from_doc, quiz_from_doc); kiểm tra quiz:
bản sao các quy tắc của packages/grader/grader/lessons.py (API không phụ thuộc gói grader).
"""

from __future__ import annotations

import base64
import hashlib
import hmac
import json
import logging
import time
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from typing import Any, Literal

from pydantic import BaseModel, Field, ValidationError, model_validator

log = logging.getLogger(__name__)

API_VERSION = "v2025-01-01"
QUERY = """{
  "topics": *[_type == "topicContent" && _id in path("private.topic.*")]{
    slug, title, titleVi, description, descriptionVi, lessonMd, lessonMdVi
  },
  "quizzes": *[_type == "quiz" && _id in path("private.quiz.*")]{
    slug, title, titleVi, questions
  }
}"""
SIGNATURE_MAX_AGE_S = 600


# --------------------------------------------------------------------------- quiz rules (mirror of grader.lessons)
class QuizQuestion(BaseModel):
    kind: Literal["choice", "order"] = "choice"
    prompt: str = Field(min_length=1)
    prompt_vi: str = ""
    options: list[str] = Field(default_factory=list, max_length=6)
    options_vi: list[str] = []
    answer: int | None = Field(default=None, ge=0)
    items: list[str] = Field(default_factory=list, max_length=12)
    items_vi: list[str] = []
    code: bool = False
    explanation: str = Field(min_length=1)
    explanation_vi: str = ""
    image: str = Field(default="", pattern=r"^(/[a-z0-9/_.-]+\.(webp|png|svg))?$")  # picture above the question
    image_alt: str = ""
    image_alt_vi: str = ""

    @model_validator(mode="after")
    def _check(self) -> QuizQuestion:
        if self.kind == "order":
            if len(self.items) < 3:
                raise ValueError("an order question needs at least 3 items")
            if self.options or self.answer is not None:
                raise ValueError("an order question has items, not options / answer")
            if self.items_vi and len(self.items_vi) != len(self.items):
                raise ValueError("items_vi must have as many items as items")
            if len({i.strip() for i in self.items}) != len(self.items):
                raise ValueError("items must be different (ignoring indentation)")
            if self.code and [i for i in self.items if (len(i) - len(i.lstrip(" "))) % 4]:
                raise ValueError("code items must be indented by multiples of 4 spaces")
            return self
        if len(self.options) < 2:
            raise ValueError("a choice question needs 2-6 options")
        if self.answer is None:
            raise ValueError("a choice question needs exactly one correct option")
        if self.answer >= len(self.options):
            raise ValueError("answer is not an option index")
        if self.options_vi and len(self.options_vi) != len(self.options):
            raise ValueError("options_vi must have as many items as options")
        if len(set(self.options)) != len(self.options):
            raise ValueError("options must be different")
        return self


class QuizSpec(BaseModel):
    slug: str = Field(pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
    title: str = Field(min_length=1)
    title_vi: str = ""
    questions: list[QuizQuestion] = Field(min_length=1, max_length=20)


# --------------------------------------------------------------------------- Sanity document -> DB row
def _s(value: Any) -> str:
    return value.strip() if isinstance(value, str) else ""


def topic_from_doc(doc: dict[str, Any]) -> dict[str, str]:
    return {
        "slug": _s(doc.get("slug")),
        "title": _s(doc.get("title")),
        "title_vi": _s(doc.get("titleVi")),
        "description": _s(doc.get("description")),
        "description_vi": _s(doc.get("descriptionVi")),
        "lesson_md": _s(doc.get("lessonMd")),
        "lesson_md_vi": _s(doc.get("lessonMdVi")),
    }


def quiz_from_doc(doc: dict[str, Any]) -> dict[str, Any]:
    questions = []
    for q in doc.get("questions") or []:
        base = {
            "prompt": _s(q.get("prompt")),
            "prompt_vi": _s(q.get("promptVi")),
            "explanation": _s(q.get("explanation")),
            "explanation_vi": _s(q.get("explanationVi")),
            "image": _s(q.get("image")),
            "image_alt": _s(q.get("imageAlt")),
            "image_alt_vi": _s(q.get("imageAltVi")),
        }
        if q.get("_type") == "orderQuestion":
            # Leading spaces = indentation of a code line: only trailing spaces are removed.
            items = [i.rstrip() for i in q.get("items") or [] if isinstance(i, str) and i.strip()]
            items_vi = [i.rstrip() for i in q.get("itemsVi") or [] if isinstance(i, str) and i.strip()]
            questions.append({"kind": "order", **base, "items": items, "items_vi": items_vi, "code": bool(q.get("code"))})
        else:
            opts = q.get("options") or []
            correct = [j for j, o in enumerate(opts) if o.get("isCorrect")]
            vi = [_s(o.get("textVi")) for o in opts]
            questions.append(
                {
                    "kind": "choice",
                    **base,
                    "options": [_s(o.get("text")) for o in opts],
                    "options_vi": vi if any(vi) else [],
                    "answer": correct[0] if len(correct) == 1 else None,
                }
            )
    return {"slug": _s(doc.get("slug")), "title": _s(doc.get("title")), "title_vi": _s(doc.get("titleVi")), "questions": questions}


@dataclass
class SyncReport:
    topics_seen: int = 0
    quizzes_seen: int = 0
    topics_updated: int = 0
    quizzes_updated: int = 0
    skipped: list[str] = field(default_factory=list)  # "<slug>: <reason>"

    def as_dict(self) -> dict[str, Any]:
        return {
            "topics_seen": self.topics_seen,
            "quizzes_seen": self.quizzes_seen,
            "topics_updated": self.topics_updated,
            "quizzes_updated": self.quizzes_updated,
            "skipped": self.skipped,
        }


def prepare(data: dict[str, Any], report: SyncReport) -> tuple[list[dict[str, str]], list[dict[str, Any]]]:
    """Validated rows from the Sanity query result; invalid documents go to report.skipped."""
    topics: list[dict[str, str]] = []
    for doc in data.get("topics") or []:
        row = topic_from_doc(doc)
        report.topics_seen += 1
        if not row["slug"]:
            report.skipped.append("(chủ đề không có slug)")
        elif not row["title"]:
            report.skipped.append(f"{row['slug']}: thiếu tên tiếng Anh")
        else:
            topics.append(row)
    quizzes: list[dict[str, Any]] = []
    for doc in data.get("quizzes") or []:
        report.quizzes_seen += 1
        raw = quiz_from_doc(doc)
        try:
            spec = QuizSpec.model_validate(raw)
        except ValidationError as exc:
            first = exc.errors()[0]
            report.skipped.append(f"{raw['slug'] or '(quiz)'}: {'.'.join(map(str, first['loc']))}: {first['msg']}")
            continue
        quizzes.append(spec.model_dump(mode="json"))
    return topics, quizzes


# --------------------------------------------------------------------------- Sanity HTTP + DB
def fetch(project_id: str, dataset: str, token: str, timeout: float = 20.0) -> dict[str, Any]:
    """Published documents only (perspective=published); the token is needed for private.* IDs."""
    qs = urllib.parse.urlencode({"query": QUERY, "perspective": "published"})
    url = f"https://{project_id}.api.sanity.io/{API_VERSION}/data/query/{urllib.parse.quote(dataset)}?{qs}"
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310 (fixed https host)
        return json.loads(resp.read().decode("utf-8"))["result"] or {}


UPDATE_TOPIC_SQL = """
UPDATE topics SET title = %(title)s, title_vi = %(title_vi)s, description = %(description)s,
       description_vi = %(description_vi)s, lesson_md = %(lesson_md)s, lesson_md_vi = %(lesson_md_vi)s, synced_at = now()
WHERE slug = %(slug)s AND (title, title_vi, description, description_vi, lesson_md, lesson_md_vi)
      IS DISTINCT FROM (%(title)s, %(title_vi)s, %(description)s, %(description_vi)s, %(lesson_md)s, %(lesson_md_vi)s)
"""
UPDATE_QUIZ_SQL = """
UPDATE quizzes SET title = %(title)s, title_vi = %(title_vi)s, questions = %(questions)s, synced_at = now()
WHERE slug = %(slug)s AND (title, title_vi, questions) IS DISTINCT FROM (%(title)s, %(title_vi)s, %(questions)s)
"""


def apply(conn: Any, topics: list[dict[str, str]], quizzes: list[dict[str, Any]], report: SyncReport) -> None:
    """One transaction on an open psycopg connection. Only rows whose content changed are written."""
    from psycopg.types.json import Jsonb

    with conn.transaction(), conn.cursor() as cur:
        for row in topics:
            cur.execute(UPDATE_TOPIC_SQL, row)
            report.topics_updated += cur.rowcount
        for quiz in quizzes:
            cur.execute(UPDATE_QUIZ_SQL, {**quiz, "questions": Jsonb(quiz["questions"])})
            report.quizzes_updated += cur.rowcount


def sync_from_sanity(settings: Any) -> SyncReport:
    """Fetch from Sanity, validate, write. Raises RuntimeError when Sanity is not configured."""
    import psycopg

    from app.core.config import libpq_url

    if not (settings.sanity_project_id and settings.sanity_read_token):
        raise RuntimeError("SANITY_PROJECT_ID / SANITY_READ_TOKEN chưa được khai báo")
    report = SyncReport()
    data = fetch(settings.sanity_project_id, settings.sanity_dataset, settings.sanity_read_token)
    topics, quizzes = prepare(data, report)
    with psycopg.connect(libpq_url(settings.database_url)) as conn:
        apply(conn, topics, quizzes, report)
    log.info("sanity sync: %s", report.as_dict())
    return report


# --------------------------------------------------------------------------- webhook signature (@sanity/webhook)
def _sign(secret: str, timestamp: str, body: bytes) -> str:
    mac = hmac.new(secret.encode(), timestamp.encode() + b"." + body, hashlib.sha256).digest()
    return base64.urlsafe_b64encode(mac).decode().rstrip("=")


def verify_signature(header: str | None, body: bytes, secret: str, now: float | None = None) -> bool:
    """Header `sanity-webhook-signature: t=<timestamp ms>,v1=<base64url HMAC-SHA256("<t>.<body>")>`."""
    if not header or not secret:
        return False
    parts = dict(p.split("=", 1) for p in header.split(",") if "=" in p)
    ts, sig = parts.get("t", ""), parts.get("v1", "")
    if not ts.isdigit() or not sig:
        return False
    sent = int(ts) / (1000 if len(ts) > 11 else 1)  # milliseconds (current) or seconds
    if abs((now if now is not None else time.time()) - sent) > SIGNATURE_MAX_AGE_S:
        return False
    return hmac.compare_digest(_sign(secret, ts, body), sig)
