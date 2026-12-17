# scripts/sanity/check_roundtrip.py
"""Kiểm tra hai chiều: nội dung trên Sanity (hoặc file import) đổi ngược lại phải KHỚP 100% với Git.

    python scripts/sanity/check_roundtrip.py build/sanity-import.ndjson       # kiểm file trước khi nạp
    python scripts/sanity/check_roundtrip.py build/sanity-export/data.ndjson  # kiểm sau khi nạp

Lấy dữ liệu đã nạp: (trong apps/studio)
    npx sanity dataset export production ../../build/sanity-export.tar.gz --no-assets --no-drafts
    (rồi giải nén: tar -xzf build/sanity-export.tar.gz -C build/sanity-export --strip-components 1)

So sánh: topic (title, mô tả, lesson EN/VI), quiz (đúng như cột quizzes.questions, kể cả đáp án),
chữ của 12 khóa và 5 trang, FAQ. Thoát mã 1 nếu có khác biệt.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(ROOT / "packages" / "grader")]

from build_import import COURSE_KEYS, load_i18n  # noqa: E402
from content_map import FAQ_QA, UI_PAGES, course_to_strings, faq_from_doc, quiz_from_doc, section_of, topic_from_doc, ui_page_to_strings  # noqa: E402
from grader.lessons import QuizSpec, load_topic_learning  # noqa: E402


def main(path: str) -> int:
    docs = [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]
    docs = [d for d in docs if not d["_id"].startswith("drafts.")]
    by_id = {d["_id"]: d for d in docs}
    errors: list[str] = []

    def same(label: str, want, got) -> None:
        if want != got:
            errors.append(f"{label}: Git={json.dumps(want, ensure_ascii=False)[:160]} | Sanity={json.dumps(got, ensure_ascii=False)[:160]}")

    n_topics = n_quizzes = 0
    for topic_dir in sorted(p for p in (ROOT / "problems").iterdir() if (p / "topic.yaml").is_file()):
        topic = yaml.safe_load((topic_dir / "topic.yaml").read_text(encoding="utf-8"))
        learning = load_topic_learning(topic_dir)
        doc = by_id.get("private.topic." + topic["slug"])
        if not doc:
            errors.append(f"thiếu chủ đề {topic['slug']}")
            continue
        n_topics += 1
        got = topic_from_doc(doc)
        want = {
            "slug": topic["slug"],
            "title": topic["title"].strip(),
            "title_vi": (topic.get("title_vi") or "").strip(),
            "description": (topic.get("description") or "").strip(),
            "description_vi": (topic.get("description_vi") or "").strip(),
            "lesson_md": learning.lesson_md,
            "lesson_md_vi": learning.lesson_md_vi,
        }
        for k in want:
            same(f"{topic['slug']}.{k}", want[k], got[k])
        for quiz in learning.quizzes:
            qdoc = by_id.get("private.quiz." + quiz.slug)
            if not qdoc:
                errors.append(f"thiếu quiz {quiz.slug}")
                continue
            n_quizzes += 1
            if qdoc.get("topic", {}).get("_ref") != doc["_id"]:
                errors.append(f"quiz {quiz.slug}: sai chủ đề")
            try:
                got_q = QuizSpec.model_validate(quiz_from_doc(qdoc)).model_dump(mode="json")
            except Exception as exc:  # noqa: BLE001
                errors.append(f"quiz {quiz.slug}: không hợp lệ: {exc}")
                continue
            same(f"quiz {quiz.slug}", quiz.model_dump(mode="json"), got_q)

    en, vi = load_i18n()
    for key in COURSE_KEYS:
        doc = by_id.get("course-" + key)
        if not doc:
            errors.append(f"thiếu khóa {key}")
            continue
        got_en, got_vi = course_to_strings(doc)
        want_en = {k: v for k, v in en.items() if k.startswith(f"course.{key}.") and v}
        want_vi = {k: v for k, v in vi.items() if k.startswith(f"course.{key}.") and v}
        same(f"khóa {key} (EN)", want_en, got_en)
        same(f"khóa {key} (VI)", want_vi, got_vi)

    for page in UI_PAGES:
        sections = sorted((d for d in docs if d["_type"] == "uiSection" and d.get("page") == page), key=lambda d: d.get("order", 0))
        if not sections:
            errors.append(f"thiếu chữ giao diện trang {page}")
            continue
        got_en: dict[str, str] = {}
        got_vi: dict[str, str] = {}
        got_faq: list[dict[str, str]] = []
        for d in sections:
            e, v = ui_page_to_strings(d)
            got_en.update(e)
            got_vi.update(v)
            got_faq += faq_from_doc(d)
        keys = [k for k in en if section_of(page, k) and not FAQ_QA.match(k)]
        same(f"trang {page} (EN)", {k: en[k] for k in keys if en[k]}, got_en)
        same(f"trang {page} (VI)", {k: vi[k] for k in keys if vi[k]}, got_vi)
        if page == "pricing":
            nums = sorted({int(FAQ_QA.match(k).group(2)) for k in en if FAQ_QA.match(k)})
            want_faq = [
                {"question": en[f"faq.q{n}"], "questionVi": vi[f"faq.q{n}"], "answer": en[f"faq.a{n}"], "answerVi": vi[f"faq.a{n}"]}
                for n in nums
            ]
            same("FAQ", want_faq, got_faq)

    print(f"Đã so: {n_topics} chủ đề, {n_quizzes} quiz, {len(COURSE_KEYS)} khóa, {len(UI_PAGES)} trang.")
    if errors:
        print(f"KHÁC BIỆT ({len(errors)}):")
        for e in errors[:50]:
            print("  -", e)
        return 1
    print("KHỚP 100% với Git.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        raise SystemExit(2)
    raise SystemExit(main(sys.argv[1]))
