# scripts/authoring/gen_sqlx.py
"""Generate the topics added to SQL Fundamentals ('sql') and Intermediate SQL ('sqli') on 2026-12-17:
topic.yaml + generated SQL problems. Lessons are hand-written (lesson.md / lesson.vi.md); quizzes: gen_sqlx_quizzes.py.

Run from the repo root:  python scripts/authoring/gen_sqlx.py [module ...] [--root problems]
With SQL_AUTHORING_PSQL="<psql>|<socket dir>" problems are checked with the psql CLI; sync_problems.py validates them again.
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

import yaml

from sql_authoring import PSQL, check_problem, check_problem_psql, write_problem

COURSE_TITLES = {"sql": ("SQL Fundamentals", "SQL Fundamentals"), "sqli": ("Intermediate SQL", "Intermediate SQL")}

# slug: (course, order, title, title_vi, description, description_vi, problem module or None)
TOPICS = {
    "sql-database-basics": ("sql", 1, "Databases & SQL: First Steps", "Database & SQL nhập môn",
                            "Relational databases, tables, rows and columns, primary and foreign keys, PostgreSQL data types, reading a schema and how practice works here.",
                            "Database quan hệ, bảng, dòng và cột, primary key và foreign key, kiểu dữ liệu PostgreSQL, đọc schema và cách luyện tập trên web.",
                            None),
    "sql-date-time-functions": ("sql", 4, "Date & Time Functions", "Xử lý ngày giờ",
                                "DATE_TRUNC, EXTRACT, INTERVAL, AGE and TO_CHAR; grouping by week, month and quarter; half-open date ranges and durations.",
                                "DATE_TRUNC, EXTRACT, INTERVAL, AGE và TO_CHAR; gom theo tuần, tháng, quý; khoảng ngày nửa mở và tính thời lượng.",
                                "sqlx_datetime"),
    "sql-strings-nulls-casting": ("sql", 5, "Strings, NULLs & Casting", "Chuỗi, NULL & ép kiểu",
                                  "COALESCE and NULLIF, CAST, SPLIT_PART, ILIKE, CONCAT_WS, REGEXP_REPLACE, safe division and rounding.",
                                  "COALESCE và NULLIF, CAST, SPLIT_PART, ILIKE, CONCAT_WS, REGEXP_REPLACE, chia an toàn và làm tròn.",
                                  "sqlx_strings"),
    "sql-sales-case-study": ("sql", 7, "Case Study: Sales Report", "Case study: báo cáo bán hàng",
                             "Put SELECT, GROUP BY and JOIN together on one grocery dataset: revenue by category, top customers, basket size and a city report.",
                             "Kết hợp SELECT, GROUP BY và JOIN trên một bộ dữ liệu siêu thị: doanh thu theo danh mục, khách hàng top, kích thước giỏ hàng và báo cáo theo thành phố.",
                             "sqlx_sales_case"),
    "sql-set-ops-grouping": ("sqli", 12, "Set Operations & Advanced GROUP BY", "Set operations & GROUP BY nâng cao",
                             "INTERSECT and EXCEPT, GROUPING SETS, ROLLUP and CUBE, the GROUPING() function, FILTER (WHERE …) and pivot reports with subtotals.",
                             "INTERSECT và EXCEPT, GROUPING SETS, ROLLUP và CUBE, hàm GROUPING(), FILTER (WHERE …) và báo cáo pivot có tổng phụ.",
                             "sqlx_setops"),
    "sql-window-advanced": ("sqli", 14, "Advanced Window Functions", "Window function nâng cao",
                            "ROWS vs RANGE frames, PERCENT_RANK and CUME_DIST, PERCENTILE_CONT, gaps & islands, sessionization and keeping the latest record.",
                            "Frame ROWS và RANGE, PERCENT_RANK và CUME_DIST, PERCENTILE_CONT, gaps & islands, sessionization và lấy bản ghi mới nhất.",
                            "sqlx_window_adv"),
    "sql-funnel-conversion": ("sqli", 16, "Funnel & Conversion Analysis", "Funnel & conversion",
                              "Step-by-step funnels, ordered funnels, step and overall conversion, time to convert and a calendar spine with generate_series.",
                              "Funnel theo bước, funnel có thứ tự, tỉ lệ chuyển đổi từng bước và toàn phễu, time to convert và dãy ngày với generate_series.",
                              "sqlx_funnel"),
    "sql-query-performance": ("sqli", 18, "Query Performance & Clean SQL", "Hiệu năng & viết SQL sạch",
                              "How PostgreSQL runs a query, EXPLAIN, indexes, filters that can use an index, avoiding SELECT * and a style guide for readable SQL.",
                              "PostgreSQL chạy query thế nào, EXPLAIN, index, điều kiện lọc dùng được index, tránh SELECT * và quy ước viết SQL dễ đọc.",
                              None),
    "sql-business-review-case-study": ("sqli", 19, "Case Study: E-commerce Business Review", "Case study: business review e-commerce",
                                       "A monthly business review in SQL: revenue trend and MoM growth, new vs returning customers, top cities per quarter and repeat purchase.",
                                       "Business review hằng tháng bằng SQL: xu hướng doanh thu và MoM, khách mới và khách quay lại, top thành phố mỗi quý và mua lặp lại.",
                                       "sqlx_review_case"),
}

# Existing topics: new order only (content unchanged).
REORDER = {"intro-to-sql": 2, "aggregate-and-built-in-functions": 3, "joins-and-unions": 6,
           "subqueries-and-ctes": 11, "window-functions": 13, "data-cleaning": 15, "cohort-and-rfm-analysis": 17}


def topic_yaml(slug: str, meta: tuple) -> str:
    course, order, title, title_vi, desc, desc_vi, _ = meta
    doc = {"slug": slug, "title": title, "order": order, "course": course, "description": desc,
           "title_vi": title_vi, "description_vi": desc_vi}
    return f"# problems/{slug}/topic.yaml\n" + yaml.safe_dump(doc, allow_unicode=True, sort_keys=False, width=200)


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    root = Path(sys.argv[sys.argv.index("--root") + 1]) if "--root" in sys.argv else Path(__file__).resolve().parents[2] / "problems"
    if "--root" in sys.argv:
        args = [a for a in args if a != str(root)]
    failures = 0
    for slug, meta in TOPICS.items():
        (root / slug).mkdir(parents=True, exist_ok=True)
        (root / slug / "topic.yaml").write_text(topic_yaml(slug, meta), encoding="utf-8")
        module = meta[6]
        if not module or (args and module not in args):
            continue
        for p in importlib.import_module(module).PROBLEMS:
            folder = write_problem(p, root, slug, (meta[2], meta[3]), COURSE_TITLES[meta[0]])
            errors = check_problem_psql(p, folder) if PSQL else check_problem(folder)
            print(("OK  " if not errors else "FAIL"), p.slug, "; ".join(errors), flush=True)
            failures += bool(errors)
    print("failures:", failures)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
