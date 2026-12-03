# scripts/authoring/pyi_problems.py
"""Python for Intermediate (pyi, python-8kn): topic metadata and the problems of every topic."""

from __future__ import annotations

from pyi_problems_a import TOPIC_PROBLEMS as _A
from pyi_problems_b import TOPIC_PROBLEMS as _B

PYI_TOPICS = {
    "pyi-comprehensions": (801, "Comprehensions & Pythonic Iteration", "Comprehension & cách lặp kiểu Python",
                           "List / dict / set comprehensions, zip, sorting with key functions, any / all and nested comprehensions.",
                           "List / dict / set comprehension, zip, sắp xếp bằng hàm key, any / all và comprehension lồng nhau."),
    "pyi-functions": (802, "Functions in Depth", "Hàm nâng cao",
                      "*args, mutable defaults, functions as values, closures, pure functions and keyword-only parameters.",
                      "*args, giá trị mặc định khả biến, hàm là giá trị, closure, hàm thuần và tham số chỉ truyền theo tên."),
    "pyi-errors": (803, "Errors & Data Validation", "Lỗi & kiểm tra dữ liệu",
                   "try / except / else, catching the right exception, raising errors, custom exceptions and validating input rows.",
                   "try / except / else, bắt đúng exception, raise lỗi, exception tự định nghĩa và kiểm tra dữ liệu đầu vào."),
    "pyi-datetime-regex": (804, "Dates, Times & Regular Expressions", "Ngày giờ & biểu thức chính quy",
                           "datetime parsing and formatting, timedelta, ISO weeks, business days and regex for extracting and cleaning text.",
                           "Đọc và định dạng datetime, timedelta, tuần ISO, ngày làm việc và regex để trích xuất, làm sạch văn bản."),
    "pyi-collections": (805, "The collections Module", "Module collections",
                        "Counter, defaultdict, heapq, sets for fast lookups, ranking and generators for streaming data.",
                        "Counter, defaultdict, heapq, set để tra cứu nhanh, xếp hạng và generator cho dữ liệu dạng luồng."),
    "pyi-files": (806, "Working with CSV & JSON Files", "Làm việc với file CSV & JSON",
                  "csv.DictReader, json.loads / dumps, flattening nested JSON, exploding line items and joining two sources.",
                  "csv.DictReader, json.loads / dumps, làm phẳng JSON lồng nhau, tách từng dòng món và ghép hai nguồn dữ liệu."),
    "pyi-oop": (807, "Classes & Objects", "Class & đối tượng",
                "Classes, attributes and methods, __repr__, instance vs class attributes, inheritance and dataclasses.",
                "Class, thuộc tính và phương thức, __repr__, thuộc tính đối tượng và thuộc tính class, kế thừa và dataclass."),
    "pyi-numpy-pipeline": (808, "NumPy & a Mini Data Pipeline", "NumPy & một pipeline dữ liệu nhỏ",
                           "Arrays, vectorized arithmetic, boolean masks, np.where, axis aggregation, NaN and an end-to-end pipeline.",
                           "Mảng, phép tính vector hóa, mặt nạ boolean, np.where, tổng hợp theo trục, NaN và một pipeline trọn vẹn."),
}

TOPIC_PROBLEMS = {**_A, **_B}
