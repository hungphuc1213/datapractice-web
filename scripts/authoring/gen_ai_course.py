# scripts/authoring/gen_ai_course.py
"""Course AI for Data Analyst ("ai"): topic.yaml, SQL problems and quizzes. Lessons are written by hand in problems/ai-*.

    python scripts/authoring/gen_ai_course.py            # everything (problems need the grader PostgreSQL)
    python scripts/authoring/gen_ai_course.py quizzes    # only topic.yaml + quizzes
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ai_quizzes import QUIZZES  # noqa: E402
from gen_python_courses import topic_yaml  # noqa: E402
from theory_quiz_lib import write_quiz  # noqa: E402

ROOT = Path(__file__).resolve().parents[2] / "problems"
COURSE = ("AI for Data Analyst", "AI for Data Analyst")
TOPICS = {
    "ai-llm-foundations": (1301, "LLM Fundamentals for Analysts", "Nền tảng LLM cho người làm phân tích",
                           "Tokens, context window, hallucination, and which analysis tasks suit an AI assistant.",
                           "Token, context window, hallucination và những việc phân tích phù hợp với trợ lý AI."),
    "ai-prompt-engineering": (1302, "Prompt Engineering for Analysis", "Prompt engineering cho phân tích dữ liệu",
                              "Goal, context, rules, output format, examples, and how to test a prompt like an experiment.",
                              "Goal, context, rules, output format, ví dụ mẫu và cách kiểm thử prompt như một thí nghiệm."),
    "ai-assisted-sql": (1303, "AI-assisted SQL", "Viết SQL cùng AI",
                        "Give the schema and grain, then review the draft: fan-out, lost rows and date boundaries.",
                        "Cung cấp schema và grain, rồi review bản nháp: fan-out, mất dòng và biên ngày tháng."),
    "ai-data-cleaning": (1304, "Data Cleaning & Text Classification", "Làm sạch dữ liệu và phân loại text",
                         "Turn free text into a controlled list, deduplicate safely and keep an audit trail.",
                         "Đưa text tự do về danh mục chuẩn, khử trùng lặp an toàn và lưu dấu vết xử lý."),
    "ai-eda-insight": (1305, "EDA & Insight with AI", "EDA và insight cùng AI",
                       "Generate hypotheses, verify AI claims, mix effects, driver analysis and honest wording.",
                       "Tạo giả thuyết, kiểm chứng nhận định của AI, mix effect, driver analysis và cách diễn đạt trung thực."),
    "ai-validation": (1306, "Validation & Evaluation", "Validation và evaluation",
                      "Reconciliation, golden sets, precision and recall, and a review checklist before publishing.",
                      "Đối chiếu số liệu, golden set, precision và recall, checklist review trước khi công bố."),
    "ai-privacy-governance": (1307, "Data Privacy & Governance", "Bảo mật dữ liệu và governance",
                              "Classify data, minimise and mask it, prevent prompt injection and record AI usage.",
                              "Phân loại dữ liệu, tối thiểu hóa và che dữ liệu, phòng prompt injection, ghi nhận việc dùng AI."),
    "ai-workflow": (1308, "AI Workflow & Capstone", "AI workflow và capstone",
                    "From one-off chats to a controlled workflow: semantic layer, agents, human review and ROI.",
                    "Từ các đoạn chat rời rạc đến quy trình có kiểm soát: semantic layer, agent, người duyệt và ROI."),
}


def main() -> int:
    failures = 0
    for slug, meta in TOPICS.items():
        (ROOT / slug).mkdir(parents=True, exist_ok=True)
        (ROOT / slug / "topic.yaml").write_text(topic_yaml(slug, "ai", meta), encoding="utf-8", newline="\n")
    count = 0
    for slug, pair in QUIZZES.items():
        for n, (title, title_vi, questions) in enumerate(pair, 1):
            rows = []
            for i, (en, vi, opts, opts_vi, why, why_vi) in enumerate(questions):
                o, v = opts.split("|"), (opts_vi or opts).split("|")
                assert len(questions) == 5 and len(set(o)) == len(set(v)) == 4, (slug, n, en)
                k = (i * 3 + n) % 4  # the key is not always A in the files; the API shuffles per learner anyway
                rows.append((en, vi, o[-k:] + o[:-k] if k else o, v[-k:] + v[:-k] if k else v, k, why, why_vi))
            write_quiz(slug, n, title, title_vi, rows)
            count += len(rows)
    print(count, "quiz questions")
    if sys.argv[1:] == ["quizzes"]:
        return 0
    from ai_coach import coach
    from ai_problems import DRAFTS, TOPIC_PROBLEMS
    from sql_authoring import check_problem, write_problem

    for slug, problems in TOPIC_PROBLEMS.items():
        for p in problems:
            folder = write_problem(p, ROOT, slug, TOPICS[slug][1:3], COURSE)
            (folder / "starter.sql").write_text(
                f"-- Problem: {p.slug}\n-- Tables: {', '.join(p.tables)}\n-- Bản nháp do AI viết: chạy được nhưng kết quả chưa đúng. Hãy tìm chỗ sai và sửa lại.\n-- AI draft: it runs, but the result is not right yet. Find the mistake and repair it.\n\n"
                + DRAFTS[p.slug], encoding="utf-8", newline="\n")
            coach(folder)
            errors = check_problem(folder)
            print("OK  " if not errors else "FAIL", p.slug, "; ".join(errors), flush=True)
            failures += bool(errors)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
