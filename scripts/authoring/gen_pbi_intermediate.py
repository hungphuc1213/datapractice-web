# scripts/authoring/gen_pbi_intermediate.py
"""Generate the graded problems of Intermediate Power BI (course "pbii", decision 2026-12-28), topics 1-3 (4-7:
gen_pbi_intermediate2.py), from the
seeded dataset of urbancart2.py. Same formats and helpers as gen_pbi_fundamentals.py; the lessons, quizzes and
topic.yaml files are written by hand.

    python scripts/authoring/gen_pbi_intermediate.py --root .
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_pbi_fundamentals as g  # noqa: E402
import urbancart2 as uc2  # noqa: E402
from gen_pbi_fundamentals import S, dax, steps, wrong_dax, wrong_steps  # noqa: E402

COURSE = "Intermediate Power BI"
TOPICS = {
    "pbii-power-query": ("Advanced Power Query", "Power Query nâng cao"),
    "pbii-data-modeling": ("Advanced Data Modeling", "Data modeling nâng cao"),
    "pbii-context-transition": ("Iterators & Context Transition", "Iterator và context transition"),
    "pbii-customer-product": ("Customer and Product Analysis", "Phân tích khách hàng và sản phẩm"),
    "pbii-time-intelligence": ("Advanced Time Intelligence", "Time intelligence nâng cao"),
    "pbii-interactive-reports": ("Interactive Reports", "Báo cáo tương tác"),
    "pbii-performance-security": ("Performance and Security", "Hiệu năng và bảo mật"),
    "pbii-capstone": ("Capstone: Report to the Board", "Dự án cuối khóa: báo cáo ban giám đốc"),
}
M12 = {m: "BIGINT" for m in uc2.MONTHS}
SCHEMA: dict[str, dict[str, str]] = {
    **{t: g.SCHEMA[t] for t in ("fact_orders", "dim_customer", "dim_product", "dim_channel")},
    "dim_date": {**g.SCHEMA["dim_date"], "month_start": "DATE"},
    "fact_target": {"month_start": "DATE", "region": "TEXT", "target_amount": "BIGINT"},
    "dim_tag": {"tag_id": "INTEGER", "tag_name": "TEXT"},
    "bridge_customer_tag": {"customer_id": "TEXT", "tag_id": "INTEGER"},
    "cost_history": {"product_id": "TEXT", "unit_cost": "BIGINT", "valid_from": "DATE", "valid_to": "DATE"},
    "fact_stock": {"count_date": "DATE", "category": "TEXT", "stock_units": "INTEGER"},
    "metric_list": {"metric_name": "TEXT", "sort_order": "INTEGER"},
    "user_access": {"email": "TEXT", "region": "TEXT"},
    "refunds": {"refund_id": "TEXT", "order_id": "TEXT", "refund_date": "DATE", "refund_amount": "BIGINT"},
    "targets_2026": {"region": "TEXT", **M12},
    "stock_report": {"warehouse": "TEXT", "category": "TEXT", **{m: "INTEGER" for m in uc2.MONTHS[:6]}},
    "orders_2026_raw": {"order_id": "TEXT", "order_date": "DATE", "customer_id": "TEXT", "channel": "TEXT", "status": "TEXT"},
}
STAR = ["fact_orders", "dim_customer", "dim_product", "dim_channel", "dim_date"]
TARGET_REL = "fact_target.month_start -> dim_date.date"
REVENUE = 'Revenue =\nCALCULATE (\n    SUM ( fact_orders[sales_amount] ),\n    fact_orders[status] = "Completed"\n)'
REV_EN = "`Revenue`: `sales_amount` of **Completed** orders."
REV_VI = "`Revenue`: `sales_amount` của các đơn **Completed**."


@dataclass
class P2(g.Problem):
    extra_rels: list[str] = field(default_factory=list)
    inactive: list[str] = field(default_factory=list)
    total: bool = False
    blank_is_zero: bool = False
    sample: tuple[str, str] = ("", "")  # small before / after example (statement)
    start: str = ""  # the formula to repair; "" = the empty starter


def tbl(head: str, *rows: str) -> str:
    n = head.count("|") + 1
    return "\n".join([f"| {head} |", "|" + "---|" * n, *[f"| {r} |" for r in rows]])


def problems() -> list[P2]:  # noqa: PLR0915
    P: list[P2] = []

    def Q(num, slug, title, title_vi, diff, tags, tables, ctx, ctx_vi, req, req_vi, sol, walk, walk_vi, out, wrong, sample=("", ""), **kw):  # type: ignore[no-untyped-def]
        P.append(P2(num, slug, "pbii-power-query", title, title_vi, diff, tags, "pq", tables, ctx, ctx_vi, req, req_vi, sol, walk, walk_vi,
                    wrong=wrong, output=out, sample=sample, **kw))

    def D(num, slug, topic, title, title_vi, diff, tags, ctx, ctx_vi, req, req_vi, sol, walk, walk_vi, rows, values, filters=None, wrong=(), extra=(), **kw):  # type: ignore[no-untyped-def]
        P.append(P2(num, slug, topic, title, title_vi, diff, tags, "dax", [*STAR, *extra], ctx, ctx_vi, req, req_vi, sol, walk, walk_vi,
                    wrong=list(wrong), rows=rows, values=values, filters=filters or {}, **kw))

    # ============================================================================ topic 1: Power Query
    ren = lambda a, b: {"op": "rename_column", "column": a, "new_name": b}  # noqa: E731
    pick = lambda *c: {"op": "choose_columns", "columns": list(c)}  # noqa: E731
    Q(201, "unpivot-the-target-file", "Turn the Target File into a Table", "Biến file chỉ tiêu thành bảng dữ liệu", "easy",
      ["unpivot", "rename-column"], ["targets_2026"],
      "Finance keeps the 2026 revenue targets in a planning file with one column per month. It is easy to read, but a model cannot "
      "relate twelve columns to a Date table. It needs one row per region and month.",
      "Phòng tài chính lưu chỉ tiêu doanh thu 2026 trong một file kế hoạch, mỗi tháng một cột. File này dễ đọc bằng mắt, nhưng model "
      "không thể nối mười hai cột với bảng Date. Model cần mỗi vùng, mỗi tháng là một dòng.",
      ["Start from `targets_2026`.", "Keep `region` and turn every month column into rows (**Unpivot Other Columns**).",
       "Rename `Attribute` → `month` and `Value` → `target_amount`.", "Keep `region`, `month`, `target_amount`."],
      ["Bắt đầu từ `targets_2026`.", "Giữ `region`, chuyển mọi cột tháng thành dòng (**Unpivot Other Columns**).",
       "Đổi tên `Attribute` → `month` và `Value` → `target_amount`.", "Giữ `region`, `month`, `target_amount`."],
      steps(S("targets_2026"), {"op": "unpivot_other_columns", "columns": ["region"]}, ren("Attribute", "month"), ren("Value", "target_amount"),
            pick("region", "month", "target_amount")),
      "Select the column that stays (`region`) and use **Unpivot Other Columns**. Selecting the twelve months and using **Unpivot "
      "Columns** gives the same table today. The difference shows later: when a new column arrives in the file, *Unpivot Other Columns* "
      "turns it into rows too, while a fixed list leaves it behind as an extra column.",
      "Chọn cột cần giữ (`region`) rồi dùng **Unpivot Other Columns**. Chọn mười hai cột tháng rồi dùng **Unpivot Columns** cũng ra cùng "
      "bảng ở thời điểm này. Khác biệt nằm ở về sau: khi file có thêm cột mới, *Unpivot Other Columns* tự chuyển nó thành dòng, còn danh "
      "sách cố định thì để nó lại thành một cột thừa.",
      ["region", "month", "target_amount"],
      [wrong_steps("only the first six months are unpivoted", "Chỉ unpivot sáu tháng đầu", S("targets_2026"),
                   {"op": "unpivot_columns", "columns": uc2.MONTHS[:6]}, ren("Attribute", "month"), ren("Value", "target_amount"),
                   pick("region", "month", "target_amount"))],
      (("The file (first columns):\n\n" + tbl("region | jan | feb | …", "Central | 34,000,000 | 22,000,000 | …")
        + "\n\nThe table you need:\n\n" + tbl("region | month | target_amount", "Central | jan | 34,000,000", "Central | feb | 22,000,000")),
       ("File gốc (vài cột đầu):\n\n" + tbl("region | jan | feb | …", "Central | 34.000.000 | 22.000.000 | …")
        + "\n\nBảng cần có:\n\n" + tbl("region | month | target_amount", "Central | jan | 34.000.000", "Central | feb | 22.000.000"))))
    stock = [{"op": "fill_down", "columns": ["warehouse"]}, {"op": "filter_rows", "column": "category", "condition": "not_equals", "value": "Total"}]
    stock_end = [{"op": "unpivot_other_columns", "columns": ["warehouse", "category"]}, ren("Attribute", "month"), ren("Value", "stock_units"),
                 pick("warehouse", "category", "month", "stock_units")]
    Q(202, "reshape-the-stock-report", "Clean a Printed Stock Report", "Làm sạch báo cáo tồn kho dạng in", "medium",
      ["fill-down", "filter-rows", "unpivot"], ["stock_report"],
      "The warehouse team sends a report made for printing: the warehouse name appears once per block, every block ends with a `Total` "
      "row, and each month is a column. Loaded as it is, the totals would be counted twice.",
      "Đội kho gửi một báo cáo làm ra để in: tên kho chỉ ghi một lần ở đầu mỗi khối, cuối mỗi khối có dòng `Total`, và mỗi tháng là một "
      "cột. Nếu nạp nguyên như vậy, các dòng tổng sẽ bị cộng hai lần.",
      ["Start from `stock_report`.", "Fill the empty `warehouse` cells with the name above (**Fill Down**).",
       "Remove the rows whose `category` is `Total`.", "Turn the month columns into rows, then rename `Attribute` → `month` and `Value` → `stock_units`.",
       "Keep `warehouse`, `category`, `month`, `stock_units`."],
      ["Bắt đầu từ `stock_report`.", "Điền các ô `warehouse` trống bằng tên kho phía trên (**Fill Down**).",
       "Bỏ các dòng có `category` là `Total`.", "Chuyển các cột tháng thành dòng, rồi đổi tên `Attribute` → `month` và `Value` → `stock_units`.",
       "Giữ `warehouse`, `category`, `month`, `stock_units`."],
      steps(S("stock_report"), *stock, *stock_end),
      "Fill down before anything else, while the rows are still in the printed order: the order is what tells which warehouse an empty cell "
      "belongs to. Then remove the totals and unpivot. A category a warehouse does not store has empty cells, and unpivot drops them, so "
      "those rows simply do not exist in the result.",
      "Fill Down trước tiên, khi các dòng còn đúng thứ tự như bản in, vì chính thứ tự đó cho biết ô trống thuộc kho nào. Sau đó bỏ dòng "
      "tổng rồi unpivot. Ngành hàng mà kho không chứa có các ô trống, unpivot bỏ qua ô trống nên những dòng đó không xuất hiện trong kết quả.",
      ["warehouse", "category", "month", "stock_units"],
      [wrong_steps("Total rows kept", "Còn giữ dòng Total", S("stock_report"), stock[0], *stock_end),
       wrong_steps("Fill Down missing: the warehouse is empty on most rows", "Thiếu Fill Down: phần lớn dòng bị trống tên kho",
                   S("stock_report"), stock[1], *stock_end)],
      (("One block of the report:\n\n" + tbl("warehouse | category | jan | …", "Binh Duong | Electronics | 298 | …", " | Home & Kitchen | 488 | …", " | Total | 2,161 | …")),
       ("Một khối của báo cáo:\n\n" + tbl("warehouse | category | jan | …", "Binh Duong | Electronics | 298 | …", " | Home & Kitchen | 488 | …", " | Total | 2.161 | …"))))
    clean = [{"op": "trim", "columns": ["status"]}, {"op": "capitalize_each_word", "columns": ["status"]}]
    grp = {"op": "group_by", "columns": ["channel", "status"], "aggregations": [{"name": "orders", "operation": "count_rows"}]}
    piv = {"op": "pivot_column", "column": "status", "values_column": "orders", "aggregation": "sum"}
    Q(203, "pivot-orders-by-status", "Orders by Channel and Status", "Số đơn theo kênh và trạng thái", "medium",
      ["group-by", "pivot"], ["orders_2026_raw"],
      "Operations wants a small table to paste into an email: one row per channel, one column per order status, and the number of orders in "
      "each cell. The `status` text of the export is still messy.",
      "Đội vận hành cần một bảng nhỏ để dán vào email: mỗi kênh một dòng, mỗi trạng thái đơn một cột, trong ô là số đơn. Cột `status` của "
      "file xuất vẫn còn lộn xộn.",
      ["Start from `orders_2026_raw`.", "Clean `status` with **Trim** then **Capitalize Each Word**.",
       "Count the orders per `channel` and `status` (**Group By**).", "Turn the values of `status` into columns (**Pivot Column**).",
       "Keep `channel`, `Completed`, `Cancelled`, `Returned`, in this order."],
      ["Bắt đầu từ `orders_2026_raw`.", "Làm sạch `status` bằng **Trim** rồi **Capitalize Each Word**.",
       "Đếm số đơn theo `channel` và `status` (**Group By**).", "Chuyển các giá trị của `status` thành cột (**Pivot Column**).",
       "Giữ `channel`, `Completed`, `Cancelled`, `Returned`, đúng thứ tự này."],
      steps(S("orders_2026_raw"), *clean, grp, piv, pick("channel", "Completed", "Cancelled", "Returned")),
      "Group first, so that the table only has `channel`, `status` and the count. Pivot keeps **every other column** as a row key: if "
      "`order_id` is still there, each order stays on its own row. And without the cleaning step, `completed` and `COMPLETED` would each "
      "become a column.",
      "Group trước để bảng chỉ còn `channel`, `status` và số đếm. Pivot giữ **mọi cột còn lại** làm khóa của dòng: nếu `order_id` vẫn còn, "
      "mỗi đơn sẽ nằm riêng một dòng. Và nếu bỏ qua bước làm sạch, `completed` với `COMPLETED` sẽ thành hai cột khác nhau.",
      ["channel", "Completed", "Cancelled", "Returned"],
      [wrong_steps("status not cleaned: only one spelling is counted", "Chưa làm sạch status: chỉ đếm được một cách viết", S("orders_2026_raw"), grp, piv,
                   pick("channel", "Completed", "Cancelled", "Returned"))], blank_is_zero=True)
    prof = {"op": "group_by", "columns": ["customer_id"], "aggregations": [
        {"name": "orders", "operation": "count_rows"}, {"name": "first_order", "operation": "min", "column": "order_date"},
        {"name": "last_order", "operation": "max", "column": "order_date"}, {"name": "revenue", "operation": "sum", "column": "sales_amount"}]}
    Q(204, "build-a-customer-profile", "Build a Customer Profile Table", "Tạo bảng hồ sơ khách hàng", "easy",
      ["filter-rows", "group-by"], ["fact_orders"],
      "The CRM team wants one row per customer with four facts: how many orders, the first and the last order date, and the money spent. "
      "Cancelled and returned orders do not count.",
      "Đội CRM muốn mỗi khách hàng một dòng với bốn thông tin: số đơn, ngày mua đầu tiên, ngày mua gần nhất và số tiền đã chi. Đơn hủy và "
      "đơn trả không được tính.",
      ["Start from `fact_orders` and keep the `Completed` orders.",
       "**Group By** `customer_id` with four aggregations: `orders` (Count Rows), `first_order` (Min of `order_date`), `last_order` (Max of "
       "`order_date`), `revenue` (Sum of `sales_amount`)."],
      ["Bắt đầu từ `fact_orders`, giữ các đơn `Completed`.",
       "**Group By** `customer_id` với bốn phép tính: `orders` (Count Rows), `first_order` (Min của `order_date`), `last_order` (Max của "
       "`order_date`), `revenue` (Sum của `sales_amount`)."],
      steps(S("fact_orders"), {"op": "filter_rows", "column": "status", "condition": "equals", "value": "Completed"}, prof),
      "In the Group By window, choose *Advanced* to add several aggregations at once. The filter has to come first: after grouping, `status` "
      "no longer exists and a cancelled order can no longer be told apart.",
      "Trong cửa sổ Group By, chọn *Advanced* để thêm nhiều phép tính cùng lúc. Bước lọc phải đứng trước: sau khi group, cột `status` không "
      "còn nữa nên không thể tách đơn hủy ra được.",
      ["customer_id", "orders", "first_order", "last_order", "revenue"],
      [wrong_steps("cancelled and returned orders counted", "Tính cả đơn hủy và đơn trả", S("fact_orders"), prof)])
    ref_g = {"op": "group_by", "columns": ["order_id"], "aggregations": [{"name": "payments", "operation": "count_rows"},
                                                                       {"name": "refunded", "operation": "sum", "column": "refund_amount"}]}
    ref_m = {"op": "merge_queries", "table": "fact_orders", "left_on": ["order_id"], "right_on": ["order_id"], "join_kind": "left_outer", "expand": ["sales_amount"], "prefix": False}
    Q(205, "reconcile-the-refunds", "Reconcile Refunds with Orders", "Đối soát tiền hoàn với đơn hàng", "hard",
      ["group-by", "merge", "custom-column", "grain"], ["refunds", "fact_orders"],
      "The bank splits large refunds into two payments, so an order can appear twice in `refunds`. The auditor asks for one row per "
      "refunded order: what was sold, what was paid back, and the share it represents.",
      "Ngân hàng tách khoản hoàn lớn thành hai lần chi, nên một đơn có thể xuất hiện hai lần trong `refunds`. Kiểm toán cần mỗi đơn được "
      "hoàn đúng một dòng: đã bán bao nhiêu, đã trả lại bao nhiêu, và chiếm tỷ lệ nào.",
      ["Start from `refunds` and **Group By** `order_id`: `payments` (Count Rows) and `refunded` (Sum of `refund_amount`).",
       "**Merge** with `fact_orders` on `order_id` (Left Outer) and expand `sales_amount`.",
       "**Custom Column** `refund_rate` = `[refunded] / [sales_amount]`.",
       "Keep `order_id`, `payments`, `sales_amount`, `refunded`, `refund_rate`."],
      ["Bắt đầu từ `refunds`, **Group By** `order_id`: `payments` (Count Rows) và `refunded` (Sum của `refund_amount`).",
       "**Merge** với `fact_orders` theo `order_id` (Left Outer), expand cột `sales_amount`.",
       "**Custom Column** `refund_rate` = `[refunded] / [sales_amount]`.",
       "Giữ `order_id`, `payments`, `sales_amount`, `refunded`, `refund_rate`."],
      steps(S("refunds"), ref_g, ref_m, {"op": "add_custom_column", "name": "refund_rate", "formula": "[refunded] / [sales_amount]"},
            pick("order_id", "payments", "sales_amount", "refunded", "refund_rate")),
      "Bring both tables to the same grain before joining. `refunds` has one row per payment and `fact_orders` one row per order; after the "
      "Group By both have one row per order. Merging first repeats `sales_amount` on each payment, and any later sum of it is too high.",
      "Đưa hai bảng về cùng grain rồi mới nối. `refunds` có mỗi lần chi một dòng, `fact_orders` có mỗi đơn một dòng; sau Group By cả hai đều "
      "là mỗi đơn một dòng. Nếu merge trước, `sales_amount` bị lặp lại ở từng lần chi và mọi phép cộng về sau đều bị thừa.",
      ["order_id", "payments", "sales_amount", "refunded", "refund_rate"],
      [wrong_steps("merged first, then summed: sales_amount is counted once per payment", "Merge trước rồi mới cộng: sales_amount bị tính theo từng lần chi",
                   S("refunds"), ref_m, {"op": "group_by", "columns": ["order_id"], "aggregations": [
                       {"name": "payments", "operation": "count_rows"}, {"name": "sales_amount", "operation": "sum", "column": "sales_amount"},
                       {"name": "refunded", "operation": "sum", "column": "refund_amount"}]},
                   {"op": "add_custom_column", "name": "refund_rate", "formula": "[refunded] / [sales_amount]"},
                   pick("order_id", "payments", "sales_amount", "refunded", "refund_rate"))])
    anti = {"op": "merge_queries", "table": "orders_2026_raw", "left_on": ["customer_id"], "right_on": ["customer_id"], "join_kind": "left_anti", "expand": [], "prefix": False}
    Q(206, "find-dormant-customers", "Customers Without an Order This Year", "Khách chưa mua lần nào trong năm nay", "medium",
      ["merge", "left-anti"], ["dim_customer", "orders_2026_raw"],
      "Half of 2026 has gone by. Marketing wants to call back the consumers who have not placed a single order this year. A cancelled order "
      "still counts as contact, so the status does not matter here.",
      "Nửa năm 2026 đã trôi qua. Đội marketing muốn gọi lại những khách cá nhân chưa đặt đơn nào trong năm nay. Đơn hủy vẫn được xem là có "
      "liên hệ, nên bài này không cần xét trạng thái đơn.",
      ["Start from `dim_customer` and keep the `Consumer` segment.",
       "Keep only the customers **without** a row in `orders_2026_raw` (**Merge Queries**, Left Anti, on `customer_id`).",
       "Keep `customer_id`, `full_name`, `city`."],
      ["Bắt đầu từ `dim_customer`, giữ segment `Consumer`.",
       "Chỉ giữ khách **không có** dòng nào trong `orders_2026_raw` (**Merge Queries**, Left Anti, theo `customer_id`).",
       "Giữ `customer_id`, `full_name`, `city`."],
      steps(S("dim_customer"), {"op": "filter_rows", "column": "segment", "condition": "equals", "value": "Consumer"}, anti, pick("customer_id", "full_name", "city")),
      "**Left Anti** keeps the rows of the first table that have no match in the second. There is nothing to expand: by definition the other "
      "table has no value for these customers. Check the result with a count: dormant customers + customers with an order = all consumers.",
      "**Left Anti** giữ những dòng của bảng thứ nhất không tìm thấy trong bảng thứ hai. Không có cột nào để expand, vì theo định nghĩa bảng "
      "kia không có giá trị cho các khách này. Kiểm tra bằng phép đếm: khách ngủ đông + khách có đơn = toàn bộ khách cá nhân.",
      ["customer_id", "full_name", "city"],
      [wrong_steps("Inner join: customers who did order", "Dùng Inner: ra đúng những khách đã mua", S("dim_customer"),
                   {"op": "filter_rows", "column": "segment", "condition": "equals", "value": "Consumer"}, {**anti, "join_kind": "inner"}, pick("customer_id", "full_name", "city"))])

    # ============================================================================ topic 2: modeling
    T = "pbii-data-modeling"
    y = lambda v: {"dim_date[year]": [v]}  # noqa: E731
    target = "Target = SUM ( fact_target[target_amount] )"
    ach = "Achievement % = DIVIDE ( [Revenue], [Target] )"
    D(207, "revenue-against-target", T, "Revenue against Target", "Doanh thu so với chỉ tiêu", "easy", ["multiple-facts", "divide"],
      "Finance asks one question every month: are we on target? Revenue comes from `fact_orders` (one row per order) and the target from "
      "`fact_target` (one row per month and region). The two facts meet in `dim_date`.",
      "Tháng nào phòng tài chính cũng hỏi một câu: có đạt chỉ tiêu không? Doanh thu nằm ở `fact_orders` (mỗi đơn một dòng), chỉ tiêu nằm ở "
      "`fact_target` (mỗi tháng, mỗi vùng một dòng). Hai bảng fact gặp nhau ở `dim_date`.",
      [REV_EN, "`Target`: sum of `target_amount`.", "`Achievement %`: `Revenue` divided by `Target`, as a fraction."],
      [REV_VI, "`Target`: tổng `target_amount`.", "`Achievement %`: `Revenue` chia `Target`, dạng số thập phân."],
      dax(REVENUE, target, ach),
      "Never relate two fact tables directly. Both are related to `dim_date`, so a month on the rows filters each of them on its own side. "
      "From July on there is no revenue yet: `Achievement %` is blank, not 0, because `DIVIDE` returns blank for a blank numerator.",
      "Đừng nối trực tiếp hai bảng fact. Cả hai đều nối với `dim_date`, nên một tháng trên dòng sẽ lọc từng bảng theo đường riêng. Từ tháng 7 "
      "chưa có doanh thu: `Achievement %` để trống chứ không phải 0, vì `DIVIDE` trả về trống khi tử số trống.",
      ["dim_date[month]"], ["Revenue", "Target", "Achievement %"], y(2026),
      [wrong_dax("the ratio is upside down", "Đảo ngược tử số và mẫu số", dax(REVENUE, target, "Achievement % = DIVIDE ( [Target], [Revenue] )")),
       wrong_dax("all order statuses in Revenue", "Revenue tính cả đơn hủy và đơn trả", dax("Revenue = SUM ( fact_orders[sales_amount] )", target, ach))],
      extra=["fact_target"], extra_rels=[TARGET_REL])
    target_t = "Target =\nCALCULATE (\n    SUM ( fact_target[target_amount] ),\n    TREATAS ( VALUES ( dim_customer[region] ), fact_target[region] )\n)"
    D(208, "target-by-region", T, "Bring the Target to the Region", "Đưa chỉ tiêu về từng vùng", "medium", ["treatas", "multiple-facts"],
      "The regional managers want the same comparison by region. `fact_target` has a `region` column, but `dim_customer[region]` repeats "
      "for many customers, so no one-to-many relationship is possible between them.",
      "Các quản lý vùng muốn so sánh theo từng vùng. `fact_target` có cột `region`, nhưng `dim_customer[region]` lặp lại ở nhiều khách nên "
      "không thể tạo quan hệ một-nhiều giữa hai bảng.",
      [REV_EN, "`Target`: the target of the region on the row. Pass the region filter with `TREATAS`.", "`Achievement %`: `Revenue` divided by `Target`."],
      [REV_VI, "`Target`: chỉ tiêu của vùng trên dòng đang xét. Truyền bộ lọc vùng bằng `TREATAS`.", "`Achievement %`: `Revenue` chia `Target`."],
      dax(REVENUE, target_t, ach),
      "`VALUES ( dim_customer[region] )` is the list of regions visible in the cell. `TREATAS` applies that list to `fact_target[region]` as if "
      "a relationship existed. The *Unknown* region has revenue but no target, so its target stays blank, which is the truth. When many "
      "measures need this link, a small `dim_region` table related to both sides is the better long-term design.",
      "`VALUES ( dim_customer[region] )` là danh sách vùng đang thấy trong ô. `TREATAS` áp danh sách đó lên `fact_target[region]` như thể có "
      "quan hệ. Vùng *Unknown* có doanh thu nhưng không có chỉ tiêu, nên ô chỉ tiêu để trống là đúng thực tế. Khi nhiều measure cần mối nối "
      "này, về lâu dài nên tạo bảng `dim_region` nhỏ nối với cả hai phía.",
      ["dim_customer[region]"], ["Revenue", "Target", "Achievement %"], y(2025),
      [wrong_dax("no link between the region and the target: every row shows the company target", "Không có mối nối vùng với chỉ tiêu: dòng nào cũng hiện chỉ tiêu toàn công ty",
                 dax(REVENUE, target, ach))], extra=["fact_target"], extra_rels=[TARGET_REL])
    ship = "Shipped Revenue =\nCALCULATE (\n    [Revenue],\n    USERELATIONSHIP ( fact_orders[ship_date], dim_date[date] )\n)"
    D(209, "revenue-by-ship-date", T, "Ordered or Shipped?", "Tính theo ngày đặt hay ngày giao?", "medium", ["userelationship", "role-playing-dimension"],
      "Sales reports revenue on the order date, Logistics on the shipping date, and the two never agree at the end of a month. "
      "`fact_orders[ship_date]` has an **inactive** relationship with `dim_date`, so one page can show both.",
      "Phòng bán hàng tính doanh thu theo ngày đặt, phòng giao nhận tính theo ngày giao, và cứ cuối tháng là hai bên lệch nhau. "
      "`fact_orders[ship_date]` có quan hệ **không hoạt động** (inactive) với `dim_date`, nên một trang có thể hiện cả hai số.",
      [REV_EN + " It follows `order_date`.", "`Shipped Revenue`: the same revenue, by `ship_date`."],
      [REV_VI + " Tính theo `order_date`.", "`Shipped Revenue`: cùng doanh thu đó nhưng theo `ship_date`."],
      dax(REVENUE, ship),
      "Only one relationship between two tables can be active. `USERELATIONSHIP` switches to the other one for this calculation only. Compare "
      "January: orders of the last days of December are shipped in January, so they move from one month to the next.",
      "Giữa hai bảng chỉ một quan hệ được hoạt động. `USERELATIONSHIP` chuyển sang quan hệ kia cho riêng phép tính này. Hãy nhìn tháng 1: đơn đặt "
      "những ngày cuối tháng 12 được giao trong tháng 1, nên doanh thu dời từ tháng này sang tháng khác.",
      ["dim_date[month]"], ["Revenue", "Shipped Revenue"], y(2025),
      [wrong_dax("USERELATIONSHIP missing: both columns are the same", "Thiếu USERELATIONSHIP: hai cột giống hệt nhau", dax(REVENUE, "Shipped Revenue = [Revenue]"))],
      inactive=["fact_orders.ship_date -> dim_date.date"])
    tag = "Tagged Revenue = CALCULATE ( [Revenue], bridge_customer_tag )"
    D(210, "revenue-by-customer-tag", T, "One Customer, Several Tags", "Một khách hàng, nhiều nhãn", "medium", ["many-to-many", "bridge-table"],
      "Marketing puts tags on customers, and one customer can carry several. `bridge_customer_tag` lists the pairs. With the model as it is, "
      "a tag on the rows does not filter the orders.",
      "Đội marketing gắn nhãn cho khách, và một khách có thể mang nhiều nhãn. `bridge_customer_tag` liệt kê các cặp. Với model hiện tại, đặt "
      "nhãn lên dòng không lọc được đơn hàng.",
      [REV_EN, "`Tagged Revenue`: `Revenue` of the customers who carry the tag on the row.", "`Tag Share %`: `Tagged Revenue` divided by the revenue of all customers."],
      [REV_VI, "`Tagged Revenue`: `Revenue` của những khách mang nhãn trên dòng đang xét.", "`Tag Share %`: `Tagged Revenue` chia doanh thu của toàn bộ khách."],
      dax(REVENUE, tag, "Tag Share % = DIVIDE ( [Tagged Revenue], [Revenue] )"),
      "The tag filters the bridge, but the filter stops there: it does not climb from the bridge up to `dim_customer`. Passing the bridge as a "
      "`CALCULATE` filter carries its visible customers over to the orders. `CROSSFILTER ( bridge_customer_tag[customer_id], "
      "dim_customer[customer_id], BOTH )` gives the same rows. The shares do not add up to 100%, and they should not: a customer with two "
      "tags is counted under both.",
      "Nhãn lọc được bảng bridge, nhưng bộ lọc dừng ở đó, không đi ngược lên `dim_customer`. Đưa bridge vào làm bộ lọc của `CALCULATE` sẽ mang "
      "danh sách khách đang thấy sang bảng đơn hàng. `CROSSFILTER ( bridge_customer_tag[customer_id], dim_customer[customer_id], BOTH )` cho "
      "cùng kết quả trên từng dòng. Các tỷ lệ không cộng thành 100%, và như vậy là đúng: khách có hai nhãn được tính ở cả hai.",
      ["dim_tag[tag_name]"], ["Tagged Revenue", "Tag Share %"], {},
      [wrong_dax("the tag does not reach the orders: 100% on every row", "Nhãn không lọc được đơn hàng: dòng nào cũng 100%",
                 dax(REVENUE, "Tagged Revenue = [Revenue]", "Tag Share % = DIVIDE ( [Tagged Revenue], [Revenue] )"))],
      extra=["dim_tag", "bridge_customer_tag"],
      extra_rels=["bridge_customer_tag.customer_id -> dim_customer.customer_id", "bridge_customer_tag.tag_id -> dim_tag.tag_id"])
    col = ("fact_orders[cost_at_order] =\nVAR ThisProduct = fact_orders[product_id]\nVAR ThisDate = fact_orders[order_date]\nRETURN\n"
           "    MAXX (\n        FILTER (\n            cost_history,\n            cost_history[product_id] = ThisProduct\n"
           "                && cost_history[valid_from] <= ThisDate\n                && cost_history[valid_to] >= ThisDate\n        ),\n        cost_history[unit_cost]\n    )")
    m_now = 'Margin % (Current Cost) =\nVAR Cost =\n    CALCULATE ( SUM ( fact_orders[cost_amount] ), fact_orders[status] = "Completed" )\nRETURN\n    DIVIDE ( [Revenue] - Cost, [Revenue] )'
    m_then = ('Margin % (Cost at Order) =\nVAR Cost =\n    CALCULATE (\n        SUMX ( fact_orders, fact_orders[quantity] * fact_orders[cost_at_order] ),\n'
              '        fact_orders[status] = "Completed"\n    )\nRETURN\n    DIVIDE ( [Revenue] - Cost, [Revenue] )')
    D(211, "margin-with-historical-cost", T, "Yesterday's Orders, Yesterday's Cost", "Đơn cũ phải tính theo giá vốn cũ", "hard",
      ["slowly-changing-dimension", "calculated-column", "var"],
      "Suppliers raised their prices several times. `fact_orders[cost_amount]` was computed with today's cost, so the margin of old orders looks "
      "worse than it was. `cost_history` keeps each cost with its period: `valid_from` and `valid_to`, both included.",
      "Nhà cung cấp đã tăng giá nhiều lần. `fact_orders[cost_amount]` được tính bằng giá vốn hiện tại, nên biên lợi nhuận của đơn cũ trông "
      "thấp hơn thực tế. `cost_history` lưu từng mức giá vốn cùng thời gian áp dụng: từ `valid_from` đến hết `valid_to`.",
      [REV_EN, "`Margin % (Current Cost)`: (`Revenue` − `cost_amount` of Completed orders) / `Revenue`.",
       "`Margin % (Cost at Order)`: the same margin, where each order uses `quantity` × the `unit_cost` valid on its `order_date`. A calculated "
       "column on `fact_orders` is a good place to look that cost up."],
      [REV_VI, "`Margin % (Current Cost)`: (`Revenue` − `cost_amount` của đơn Completed) / `Revenue`.",
       "`Margin % (Cost at Order)`: cùng biên lợi nhuận đó, nhưng mỗi đơn dùng `quantity` × `unit_cost` có hiệu lực vào `order_date`. Một "
       "calculated column trên `fact_orders` là chỗ phù hợp để tra giá vốn này."],
      dax(col, REVENUE, m_now, m_then),
      "A product now has several rows, so `product_id` alone no longer finds one cost: the date must be tested too. The two `VAR` lines keep the "
      "values of the current order before `FILTER` starts to walk through `cost_history`. Exactly one version is valid on a given day, so "
      "`MAXX` just reads it.",
      "Bây giờ một sản phẩm có nhiều dòng, nên chỉ `product_id` thì không còn tìm ra một mức giá: phải xét thêm ngày. Hai dòng `VAR` giữ lại giá "
      "trị của đơn đang xét trước khi `FILTER` duyệt qua `cost_history`. Mỗi ngày chỉ có đúng một phiên bản hiệu lực, nên `MAXX` chỉ để đọc "
      "giá trị đó ra.",
      ["dim_product[category]"], ["Margin % (Current Cost)", "Margin % (Cost at Order)"], {},
      [wrong_dax("the date is not tested: every order takes the highest cost of the product", "Không xét ngày: đơn nào cũng lấy mức giá vốn cao nhất của sản phẩm",
                 dax(col.replace("\n                && cost_history[valid_from] <= ThisDate\n                && cost_history[valid_to] >= ThisDate", ""), REVENUE, m_now, m_then))],
      extra=["cost_history"])

    # ============================================================================ topic 3: iterators
    T = "pbii-context-transition"
    D(212, "average-and-best-month", T, "An Average Month and the Best Month", "Tháng trung bình và tháng cao nhất", "easy", ["averagex", "maxx", "values"],
      "To plan stock, the category managers ask how much a normal month of 2025 brings in, and how much the best one did.",
      "Để lên kế hoạch nhập hàng, các quản lý ngành hàng hỏi: một tháng bình thường của năm 2025 bán được bao nhiêu, và tháng cao nhất đạt bao nhiêu.",
      [REV_EN, "`Avg Monthly Revenue`: the average of the monthly `Revenue`.", "`Best Month Revenue`: the highest monthly `Revenue`."],
      [REV_VI, "`Avg Monthly Revenue`: trung bình của `Revenue` theo tháng.", "`Best Month Revenue`: `Revenue` của tháng cao nhất."],
      dax(REVENUE, "Avg Monthly Revenue = AVERAGEX ( VALUES ( dim_date[month] ), [Revenue] )", "Best Month Revenue = MAXX ( VALUES ( dim_date[month] ), [Revenue] )"),
      "`VALUES ( dim_date[month] )` is a table of twelve rows. For each one, the measure `[Revenue]` is evaluated for that month: calling a "
      "measure inside an iterator turns the current row into a filter. `AVERAGE ( fact_orders[sales_amount] )` answers another question, the "
      "average **order**.",
      "`VALUES ( dim_date[month] )` là một bảng mười hai dòng. Ở mỗi dòng, measure `[Revenue]` được tính cho đúng tháng đó: gọi measure bên "
      "trong iterator sẽ biến dòng hiện tại thành bộ lọc. `AVERAGE ( fact_orders[sales_amount] )` trả lời câu hỏi khác, đó là giá trị trung "
      "bình của một **đơn hàng**.",
      ["dim_product[category]"], ["Avg Monthly Revenue", "Best Month Revenue"], y(2025),
      [wrong_dax("average order instead of average month", "Trung bình theo đơn thay vì theo tháng", dax(REVENUE,
                 'Avg Monthly Revenue = CALCULATE ( AVERAGE ( fact_orders[sales_amount] ), fact_orders[status] = "Completed" )',
                 "Best Month Revenue = MAXX ( VALUES ( dim_date[month] ), [Revenue] )"))])
    simple = "Simple Avg Discount % = AVERAGE ( fact_orders[discount_pct] ) / 100"
    D(213, "real-average-discount", T, "What Discount Do We Really Give?", "Thực ra đang giảm giá bao nhiêu?", "medium", ["sumx", "weighted-average"],
      "A 20% discount on a phone charger and a 20% discount on a monitor do not cost the same. The plain average of `discount_pct` treats "
      "them alike, so Finance wants the discount weighted by the money involved.",
      "Giảm 20% cho một củ sạc và giảm 20% cho một màn hình tốn số tiền rất khác nhau. Trung bình cộng của `discount_pct` xem hai đơn này như "
      "nhau, nên phòng tài chính muốn tính mức giảm có trọng số theo số tiền.",
      ["Every order counts here, whatever its status.", "`Simple Avg Discount %`: average of `discount_pct`, divided by 100.",
       "`Weighted Discount %`: discount money / money before discount. For one order, the money before discount is `quantity × unit_price` and the "
       "discount money is that amount × `discount_pct` / 100."],
      ["Bài này tính mọi đơn, bất kể trạng thái.", "`Simple Avg Discount %`: trung bình của `discount_pct`, chia 100.",
       "`Weighted Discount %`: tiền giảm / tiền trước khi giảm. Với một đơn, tiền trước khi giảm là `quantity × unit_price`, tiền giảm bằng số đó × "
       "`discount_pct` / 100."],
      dax(simple, "Weighted Discount % =\nVAR Gross =\n    SUMX ( fact_orders, fact_orders[quantity] * fact_orders[unit_price] )\nVAR Discount =\n"
          "    SUMX (\n        fact_orders,\n        fact_orders[quantity] * fact_orders[unit_price] * fact_orders[discount_pct] / 100\n    )\nRETURN\n    DIVIDE ( Discount, Gross )"),
      "`SUMX` multiplies on each row, then adds. Multiplying the totals, `SUM ( quantity ) * SUM ( unit_price )`, mixes the quantity of one order "
      "with the price of another. No measure is called inside `SUMX`, so there is no context transition here: the row context is enough.",
      "`SUMX` nhân trên từng dòng rồi mới cộng. Nếu nhân các tổng với nhau, `SUM ( quantity ) * SUM ( unit_price )`, bạn đang lấy số lượng của đơn "
      "này nhân với giá của đơn khác. Bên trong `SUMX` không gọi measure nào nên không có context transition: chỉ row context là đủ.",
      ["dim_product[category]"], ["Simple Avg Discount %", "Weighted Discount %"], {},
      [wrong_dax("the totals are multiplied instead of the rows", "Nhân các tổng với nhau thay vì nhân trên từng dòng", dax(simple,
                 "Weighted Discount % =\nDIVIDE (\n    SUM ( fact_orders[quantity] ) * SUM ( fact_orders[unit_price] ) * SUM ( fact_orders[discount_pct] ) / 100,\n"
                 "    SUM ( fact_orders[quantity] ) * SUM ( fact_orders[unit_price] )\n)"))])
    focus_in = '{ "Electronics", "Fashion" }'
    D(214, "focus-categories", T, "Focus Categories Only", "Chỉ tính các ngành hàng trọng tâm", "medium", ["calculate", "keepfilters"],
      "Electronics and Fashion are this year's focus. The report needs a column that shows their revenue and stays empty for the other "
      "categories. The first attempt showed the same number on all five rows.",
      "Electronics và Fashion là hai ngành hàng trọng tâm năm nay. Báo cáo cần một cột chỉ hiện doanh thu của hai ngành này và để trống ở các "
      "ngành còn lại. Lần thử đầu tiên cho ra cùng một con số ở cả năm dòng.",
      [REV_EN, "`Focus Revenue`: `Revenue` of Electronics and Fashion, **keeping** the category of the row. The Total row shows both together."],
      [REV_VI, "`Focus Revenue`: `Revenue` của Electronics và Fashion, **vẫn giữ** ngành hàng của dòng. Dòng Total cộng cả hai."],
      dax(REVENUE, f"Focus Revenue =\nCALCULATE (\n    [Revenue],\n    KEEPFILTERS ( dim_product[category] IN {focus_in} )\n)"),
      "A filter in `CALCULATE` replaces the filter already on the same column. On the Beauty row, Beauty is replaced by the two focus categories, "
      "so every row shows their sum. `KEEPFILTERS` intersects instead: Beauty ∩ {Electronics, Fashion} is empty, and the cell is blank.",
      "Bộ lọc trong `CALCULATE` thay thế bộ lọc sẵn có trên cùng cột. Ở dòng Beauty, Beauty bị thay bằng hai ngành trọng tâm nên dòng nào cũng "
      "hiện tổng của hai ngành. `KEEPFILTERS` lấy phần giao: Beauty ∩ {Electronics, Fashion} là rỗng nên ô để trống.",
      ["dim_product[category]"], ["Revenue", "Focus Revenue"], y(2026),
      [wrong_dax("no KEEPFILTERS: the same sum on every row", "Thiếu KEEPFILTERS: dòng nào cũng ra cùng một tổng",
                 dax(REVENUE, f"Focus Revenue = CALCULATE ( [Revenue], dim_product[category] IN {focus_in} )"))], total=True)
    limit = 100_000_000
    D(215, "bonus-with-a-correct-total", T, "A Bonus Whose Total Adds Up", "Tiền thưởng có dòng Total đúng", "medium", ["sumx", "values", "total-row"],
      "Each category manager earns 2% of the 2025 revenue **above** 100,000,000. The rows of the report were right, but the Total row "
      "showed far more than the sum of the five bonuses, and Payroll refused it.",
      "Mỗi quản lý ngành hàng được thưởng 2% phần doanh thu năm 2025 **vượt quá** 100.000.000. Từng dòng của báo cáo đều đúng, nhưng dòng Total "
      "lại cao hơn hẳn tổng của năm khoản thưởng, nên bộ phận tính lương trả lại.",
      [REV_EN, "`Bonus`: for each category, 2% of the `Revenue` above 100,000,000, and 0 below it. The Total row must equal the sum of the rows."],
      [REV_VI, "`Bonus`: với mỗi ngành hàng, 2% phần `Revenue` vượt 100.000.000, không vượt thì bằng 0. Dòng Total phải bằng tổng các dòng."],
      dax(REVENUE, f"Bonus =\nSUMX (\n    VALUES ( dim_product[category] ),\n    MAX ( [Revenue] - {limit}, 0 ) * 0.02\n)"),
      "Power BI does not add the rows to get the Total: it evaluates the measure again without the category filter. There the revenue of the "
      "whole company passes the threshold once instead of once per category. `SUMX` over `VALUES ( dim_product[category] )` computes the bonus per "
      "category and then adds, on the Total row as well.",
      "Power BI không cộng các dòng để ra Total: nó tính lại measure khi không còn bộ lọc ngành hàng. Lúc đó doanh thu cả công ty chỉ trừ ngưỡng một "
      "lần thay vì mỗi ngành một lần. `SUMX` trên `VALUES ( dim_product[category] )` tính thưởng cho từng ngành rồi mới cộng, kể cả ở dòng Total.",
      ["dim_product[category]"], ["Revenue", "Bonus"], y(2025),
      [wrong_dax("the Total applies the threshold once to the whole company", "Dòng Total chỉ trừ ngưỡng một lần cho cả công ty",
                 dax(REVENUE, f"Bonus = MAX ( [Revenue] - {limit}, 0 ) * 0.02"))], total=True, blank_is_zero=True)
    pm = "Revenue PM = CALCULATE ( [Revenue], DATEADD ( dim_date[date], -1, MONTH ) )"
    D(216, "month-over-month-growth", T, "Growth against Last Month", "Tăng trưởng so với tháng trước", "medium", ["var", "dateadd", "blank"],
      "The weekly meeting looks at growth against the previous month. The current chart has two problems: the line is flat at 0%, and July, "
      "which has no orders yet, shows −100%.",
      "Cuộc họp hằng tuần xem tăng trưởng so với tháng liền trước. Biểu đồ hiện tại có hai vấn đề: đường biểu diễn nằm ngang ở 0%, và tháng 7, "
      "tháng chưa có đơn nào, lại hiện −100%.",
      [REV_EN, "`Revenue PM`: `Revenue` of the previous month.", "`MoM %`: change against the previous month, as a fraction. **Blank** when the month itself has no revenue."],
      [REV_VI, "`Revenue PM`: `Revenue` của tháng liền trước.", "`MoM %`: mức thay đổi so với tháng trước, dạng số thập phân. **Để trống** khi chính tháng đó chưa có doanh thu."],
      dax(REVENUE, pm, "MoM % =\nVAR ThisMonth = [Revenue]\nVAR LastMonth = [Revenue PM]\nRETURN\n    IF (\n        NOT ISBLANK ( ThisMonth ),\n"
          "        DIVIDE ( ThisMonth - LastMonth, LastMonth )\n    )"),
      "A `VAR` is computed once, where it is written, and never changes afterwards. `CALCULATE ( ThisMonth, DATEADD ( … ) )` therefore returns "
      "this month again, and the growth is always 0%. Shift the **measure**, then store the result. The `IF` handles July: blank − June "
      "would otherwise be −100%.",
      "`VAR` được tính một lần ngay tại chỗ khai báo và không đổi nữa. Vì vậy `CALCULATE ( ThisMonth, DATEADD ( … ) )` vẫn trả về tháng này, và "
      "tăng trưởng luôn là 0%. Hãy dời thời gian trên **measure** rồi mới lưu kết quả. `IF` xử lý tháng 7: nếu không có nó, trống − tháng 6 sẽ "
      "thành −100%.",
      ["dim_date[month]"], ["Revenue", "Revenue PM", "MoM %"], y(2026),
      [wrong_dax("a VAR does not move with CALCULATE: the previous month equals this month", "VAR không đổi theo CALCULATE: tháng trước bằng đúng tháng này",
                 dax(REVENUE, "Revenue PM =\nVAR ThisMonth = [Revenue]\nRETURN\n    CALCULATE ( ThisMonth, DATEADD ( dim_date[date], -1, MONTH ) )",
                     "MoM % = IF ( NOT ISBLANK ( [Revenue] ), DIVIDE ( [Revenue] - [Revenue PM], [Revenue PM] ) )")),
       wrong_dax("a month without orders shows -100%", "Tháng chưa có đơn hiện -100%", dax(REVENUE, pm, "MoM % = DIVIDE ( [Revenue] - [Revenue PM], [Revenue PM] )"))])
    avg = "Avg Revenue per Customer =\nAVERAGEX ( VALUES ( fact_orders[customer_id] ), [Revenue] )"
    D(217, "customers-above-average", T, "Customers above the Average", "Khách chi nhiều hơn mức trung bình", "hard", ["filter", "var", "context-transition"],
      "The loyalty programme starts with the customers who spend more than the average customer **of their region**. Before sending invitations, "
      "Marketing needs to know how many there are.",
      "Chương trình khách hàng thân thiết bắt đầu từ những khách chi nhiều hơn mức trung bình **của vùng mình**. Trước khi gửi thư mời, đội "
      "marketing cần biết có bao nhiêu người.",
      [REV_EN, "`Avg Revenue per Customer`: average `Revenue` of the customers who have revenue in 2025.",
       "`Customers above Avg`: number of customers whose `Revenue` is higher than that average, within the region of the row."],
      [REV_VI, "`Avg Revenue per Customer`: `Revenue` trung bình của những khách có doanh thu trong năm 2025.",
       "`Customers above Avg`: số khách có `Revenue` cao hơn mức trung bình đó, xét trong vùng của dòng đang tính."],
      dax(REVENUE, avg, "Customers above Avg =\nVAR RegionAverage = [Avg Revenue per Customer]\nRETURN\n    COUNTROWS (\n        FILTER (\n"
          "            VALUES ( fact_orders[customer_id] ),\n            [Revenue] > RegionAverage\n        )\n    )"),
      "The average must be computed **before** `FILTER` starts. Written inside `FILTER`, `[Avg Revenue per Customer]` is a measure in a row "
      "context, so it is filtered to the current customer: each customer is compared with their own revenue, and nobody is above it. The `VAR` "
      "outside keeps the average of the region.",
      "Mức trung bình phải được tính **trước khi** `FILTER` chạy. Nếu viết bên trong `FILTER`, `[Avg Revenue per Customer]` là measure nằm trong row "
      "context nên bị lọc về đúng khách hiện tại: mỗi khách bị so với chính doanh thu của mình, và không ai cao hơn. `VAR` đặt bên ngoài giữ được "
      "mức trung bình của cả vùng.",
      ["dim_customer[region]"], ["Avg Revenue per Customer", "Customers above Avg"], y(2025),
      [wrong_dax("the average is computed inside FILTER: every customer is compared with themselves", "Tính trung bình bên trong FILTER: khách nào cũng so với chính mình",
                 dax(REVENUE, avg, "Customers above Avg =\nCOUNTROWS (\n    FILTER ( VALUES ( fact_orders[customer_id] ), [Revenue] > [Avg Revenue per Customer] )\n)"))])
    return P


# ---------------------------------------------------------------------------------------------- writing
def _rels(p: P2) -> list[str]:
    return [*g.RELATIONSHIPS, *p.extra_rels]


def statement(p: P2, vi: bool) -> str:
    topic, title = TOPICS[p.topic][1 if vi else 0], p.title_vi if vi else p.title
    kind = "Power Query" if p.mode == "pq" else "DAX"
    head = (f"> Khóa: **{COURSE}** · Chủ đề: **{topic}** · Độ khó: **{g.DIFF_VI[p.difficulty]}** · Dạng bài: **{kind}**" if vi
            else f"> Course: **{COURSE}** · Topic: **{topic}** · Difficulty: **{p.difficulty}** · Type: **{kind}**")
    L = [f"# {title}", "", head, "", "## Bối cảnh" if vi else "## Context", "", p.context_vi if vi else p.context, ""]
    if p.sample[0]:
        L += [p.sample[1 if vi else 0], ""]
    L += ["## Yêu cầu" if vi else "## Requirements", "", *[f"- {r}" for r in (p.requirements_vi if vi else p.requirements)], ""]
    if p.mode == "pq":
        cols, srcs = ", ".join(f"`{c}`" for c in p.output), ", ".join(f"`{t}`" for t in p.tables)
        L += ["## Kết quả" if vi else "## Output", "",
              (f"Bảng do bước cuối cùng trả về, gồm các cột {cols}, đúng thứ tự này (thứ tự dòng không quan trọng). Bảng nguồn: {srcs} (xem tab *Data*)." if vi else
               f"The table the last step returns, with the columns {cols}, in this order (row order does not matter). Source tables: {srcs} (see the *Data* tab)."), ""]
        return "\n".join(L) + "\n"
    rows = ", ".join(f"`{r}`" for r in p.rows)
    if p.total:
        rows += " (có dòng Total)" if vi else " (with the Total row)"
    flt = ", ".join(f"`{k}` = {', '.join(map(str, v))}" for k, v in p.filters.items()) or ("không" if vi else "none")
    L += ["## Visual được chấm" if vi else "## The graded visual", "", "| Thành phần | Thiết lập |" if vi else "| Element | Setting |", "|---|---|",
          f"| {'Hàng (Rows)' if vi else 'Rows'} | {rows} |",
          f"| {'Giá trị (measure cần định nghĩa)' if vi else 'Values (measures to define)'} | {', '.join(f'`{v}`' for v in p.values)} |",
          f"| {'Slicer / bộ lọc' if vi else 'Slicers / filters'} | {flt} |", "", "## Mô hình dữ liệu" if vi else "## Data model", "",
          ("Quan hệ một-nhiều, lọc một chiều; `dim_date` là bảng Date đã mark (cột `date`):" if vi else
           "One-to-many relationships, single filter direction; `dim_date` is the marked date table (column `date`):"), "",
          *[f"- `{r.replace(' -> ', '` → `')}`" for r in _rels(p)],
          *[f"- `{r.replace(' -> ', '` → `')}` " + ("(**không hoạt động**)" if vi else "(**inactive**)") for r in p.inactive]]
    free = [t for t in p.tables if t in ("cost_history", "metric_list", "user_access")]
    if free:
        L += [f"- `{free[0]}`: " + ("không có quan hệ" if vi else "no relationship")]
    return "\n".join([*L, ""]) + "\n"


def problem_yaml(p: P2) -> str:
    pbi: dict[str, Any] = {"mode": p.mode}
    if p.mode == "dax":
        pbi["relationships"] = _rels(p)
        if p.inactive:
            pbi["inactive_relationships"] = p.inactive
        pbi["date_table"] = "dim_date.date"
        pbi["visual"] = {"rows": p.rows, "values": p.values, "filters": p.filters, **({"total": True} if p.total else {})}
    checker: dict[str, Any] = {"order_matters": False, "check_column_names": True, "float_tolerance": 1e-6}
    if p.blank_is_zero:
        checker["null_equals_zero"] = True
    doc = {"slug": p.full_slug, "title": p.title, "title_vi": p.title_vi, "type": "pbi", "difficulty": p.difficulty, "tags": p.tags, "timeout_s": 10,
           "tables": {t: SCHEMA[t] for t in p.tables}, "checker": {**checker, "pbi": pbi},
           "tests": [{"id": "visible", "hidden": False, "weight": 1}, {"id": "hidden_1", "hidden": True, "weight": 1}]}
    return f"# problems/{p.topic}/{p.full_slug}/problem.yaml (generated by scripts/authoring/gen_pbi_intermediate.py)\n" + yaml.dump(
        doc, Dumper=_Plain, sort_keys=False, allow_unicode=True, width=120)


class _Plain(yaml.SafeDumper):
    def ignore_aliases(self, data: Any) -> bool:
        return True


def write_problem(root: Path, p: P2, data: dict[str, dict[str, pd.DataFrame]]) -> None:
    folder = root / "problems" / p.topic / p.full_slug
    (folder / "wrong_solutions").mkdir(parents=True, exist_ok=True)
    files = {"problem.yaml": problem_yaml(p), "statement.md": statement(p, False), "statement.vi.md": statement(p, True), "editorial.md": g.editorial(p, False),
             "editorial.vi.md": g.editorial(p, True), "starter.txt": p.start.strip() + "\n" if p.start else g.starter(p), "solution.txt": p.solution.rstrip("\n") + "\n",
             **{f"wrong_solutions/wrong_{i}.txt": code for i, (_b, _v, code) in enumerate(p.wrong, 1)}}
    for name, text in files.items():
        (folder / name).write_text(text, encoding="utf-8", newline="\n")
    for test, frames_ in data.items():
        d = folder / "data" / test
        d.mkdir(parents=True, exist_ok=True)
        for t in p.tables:
            (d / f"{t}.csv").write_text(g._csv(frames_[t][list(SCHEMA[t])]), encoding="utf-8", newline="\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", type=Path, default=Path("."), help="repository root")
    root = ap.parse_args().root
    from gen_pbi_intermediate2 import problems as more
    from gen_pbi_intermediate3 import problems as capstone

    ps = [*problems(), *more(), *capstone()]
    assert len({p.num for p in ps}) == len(ps)
    data = {"visible": uc2.frames(*g.VISIBLE), "hidden_1": uc2.frames(*g.HIDDEN)}
    for p in ps:
        write_problem(root, p, data)
    print(f"wrote {len(ps)} problems")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
