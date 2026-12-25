# scripts/sanity/content_map.py
"""Chuyển đổi hai chiều giữa nội dung trong Git và document Sanity (architecture.md §12).

Git -> Sanity: topic_doc(), quiz_doc(), course_doc(), ui_page_doc()   (dùng bởi build_import.py)
Sanity -> dạng DB/Git: topic_from_doc(), quiz_from_doc(), ...        (dùng bởi check_roundtrip.py, và API ở bước 4)

Chỉ dùng thư viện chuẩn: chạy được ở máy dev, trong CI và trong container API.
"""

from __future__ import annotations

import re
from fnmatch import fnmatchcase
from typing import Any

TOPIC_PREFIX = "private.topic."
QUIZ_PREFIX = "private.quiz."
COURSE_PREFIX = "course-"
UI_PREFIX = "ui-"

COURSE_FIELDS = ("title", "tagline", "description", "short")  # + skills (chuỗi "a|b|c" trong i18n)

# Chữ giao diện: mỗi trang chia thành nhiều MỤC (document uiSection, ID ui-<trang>-<mục>), đặt tên theo vị trí trên web.
# Mỗi mục: (mã, tiêu đề, mẫu key kiểu glob). Key thuộc mục ĐẦU TIÊN có mẫu khớp. Thứ tự = thứ tự hiện trong Studio.
UI_PAGES: dict[str, str] = {
    "courses": "Trang Khóa học",
    "submissions": "Bài nộp",
    "rankings": "Xếp hạng",
    "discuss": "Thảo luận",
    "pricing": "Bảng giá & thanh toán",
}
UI_SECTIONS: dict[str, list[tuple[str, str, list[str]]]] = {
    "courses": [
        ("menu", "Menu đầu trang", ["nav.*"]),
        ("hero", "Đầu trang: tiêu đề, lời chào, số liệu", ["courses.eyebrow", "courses.title", "courses.subtitle", "catalog.guestTitle",
                                                       "catalog.signIn", "catalog.haveAccount", "catalog.signInLink", "catalog.g.*"]),
        ("progress", "Tiến độ của tôi & gợi ý khóa tiếp theo", ["catalog.continueEyebrow", "catalog.resume", "catalog.streak", "catalog.days",
                                                               "catalog.solvedAll", "catalog.rank", "catalog.certs", "catalog.recommended*",
                                                               "catalog.suggest*", "catalog.redoOnboarding"]),
        ("path", "Lộ trình học, bộ lọc, tìm kiếm", ["catalog.path*", "catalog.track.*", "catalog.view*", "catalog.filter*", "catalog.type.*",
                                                    "catalog.search*", "catalog.clear", "catalog.empty", "catalog.reset"]),
        ("cards", "Thẻ khóa học (nhãn, nút)", ["courses.*", "catalog.*"]),
        ("why", "Khối 'Vì sao chọn LYDATA'", ["why.*"]),
        ("daily", "Thử thách hôm nay & Top tuần", ["spot.*"]),
        ("testimonials", "Học viên nói gì", ["testi.*"]),
        ("hub", "Trang một khóa: danh sách đề & bộ lọc", ["hub.*", "filter.*"]),
        ("enroll", "Trang một khóa: ghi danh", ["enroll.*"]),
        ("calendar", "Trang một khóa: lịch luyện tập", ["cal.*"]),
        ("theory", "Khóa lý thuyết: hướng dẫn cách học", ["fnd.*"]),
    ],
    "submissions": [
        ("list", "Trang Bài nộp của tôi", ["sub.*"]),
        ("tab", "Tab Bài nộp trong trang làm bài", ["wssub.*"]),
    ],
    "rankings": [
        ("header", "Đầu trang & các tab tuần / tháng", ["rank.eyebrow", "rank.title", "rank.week", "rank.month", "rank.all", "rank.h.*",
                                                      "rank.learners", "rank.scored", "rank.countLine", "rank.since"]),
        ("rules", "Cách tính điểm", ["rank.rule", "rank.how", "rank.timeRule", "rank.revealRule", "rank.tieRule", "rank.staffNote",
                                     "rank.earn*", "rank.perProblem", "rank.pts"]),
        ("podium", "Top 3 (bục vinh danh)", ["rank.winners", "rank.place*", "rank.podium.*"]),
        ("me", "Thứ hạng của tôi & thông báo", ["rank.noPoints", "rank.guest", "rank.youLead", "rank.gap", "rank.solveCta",
                                                "rank.notRanked", "rank.empty", "rank.weekEmpty"]),
        ("table", "Bảng xếp hạng (cột, dòng)", ["rank.*"]),
    ],
    "discuss": [
        ("list", "Danh sách bài viết & bộ lọc", ["discuss.eyebrow", "discuss.title", "discuss.new", "discuss.search", "discuss.all",
                                                "discuss.announcement", "discuss.bug", "discuss.idea", "discuss.problem", "discuss.empty",
                                                "discuss.instructor", "discuss.securityNote"]),
        ("compose", "Viết bài mới", ["discuss.createError", "discuss.newPost", "discuss.close", "discuss.*Ph", "discuss.topic*"]),
        ("comments", "Bình luận", ["discuss.comment*", "discuss.deleteComment"]),
        ("locked", "Thảo luận của bài tập (khóa đến khi giải xong)", ["discuss.*"]),
        ("tab", "Tab Thảo luận trong trang làm bài", ["wsdisc.*"]),
    ],
    "pricing": [
        ("hero", "Đầu trang & lời kêu gọi", ["store.eyebrow", "store.title", "store.subtitle", "store.readyTitle", "store.readySubtitle",
                                            "store.startFree", "plans.headline*", "plans.sub"]),
        ("plans", "Chọn gói & thời hạn", ["store.free", "store.forever", "store.current", "store.individual", "store.student", "store.month*",
                                          "store.perMonth", "store.best", "store.soon", "store.studentNote", "store.pickPlan", "store.save",
                                          "store.*total", "store.billedMonthly", "store.includes", "store.cardTitle", "store.checkoutSoon",
                                          "store.contactToUpgrade", "store.footnote*", "plans.current*", "plans.extend*", "plans.from",
                                          "plans.oneMonth", "plans.noDiscount", "plans.oneTime", "plans.pickFirst", "plans.keepFree"]),
        ("benefits", "Quyền lợi từng gói", ["store.f.*", "store.everything", "store.included", "store.notIncluded"]),
        ("compare", "Bảng so sánh Free / Premium", ["cmp.*", "plans.compareTitle", "plans.bothInclude", "plans.included*", "plans.tab.*"]),
        ("access", "Nội dung trong từng gói", ["store.access.*", "store.*"]),
        ("trust", "Khối 'Thanh toán đơn giản' & Zalo", ["plans.*"]),
        ("faq", "Câu hỏi thường gặp", ["faq.*"]),
        ("pay-form", "Thanh toán · bước 1: thông tin đăng ký", ["pay.title", "pay.back", "pay.close", "pay.formTitle", "pay.f.*", "pay.pickBank*",
                                                               "pay.proof*", "pay.next", "pay.cta", "pay.footnote"]),
        ("pay-otp", "Thanh toán · xác thực email trường", ["pay.otp.*"]),
        ("pay-transfer", "Thanh toán · bước 2: chuyển khoản & cảm ơn", ["pay.qrAlt", "pay.noQr", "pay.scan", "pay.bank", "pay.account*",
                                                                       "pay.amount", "pay.memo*", "pay.expires", "pay.done", "pay.copy*",
                                                                       "pay.thanks*", "pay.banner.*"]),
        ("pay-zalo", "Thanh toán · tư vấn Zalo", ["pay.zalo.*"]),
        ("pay-errors", "Thanh toán · thông báo lỗi", ["pay.*"]),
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
        if q.get("image"):
            common |= {"image": q["image"], "imageAlt": q.get("image_alt") or "", "imageAltVi": q.get("image_alt_vi") or ""}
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
            "image": (q.get("image") or "").strip(),
            "image_alt": (q.get("imageAlt") or "").strip(),
            "image_alt_vi": (q.get("imageAltVi") or "").strip(),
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
def section_of(page: str, key: str) -> str | None:
    for sid, _title, patterns in UI_SECTIONS[page]:
        if any(fnmatchcase(key, pat) for pat in patterns):
            return sid
    return None


def ui_section_docs(page: str, en: dict[str, str], vi: dict[str, str]) -> list[dict[str, Any]]:
    """Các document uiSection của một trang (thứ tự = thứ tự trong UI_SECTIONS)."""
    sections = {sid: {"title": title, "strings": [], "faq": {}} for sid, title, _ in UI_SECTIONS[page]}
    for key in en:
        sid = section_of(page, key)
        if sid is None:
            continue
        m = FAQ_QA.match(key)
        if m:
            item = sections[sid]["faq"].setdefault(int(m.group(2)), {})
            item["question" if m.group(1) == "q" else "answer"] = en[key]
            item["questionVi" if m.group(1) == "q" else "answerVi"] = vi.get(key, "")
            continue
        sections[sid]["strings"].append(
            {
                "_key": key.replace(".", "_"),
                "_type": "uiString",
                "key": key,
                "note": "Giữ dấu | để ngăn cách các mục" if "|" in en[key] else "",
                "placeholders": placeholders(en[key]),
                "en": en[key],
                "vi": vi.get(key, ""),
            }
        )
    docs = []
    for order, (sid, sec) in enumerate(sections.items()):
        if not sec["strings"] and not sec["faq"]:
            continue
        doc: dict[str, Any] = {
            "_id": f"{UI_PREFIX}{page}-{sid}",
            "_type": "uiSection",
            "page": page,
            "section": sid,
            "title": sec["title"],
            "order": order,
            "strings": sec["strings"],
        }
        if sec["faq"]:
            doc["faq"] = [{"_key": f"faq{n}", "_type": "faqItem", **sec["faq"][n]} for n in sorted(sec["faq"])]
        docs.append(doc)
    return docs


def ui_page_to_strings(doc: dict[str, Any]) -> tuple[dict[str, str], dict[str, str]]:
    """Document uiSection -> key i18n (EN, VI). Bỏ ô trống và ô sai biến {x} (web dùng chữ mặc định)."""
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
