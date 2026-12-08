# scripts/sanity/content_map.py
"""Chuyển đổi hai chiều giữa nội dung trong Git và document Sanity (architecture.md §12).

Git -> Sanity: topic_doc(), quiz_doc(), course_doc(), ui_page_doc()   (dùng bởi build_import.py)
Sanity -> dạng DB/Git: topic_from_doc(), quiz_from_doc(), ...        (dùng bởi check_roundtrip.py, và API ở bước 4)

Chỉ dùng thư viện chuẩn: chạy được ở máy dev, trong CI và trong container API.
"""

from __future__ import annotations

import re
from typing import Any

TOPIC_PREFIX = "private.topic."
QUIZ_PREFIX = "private.quiz."
COURSE_PREFIX = "course-"
UI_PREFIX = "ui-"

COURSE_FIELDS = ("title", "tagline", "description", "short")  # + skills (chuỗi "a|b|c" trong i18n)

# Trang -> (tiêu đề nhóm, các tiền tố key). Thứ tự trong danh sách = thứ tự hiện trong Studio.
UI_PAGES: dict[str, list[tuple[str, str]]] = {
    "courses": [
        ("nav", "Menu đầu trang"),
        ("courses", "Danh sách khóa học"),
        ("catalog", "Danh sách khóa học"),
        ("why", "Khối 'Vì sao chọn LYDATA'"),
        ("spot", "Thử thách hôm nay / Top tuần"),
        ("testi", "Học viên nói gì"),
        ("hub", "Trang một khóa"),
        ("filter", "Trang một khóa · bộ lọc đề"),
        ("enroll", "Trang một khóa · ghi danh"),
        ("cal", "Trang một khóa · lịch luyện tập"),
        ("fnd", "Khóa lý thuyết · cách học"),
    ],
    "submissions": [("sub", "Trang Bài nộp"), ("wssub", "Tab Bài nộp trong trang làm bài")],
    "rankings": [("rank", "Trang Xếp hạng")],
    "discuss": [("discuss", "Trang Thảo luận"), ("wsdisc", "Tab Thảo luận trong trang làm bài")],
    "pricing": [
        ("store", "Trang Bảng giá"),
        ("plans", "Trang Bảng giá · các gói"),
        ("cmp", "Trang Bảng giá · bảng so sánh"),
        ("faq", "Trang Bảng giá · câu hỏi thường gặp"),
        ("pay", "Hộp thoại thanh toán"),
    ],
}
FAQ_QA = re.compile(r"^faq\.([qa])(\d+)$")
PLACEHOLDER = re.compile(r"\{[a-zA-Z0-9_]+\}")


def placeholders(text: str) -> list[str]:
    return sorted(set(PLACEHOLDER.findall(text or "")))


# --------------------------------------------------------------------------- topic + lesson
def topic_doc(topic: dict[str, Any], lesson_md: str, lesson_md_vi: str) -> dict[str, Any]:
    return {
        "_id": TOPIC_PREFIX + topic["slug"],
        "_type": "topicContent",
        "slug": topic["slug"],
        "course": topic.get("course") or "sql",
        "order": topic["order"],
        "title": topic["title"],
        "titleVi": topic.get("title_vi") or "",
        "description": topic.get("description") or "",
        "descriptionVi": topic.get("description_vi") or "",
        "lessonMd": lesson_md,
        "lessonMdVi": lesson_md_vi,
    }


def topic_from_doc(doc: dict[str, Any]) -> dict[str, Any]:
    """Các cột của bảng `topics` mà Sanity quản lý."""
    return {
        "slug": doc["slug"],
        "title": (doc.get("title") or "").strip(),
        "title_vi": (doc.get("titleVi") or "").strip(),
        "description": (doc.get("description") or "").strip(),
        "description_vi": (doc.get("descriptionVi") or "").strip(),
        "lesson_md": (doc.get("lessonMd") or "").strip(),
        "lesson_md_vi": (doc.get("lessonMdVi") or "").strip(),
    }


# --------------------------------------------------------------------------- quiz
def quiz_doc(quiz: dict[str, Any], topic: dict[str, Any], order: int) -> dict[str, Any]:
    """`quiz` = QuizSpec.model_dump() (dạng đã chuẩn hóa, giống cột quizzes.questions)."""
    questions = []
    for i, q in enumerate(quiz["questions"]):
        common = {
            "_key": f"q{i}",
            "prompt": q["prompt"],
            "promptVi": q.get("prompt_vi") or "",
            "explanation": q["explanation"],
            "explanationVi": q.get("explanation_vi") or "",
        }
        if q.get("kind", "choice") == "order":
            questions.append(
                {**common, "_type": "orderQuestion", "items": list(q["items"]), "itemsVi": list(q.get("items_vi") or []), "code": bool(q.get("code"))}
            )
        else:
            vi = list(q.get("options_vi") or [])
            questions.append(
                {
                    **common,
                    "_type": "choiceQuestion",
                    "options": [
                        {"_key": f"o{j}", "_type": "quizOption", "text": text, "textVi": vi[j] if j < len(vi) else "", "isCorrect": j == q["answer"]}
                        for j, text in enumerate(q["options"])
                    ],
                }
            )
    return {
        "_id": QUIZ_PREFIX + quiz["slug"],
        "_type": "quiz",
        "slug": quiz["slug"],
        "course": topic.get("course") or "sql",
        "order": order,
        "topic": {"_type": "reference", "_ref": TOPIC_PREFIX + topic["slug"]},
        "title": quiz["title"],
        "titleVi": quiz.get("title_vi") or "",
        "questions": questions,
    }


def quiz_from_doc(doc: dict[str, Any]) -> dict[str, Any]:
    """Document Sanity -> dict hợp lệ cho grader.lessons.QuizSpec (cột quizzes.questions)."""
    questions = []
    for q in doc.get("questions") or []:
        base = {
            "prompt": (q.get("prompt") or "").strip(),
            "prompt_vi": (q.get("promptVi") or "").strip(),
            "explanation": (q.get("explanation") or "").strip(),
            "explanation_vi": (q.get("explanationVi") or "").strip(),
        }
        if q.get("_type") == "orderQuestion":
            # Không strip từng dòng: khoảng trắng đầu dòng = thụt lề của câu code.
            items = [i.rstrip() for i in q.get("items") or [] if i.strip()]
            items_vi = [i.rstrip() for i in q.get("itemsVi") or [] if i.strip()]
            questions.append({"kind": "order", **base, "items": items, "items_vi": items_vi, "code": bool(q.get("code"))})
        else:
            opts = q.get("options") or []
            correct = [j for j, o in enumerate(opts) if o.get("isCorrect")]
            vi = [(o.get("textVi") or "").strip() for o in opts]
            questions.append(
                {
                    "kind": "choice",
                    **base,
                    "options": [(o.get("text") or "").strip() for o in opts],
                    "options_vi": vi if any(vi) else [],
                    "answer": correct[0] if len(correct) == 1 else None,  # != 1 đáp án -> QuizSpec báo lỗi
                }
            )
    return {
        "slug": doc["slug"],
        "title": (doc.get("title") or "").strip(),
        "title_vi": (doc.get("titleVi") or "").strip(),
        "questions": questions,
    }


# --------------------------------------------------------------------------- course
def course_doc(key: str, en: dict[str, str], vi: dict[str, str]) -> dict[str, Any]:
    doc: dict[str, Any] = {"_id": COURSE_PREFIX + key, "_type": "course", "key": key}
    for f in COURSE_FIELDS:
        doc[f] = en.get(f"course.{key}.{f}", "")
        doc[f + "Vi"] = vi.get(f"course.{key}.{f}", "")
    doc["skills"] = [s for s in en.get(f"course.{key}.skills", "").split("|") if s]
    doc["skillsVi"] = [s for s in vi.get(f"course.{key}.skills", "").split("|") if s]
    return doc


def course_to_strings(doc: dict[str, Any]) -> tuple[dict[str, str], dict[str, str]]:
    """Document khóa -> key i18n (EN, VI) để web ghép đè. Ô trống không có mặt (web dùng mặc định)."""
    key = doc["key"]
    en: dict[str, str] = {}
    vi: dict[str, str] = {}
    for f in COURSE_FIELDS:
        if (doc.get(f) or "").strip():
            en[f"course.{key}.{f}"] = doc[f].strip()
        if (doc.get(f + "Vi") or "").strip():
            vi[f"course.{key}.{f}"] = doc[f + "Vi"].strip()
    skills = [s.strip() for s in doc.get("skills") or [] if s.strip()]
    skills_vi = [s.strip() for s in doc.get("skillsVi") or [] if s.strip()]
    if skills:
        en[f"course.{key}.skills"] = "|".join(skills)
    if skills_vi:
        vi[f"course.{key}.skills"] = "|".join(skills_vi)
    return en, vi


# --------------------------------------------------------------------------- UI pages
def ui_page_doc(page: str, en: dict[str, str], vi: dict[str, str]) -> dict[str, Any]:
    strings = []
    faq: dict[int, dict[str, str]] = {}
    for prefix, label in UI_PAGES[page]:
        for key in [k for k in en if k.split(".", 1)[0] == prefix]:
            m = FAQ_QA.match(key)
            if m:
                item = faq.setdefault(int(m.group(2)), {})
                item["question" if m.group(1) == "q" else "answer"] = en[key]
                item["questionVi" if m.group(1) == "q" else "answerVi"] = vi.get(key, "")
                continue
            where = label + (" · giữ dấu | để ngăn cách" if "|" in en[key] else "")
            strings.append(
                {
                    "_key": key.replace(".", "_"),
                    "_type": "uiString",
                    "key": key,
                    "where": where,
                    "placeholders": placeholders(en[key]),
                    "en": en[key],
                    "vi": vi.get(key, ""),
                }
            )
    doc: dict[str, Any] = {"_id": UI_PREFIX + page, "_type": "uiPage", "page": page, "strings": strings}
    if page == "pricing":
        doc["faq"] = [{"_key": f"faq{n}", "_type": "faqItem", **faq[n]} for n in sorted(faq)]
    return doc


def ui_page_to_strings(doc: dict[str, Any]) -> tuple[dict[str, str], dict[str, str]]:
    """Document trang -> key i18n (EN, VI). Bỏ ô trống và ô sai biến {x} (web dùng chữ mặc định)."""
    en: dict[str, str] = {}
    vi: dict[str, str] = {}
    for s in doc.get("strings") or []:
        want = sorted(s.get("placeholders") or [])
        for lang, out in (("en", en), ("vi", vi)):
            text = (s.get(lang) or "").strip()
            if text and placeholders(text) == want:
                out[s["key"]] = text
    return en, vi


def faq_from_doc(doc: dict[str, Any]) -> list[dict[str, str]]:
    return [
        {k: (item.get(k) or "").strip() for k in ("question", "questionVi", "answer", "answerVi")}
        for item in doc.get("faq") or []
        if (item.get("question") or item.get("questionVi"))
    ]
