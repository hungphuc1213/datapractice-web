# scripts/authoring/gen_kpi_story_courses.py
"""Generate the KPI Metrics (kpi, topics 901-908) and Data Storytelling (story, topics 1001-1007) courses:
topic.yaml for every topic and the generated SQL problems (sql-8TN, sql-9TN). Lessons are written by hand;
quizzes by gen_kpi_story_quizzes.py. Topics without problems are lesson + quiz only (MIXED_COURSES in the loader).

Run from the repo root:  python scripts/authoring/gen_kpi_story_courses.py [kpi|story|all] [problems_root]
Without psycopg / sqlglot (author laptop), set SQL_AUTHORING_PSQL="<psql binary>|<socket dir>" to check the
problems with the psql CLI; `sync_problems.py --validate-all` remains the authoritative check.
"""

from __future__ import annotations

import sys
from pathlib import Path

from gen_python_courses import topic_yaml
from sql_authoring import PSQL, check_problem, check_problem_psql, write_problem

KPI_TOPICS = {
    "kpi-metric-kpi-okr": (901, "Metric, KPI & OKR", "Metric, KPI & OKR",
                           "What separates a metric from a KPI and an OKR, SMART goals, leading vs lagging and vanity vs actionable metrics.",
                           "Phân biệt metric, KPI và OKR, mục tiêu SMART, chỉ số leading và lagging, vanity và actionable metric."),
    "kpi-metric-frameworks": (902, "Metric Frameworks: North Star & Guardrails", "Framework metric: North Star & guardrail",
                              "North Star Metric, input metrics, One Metric That Matters and guardrail metrics.",
                              "North Star Metric, input metric, One Metric That Matters và guardrail metric."),
    "kpi-goals-to-metrics": (903, "From Goals to Metrics", "Từ mục tiêu đến metric",
                             "Question first, 5W1H, Goals → Metrics → Data → Evaluation, the seven steps and metric trees.",
                             "Câu hỏi trước, 5W1H, Goals → Metrics → Data → Evaluation, bảy bước và metric tree."),
    "kpi-business-models": (904, "KPIs by Business Model", "KPI theo mô hình kinh doanh",
                            "E-commerce, e-wallet, subscription and marketing KPIs computed in SQL: GMV, AOV, MRR, churn, CTR, ROAS, LTV / CAC.",
                            "KPI của e-commerce, ví điện tử, subscription và marketing tính bằng SQL: GMV, AOV, MRR, churn, CTR, ROAS, LTV / CAC."),
    "kpi-metric-definitions": (905, "Defining Metrics Precisely", "Định nghĩa metric chuẩn",
                               "Numerator, denominator, grain, time window and filters; same name, different metric; the metric dictionary.",
                               "Tử số, mẫu số, grain, khoảng thời gian và bộ lọc; cùng tên khác cách tính; metric dictionary."),
    "kpi-product-growth": (906, "Product & Growth Metrics", "Product & growth metrics",
                           "AARRR, activation, cohort retention D1 / D7 / D30, DAU / MAU stickiness and MAU growth accounting.",
                           "AARRR, activation, retention theo cohort D1 / D7 / D30, stickiness DAU / MAU và growth accounting của MAU."),
    "kpi-variance-analysis": (907, "Explaining KPI Changes", "Phân tích biến động KPI",
                              "Variance vs target and last period, volume × rate decomposition, mix effect, driver trees and drill-down.",
                              "Chênh lệch so với target và kỳ trước, phân rã volume × rate, mix effect, driver tree và drill-down."),
    "kpi-targets-monitoring": (908, "Setting Targets & Monitoring KPIs", "Đặt target & theo dõi KPI",
                               "Target-setting methods, seasonal targets, alert thresholds, KPI scorecards and update frequency.",
                               "Các cách đặt target, target theo mùa vụ, ngưỡng cảnh báo, KPI scorecard và tần suất cập nhật."),
}

STORY_TOPICS = {
    "story-what-is-storytelling": (1001, "What Is Data Storytelling?", "Data storytelling là gì?",
                                   "Data + narrative + visuals, facts vs insights, and when a story helps or hurts.",
                                   "Data + narrative + visuals, fact và insight, khi nào câu chuyện giúp ích và khi nào không."),
    "story-audience-big-idea": (1002, "Audience & Big Idea", "Audience & big idea",
                                "What each audience cares about, data literacy, the one-sentence big idea and the one-minute story.",
                                "Mỗi đối tượng quan tâm điều gì, mức hiểu dữ liệu, big idea một câu và one-minute story."),
    "story-structure": (1003, "Story Structure: SCQA & Pyramid", "Cấu trúc câu chuyện: SCQA & Pyramid",
                        "Beginning / middle / end, Situation-Complication-Question-Answer and the Pyramid Principle.",
                        "Mở đầu / thân bài / kết thúc, Situation-Complication-Question-Answer và Pyramid Principle."),
    "story-narrative-techniques": (1004, "Narrative Flow & Techniques", "Mạch kể & kỹ thuật",
                                   "Chronological vs lead with the ending, horizontal / vertical logic, storyboards, divergences and hidden gems.",
                                   "Theo trình tự hay lead with the ending, horizontal / vertical logic, storyboard, divergence và hidden gem."),
    "story-insight-to-action": (1005, "From Insight to Recommendation", "Từ insight đến đề xuất",
                                "So what? → Now what?, backing insights with data, conclusions vs hypotheses and actionable recommendations.",
                                "So what? → Now what?, insight có bằng chứng, kết luận và giả thuyết, đề xuất hành động được."),
    "story-visual-storytelling": (1006, "Visual Storytelling", "Visual storytelling",
                                  "Focus attention, declutter, message titles, annotations, colour with meaning and telling the truth.",
                                  "Hướng sự chú ý, loại bỏ rối mắt, tiêu đề thông điệp, chú thích, màu có ý nghĩa và nói sự thật."),
    "story-formats-delivery": (1007, "Formats & Delivery", "Hình thức & trình bày",
                               "Single chart, deck, memo, dashboard or update message; presenting live and handling tough questions.",
                               "Một biểu đồ, bộ slide, memo, dashboard hay tin nhắn cập nhật; trình bày trực tiếp và xử lý câu hỏi khó."),
}

COURSE_TITLES = {"kpi": ("KPI Metrics", "KPI Metrics"), "story": ("Data Storytelling", "Data Storytelling")}


def build(course: str, topics: dict, problems: dict, root: Path) -> int:
    failures = 0
    for slug, meta in topics.items():
        (root / slug).mkdir(parents=True, exist_ok=True)
        (root / slug / "topic.yaml").write_text(topic_yaml(slug, course, meta), encoding="utf-8")
        for p in problems.get(slug, []):
            folder = write_problem(p, root, slug, (meta[1], meta[2]), COURSE_TITLES[course])
            errors = check_problem_psql(p, folder) if PSQL else check_problem(folder)
            print(("OK  " if not errors else "FAIL"), p.slug, "; ".join(errors))
            failures += bool(errors)
    return failures


def main() -> int:
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    root = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parents[2] / "problems"
    failures = 0
    if which in ("kpi", "all"):
        from kpi_problems import TOPIC_PROBLEMS as K

        failures += build("kpi", KPI_TOPICS, K, root)
    if which in ("story", "all"):
        from story_problems import TOPIC_PROBLEMS as S

        failures += build("story", STORY_TOPICS, S, root)
    print("failures:", failures)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
