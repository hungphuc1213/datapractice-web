# scripts/authoring/gen_pbi_fundamentals.py
"""Generate the 31 graded problems of Power BI Fundamentals (course "pbi") from the seeded UrbanCart dataset
(scripts/authoring/urbancart.py). Decision 2026-12-16: everything is practised on the web, no Power BI Desktop:

  topic 2 (Power Query)       mode "pq":  the learner builds a query step by step (JSON), grader/powerquery.py
  topics 3-6 (model, DAX...)  mode "dax": the learner writes measures / calculated columns, grader/dax.py evaluates
                                          them on the problem's table visual

Test data: Test 1 (visible) = UrbanCart at 1/4 size; the hidden test = another UrbanCart (other seed, smaller), so a
typed-in number never passes. Lessons, quizzes and topic.yaml are written by hand.

    python scripts/authoring/gen_pbi_fundamentals.py --root .
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import urbancart as uc  # noqa: E402

VISIBLE = (uc.SEED, 0.25)
HIDDEN = (7177, 0.15)
COURSE = "Power BI Fundamentals"
TOPICS = {
    "pbi-power-query": ("Data Preparation with Power Query", "Chuẩn hóa dữ liệu với Power Query"),
    "pbi-data-modeling": ("Dimensional Modeling", "Dimensional Modeling"),
    "pbi-dax-basics": ("DAX & Evaluation Context", "DAX & Evaluation Context"),
    "pbi-visualization": ("Report Design & Interactivity", "Thiết kế báo cáo & tương tác"),
    "pbi-case-study": ("Deployment, Governance & Capstone", "Triển khai, quản trị & Capstone"),
}
DIFF_VI = {"easy": "dễ", "medium": "trung bình", "hard": "khó"}

SCHEMA: dict[str, dict[str, str]] = {
    "orders_raw": {"order_id": "TEXT", "order_date": "DATE", "ship_date": "DATE", "customer_id": "TEXT",
                   "product_id": "TEXT", "channel_id": "INTEGER", "quantity": "INTEGER", "unit_price": "BIGINT",
                   "discount_pct": "INTEGER", "status": "TEXT"},
    "customers_raw": {"customer_id": "TEXT", "full_name": "TEXT", "gender": "TEXT", "birth_year": "INTEGER",
                      "city": "TEXT", "segment": "TEXT", "signup_date": "DATE"},
    "products": {"product_id": "TEXT", "product_name": "TEXT", "category": "TEXT", "subcategory": "TEXT",
                 "brand": "TEXT", "unit_cost": "BIGINT", "list_price": "BIGINT"},
    "channels": {"channel_id": "INTEGER", "channel_name": "TEXT"},
    "fact_orders": {"order_id": "TEXT", "order_date": "DATE", "ship_date": "DATE", "customer_id": "TEXT",
                    "product_id": "TEXT", "channel_id": "INTEGER", "quantity": "INTEGER", "unit_price": "BIGINT",
                    "discount_pct": "INTEGER", "status": "TEXT", "sales_amount": "BIGINT", "cost_amount": "BIGINT"},
    "dim_customer": {"customer_id": "TEXT", "full_name": "TEXT", "gender": "TEXT", "birth_year": "INTEGER",
                     "city": "TEXT", "region": "TEXT", "segment": "TEXT", "signup_date": "DATE"},
    "dim_product": {"product_id": "TEXT", "product_name": "TEXT", "category": "TEXT", "subcategory": "TEXT",
                    "brand": "TEXT", "unit_cost": "BIGINT", "list_price": "BIGINT"},
    "dim_channel": {"channel_id": "INTEGER", "channel_name": "TEXT"},
    "dim_date": {"date": "DATE", "year": "INTEGER", "quarter": "TEXT", "month": "INTEGER", "month_name": "TEXT"},
}
SCHEMA["orders_2025_q4"] = dict(SCHEMA["orders_raw"])
STAR = ["fact_orders", "dim_customer", "dim_product", "dim_channel", "dim_date"]
RELATIONSHIPS = [
    "fact_orders.customer_id -> dim_customer.customer_id",
    "fact_orders.product_id -> dim_product.product_id",
    "fact_orders.channel_id -> dim_channel.channel_id",
    "fact_orders.order_date -> dim_date.date",
]


def frames(seed: int, scale: float) -> dict[str, pd.DataFrame]:
    d = uc.build(seed, scale)
    return {
        "orders_raw": d.orders_raw, "orders_2025_q4": d.orders_q4, "customers_raw": d.customers_raw,
        "products": d.products, "channels": d.channels, "fact_orders": d.orders, "dim_customer": d.customers,
        "dim_product": d.products, "dim_channel": d.channels, "dim_date": uc.date_table(),
    }


# ------------------------------------------------------------------------------------------------ model
@dataclass
class Problem:
    num: int
    slug: str
    topic: str
    title: str
    title_vi: str
    difficulty: str
    tags: list[str]
    mode: str  # pq | dax
    tables: list[str]
    context: str
    context_vi: str
    requirements: list[str]
    requirements_vi: list[str]
    solution: str
    walkthrough: str
    walkthrough_vi: str
    wrong: list[tuple[str, str, str]] = field(default_factory=list)  # (bug, bug_vi, code)
    output: list[str] = field(default_factory=list)  # pq: expected output columns (statement)
    rows: list[str] = field(default_factory=list)  # dax visual
    values: list[str] = field(default_factory=list)
    filters: dict[str, list[Any]] = field(default_factory=dict)
    date_only: bool = False  # dax: dim_date has only its date column (the learner adds the others)

    @property
    def full_slug(self) -> str:
        return f"pbi-{self.num}-{self.slug}"


def steps(*items: dict[str, Any]) -> str:
    return json.dumps({"steps": list(items)}, ensure_ascii=False, indent=2) + "\n"


def wrong_steps(bug: str, bug_vi: str, *items: dict[str, Any]) -> tuple[str, str, str]:
    return bug, bug_vi, json.dumps({"bug": bug, "bug_vi": bug_vi, "steps": list(items)}, ensure_ascii=False, indent=2) + "\n"


def wrong_dax(bug: str, bug_vi: str, code: str) -> tuple[str, str, str]:
    return bug, bug_vi, f"-- Bug: {bug}\n-- Bug (vi): {bug_vi}\n{code.strip()}\n"


S = lambda table: {"op": "source", "table": table}  # noqa: E731
CITY_STEPS = [{"op": "replace_values", "column": "city", "find": k, "replace_with": v, "match_entire_cell": True}
              for k, v in uc.CITY_VARIANTS.items()]
NAME_STEPS = [{"op": "trim", "columns": ["full_name"]}, {"op": "capitalize_each_word", "columns": ["full_name"]}]

BASE = "Total Revenue = SUM ( fact_orders[sales_amount] )"
ORDERS = "Total Orders = COUNTROWS ( fact_orders )"
REVENUE = 'Revenue =\nCALCULATE ( [Total Revenue], fact_orders[status] = "Completed" )'
REV_LY = "Revenue LY =\nCALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) )"


def dax(*parts: str) -> str:
    return "\n\n".join(p.strip() for p in parts) + "\n"


# ------------------------------------------------------------------------------------------- problems
def problems() -> list[Problem]:  # noqa: PLR0915 - every problem in one place on purpose
    P: list[Problem] = []
    raw = ["orders_raw"]

    # ===================================================================== topic 2: Power Query (mode pq)
    P.append(Problem(
        101, "pick-the-columns", "pbi-power-query", 'Build the Shipping Extract', 'Tạo extract giao nhận', "easy",
        ["source", "choose-columns"], "pq", raw,
        ('The logistics partner receives a daily extract. The data-sharing agreement limits it to five fields, so '
         'every other column of `orders_raw` must stay inside UrbanCart.'),
        ('Đối tác giao nhận nhận một file extract mỗi ngày. Thỏa thuận chia sẻ dữ liệu chỉ cho phép năm trường, nên '
         'mọi cột khác của `orders_raw` phải ở lại UrbanCart.'),
        ["Start the query from `orders_raw` (**Source**).",
         "Keep only `order_id`, `order_date`, `customer_id`, `quantity`, `status` (**Choose Columns**)."],
        ["Bắt đầu query từ `orders_raw` (**Source**).",
         "Chỉ giữ `order_id`, `order_date`, `customer_id`, `quantity`, `status` (**Choose Columns**)."],
        steps(S("orders_raw"), {"op": "choose_columns", "columns": ["order_id", "order_date", "customer_id", "quantity", "status"]}),
        "Two steps: **Source** `orders_raw`, then **Choose Columns** with the five columns. Removing the other five "
        "(**Remove Columns**) gives the same table, but Choose Columns keeps working when the export gains new columns.",
        "Hai bước: **Source** `orders_raw`, rồi **Choose Columns** với năm cột. Xóa năm cột còn lại (**Remove Columns**) "
        "cũng ra cùng bảng, nhưng Choose Columns vẫn đúng khi file xuất thêm cột mới.",
        wrong=[wrong_steps("status column missing", "Thiếu cột status",
                           S("orders_raw"), {"op": "choose_columns", "columns": ["order_id", "order_date", "customer_id", "quantity"]})],
        output=["order_id", "order_date", "customer_id", "quantity", "status"],
    ))
    P.append(Problem(
        102, "fill-missing-discounts", "pbi-power-query", 'Impute Missing Discounts', 'Xử lý giá trị thiếu của discount',
        "easy", ["replace-values", "null"], "pq", raw,
        ('Data profiling flags empty `discount_pct` values in `orders_raw`. The promotion team confirms the business '
         'rule: no value recorded means no promotion, that is 0%.'),
        ('Data profiling phát hiện một số đơn trong `orders_raw` bị trống `discount_pct`. Team khuyến mãi xác nhận '
         'quy tắc nghiệp vụ: không ghi nhận giá trị nghĩa là không có khuyến mãi, tức 0%.'),
        ["Start from `orders_raw`.",
         "Replace the empty (`null`) values of `discount_pct` with `0` (**Replace Values**, value to find: `null`).",
         "Keep `order_id`, `discount_pct`."],
        ["Bắt đầu từ `orders_raw`.",
         "Thay các giá trị trống (`null`) của `discount_pct` bằng `0` (**Replace Values**, giá trị cần tìm: `null`).",
         "Giữ `order_id`, `discount_pct`."],
        steps(S("orders_raw"), {"op": "replace_values", "column": "discount_pct", "find": None, "replace_with": 0},
              {"op": "choose_columns", "columns": ["order_id", "discount_pct"]}),
        "**Replace Values** on `discount_pct` with *Value To Find* = `null` and *Replace With* = `0`. Filtering the "
        "empty rows out instead would lose real orders: an empty discount means \"no discount\", not \"no order\".",
        "**Replace Values** trên `discount_pct` với *Value To Find* = `null` và *Replace With* = `0`. Nếu lọc bỏ các dòng "
        "trống thì mất đơn thật: discount trống nghĩa là \"không giảm giá\", không phải \"không có đơn\".",
        wrong=[wrong_steps("rows with an empty discount removed", "Lọc bỏ các dòng discount trống",
                           S("orders_raw"), {"op": "filter_rows", "column": "discount_pct", "condition": "is_not_null"},
                           {"op": "choose_columns", "columns": ["order_id", "discount_pct"]})],
        output=["order_id", "discount_pct"],
    ))
    P.append(Problem(
        103, "remove-duplicate-orders", "pbi-power-query", 'Deduplicate the Order Export', 'Khử trùng lặp dữ liệu đơn hàng', "easy",
        ["remove-duplicates"], "pq", raw,
        ('Row counts do not reconcile: the export job ran twice on some days, so `orders_raw` contains rows that are '
         'identical on every column. Left untreated, they inflate revenue.'),
        ('Số dòng không khớp khi đối chiếu: job xuất dữ liệu chạy hai lần vào vài ngày, nên `orders_raw` có các dòng '
         'giống hệt nhau ở mọi cột. Nếu không xử lý, doanh thu sẽ bị thổi phồng.'),
        ["Start from `orders_raw`.",
         "**Remove Duplicates** on **every column** (rows identical on all columns).",
         "Keep `order_id`, `status`."],
        ["Bắt đầu từ `orders_raw`.",
         "**Remove Duplicates** trên **tất cả các cột** (dòng giống hệt nhau ở mọi cột).",
         "Giữ `order_id`, `status`."],
        steps(S("orders_raw"), {"op": "remove_duplicates", "columns": []}, {"op": "choose_columns", "columns": ["order_id", "status"]}),
        "Remove Duplicates compares the selected columns. With every column selected it removes only fully identical rows. "
        "Choosing the two columns first and removing duplicates afterwards would also merge two different orders that "
        "happen to share the same id and status.",
        "Remove Duplicates so sánh các cột đang chọn. Chọn tất cả các cột thì chỉ xóa các dòng giống hệt nhau. Nếu chọn "
        "hai cột trước rồi mới xóa trùng, hai đơn khác nhau nhưng trùng id và status cũng bị gộp làm một.",
        wrong=[wrong_steps("duplicates kept", "Chưa xóa dòng trùng", S("orders_raw"), {"op": "choose_columns", "columns": ["order_id", "status"]})],
        output=["order_id", "status"],
    ))
    variants = "\n".join(f"| `{k}` | `{v}` |" for k, v in uc.CITY_VARIANTS.items())
    P.append(Problem(
        104, "clean-customer-names-and-cities", "pbi-power-query", 'Standardise Customer Master Data',
        'Chuẩn hóa master data khách hàng', "medium", ["trim", "capitalize-each-word", "replace-values"], "pq",
        ["customers_raw"],
        (('The CRM migration needs clean customer master data. Names mix upper and lower case with stray spaces, and '
         'one city appears under several spellings.\n'
         '\n'
         '| Spelling | Replace with |\n'
         '|---|---|\n') + variants),
        (('Dự án chuyển đổi CRM cần master data khách hàng đã chuẩn hóa. Tên đang lẫn chữ hoa, chữ thường và thừa '
         'khoảng trắng, còn một thành phố lại có nhiều cách viết.\n'
         '\n'
         '| Cách viết | Thay bằng |\n'
         '|---|---|\n') + variants),
        ["Start from `customers_raw`.",
         "`full_name`: **Trim**, then **Capitalize Each Word** (\"  NGUYEN minh anh \" → \"Nguyen Minh Anh\").",
         "`city`: replace each spelling above with its standard name (**Match entire cell contents** on), and empty "
         "cities (`null`) with `Unknown`.",
         "Keep `customer_id`, `full_name`, `city`."],
        ["Bắt đầu từ `customers_raw`.",
         "`full_name`: **Trim**, rồi **Capitalize Each Word** (\"  NGUYEN minh anh \" → \"Nguyen Minh Anh\").",
         "`city`: thay mỗi cách viết ở bảng trên bằng tên chuẩn (bật **Match entire cell contents**), và city trống "
         "(`null`) bằng `Unknown`.",
         "Giữ `customer_id`, `full_name`, `city`."],
        steps(S("customers_raw"), *NAME_STEPS, *CITY_STEPS,
              {"op": "replace_values", "column": "city", "find": None, "replace_with": "Unknown"},
              {"op": "choose_columns", "columns": ["customer_id", "full_name", "city"]}),
        "One **Replace Values** step per spelling, each with *Match entire cell contents*: without it, `HCM` is also "
        "replaced inside `TP HCM`, giving `TP Ho Chi Minh City`. Then one more Replace Values with *find* = `null`.",
        "Mỗi cách viết một bước **Replace Values**, bước nào cũng bật *Match entire cell contents*: nếu không, chữ `HCM` "
        "nằm trong `TP HCM` cũng bị thay, thành `TP Ho Chi Minh City`. Sau đó thêm một Replace Values với *find* = `null`.",
        wrong=[wrong_steps("Match entire cell contents off: TP HCM becomes TP Ho Chi Minh City",
                           "Không bật Match entire cell contents: TP HCM thành TP Ho Chi Minh City",
                           S("customers_raw"), *NAME_STEPS, *[{**s, "match_entire_cell": False} for s in CITY_STEPS],
                           {"op": "replace_values", "column": "city", "find": None, "replace_with": "Unknown"},
                           {"op": "choose_columns", "columns": ["customer_id", "full_name", "city"]}),
               wrong_steps("names trimmed but not capitalized", "Tên chỉ Trim, chưa Capitalize Each Word",
                           S("customers_raw"), {"op": "trim", "columns": ["full_name"]}, *CITY_STEPS,
                           {"op": "replace_values", "column": "city", "find": None, "replace_with": "Unknown"},
                           {"op": "choose_columns", "columns": ["customer_id", "full_name", "city"]})],
        output=["customer_id", "full_name", "city"],
    ))
    STATUS = [{"op": "trim", "columns": ["status"]}, {"op": "capitalize_each_word", "columns": ["status"]}]
    P.append(Problem(
        105, "list-cancelled-orders", "pbi-power-query", 'Extract Cancelled Orders for Win-back', 'Lọc đơn hủy cho chiến dịch win-back', "medium",
        ["remove-duplicates", "trim", "filter-rows"], "pq", raw,
        ('Customer Success launches a win-back campaign for customers with a cancelled order. The list must be '
         'complete: `orders_raw` has duplicated rows, and `status` is typed in many ways (`cancelled`, ` Cancelled`, '
         '`CANCELLED`...).'),
        ('Customer Success chạy chiến dịch win-back cho khách có đơn bị hủy. Danh sách phải đầy đủ: `orders_raw` có '
         'dòng trùng, và `status` được gõ nhiều kiểu (`cancelled`, ` Cancelled`, `CANCELLED`...).'),
        ["Remove the duplicate rows (every column).",
         "Clean `status` with **Trim** then **Capitalize Each Word**.",
         "Keep the rows whose `status` equals `Cancelled`.",
         "Keep `order_id`, `customer_id`, `status`."],
        ["Xóa các dòng trùng (trên mọi cột).",
         "Làm sạch `status` bằng **Trim** rồi **Capitalize Each Word**.",
         "Giữ các dòng có `status` bằng `Cancelled`.",
         "Giữ `order_id`, `customer_id`, `status`."],
        steps(S("orders_raw"), {"op": "remove_duplicates", "columns": []}, *STATUS,
              {"op": "filter_rows", "column": "status", "condition": "equals", "value": "Cancelled"},
              {"op": "choose_columns", "columns": ["order_id", "customer_id", "status"]}),
        "Clean first, filter after: filtering `equals Cancelled` before Trim / Capitalize keeps only one of the spellings. "
        "Power Query compares text exactly (case and spaces count).",
        "Làm sạch trước, lọc sau: lọc `equals Cancelled` trước khi Trim / Capitalize thì chỉ giữ được một cách viết. Power "
        "Query so sánh text chính xác từng ký tự (chữ hoa và khoảng trắng đều tính).",
        wrong=[wrong_steps("filter before cleaning", "Lọc trước khi làm sạch",
                           S("orders_raw"), {"op": "remove_duplicates", "columns": []},
                           {"op": "filter_rows", "column": "status", "condition": "equals", "value": "Cancelled"}, *STATUS,
                           {"op": "choose_columns", "columns": ["order_id", "customer_id", "status"]}),
               wrong_steps("duplicates kept", "Chưa xóa dòng trùng", S("orders_raw"), *STATUS,
                           {"op": "filter_rows", "column": "status", "condition": "equals", "value": "Cancelled"},
                           {"op": "choose_columns", "columns": ["order_id", "customer_id", "status"]})],
        output=["order_id", "customer_id", "status"],
    ))
    P.append(Problem(
        106, "split-customer-names", "pbi-power-query", 'Parse Names for Email Personalisation', 'Tách họ tên để cá nhân hóa email', "medium",
        ["split-column", "rename-column"], "pq", ["customers_raw"],
        ('The email platform personalises greetings from two separate fields. `customers_raw` stores a single '
         '`full_name`, which also needs cleaning first.'),
        ('Nền tảng email cá nhân hóa lời chào từ hai trường riêng. `customers_raw` chỉ có một cột `full_name`, và '
         'cột này cần được làm sạch trước.'),
        ["Clean `full_name` (**Trim**, **Capitalize Each Word**).",
         "**Split Column** `full_name` by the space delimiter **at the left-most delimiter** (\"Nguyen Minh Anh\" → "
         "\"Nguyen\" + \"Minh Anh\").",
         "Rename `full_name.1` → `family_name` and `full_name.2` → `other_names`.",
         "Keep `customer_id`, `family_name`, `other_names`."],
        ["Làm sạch `full_name` (**Trim**, **Capitalize Each Word**).",
         "**Split Column** `full_name` theo dấu cách **tại dấu cách bên trái nhất** (\"Nguyen Minh Anh\" → \"Nguyen\" + "
         "\"Minh Anh\").",
         "Đổi tên `full_name.1` → `family_name` và `full_name.2` → `other_names`.",
         "Giữ `customer_id`, `family_name`, `other_names`."],
        steps(S("customers_raw"), *NAME_STEPS, {"op": "split_column", "column": "full_name", "delimiter": " ", "at": "left_most"},
              {"op": "rename_column", "column": "full_name.1", "new_name": "family_name"},
              {"op": "rename_column", "column": "full_name.2", "new_name": "other_names"},
              {"op": "choose_columns", "columns": ["customer_id", "family_name", "other_names"]}),
        "Clean before splitting: a leading space would give an empty family name. *Left-most delimiter* splits once, at "
        "the first space; *each occurrence* would give three columns and separate the middle name.",
        "Làm sạch trước khi tách: một dấu cách ở đầu sẽ cho ra họ rỗng. *Left-most delimiter* chỉ tách một lần, ở dấu cách "
        "đầu tiên; *each occurrence* sẽ ra ba cột và tách rời tên đệm.",
        wrong=[wrong_steps("split at the right-most delimiter", "Tách tại dấu cách bên phải nhất",
                           S("customers_raw"), *NAME_STEPS, {"op": "split_column", "column": "full_name", "delimiter": " ", "at": "right_most"},
                           {"op": "rename_column", "column": "full_name.1", "new_name": "family_name"},
                           {"op": "rename_column", "column": "full_name.2", "new_name": "other_names"},
                           {"op": "choose_columns", "columns": ["customer_id", "family_name", "other_names"]})],
        output=["customer_id", "family_name", "other_names"],
    ))
    P.append(Problem(
        107, "product-margin-and-price-band", "pbi-power-query", 'Derive Unit Margin and Price Band',
        'Tính unit margin và price band', "easy", ["custom-column", "conditional-column"], "pq", ["products"],
        ('Merchandising is planning promotions by price segment. It needs the unit margin of each product and a '
         'price band to group them.'),
        ('Team merchandising lên kế hoạch khuyến mãi theo phân khúc giá. Họ cần unit margin của từng sản phẩm và một '
         'price band để phân nhóm.'),
        ["Start from `products`.",
         "**Custom Column** `margin` = `[list_price] - [unit_cost]`.",
         "**Conditional Column** `price_band`: `Budget` if `list_price` < 500000, else `Mid-range` if `list_price` < "
         "2000000, else `Premium`.",
         "Keep `product_id`, `margin`, `price_band`."],
        ["Bắt đầu từ `products`.",
         "**Custom Column** `margin` = `[list_price] - [unit_cost]`.",
         "**Conditional Column** `price_band`: `Budget` nếu `list_price` < 500000, nếu không thì `Mid-range` nếu "
         "`list_price` < 2000000, còn lại `Premium`.",
         "Giữ `product_id`, `margin`, `price_band`."],
        steps(S("products"), {"op": "add_custom_column", "name": "margin", "formula": "[list_price] - [unit_cost]"},
              {"op": "add_conditional_column", "name": "price_band",
               "rules": [{"column": "list_price", "condition": "less_than", "value": 500000, "output": "Budget"},
                         {"column": "list_price", "condition": "less_than", "value": 2000000, "output": "Mid-range"}],
               "else_output": "Premium"},
              {"op": "choose_columns", "columns": ["product_id", "margin", "price_band"]}),
        "The rules of a conditional column are read top-down and the first true one wins: test `< 500000` first, "
        "otherwise every Budget product would already match `< 2000000`.",
        "Các điều kiện của conditional column được xét từ trên xuống, điều kiện đúng đầu tiên thắng: xét `< 500000` "
        "trước, nếu không thì mọi sản phẩm Budget đã khớp `< 2000000`.",
        wrong=[wrong_steps("rules in the wrong order", "Sai thứ tự điều kiện",
                           S("products"), {"op": "add_custom_column", "name": "margin", "formula": "[list_price] - [unit_cost]"},
                           {"op": "add_conditional_column", "name": "price_band",
                            "rules": [{"column": "list_price", "condition": "less_than", "value": 2000000, "output": "Mid-range"},
                                      {"column": "list_price", "condition": "less_than", "value": 500000, "output": "Budget"}],
                            "else_output": "Premium"},
                           {"op": "choose_columns", "columns": ["product_id", "margin", "price_band"]})],
        output=["product_id", "margin", "price_band"],
    ))
    P.append(Problem(
        108, "category-of-q4-orders", "pbi-power-query", 'Enrich Q4 Orders with Category', 'Bổ sung category cho đơn hàng Q4',
        "medium", ["merge-queries", "left-outer-join", "expand"], "pq", ["orders_2025_q4", "products"],
        ('`orders_2025_q4` (October to December 2025) carries only the `product_id` key. The category manager wants '
         'to read the peak season by product category, without losing a single order.'),
        ('`orders_2025_q4` (tháng 10 đến tháng 12/2025) chỉ có khóa `product_id`. Category manager muốn đọc mùa cao '
         'điểm theo ngành hàng mà không được mất đơn nào.'),
        ["Start from `orders_2025_q4`.",
         "**Merge Queries** with `products` on `product_id` (**Left Outer**) and expand only `category` (no prefix).",
         "Keep `order_id`, `category`."],
        ["Bắt đầu từ `orders_2025_q4`.",
         "**Merge Queries** với `products` theo `product_id` (**Left Outer**), chỉ expand cột `category` (không prefix).",
         "Giữ `order_id`, `category`."],
        steps(S("orders_2025_q4"), {"op": "merge_queries", "table": "products", "left_on": ["product_id"], "right_on": ["product_id"],
                                    "join_kind": "left_outer", "expand": ["category"], "prefix": False},
              {"op": "choose_columns", "columns": ["order_id", "category"]}),
        "Merge from the orders (one row per order) to the products: Left Outer keeps every order even if a product were "
        "missing. Merging the other way round would give one row per product.",
        "Merge từ bảng đơn hàng (mỗi đơn một dòng) sang bảng sản phẩm: Left Outer giữ mọi đơn kể cả khi thiếu sản phẩm. "
        "Merge theo chiều ngược lại sẽ ra mỗi sản phẩm một dòng.",
        wrong=[wrong_steps("subcategory expanded instead of category", "Expand nhầm subcategory",
                           S("orders_2025_q4"), {"op": "merge_queries", "table": "products", "left_on": ["product_id"], "right_on": ["product_id"],
                                                 "join_kind": "left_outer", "expand": ["subcategory"], "prefix": False},
                           {"op": "rename_column", "column": "subcategory", "new_name": "category"},
                           {"op": "choose_columns", "columns": ["order_id", "category"]})],
        output=["order_id", "category"],
    ))
    P.append(Problem(
        109, "bulk-orders-across-files", "pbi-power-query", 'Consolidate Bulk Orders Across Extracts', 'Hợp nhất đơn số lượng lớn từ hai extract',
        "medium", ["append-queries", "remove-duplicates", "filter-rows"], "pq", ["orders_raw", "orders_2025_q4"],
        ('Fulfilment reserves special packaging for orders of 5 items or more. The 2024-2025 history is split across '
         'two extracts: `orders_raw` (to September 2025) and `orders_2025_q4`.'),
        ('Bộ phận fulfilment chuẩn bị bao bì riêng cho đơn từ 5 sản phẩm trở lên. Lịch sử 2024-2025 đang nằm ở hai '
         'extract: `orders_raw` (đến tháng 9/2025) và `orders_2025_q4`.'),
        ["Start from `orders_raw` and **Append** `orders_2025_q4`.",
         "Remove the duplicate rows.",
         "Keep the orders with `quantity` ≥ 5.",
         "Keep `order_id`, `quantity`."],
        ["Bắt đầu từ `orders_raw` và **Append** `orders_2025_q4`.",
         "Xóa các dòng trùng.",
         "Giữ các đơn có `quantity` ≥ 5.",
         "Giữ `order_id`, `quantity`."],
        steps(S("orders_raw"), {"op": "append_queries", "tables": ["orders_2025_q4"]}, {"op": "remove_duplicates", "columns": []},
              {"op": "filter_rows", "column": "quantity", "condition": "greater_or_equal", "value": 5},
              {"op": "choose_columns", "columns": ["order_id", "quantity"]}),
        "Append stacks the rows of both tables by column name. *Greater than or equal to* 5 keeps the orders of exactly "
        "5 items, *greater than* would drop them.",
        "Append xếp chồng dòng của hai bảng theo tên cột. *Greater than or equal to* 5 giữ cả đơn đúng 5 sản phẩm, "
        "*greater than* sẽ bỏ mất các đơn này.",
        wrong=[wrong_steps("Q4 not appended", "Chưa append quý 4",
                           S("orders_raw"), {"op": "remove_duplicates", "columns": []},
                           {"op": "filter_rows", "column": "quantity", "condition": "greater_or_equal", "value": 5},
                           {"op": "choose_columns", "columns": ["order_id", "quantity"]}),
               wrong_steps("greater than 5 instead of >= 5", "Lọc > 5 thay vì >= 5",
                           S("orders_raw"), {"op": "append_queries", "tables": ["orders_2025_q4"]}, {"op": "remove_duplicates", "columns": []},
                           {"op": "filter_rows", "column": "quantity", "condition": "greater_than", "value": 5},
                           {"op": "choose_columns", "columns": ["order_id", "quantity"]})],
        output=["order_id", "quantity"],
    ))

    # ===================================================================== topics 3-6: DAX (mode dax)
    def D(num, slug, topic, title, title_vi, diff, tags, context, context_vi, req, req_vi, solution, walk, walk_vi,
          rows, values, filters=None, wrong=(), date_only=False):
        P.append(Problem(num, slug, topic, title, title_vi, diff, tags, "dax", STAR, context, context_vi, req, req_vi,
                         solution, walk, walk_vi, list(wrong), rows=rows, values=values, filters=filters or {},
                         date_only=date_only))

    D(110, "sales-by-region", "pbi-data-modeling", 'Validate Filter Propagation by Region', 'Kiểm chứng filter propagation theo vùng', "easy",
      ["relationships", "star-schema", "sum"],
      ('Before the model goes live, the data team validates that a filter on a dimension reaches the fact. The '
         'test case is revenue by region: `region` lives in `dim_customer`, the amounts live in `fact_orders`.'),
      ('Trước khi đưa model vào sử dụng, đội dữ liệu cần kiểm chứng bộ lọc từ dimension có đi tới fact hay không. '
         'Ca kiểm thử là doanh thu theo vùng: `region` nằm ở `dim_customer`, số tiền nằm ở `fact_orders`.'),
      ['`Total Revenue`: sum of `sales_amount`, every order status.',
         'No filter argument is needed: the relationship carries the region filter to the fact.'],
      ['`Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.',
         'Không cần thêm bộ lọc trong công thức: relationship sẽ đưa bộ lọc vùng sang bảng fact.'],
      dax(BASE),
      "In each row of the visual, `dim_customer[region]` filters `dim_customer`; the relationship "
      "`dim_customer[customer_id]` (1) → `fact_orders[customer_id]` (*) carries the filter to the orders, and `SUM` adds "
      "only that region's sales.",
      "Ở mỗi dòng của visual, `dim_customer[region]` lọc bảng `dim_customer`; relationship `dim_customer[customer_id]` (1) "
      "→ `fact_orders[customer_id]` (*) đưa bộ lọc sang bảng đơn hàng, và `SUM` chỉ cộng doanh số của vùng đó.",
      ["dim_customer[region]"], ["Total Revenue"],
      wrong=[wrong_dax("averages the sales instead of summing them", "Lấy trung bình thay vì tổng",
                       "Total Revenue = AVERAGE ( fact_orders[sales_amount] )")])
    D(111, "build-the-date-columns", "pbi-data-modeling", 'Extend the Date Dimension', 'Mở rộng date dimension', "medium",
      ["date-table", "calculated-column", "year", "quarter"],
      ('Finance closes its books by year and quarter, but this version of `dim_date` only has the `date` column '
         '(one row per day of 2024-2025, marked as date table).'),
      ('Finance chốt sổ theo năm và quý, nhưng phiên bản `dim_date` này chỉ có cột `date` (mỗi ngày của 2024-2025 '
         'một dòng, đã mark as date table).'),
      ['Calculated column `dim_date[year]`: the year of `date`, as a number.',
         'Calculated column `dim_date[quarter]`: the text `Q1` to `Q4`.',
         '`Total Revenue`: sum of `sales_amount`, every order status.'],
      ['Calculated column `dim_date[year]`: năm của `date`, dạng số.',
         'Calculated column `dim_date[quarter]`: text từ `Q1` đến `Q4`.',
         '`Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.'],
      dax("dim_date[year] = YEAR ( dim_date[date] )", 'dim_date[quarter] = "Q" & QUARTER ( dim_date[date] )', BASE),
      "A calculated column is written `table[column] = formula` and computed once per row of its table (row context). "
      "`&` joins text: `\"Q\" & 2` gives `Q2`. The visual can then group by the new columns.",
      "Calculated column được viết `table[cột] = công thức` và tính một lần cho từng dòng của bảng (row context). `&` nối "
      "text: `\"Q\" & 2` cho ra `Q2`. Sau đó visual nhóm được theo các cột mới.",
      ["dim_date[year]", "dim_date[quarter]"], ["Total Revenue"], date_only=True,
      wrong=[wrong_dax("quarter without the Q prefix", "Cột quarter thiếu chữ Q",
                       "dim_date[year] = YEAR ( dim_date[date] )\n\ndim_date[quarter] = QUARTER ( dim_date[date] )\n\n" + BASE)])
    D(112, "gross-amount-column", "pbi-dax-basics", 'Quantify Gross Sales Before Discount', 'Đo gross sales trước chiết khấu',
      "easy", ["calculated-column", "row-context", "sum"],
      ('Sales wants to know what promotions really cost. The first step is gross sales: the value of each order at '
         'its unit price, before any discount.'),
      ('Sales muốn biết khuyến mãi thực sự tốn bao nhiêu. Bước đầu tiên là gross sales: giá trị từng đơn theo đơn '
         'giá, trước mọi chiết khấu.'),
      ['Calculated column `fact_orders[gross_amount]`: quantity times unit price, for each order.',
         '`Gross Amount`: sum of that column.'],
      ['Calculated column `fact_orders[gross_amount]`: số lượng nhân đơn giá của từng đơn.',
         '`Gross Amount`: tổng của cột vừa tạo.'],
      dax("fact_orders[gross_amount] = fact_orders[quantity] * fact_orders[unit_price]",
          "Gross Amount = SUM ( fact_orders[gross_amount] )"),
      "The column multiplies each row's own quantity and price (row context); the measure then sums the column in each "
      "cell of the visual (filter context). Compare it with `sales_amount`: the gap is the total discount.",
      "Cột nhân quantity với unit_price của chính dòng đó (row context); measure cộng cả cột trong từng ô của visual "
      "(filter context). So với `sales_amount`, phần chênh lệch chính là tổng tiền giảm giá.",
      ["dim_date[year]"], ["Gross Amount"],
      wrong=[wrong_dax("sums sales_amount (already discounted)", "Cộng nhầm sales_amount (đã giảm giá)",
                       "fact_orders[gross_amount] = fact_orders[sales_amount]\n\nGross Amount = SUM ( fact_orders[gross_amount] )")])
    D(113, "total-revenue-measure", "pbi-dax-basics", 'Establish the Base Revenue Measure', 'Tạo base measure doanh thu',
      "easy", ["measure", "sum"],
      ('Three teams currently sum `sales_amount` in three different ways. The model needs one explicit base '
         'measure that every later KPI will reference.'),
      ('Ba team đang cộng `sales_amount` theo ba cách khác nhau. Model cần một base measure tường minh để mọi KPI '
         'về sau cùng tham chiếu.'),
      ['`Total Revenue`: sum of `sales_amount`, every order status.'],
      ['`Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.'],
      dax(BASE),
      "A measure is not stored: it is evaluated in each cell of the visual with that cell's filters. In the `App` row it "
      "only sums the orders of the App channel.",
      "Measure không được lưu sẵn: nó được tính ở từng ô của visual với bộ lọc của ô đó. Ở dòng `App`, measure chỉ cộng "
      "các đơn của kênh App.",
      ["dim_channel[channel_name]"], ["Total Revenue"],
      wrong=[wrong_dax("counts orders instead of summing sales", "Đếm đơn thay vì cộng doanh số",
                       "Total Revenue = COUNTROWS ( fact_orders )")])
    D(114, "orders-and-customers", "pbi-dax-basics", 'Measure Order Volume and Active Buyers', 'Đo order volume và active buyers', "easy",
      ["countrows", "distinctcount"],
      ('The CEO wants to know whether growth comes from more buyers or from more orders per buyer. That takes two '
         'base measures.'),
      ('CEO muốn biết tăng trưởng đến từ nhiều người mua hơn hay mỗi người mua nhiều đơn hơn. Để trả lời cần hai '
         'base measure.'),
      ['`Total Orders`: number of rows of `fact_orders`.',
         '`Customers`: number of **distinct** customers who placed at least one order.'],
      ['`Total Orders`: số dòng của `fact_orders`.', '`Customers`: số khách hàng **khác nhau** có ít nhất một đơn.'],
      dax(ORDERS, "Customers = DISTINCTCOUNT ( fact_orders[customer_id] )"),
      "Each row of `fact_orders` is one order, so counting rows counts orders. `COUNT ( fact_orders[customer_id] )` would "
      "count order rows again; `DISTINCTCOUNT` counts each customer once.",
      "Mỗi dòng của `fact_orders` là một đơn, nên đếm dòng là đếm đơn. `COUNT ( fact_orders[customer_id] )` lại đếm số dòng; "
      "`DISTINCTCOUNT` đếm mỗi khách một lần.",
      ["dim_date[year]"], ["Total Orders", "Customers"],
      wrong=[wrong_dax("COUNT instead of DISTINCTCOUNT", "Dùng COUNT thay vì DISTINCTCOUNT",
                       ORDERS + "\n\nCustomers = COUNT ( fact_orders[customer_id] )")])
    D(115, "average-items-per-order", "pbi-dax-basics", 'Benchmark Basket Size by Category', 'So sánh basket size theo category', "easy",
      ["average"],
      ('Logistics is redesigning its standard box and needs the average basket size, in items per order, for each '
         'product category.'),
      ('Bộ phận logistics thiết kế lại hộp tiêu chuẩn và cần basket size trung bình, tính bằng số sản phẩm mỗi '
         'đơn, cho từng category.'),
      ['`Avg Quantity`: average of `quantity` per order.'],
      ['`Avg Quantity`: trung bình của `quantity` trên mỗi đơn.'],
      dax("Avg Quantity = AVERAGE ( fact_orders[quantity] )"),
      "`AVERAGE` divides the sum of the column by the number of non-blank values in the cell's rows.",
      "`AVERAGE` chia tổng của cột cho số giá trị không trống trong các dòng của ô.",
      ["dim_product[category]"], ["Avg Quantity"],
      wrong=[wrong_dax("maximum instead of average", "Lấy MAX thay vì trung bình", "Avg Quantity = MAX ( fact_orders[quantity] )")])
    D(116, "average-order-value", "pbi-dax-basics", 'Compute Average Order Value (AOV)', 'Tính Average Order Value (AOV)', "easy",
      ["divide", "measure-reuse"],
      ('Order volume is rising, but marketing suspects each order is worth less. Average order value settles the '
         'question.'),
      ('Số đơn đang tăng, nhưng marketing nghi ngờ giá trị mỗi đơn lại giảm. Average order value sẽ trả lời câu '
         'hỏi này.'),
      ['`Total Revenue`: sum of `sales_amount`, every order status.',
         '`Total Orders`: number of rows of `fact_orders`.',
         '`AOV`: revenue per order, built from the two measures above with a safe division.'],
      ['`Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.',
         '`Total Orders`: số dòng của `fact_orders`.',
         '`AOV`: doanh thu trên mỗi đơn, xây từ hai measure trên bằng phép chia an toàn.'],
      dax(BASE, ORDERS, "AOV = DIVIDE ( [Total Revenue], [Total Orders] )"),
      "A measure can reuse other measures: `[Total Revenue]` and `[Total Orders]` are evaluated in the same cell, then "
      "divided. `DIVIDE` returns BLANK instead of an error when the denominator is 0.",
      "Measure có thể dùng lại measure khác: `[Total Revenue]` và `[Total Orders]` được tính trong cùng một ô rồi chia "
      "cho nhau. `DIVIDE` trả về BLANK thay vì lỗi khi mẫu số bằng 0.",
      ["dim_date[year]"], ["AOV"],
      wrong=[wrong_dax("divides by the number of customers", "Chia cho số khách hàng",
                       BASE + "\n\nAOV = DIVIDE ( [Total Revenue], DISTINCTCOUNT ( fact_orders[customer_id] ) )")])
    D(117, "gross-margin-percent", "pbi-dax-basics", 'Analyse Gross Margin by Category', 'Phân tích gross margin theo category', "medium",
      ["divide", "percentage", "var"],
      ('Finance compares the profitability of product categories. `cost_amount` holds the purchase cost of each '
         'order.'),
      'Finance so sánh khả năng sinh lời giữa các category. `cost_amount` là giá vốn của từng đơn.',
      ['`Total Revenue`: sum of `sales_amount`, every order status.',
         '`Total Cost`: sum of `cost_amount`.',
         '`Margin %`: gross margin as a share of **revenue**, as a fraction (0.28 means 28%).'],
      ['`Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.',
         '`Total Cost`: tổng `cost_amount`.',
         '`Margin %`: lãi gộp tính trên **doanh thu**, dạng số thập phân (0.28 nghĩa là 28%).'],
      dax(BASE, "Total Cost = SUM ( fact_orders[cost_amount] )",
          "Margin % = DIVIDE ( [Total Revenue] - [Total Cost], [Total Revenue] )"),
      "A ratio of sums weights each order by its size. Never average a per-row margin. Formatting as % is display only: "
      "the measure returns 0.28 for 28%.",
      "Tỷ lệ của các tổng tính theo quy mô từng đơn. Đừng lấy trung bình margin của từng dòng. Định dạng % chỉ là cách "
      "hiển thị: measure trả về 0.28 cho 28%.",
      ["dim_product[category]"], ["Margin %"],
      wrong=[wrong_dax("divides by the cost (markup, not margin)", "Chia cho giá vốn (markup, không phải margin)",
                       BASE + "\n\nTotal Cost = SUM ( fact_orders[cost_amount] )\n\nMargin % = DIVIDE ( [Total Revenue] - [Total Cost], [Total Cost] )")])
    D(118, "order-size-with-switch", "pbi-dax-basics", 'Segment Orders by Value Tier', 'Phân khúc đơn hàng theo value tier', "medium",
      ["switch", "calculated-column"],
      ('Sales operations will route high-value orders to a dedicated team. The tiers are `Large` from 5,000,000 '
         'VND, `Medium` from 1,000,000 VND and `Small` below.'),
      ('Sales operations sẽ chuyển đơn giá trị cao cho một đội riêng. Các tier gồm `Large` từ 5.000.000 VND, '
         '`Medium` từ 1.000.000 VND, thấp hơn là `Small`.'),
      ['Calculated column `fact_orders[order_size]`: the tier of each order, from `sales_amount`. Readers will use '
         'it in slicers.',
         '`Total Orders`: number of rows of `fact_orders`.',
         '`Total Revenue`: sum of `sales_amount`, every order status.'],
      ['Calculated column `fact_orders[order_size]`: tier của từng đơn, dựa trên `sales_amount`. Người đọc sẽ dùng '
         'cột này trong slicer.',
         '`Total Orders`: số dòng của `fact_orders`.',
         '`Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.'],
      dax('fact_orders[order_size] =\nSWITCH (\n    TRUE (),\n    fact_orders[sales_amount] >= 5000000, "Large",\n'
          '    fact_orders[sales_amount] >= 1000000, "Medium",\n    "Small"\n)', ORDERS, BASE),
      "`SWITCH ( TRUE (), ... )` returns the result of the first true condition, so test the highest threshold first. "
      "The new column can then be used as rows of a visual, like any column.",
      "`SWITCH ( TRUE (), ... )` trả về kết quả của điều kiện đúng đầu tiên, nên xét ngưỡng cao nhất trước. Cột mới dùng "
      "làm hàng của visual được như mọi cột khác.",
      ["fact_orders[order_size]"], ["Total Orders", "Total Revenue"],
      wrong=[wrong_dax("Medium tested first", "Xét Medium trước",
                       'fact_orders[order_size] =\nSWITCH ( TRUE (), fact_orders[sales_amount] >= 1000000, "Medium", '
                       'fact_orders[sales_amount] >= 5000000, "Large", "Small" )\n\n' + ORDERS + "\n\n" + BASE)])
    D(119, "completed-revenue-with-calculate", "pbi-dax-basics", 'Define Recognised Revenue',
      'Định nghĩa doanh thu ghi nhận', "easy", ["calculate", "filter-context"],
      ('Finance recognises revenue on **Completed** orders only, while Sales tracks every order. The model must '
         'expose both, under two clear names.'),
      ('Finance chỉ ghi nhận doanh thu từ đơn **Completed**, còn Sales theo dõi mọi đơn. Model cần có cả hai, với '
         'hai tên gọi rõ ràng.'),
      ['`Total Revenue`: sum of `sales_amount`, every order status.',
         '`Revenue`: the same amount for **Completed** orders only.'],
      ['`Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.',
         '`Revenue`: cùng số tiền đó nhưng chỉ tính đơn **Completed**.'],
      dax(BASE, REVENUE),
      "`CALCULATE` evaluates `[Total Revenue]` with one more filter, `status = \"Completed\"`, added to the filters of "
      "the cell (here the year).",
      "`CALCULATE` tính `[Total Revenue]` với thêm một bộ lọc `status = \"Completed\"`, cộng vào các bộ lọc của ô (ở đây "
      "là năm).",
      ["dim_date[year]"], ["Total Revenue", "Revenue"],
      wrong=[wrong_dax("no status filter", "Thiếu bộ lọc status", BASE + "\n\nRevenue = [Total Revenue]")])
    D(120, "app-revenue", "pbi-dax-basics", 'Isolate App Channel Revenue', 'Tách doanh thu kênh App', "medium", ["calculate", "multiple-filters"],
      ("The mobile team's yearly target is based on recognised revenue from the App channel. The figure must stay "
         'fixed on App, whatever the visual shows.'),
      ('Chỉ tiêu năm của team mobile dựa trên doanh thu ghi nhận của kênh App. Con số phải luôn cố định theo App, '
         'bất kể visual đang hiển thị gì.'),
      ['`Total Revenue`: sum of `sales_amount`, every order status.',
         '`Revenue`: the same amount for **Completed** orders only.',
         '`App Revenue`: `Revenue` restricted to the channel named `App`.'],
      ['`Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.',
         '`Revenue`: cùng số tiền đó nhưng chỉ tính đơn **Completed**.',
         '`App Revenue`: `Revenue` giới hạn ở kênh có tên `App`.'],
      dax(BASE, REVENUE, 'App Revenue =\nCALCULATE ( [Revenue], dim_channel[channel_name] = "App" )'),
      "Filters stack: the status filter inside `[Revenue]`, the channel filter of `App Revenue` and the year of the "
      "visual. A filter on a dimension column reaches the orders through the relationship.",
      "Các bộ lọc cộng dồn: bộ lọc status bên trong `[Revenue]`, bộ lọc kênh của `App Revenue` và năm của visual. Bộ lọc "
      "trên cột của dimension đi tới bảng đơn hàng qua relationship.",
      ["dim_date[year]"], ["App Revenue"],
      wrong=[wrong_dax("starts from Total Revenue (all statuses)", "Dùng Total Revenue làm gốc (mọi status)",
                       BASE + '\n\nApp Revenue = CALCULATE ( [Total Revenue], dim_channel[channel_name] = "App" )')])
    D(121, "cancellation-rate", "pbi-dax-basics", 'Monitor the Cancellation Rate', 'Theo dõi cancellation rate', "medium",
      ["calculate", "divide", "percentage"],
      'Operations monitors order quality by channel. A high cancellation rate points to stock or payment problems.',
      ('Vận hành theo dõi chất lượng đơn hàng theo kênh. Cancellation rate cao là dấu hiệu của vấn đề tồn kho hoặc '
         'thanh toán.'),
      ['`Total Orders`: number of rows of `fact_orders`.',
         '`Cancelled Orders`: orders whose status is `Cancelled`.',
         '`Cancellation Rate`: cancelled orders over **all** orders.'],
      ['`Total Orders`: số dòng của `fact_orders`.',
         '`Cancelled Orders`: số đơn có status là `Cancelled`.',
         '`Cancellation Rate`: đơn hủy trên **tất cả** đơn.'],
      dax(ORDERS, 'Cancelled Orders =\nCALCULATE ( [Total Orders], fact_orders[status] = "Cancelled" )',
          "Cancellation Rate = DIVIDE ( [Cancelled Orders], [Total Orders] )"),
      "The denominator `[Total Orders]` has no status filter: it counts every order of the channel.",
      "Mẫu số `[Total Orders]` không có bộ lọc status: nó đếm mọi đơn của kênh.",
      ["dim_channel[channel_name]"], ["Cancellation Rate"],
      wrong=[wrong_dax("divides by completed orders", "Chia cho số đơn Completed",
                       ORDERS + '\n\nCancelled Orders = CALCULATE ( [Total Orders], fact_orders[status] = "Cancelled" )\n\n'
                       'Cancellation Rate = DIVIDE ( [Cancelled Orders], CALCULATE ( [Total Orders], fact_orders[status] = "Completed" ) )')])
    D(122, "category-share-of-revenue", "pbi-dax-basics", 'Calculate Category Contribution', 'Tính contribution theo category',
      "medium", ["all", "percent-of-total"],
      ('The board is reviewing the product portfolio and asks how much each category contributes to recognised '
         'revenue.'),
      ('Hội đồng quản trị rà soát danh mục sản phẩm và muốn biết mỗi category đóng góp bao nhiêu vào doanh thu ghi '
         'nhận.'),
      ['`Total Revenue`: sum of `sales_amount`, every order status.',
         '`Revenue`: the same amount for **Completed** orders only.',
         '`Revenue % of Total`: `Revenue` of the row over `Revenue` of **all products**.'],
      ['`Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.',
         '`Revenue`: cùng số tiền đó nhưng chỉ tính đơn **Completed**.',
         '`Revenue % of Total`: `Revenue` của dòng chia cho `Revenue` của **mọi sản phẩm**.'],
      dax(BASE, REVENUE, "Revenue % of Total =\nDIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_product ) ) )"),
      "In the Electronics row the numerator is filtered on Electronics; `ALL ( dim_product )` removes the product filters, "
      "so the denominator is the revenue of every category. The rows add up to 100%.",
      "Ở dòng Electronics, tử số bị lọc theo Electronics; `ALL ( dim_product )` gỡ các bộ lọc về sản phẩm, nên mẫu số là "
      "doanh thu của mọi category. Các dòng cộng lại bằng 100%.",
      ["dim_product[category]"], ["Revenue % of Total"],
      wrong=[wrong_dax("no ALL: every row is 100%", "Thiếu ALL: dòng nào cũng 100%",
                       BASE + "\n\n" + REVENUE + "\n\nRevenue % of Total = DIVIDE ( [Revenue], [Revenue] )")])
    D(123, "region-share-2025", "pbi-dax-basics", 'Compare Regional Share Within a Year', 'So sánh tỷ trọng vùng trong một năm', "medium",
      ["all", "percent-of-total", "slicer"],
      ('The page has a year slicer set to 2025. Regional shares must add up to 100% of 2025, not of the whole '
         'history.'),
      ('Trang báo cáo có slicer năm đang chọn 2025. Tỷ trọng các vùng phải cộng lại bằng 100% của năm 2025, không '
         'phải của toàn bộ lịch sử.'),
      ['`Total Revenue`: sum of `sales_amount`, every order status.',
         '`Revenue`: the same amount for **Completed** orders only.',
         "`Region %`: the region's share of `Revenue`. The denominator drops the region filter and **keeps** the "
         'year.'],
      ['`Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.',
         '`Revenue`: cùng số tiền đó nhưng chỉ tính đơn **Completed**.',
         '`Region %`: tỷ trọng `Revenue` của vùng. Mẫu số bỏ bộ lọc vùng nhưng **giữ** năm.'],
      dax(BASE, REVENUE, "Region % =\nDIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_customer[region] ) ) )"),
      "`ALL` on one column removes only that column's filter, so the 2025 slicer still applies to the denominator. "
      "`ALL ( fact_orders )` would remove every filter reaching the orders, the year included.",
      "`ALL` trên một cột chỉ gỡ bộ lọc của cột đó, nên slicer 2025 vẫn áp dụng cho mẫu số. `ALL ( fact_orders )` sẽ gỡ "
      "mọi bộ lọc đi tới bảng đơn hàng, kể cả năm.",
      ["dim_customer[region]"], ["Region %"], {"dim_date[year]": [2025]},
      wrong=[wrong_dax("ALL(fact_orders) also removes the year", "ALL(fact_orders) gỡ luôn bộ lọc năm",
                       BASE + "\n\n" + REVENUE + "\n\nRegion % = DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( fact_orders ) ) )")])
    D(124, "channel-share-2025", "pbi-dax-basics", 'Assess Channel Mix in 2025', 'Đánh giá channel mix năm 2025', "medium",
      ["all", "percent-of-total"],
      ('Marketplace sales carry a commission. To budget it, Finance needs the 2025 channel mix on recognised '
         'revenue.'),
      ('Doanh số trên Marketplace phải trả hoa hồng. Để lập ngân sách, Finance cần channel mix năm 2025 tính trên '
         'doanh thu ghi nhận.'),
      ['`Total Revenue`: sum of `sales_amount`, every order status.',
         '`Revenue`: the same amount for **Completed** orders only.',
         "`Channel %`: the channel's share of `Revenue`, across all channels, within the selected year."],
      ['`Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.',
         '`Revenue`: cùng số tiền đó nhưng chỉ tính đơn **Completed**.',
         '`Channel %`: tỷ trọng `Revenue` của kênh trên mọi kênh, trong năm đang chọn.'],
      dax(BASE, REVENUE, "Channel % =\nDIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_channel ) ) )"),
      "The four channels add up to 100%: a quick check that the denominator is right.",
      "Bốn kênh cộng lại bằng 100%: cách kiểm tra nhanh mẫu số đã đúng chưa.",
      ["dim_channel[channel_name]"], ["Channel %"], {"dim_date[year]": [2025]},
      wrong=[wrong_dax("share of the all-status revenue", "Tỷ trọng trên doanh thu mọi status",
                       BASE + "\n\n" + REVENUE + "\n\nChannel % = DIVIDE ( [Revenue], CALCULATE ( [Total Revenue], ALL ( dim_channel ) ) )")])
    D(125, "revenue-year-to-date", "pbi-dax-basics", 'Track Year-to-Date Revenue', 'Theo dõi doanh thu year-to-date', "medium",
      ["time-intelligence", "totalytd"],
      'At each month-end close, management compares cumulative recognised revenue with the annual plan.',
      'Mỗi kỳ chốt tháng, ban giám đốc so doanh thu ghi nhận lũy kế với kế hoạch năm.',
      ['`Total Revenue`: sum of `sales_amount`, every order status.',
         '`Revenue`: the same amount for **Completed** orders only.',
         '`Revenue YTD`: `Revenue` accumulated since January 1st of the same year, based on `dim_date[date]`.'],
      ['`Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.',
         '`Revenue`: cùng số tiền đó nhưng chỉ tính đơn **Completed**.',
         '`Revenue YTD`: `Revenue` lũy kế từ ngày 1/1 của cùng năm, dựa trên `dim_date[date]`.'],
      dax(BASE, REVENUE, "Revenue YTD = TOTALYTD ( [Revenue], dim_date[date] )"),
      "In the June 2025 row, `TOTALYTD` replaces June with January 1st → June 30th 2025. Time intelligence uses the date "
      "column of the marked date table, `dim_date[date]`, never `fact_orders[order_date]`.",
      "Ở dòng tháng 6/2025, `TOTALYTD` thay tháng 6 bằng khoảng 1/1 → 30/6/2025. Time intelligence dùng cột ngày của bảng "
      "Date đã mark, `dim_date[date]`, không dùng `fact_orders[order_date]`.",
      ["dim_date[year]", "dim_date[month]"], ["Revenue", "Revenue YTD"],
      wrong=[wrong_dax("YTD over all statuses", "YTD tính mọi status",
                       BASE + "\n\n" + REVENUE + "\n\nRevenue YTD = TOTALYTD ( [Total Revenue], dim_date[date] )")])
    D(126, "same-month-last-year", "pbi-dax-basics", 'Build a Like-for-Like Baseline', 'Tạo baseline cùng kỳ năm trước', "medium",
      ["time-intelligence", "sameperiodlastyear"],
      ('Sales at UrbanCart are seasonal, so comparing May with April says little. Each month of 2025 needs the '
         'same month of 2024 as its baseline.'),
      ('Doanh số của UrbanCart có tính mùa vụ nên so tháng 5 với tháng 4 không nói lên nhiều. Mỗi tháng của 2025 '
         'cần lấy cùng tháng năm 2024 làm baseline.'),
      ['`Total Revenue`: sum of `sales_amount`, every order status.',
         '`Revenue`: the same amount for **Completed** orders only.',
         '`Revenue LY`: `Revenue` of the same period one year earlier.'],
      ['`Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.',
         '`Revenue`: cùng số tiền đó nhưng chỉ tính đơn **Completed**.',
         '`Revenue LY`: `Revenue` của cùng kỳ năm trước.'],
      dax(BASE, REVENUE, REV_LY),
      "`SAMEPERIODLASTYEAR` shifts the dates of the cell back one year: the June 2025 row shows June 2024.",
      "`SAMEPERIODLASTYEAR` lùi các ngày của ô về một năm: dòng tháng 6/2025 hiện doanh thu tháng 6/2024.",
      ["dim_date[month]"], ["Revenue", "Revenue LY"], {"dim_date[year]": [2025]},
      wrong=[wrong_dax("shifts one month instead of one year", "Lùi một tháng thay vì một năm",
                       BASE + "\n\n" + REVENUE + "\n\nRevenue LY = CALCULATE ( [Revenue], DATEADD ( dim_date[date], -1, MONTH ) )")])
    D(127, "year-over-year-growth", "pbi-dax-basics", 'Report Year-over-Year Growth', 'Báo cáo tăng trưởng year-over-year', "medium",
      ["time-intelligence", "yoy", "divide"],
      'The annual report opens with one headline: how fast did recognised revenue grow?',
      'Báo cáo thường niên mở đầu bằng một con số: doanh thu ghi nhận tăng trưởng bao nhiêu?',
      ['`Total Revenue`: sum of `sales_amount`, every order status.',
         '`Revenue`: the same amount for **Completed** orders only.',
         '`Revenue LY`: `Revenue` of the same period one year earlier.',
         '`Revenue YoY %`: the change against last year, relative to **last year**, as a fraction.'],
      ['`Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn.',
         '`Revenue`: cùng số tiền đó nhưng chỉ tính đơn **Completed**.',
         '`Revenue LY`: `Revenue` của cùng kỳ năm trước.',
         '`Revenue YoY %`: mức thay đổi so với năm trước, tính trên **năm trước**, dạng số thập phân (0.09 nghĩa là 9%).'],
      dax(BASE, REVENUE, REV_LY, "Revenue YoY % = DIVIDE ( [Revenue] - [Revenue LY], [Revenue LY] )"),
      "At year level `SAMEPERIODLASTYEAR` shifts the whole year. 2024 has no previous year in the date table, so its row "
      "is blank and the visual hides it.",
      "Ở cấp năm, `SAMEPERIODLASTYEAR` lùi cả năm. Năm 2024 không có năm trước trong bảng Date nên dòng đó để trống và "
      "visual ẩn nó đi.",
      ["dim_date[year]"], ["Revenue YoY %"],
      wrong=[wrong_dax("divides by this year's revenue", "Chia cho doanh thu năm nay",
                       BASE + "\n\n" + REVENUE + "\n\n" + REV_LY + "\n\nRevenue YoY % = DIVIDE ( [Revenue] - [Revenue LY], [Revenue] )")])

    D(128, "slicers-and-share", "pbi-visualization", 'Control Slicer Scope with ALL',
      'Kiểm soát phạm vi slicer bằng ALL', "medium", ["slicer", "all", "filter-context"],
      ("The Fashion category manager's page has two slicers: year = 2025 and category = Fashion. The page must also "
         'show how much Fashion weighs among all categories each month, so one measure has to ignore the category '
         'slicer.'),
      ('Trang báo cáo của category manager ngành Fashion có hai slicer: năm = 2025 và category = Fashion. Trang còn phải cho '
         'biết Fashion chiếm bao nhiêu trong mọi category ở từng tháng, nên cần một measure bỏ qua slicer category.'),
      ['`Total Revenue`: sum of `sales_amount`, every order status. It follows both slicers.',
         '`All Categories`: `Total Revenue` ignoring the category slicer and keeping year and month.',
         '`Category Share`: `Total Revenue` over `All Categories`.'],
      ['`Total Revenue`: tổng `sales_amount`, mọi trạng thái đơn. Measure này theo cả hai slicer.',
         '`All Categories`: `Total Revenue` bỏ qua slicer category, vẫn giữ năm và tháng.',
         '`Category Share`: `Total Revenue` chia cho `All Categories`.'],
      dax(BASE, "All Categories =\nCALCULATE ( [Total Revenue], ALL ( dim_product[category] ) )",
          "Category Share = DIVIDE ( [Total Revenue], [All Categories] )"),
      "Slicers are filters on the page: every measure sees them. `ALL` inside a measure removes one of them for that "
      "measure only, which is how a card can show \"all categories\" while the page is filtered on Fashion.",
      "Slicer là bộ lọc của trang: measure nào cũng thấy chúng. `ALL` bên trong một measure gỡ một bộ lọc chỉ cho measure "
      "đó, nhờ vậy một card vẫn hiện \"mọi category\" trong khi trang đang lọc Fashion.",
      ["dim_date[month]"], ["Total Revenue", "All Categories", "Category Share"],
      {"dim_date[year]": [2025], "dim_product[category]": ["Fashion"]},
      wrong=[wrong_dax("ALL on the whole product table and the date table", "ALL trên cả bảng sản phẩm và bảng Date",
                       BASE + "\n\nAll Categories = CALCULATE ( [Total Revenue], ALL ( dim_product ), ALL ( dim_date ) )\n\n"
                       "Category Share = DIVIDE ( [Total Revenue], [All Categories] )")])

    D(129, "case-study-kpi-cards", "pbi-case-study", 'Capstone 1: Executive KPI Set', 'Capstone 1: Bộ KPI cho executive summary',
      "medium", ["case-study", "kpi-cards"],
      ("The CEO needs a one-page **Sales Overview 2025** to prepare next year's budget. The top tier holds four "
         'KPI cards, all computed on **Completed** orders. The page filter is year = 2025.'),
      ('CEO cần một trang **Sales Overview 2025** để chuẩn bị ngân sách năm sau. Tầng trên cùng gồm bốn KPI card, '
         'tất cả tính trên đơn **Completed**. Page filter là năm = 2025.'),
      ['`Revenue`: `sales_amount` of Completed orders.',
         '`Completed Orders`: number of Completed orders.',
         '`AOV (Completed)`: `Revenue` per completed order.',
         '`Margin % (Completed)`: (`Revenue` − cost of Completed orders) / `Revenue`, as a fraction.'],
      ['`Revenue`: `sales_amount` của đơn Completed.',
         '`Completed Orders`: số đơn Completed.',
         '`AOV (Completed)`: `Revenue` trên mỗi đơn hoàn tất.',
         '`Margin % (Completed)`: (`Revenue` − giá vốn của đơn Completed) / `Revenue`, dạng số thập phân (0.28 nghĩa là 28%).'],
      dax(BASE, REVENUE, ORDERS, 'Completed Orders =\nCALCULATE ( [Total Orders], fact_orders[status] = "Completed" )',
          'Completed Cost =\nCALCULATE ( SUM ( fact_orders[cost_amount] ), fact_orders[status] = "Completed" )',
          "AOV (Completed) = DIVIDE ( [Revenue], [Completed Orders] )",
          "Margin % (Completed) = DIVIDE ( [Revenue] - [Completed Cost], [Revenue] )"),
      "Keep numerator and denominator on the same orders: completed revenue divided by every order understates the AOV.",
      "Giữ tử số và mẫu số trên cùng một tập đơn: doanh thu hoàn tất chia cho mọi đơn sẽ làm AOV thấp đi.",
      [], ["Revenue", "Completed Orders", "AOV (Completed)", "Margin % (Completed)"], {"dim_date[year]": [2025]},
      wrong=[wrong_dax("AOV divided by every order", "AOV chia cho mọi đơn",
                       BASE + "\n\n" + REVENUE + "\n\n" + ORDERS + '\n\nCompleted Orders = CALCULATE ( [Total Orders], fact_orders[status] = "Completed" )\n\n'
                       'Completed Cost = CALCULATE ( SUM ( fact_orders[cost_amount] ), fact_orders[status] = "Completed" )\n\n'
                       "AOV (Completed) = DIVIDE ( [Revenue], [Total Orders] )\n\nMargin % (Completed) = DIVIDE ( [Revenue] - [Completed Cost], [Revenue] )")])
    D(130, "case-study-monthly-trend", "pbi-case-study", 'Capstone 2: Revenue Trend and YoY', 'Capstone 2: Xu hướng doanh thu và YoY',
      "medium", ["case-study", "line-chart", "time-intelligence"],
      ('The middle tier explains when growth happened: a line chart of monthly revenue in 2025 against 2024, with '
         'the growth rate in the tooltip.'),
      ('Tầng giữa trả lời câu hỏi tăng trưởng đến từ thời điểm nào: line chart doanh thu từng tháng của 2025 so '
         'với 2024, kèm tỷ lệ tăng trưởng trong tooltip.'),
      ['`Revenue`: `sales_amount` of Completed orders.',
         '`Revenue LY`: `Revenue` of the same month last year.',
         '`Revenue YoY %`: change relative to last year, as a fraction.'],
      ['`Revenue`: `sales_amount` của đơn Completed.',
         '`Revenue LY`: `Revenue` của cùng tháng năm trước.',
         '`Revenue YoY %`: mức thay đổi so với năm trước, dạng số thập phân (0.09 nghĩa là 9%).'],
      dax(BASE, REVENUE, REV_LY, "Revenue YoY % = DIVIDE ( [Revenue] - [Revenue LY], [Revenue LY] )"),
      "Put the month number on the axis so the months are in calendar order. The three measures come from the "
      "DAX topic: the capstone reuses them on one page.",
      "Đưa số tháng lên trục để các tháng đúng thứ tự. Ba measure này đã có ở chủ đề DAX: capstone dùng lại "
      "chúng trên một trang.",
      ["dim_date[month]"], ["Revenue", "Revenue LY", "Revenue YoY %"], {"dim_date[year]": [2025]},
      wrong=[wrong_dax("growth over all statuses", "Tăng trưởng tính mọi status",
                       BASE + "\n\nRevenue = [Total Revenue]\n\nRevenue LY = CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) )\n\n"
                       "Revenue YoY % = DIVIDE ( [Revenue] - [Revenue LY], [Revenue LY] )")])
    D(131, "case-study-city-breakdown", "pbi-case-study", 'Capstone 3: Revenue Contribution by City', 'Capstone 3: Đóng góp doanh thu theo thành phố',
      "medium", ["case-study", "bar-chart", "percent-of-total"],
      ('The bottom tier shows where revenue is concentrated, so that the CEO can decide which markets receive '
         'budget first.'),
      'Tầng dưới cho thấy doanh thu tập trung ở đâu, để CEO quyết định thị trường nào được ưu tiên ngân sách.',
      ['`Revenue`: `sales_amount` of Completed orders.',
         "`City %`: the city's share of `Revenue` across all cities, within 2025."],
      ['`Revenue`: `sales_amount` của đơn Completed.',
         '`City %`: tỷ trọng `Revenue` của thành phố trên mọi thành phố, trong năm 2025.'],
      dax(BASE, REVENUE, "City % =\nDIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_customer[city] ) ) )"),
      "The bar chart sorted by `[Revenue]` shows which city leads; the share makes the gap readable. Ha Noi and Ho Chi Minh "
      "City are close: read the values, not the bar lengths.",
      "Bar chart sắp theo `[Revenue]` cho biết thành phố nào dẫn đầu; tỷ trọng giúp đọc khoảng cách. Ha Noi và Ho Chi Minh "
      "City khá sát nhau: hãy đọc giá trị, đừng nhìn độ dài cột.",
      ["dim_customer[city]"], ["Revenue", "City %"], {"dim_date[year]": [2025]},
      wrong=[wrong_dax("ALL on the region instead of the city", "ALL trên region thay vì city",
                       BASE + "\n\n" + REVENUE + "\n\nCity % = DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_customer[region] ) ) )")])
    return P


# ---------------------------------------------------------------------------------------------- writing
def _schema(p: Problem) -> dict[str, dict[str, str]]:
    out = {t: dict(SCHEMA[t]) for t in p.tables}
    if p.date_only:
        out["dim_date"] = {"date": "DATE"}
    return out


def _md_list(items: list[str]) -> list[str]:
    return [f"- {r}" for r in items]


# Real Power BI Desktop / Power Query screenshot of each problem (apps/web/public/pbi, see crop_pbi_shots.py).
# DAX problems show the finished visual: the same numbers as Test 1.
PQ_PICTURES = {
    101: ("pq-editor", "The raw table in the Power Query Editor.", "Bảng gốc trong Power Query Editor."),
    102: ("pq-missing", "The orders whose discount_pct is empty.", "Các đơn đang bị trống discount_pct."),
    103: ("pq-duplicates", "Orders exported twice: the same row appears again.", "Đơn bị xuất hai lần: cùng một dòng xuất hiện lại."),
    104: ("pq-quality", "The raw customers: random upper case, spaces, empty cities.", "Dữ liệu khách hàng gốc: viết hoa lộn xộn, thừa khoảng trắng, thiếu thành phố."),
    105: ("pq-status", "The status column before cleaning: one status, many spellings.", "Cột status khi chưa làm sạch: một trạng thái có nhiều cách viết."),
    106: ("pq-split-menu", "The Split column menu of the Power Query Editor.", "Menu Split column trong Power Query Editor."),
    107: ("pq-add-column", "The products table and the Add column tab.", "Bảng products và tab Add column."),
    108: ("pq-merge", "The Merge dialog between the Q4 orders and products.", "Hộp thoại Merge giữa đơn quý 4 và products."),
    109: ("pq-append", "Both order files after an Append.", "Hai file đơn hàng sau khi Append."),
}


def picture(p: Problem, vi: bool) -> str:
    name, en, vn = PQ_PICTURES.get(p.num) or (
        f"visual-{p.num}", "The finished visual in Power BI Desktop. Run your code: Test 1 gives the same numbers.",
        "Visual hoàn chỉnh trong Power BI Desktop. Bấm Chạy thử: Test 1 ra đúng các con số này.")
    return f"![{vn if vi else en}](/pbi/{name}.webp)"


def statement(p: Problem, vi: bool) -> str:
    topic = TOPICS[p.topic][1 if vi else 0]
    title = p.title_vi if vi else p.title
    kind = ("Power Query" if p.mode == "pq" else "DAX")
    head = (f"> Khóa: **{COURSE}** · Chủ đề: **{topic}** · Độ khó: **{DIFF_VI[p.difficulty]}** · Dạng bài: **{kind}**"
            if vi else f"> Course: **{COURSE}** · Topic: **{topic}** · Difficulty: **{p.difficulty}** · Type: **{kind}**")
    L = [f"# {title}", "", head, "", "## Bối cảnh" if vi else "## Context", "", p.context_vi if vi else p.context, "", picture(p, vi), "",
         "## Yêu cầu" if vi else "## Requirements", "", *_md_list(p.requirements_vi if vi else p.requirements), ""]
    if p.mode == "pq":
        cols = ", ".join(f"`{c}`" for c in p.output)
        srcs = ", ".join(f"`{t}`" for t in p.tables)
        L += ["## Kết quả" if vi else "## Output", "",
              (f"Bảng do bước cuối cùng trả về, gồm các cột {cols} (thứ tự dòng không quan trọng). Bảng nguồn: {srcs} "
               "(xem tab *Data*).") if vi else
              (f"The table the last step returns, with the columns {cols} (row order does not matter). Source tables: "
               f"{srcs} (see the *Data* tab)."), ""]
    else:
        rows = ", ".join(f"`{r}`" for r in p.rows) or ("không có (một dòng tổng)" if vi else "none (one total row)")
        vals = ", ".join(f"`{v}`" for v in p.values)
        flt = ", ".join(f"`{k}` = {', '.join(map(str, v))}" for k, v in p.filters.items()) or ("không" if vi else "none")
        rels = "\n".join(f"- `{r.replace(' -> ', '` → `')}`" for r in RELATIONSHIPS)
        L += ["## Visual được chấm" if vi else "## The graded visual", "",
              "| Thành phần | Thiết lập |" if vi else "| Element | Setting |", "|---|---|",
              f"| {'Hàng (Rows)' if vi else 'Rows'} | {rows} |",
              f"| {'Giá trị (measure cần định nghĩa)' if vi else 'Values (measures to define)'} | {vals} |",
              f"| {'Slicer / bộ lọc' if vi else 'Slicers / filters'} | {flt} |", "",
              "## Mô hình dữ liệu" if vi else "## Data model", "",
              ("Quan hệ một-nhiều, lọc một chiều từ dimension sang fact; `dim_date` là bảng Date đã mark (cột `date`):"
               if vi else "One-to-many relationships, single filter direction from the dimension to the fact; `dim_date` "
               "is the marked date table (column `date`):"), "", rels, ""]
        if p.date_only:
            L += [("Ở bài này `dim_date` chỉ có cột `date`." if vi else "In this problem `dim_date` only has its `date` column."), ""]
    return "\n".join(L) + "\n"


def editorial(p: Problem, vi: bool) -> str:
    fence = "json" if p.mode == "pq" else "dax"
    sol = p.solution.strip()
    out = ["## Hướng dẫn giải" if vi else "## Walkthrough", "", p.walkthrough_vi if vi else p.walkthrough, "",
           "## Lời giải mẫu" if vi else "## Reference solution", "", f"```{fence}", sol, "```", ""]
    if p.wrong:
        out += ["## Lỗi hay gặp" if vi else "## Common mistakes", "", *[f"- {(w[1] if vi else w[0])}" for w in p.wrong], ""]
    return "\n".join(out)


def starter(p: Problem) -> str:
    if p.mode == "pq":
        return steps(S(p.tables[0]))
    return "-- Define each measure on its own line: Measure name = formula\n-- Calculated column: table[column] = formula\n\n"


def problem_yaml(p: Problem) -> str:
    import yaml

    pbi: dict[str, Any] = {"mode": p.mode}
    if p.mode == "dax":
        pbi["relationships"] = RELATIONSHIPS
        pbi["date_table"] = "dim_date.date"
        pbi["visual"] = {"rows": p.rows, "values": p.values, "filters": p.filters}
    doc = {
        "slug": p.full_slug, "title": p.title, "title_vi": p.title_vi, "type": "pbi", "difficulty": p.difficulty,
        "tags": p.tags, "timeout_s": 10, "tables": _schema(p),
        "checker": {"order_matters": False, "check_column_names": True, "float_tolerance": 1e-6, "pbi": pbi},
        "tests": [{"id": "visible", "hidden": False, "weight": 1}, {"id": "hidden_1", "hidden": True, "weight": 1}],
    }
    header = f"# problems/{p.topic}/{p.full_slug}/problem.yaml (generated by scripts/authoring/gen_pbi_fundamentals.py)\n"
    return header + yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=120)


def _csv(df: pd.DataFrame) -> str:
    return df.to_csv(index=False, lineterminator="\n")


def write_problem(root: Path, p: Problem, data: dict[str, dict[str, pd.DataFrame]]) -> None:
    folder = root / "problems" / p.topic / p.full_slug
    (folder / "wrong_solutions").mkdir(parents=True, exist_ok=True)

    def w(name: str, text: str) -> None:
        (folder / name).write_text(text, encoding="utf-8", newline="\n")

    w("problem.yaml", problem_yaml(p))
    w("statement.md", statement(p, False))
    w("statement.vi.md", statement(p, True))
    w("editorial.md", editorial(p, False))
    w("editorial.vi.md", editorial(p, True))
    w("starter.txt", starter(p))
    w("solution.txt", p.solution if p.solution.endswith("\n") else p.solution + "\n")
    for i, (_b, _bv, code) in enumerate(p.wrong, 1):
        w(f"wrong_solutions/wrong_{i}.txt", code)
    schema = _schema(p)
    for test, frames_ in data.items():
        d = folder / "data" / test
        d.mkdir(parents=True, exist_ok=True)
        for t, cols in schema.items():
            (d / f"{t}.csv").write_text(_csv(frames_[t][list(cols)]), encoding="utf-8", newline="\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", type=Path, default=Path("."), help="repository root")
    args = ap.parse_args()
    ps = problems()
    assert len(ps) == 31 and len({p.num for p in ps}) == 31
    data = {"visible": frames(*VISIBLE), "hidden_1": frames(*HIDDEN)}
    for p in ps:
        write_problem(args.root, p, data)
    print(f"wrote {len(ps)} problems under {args.root.resolve() / 'problems'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
