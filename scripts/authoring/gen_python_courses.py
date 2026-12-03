# scripts/authoring/gen_python_courses.py
"""Generate the Python for Beginner (pyb, python-7kn) and Python for Intermediate (pyi, python-8kn) courses:
topic.yaml + every problem folder, then grade each problem with grader.local.

Run from the repo root:  python scripts/authoring/gen_python_courses.py [pyb|pyi|all] [problems_root]
Lessons (lesson.md / lesson.vi.md) are written by hand; quizzes by gen_pyb_quizzes.py / gen_pyi_quizzes.py.
"""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))

from pyfunc_authoring import check_problem, write_problem  # noqa: E402

PYB_TOPICS = {
    "pyb-basics": (701, "Python Basics: Variables, Types & Operators", "Python cơ bản: biến, kiểu dữ liệu & toán tử",
                   "Values, variables, int / float / str / bool, type conversion, arithmetic, rounding and your first functions.",
                   "Giá trị, biến, int / float / str / bool, chuyển kiểu, phép tính, làm tròn và những hàm đầu tiên."),
    "pyb-strings": (702, "Working with Strings", "Làm việc với chuỗi",
                    "Indexes and slices, strip / split / join / replace, f-strings and number formatting for business text.",
                    "Chỉ số và cắt chuỗi, strip / split / join / replace, f-string và định dạng số cho dữ liệu văn bản."),
    "pyb-conditions": (703, "Conditions & Logic", "Điều kiện & logic",
                       "Comparisons, and / or / not, if / elif / else, boundaries, truthiness and None in business rules.",
                       "So sánh, and / or / not, if / elif / else, giá trị biên, truthiness và None trong quy tắc kinh doanh."),
    "pyb-loops": (704, "Loops", "Vòng lặp",
                  "for and range, enumerate, the accumulator pattern, while, break / continue and early return.",
                  "for và range, enumerate, mẫu tích lũy, while, break / continue và return sớm."),
    "pyb-lists": (705, "Lists & Tuples", "List & tuple",
                  "Indexing, slicing, append / remove, sorted vs sort, built-ins, copies, tuples and unpacking.",
                  "Chỉ số, cắt đoạn, append / remove, sorted và sort, hàm có sẵn, bản sao, tuple và unpacking."),
    "pyb-dicts": (706, "Dictionaries & Sets", "Dictionary & set",
                  "Lookups with get, counting and grouping with dicts, nested dicts, sorting dicts and set operations.",
                  "Tra cứu bằng get, đếm và gom nhóm bằng dict, dict lồng nhau, sắp xếp dict và phép toán trên set."),
    "pyb-functions": (707, "Functions", "Hàm",
                      "def and return, default and keyword arguments, several return values, scope and small helpers.",
                      "def và return, đối số mặc định và theo tên, trả về nhiều giá trị, phạm vi biến và hàm phụ."),
    "pyb-case-orders": (708, "Case Study: Order Data", "Case study: dữ liệu đơn hàng",
                        "A list of order records: clean, filter, group, rank and handle bad rows with try / except.",
                        "Danh sách bản ghi đơn hàng: làm sạch, lọc, gom nhóm, xếp hạng và xử lý dòng lỗi bằng try / except."),
}


def topic_yaml(slug: str, course: str, meta: tuple) -> str:
    order, title, title_vi, desc, desc_vi = meta
    doc = {"slug": slug, "title": title, "order": order, "course": course, "description": desc,
           "title_vi": title_vi, "description_vi": desc_vi}
    return f"# problems/{slug}/topic.yaml\n" + yaml.safe_dump(doc, allow_unicode=True, sort_keys=False, width=200)


def build(course: str, topics: dict, problems: dict, root: Path) -> int:
    failures = 0
    for slug, meta in topics.items():
        (root / slug).mkdir(parents=True, exist_ok=True)
        (root / slug / "topic.yaml").write_text(topic_yaml(slug, course, meta), encoding="utf-8")
        for p in problems.get(slug, []):
            folder = write_problem(p, root, slug, (meta[1], meta[2]))
            errors = check_problem(folder)
            print(("OK  " if not errors else "FAIL"), p.slug, "; ".join(errors))
            failures += bool(errors)
    return failures


def main() -> int:
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    root = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parents[2] / "problems"
    failures = 0
    if which in ("pyb", "all"):
        from pyb_problems_a import TOPIC_PROBLEMS as A
        from pyb_problems_b import TOPIC_PROBLEMS as B

        failures += build("pyb", PYB_TOPICS, {**A, **B}, root)
    if which in ("pyi", "all"):
        from pyi_problems import PYI_TOPICS, TOPIC_PROBLEMS as C

        failures += build("pyi", PYI_TOPICS, C, root)
    print("failures:", failures)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
