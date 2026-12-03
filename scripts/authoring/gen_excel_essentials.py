# scripts/authoring/gen_excel_essentials.py
# ruff: noqa: E501, B905  (problem texts: long EN/VI strings are kept on one line)
"""Generate the Excel topic `excel-essentials` (excel-101..110): Excel Essentials & Cell References.

    python scripts/authoring/gen_excel_essentials.py              # write problems/excel-essentials/excel-1xx-*
    python scripts/authoring/gen_excel_essentials.py --check      # Univer vs pandas (tools container)

Dataset: TrailNest, an invented outdoor-gear shop. Fixed layouts on every test (10 products, 8 weeks,
1 settings row) with different values, so formulas are re-checked on new data. lesson.md / quizzes are
hand-written files in the topic folder and are not touched here.
"""

from __future__ import annotations

import random
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from excel_authoring import TOPIC_TITLE, Col, ExcelProblem, Sheet, Tables, main, money, xround

TOPIC = {
    "slug": "excel-essentials",
    "title": "Excel Essentials & Cell References",
    "order": 201,
    "course": "excel",
    "description": "Formulas and operators, relative, absolute ($A$1) and mixed references, fill down, SUM, AVERAGE, MIN, MAX, COUNT, ROUND and SUMPRODUCT.",
    "title_vi": "Nền tảng bảng tính & tham chiếu ô",
    "description_vi": "Công thức và toán tử, tham chiếu tương đối, tuyệt đối ($A$1) và hỗn hợp, kéo công thức, SUM, AVERAGE, MIN, MAX, COUNT, ROUND và SUMPRODUCT.",
}
TOPIC_TITLE.update(en=TOPIC["title"], vi=TOPIC["title_vi"])

N_PRODUCTS = 10
N_WEEKS = 8
P_ROWS = range(2, N_PRODUCTS + 2)  # sheet rows of products
W_ROWS = range(2, N_WEEKS + 2)

CATALOG = [
    ("Trail Backpack 30L", "Packs"), ("Daypack 18L", "Packs"), ("Dome Tent 2P", "Shelter"),
    ("Ultralight Tarp", "Shelter"), ("Sleeping Bag -5C", "Sleep"), ("Foam Sleeping Pad", "Sleep"),
    ("Headlamp 300lm", "Lighting"), ("Camp Lantern", "Lighting"), ("Trekking Poles", "Accessories"),
    ("Compass", "Accessories"), ("Camp Stove", "Cooking"), ("Titanium Pot", "Cooking"),
    ("Water Filter", "Water"), ("Insulated Bottle", "Water"), ("Rain Jacket", "Apparel"),
    ("Merino Socks", "Apparel"), ("Hiking Boots", "Footwear"), ("Trail Sandals", "Footwear"),
]

PRODUCTS = Sheet(
    "products",
    [
        Col("product_id", "INTEGER", "Product ID", "Mã sản phẩm"),
        Col("product_name", "TEXT", "Product name", "Tên sản phẩm"),
        Col("category", "TEXT", "Category", "Nhóm hàng"),
        Col("unit_cost", "NUMERIC(8,2)", "Purchase cost of one unit (USD)", "Giá vốn một đơn vị (USD)"),
        Col("unit_price", "NUMERIC(8,2)", "Selling price of one unit (USD, before VAT)", "Giá bán một đơn vị (USD, chưa VAT)"),
        Col("stock_qty", "INTEGER", "Units in the warehouse (0 = out of stock)", "Số đơn vị trong kho (0 = hết hàng)"),
    ],
    f"{N_PRODUCTS} products in rows 2-{N_PRODUCTS + 1} on every test",
    f"{N_PRODUCTS} sản phẩm ở dòng 2-{N_PRODUCTS + 1} trên mọi test",
)
SETTINGS = Sheet(
    "settings",
    [
        Col("vat_rate", "NUMERIC(5,3)", "VAT rate (0.08 = 8%)", "Thuế suất VAT (0.08 = 8%)"),
        Col("fx_rate", "INTEGER", "VND for 1 USD", "Số VND cho 1 USD"),
        Col("target_margin", "NUMERIC(5,3)", "Target gross margin on the selling price (0.4 = 40%)", "Biên lợi nhuận gộp mục tiêu trên giá bán (0.4 = 40%)"),
    ],
    "one row (row 2): the shop's current parameters",
    "một dòng (dòng 2): các tham số hiện tại của cửa hàng",
)
WEEKLY = Sheet(
    "weekly_sales",
    [
        Col("week", "INTEGER", "Week number of the quarter", "Số thứ tự tuần trong quý"),
        Col("online", "NUMERIC(10,2)", "Online shop revenue (USD)", "Doanh thu cửa hàng online (USD)"),
        Col("in_store", "NUMERIC(10,2)", "Physical store revenue (USD)", "Doanh thu cửa hàng trực tiếp (USD)"),
        Col("returns", "NUMERIC(10,2)", "Refunds paid back to customers (USD)", "Tiền hoàn trả cho khách (USD)"),
    ],
    f"{N_WEEKS} weeks in rows 2-{N_WEEKS + 1} on every test",
    f"{N_WEEKS} tuần ở dòng 2-{N_WEEKS + 1} trên mọi test",
)

CONTEXT_EN = (
    "You are the Data Analyst of **TrailNest**, a (fictional) outdoor-gear shop with an online store and one "
    "physical store. The owner keeps everything in one workbook and asks you for a few formulas."
)
CONTEXT_VI = (
    "Bạn là Data Analyst của **TrailNest**, một cửa hàng đồ dã ngoại (hư cấu) có một cửa hàng online và một "
    "cửa hàng trực tiếp. Chủ cửa hàng lưu mọi thứ trong một workbook và nhờ bạn viết vài công thức."
)


# --- data ------------------------------------------------------------------------------------------


def products(rng: random.Random) -> list[dict[str, object]]:
    items = rng.sample(CATALOG, N_PRODUCTS)
    first = rng.randrange(100, 900, 10)
    rows = []
    for i, (name, cat) in enumerate(items):
        cost = money(rng, 4, 160)
        price = round(cost * rng.uniform(1.25, 2.2), 2)
        stock = 0 if rng.random() < 0.12 else rng.randint(1, 90)
        rows.append(
            {"product_id": first + i * rng.choice([1, 1, 2]), "product_name": name, "category": cat,
             "unit_cost": cost, "unit_price": price, "stock_qty": stock}
        )
    # product ids must stay increasing and unique
    for i in range(1, len(rows)):
        if rows[i]["product_id"] <= rows[i - 1]["product_id"]:  # type: ignore[operator]
            rows[i]["product_id"] = rows[i - 1]["product_id"] + 1  # type: ignore[operator]
    return rows


def settings(rng: random.Random) -> list[dict[str, object]]:
    return [
        {
            "vat_rate": rng.choice([0.05, 0.08, 0.1, 0.12]),
            "fx_rate": rng.randrange(23800, 26200, 10),
            "target_margin": rng.choice([0.3, 0.35, 0.4, 0.45]),
        }
    ]


def weekly(rng: random.Random, blanks: int = 0) -> list[dict[str, object]]:
    rows = [
        {"week": w, "online": money(rng, 1500, 9500), "in_store": money(rng, 2000, 12000), "returns": money(rng, 0, 800)}
        for w in range(1, N_WEEKS + 1)
    ]
    for i in rng.sample(range(N_WEEKS), blanks):
        rows[i]["online"] = None
    return rows


def b_products(rng: random.Random, idx: int) -> Tables:
    return {"products": products(rng)}


def b_products_settings(rng: random.Random, idx: int) -> Tables:
    return {"products": products(rng), "settings": settings(rng)}


def b_products_uneven(rng: random.Random, idx: int) -> Tables:
    """Test 2 (weighted vs simple average): stock is very uneven, so the two averages differ clearly."""
    rows = products(rng)
    if idx == 1:
        big = rng.randrange(len(rows))
        for i, r in enumerate(rows):
            r["stock_qty"] = rng.randint(70, 95) if i == big else rng.randint(1, 6)
    return {"products": rows}


def b_weekly(rng: random.Random, idx: int) -> Tables:
    return {"weekly_sales": weekly(rng)}


def b_weekly_last_week_big(rng: random.Random, idx: int) -> Tables:
    """Test 1 (sum of rows 2-9): the last week is the strongest, so a range stopping at row 8 is far off."""
    rows = weekly(rng)
    if idx == 0:
        rows[-1]["online"] = round(max(r["online"] for r in rows) + money(rng, 500, 1500), 2)  # type: ignore[operator]
        rows[-1]["in_store"] = round(max(r["in_store"] for r in rows) + money(rng, 500, 1500), 2)  # type: ignore[operator]
    return {"weekly_sales": rows}


def b_weekly_blanks(rng: random.Random, idx: int) -> Tables:
    """Test 1: two closed weeks (blank). Test 2: the last week is the best week. Test 3: one closed week."""
    rows = weekly(rng)
    blanks = rng.sample(range(N_WEEKS - 1), {0: 2, 1: 1, 2: 1}[idx])
    for i in blanks:
        rows[i]["online"] = None
    if idx == 1:
        best = max(r["online"] for r in rows if r["online"] is not None)  # type: ignore[type-var]
        rows[-1]["online"] = round(best + money(rng, 300, 1200), 2)  # type: ignore[operator]
    return {"weekly_sales": rows}


# --- helpers ---------------------------------------------------------------------------------------


def per_row(rows: range, **cols: str) -> dict[str, str]:
    """{"A2": formula with {r} -> 2, ...} for every row and column letter given."""
    return {f"{col}{r}": f.replace("{r}", str(r)) for r in rows for col, f in cols.items()}


def header(*labels: str) -> dict[str, str]:
    return {f"{chr(65 + i)}1": label for i, label in enumerate(labels)}


def tpl(labels: list[str], editable: str, columns: dict[str, dict[str, object]] | None = None) -> dict[str, object]:
    out: dict[str, object] = {"version": 1, "answer_sheet": "Answer", "cells": header(*labels), "editable": [editable]}
    if columns:
        out["columns"] = columns
    return out


ONE_ROW_EN = "One row (row 2)."
ONE_ROW_VI = "Một dòng (dòng 2)."
PID = Col("product_id", "number", "`product_id` of the same row of `products`", "`product_id` ở cùng dòng của `products`")
WEEK = Col("week", "number", "`week` of the same row of `weekly_sales`", "`week` ở cùng dòng của `weekly_sales`")
LAST_P = N_PRODUCTS + 1
LAST_W = N_WEEKS + 1


# --- problems --------------------------------------------------------------------------------------

P: list[ExcelProblem] = []

# 101 ------------------------------------------------------------------------------------------------
P.append(
    ExcelProblem(
        slug="excel-101-weekly-revenue-totals",
        title="Weekly Revenue Totals",
        title_vi="Tổng doanh thu theo tuần",
        difficulty="easy",
        tags=["sum", "operators"],
        sheets=[WEEKLY],
        build=b_weekly_last_week_big,
        template=tpl(["total_online", "total_in_store", "total_returns", "net_revenue"], "A2:D2"),
        target="A1:D2",
        answer_cols=[
            Col("total_online", "number", "Sum of `online` over the 8 weeks", "Tổng `online` của 8 tuần"),
            Col("total_in_store", "number", "Sum of `in_store`", "Tổng `in_store`"),
            Col("total_returns", "number", "Sum of `returns`", "Tổng `returns`"),
            Col("net_revenue", "number", "total_online + total_in_store − total_returns", "total_online + total_in_store − total_returns"),
        ],
        solution={
            "A2": f"=SUM(weekly_sales!B2:B{LAST_W})",
            "B2": f"=SUM(weekly_sales!C2:C{LAST_W})",
            "C2": f"=SUM(weekly_sales!D2:D{LAST_W})",
            "D2": "=A2+B2-C2",
        },
        wrong={
            "net_online_only": (
                "Builds the net revenue from the online total only -> in-store sales are part of the revenue",
                "Tính doanh thu thuần chỉ từ tổng online -> doanh thu trực tiếp cũng là doanh thu",
                {"A2": f"=SUM(weekly_sales!B2:B{LAST_W})", "B2": f"=SUM(weekly_sales!C2:C{LAST_W})",
                 "C2": f"=SUM(weekly_sales!D2:D{LAST_W})", "D2": "=A2-C2"},
            ),
            "adds_returns": (
                "Adds the returns to the net revenue -> refunds must be subtracted",
                "Cộng tiền hoàn trả vào doanh thu thuần -> tiền hoàn trả phải bị trừ",
                {"A2": f"=SUM(weekly_sales!B2:B{LAST_W})", "B2": f"=SUM(weekly_sales!C2:C{LAST_W})",
                 "C2": f"=SUM(weekly_sales!D2:D{LAST_W})", "D2": "=A2+B2+C2"},
            ),
            "range_misses_last_week": (
                f"Sums rows 2-{LAST_W - 1} only -> the last week (row {LAST_W}) is left out",
                f"Chỉ cộng dòng 2-{LAST_W - 1} -> bỏ sót tuần cuối (dòng {LAST_W})",
                {"A2": f"=SUM(weekly_sales!B2:B{LAST_W - 1})", "B2": f"=SUM(weekly_sales!C2:C{LAST_W - 1})",
                 "C2": f"=SUM(weekly_sales!D2:D{LAST_W - 1})", "D2": "=A2+B2-C2"},
            ),
        },
        reference=lambda f: pd.DataFrame(
            [[
                f["weekly_sales"].online.sum(), f["weekly_sales"].in_store.sum(), f["weekly_sales"].returns.sum(),
                f["weekly_sales"].online.sum() + f["weekly_sales"].in_store.sum() - f["weekly_sales"].returns.sum(),
            ]],
            columns=["total_online", "total_in_store", "total_returns", "net_revenue"],
        ),
        context_en=CONTEXT_EN + " First question: how much did the shop make this quarter?",
        context_vi=CONTEXT_VI + " Câu hỏi đầu tiên: quý này cửa hàng thu được bao nhiêu?",
        rules=[
            ('`total_online`, `total_in_store`, `total_returns`: the **sum** of each column of `weekly_sales` over **all 8 weeks** (rows 2-9).', '`total_online`, `total_in_store`, `total_returns`: **tổng** của từng cột trong `weekly_sales` qua **cả 8 tuần** (dòng 2-9).', 'range_misses_last_week'),
            ('`net_revenue` includes **both** channels: `total_online` + `total_in_store` (reference the cells `A2` and `B2`).', '`net_revenue` gồm **cả hai** kênh: `total_online` + `total_in_store` (tham chiếu ô `A2` và `B2`).', 'net_online_only'),
            ('Refunds are **subtracted**: `net_revenue` = `total_online` + `total_in_store` − `total_returns`.', 'Tiền hoàn trả bị **trừ** đi: `net_revenue` = `total_online` + `total_in_store` − `total_returns`.', 'adds_returns'),
        ],
        approach_en=[
            f"A formula starts with `=`. `SUM(range)` adds every number of a range: `weekly_sales!B2:B{LAST_W}` is column B of the `weekly_sales` sheet, rows 2 to {LAST_W} (the header in row 1 is left out).",
            "Do the same for columns C and D.",
            "Build the net revenue from the cells of the Answer sheet: `=A2+B2-C2`. If a total changes, the net follows.",
        ],
        approach_vi=[
            f"Công thức bắt đầu bằng `=`. `SUM(vùng)` cộng mọi số trong vùng: `weekly_sales!B2:B{LAST_W}` là cột B của sheet `weekly_sales`, dòng 2 đến {LAST_W} (bỏ header ở dòng 1).",
            "Làm tương tự với cột C và D.",
            "Tính doanh thu thuần từ các ô của sheet Answer: `=A2+B2-C2`. Khi một tổng thay đổi, doanh thu thuần đổi theo.",
        ],
        insight_en="Returns are what share of the gross revenue (online + in-store)? Is that a number the owner should worry about?",
        insight_vi="Tiền hoàn trả chiếm bao nhiêu phần trăm doanh thu gộp (online + trực tiếp)? Chủ cửa hàng có nên lo về con số này không?",
        required_functions=["SUM"],
        order_note_en=ONE_ROW_EN,
        order_note_vi=ONE_ROW_VI,
    )
)

# 102 ------------------------------------------------------------------------------------------------
P.append(
    ExcelProblem(
        slug="excel-102-unit-margin-per-product",
        title="Unit Margin per Product",
        title_vi="Lợi nhuận gộp trên mỗi đơn vị sản phẩm",
        difficulty="easy",
        tags=["relative-reference", "fill-down"],
        sheets=[PRODUCTS],
        build=b_products,
        template=tpl(["product_id", "unit_margin"], f"A2:B{LAST_P}", {"B": {"format": "number", "decimals": 2}}),
        target=f"A1:B{LAST_P}",
        answer_cols=[PID, Col("unit_margin", "number", "`unit_price` − `unit_cost` of that product", "`unit_price` − `unit_cost` của sản phẩm đó")],
        solution=per_row(P_ROWS, A="=products!A{r}", B="=products!E{r}-products!D{r}"),
        wrong={
            "ids_offset": (
                "Starts at products!A3 -> every product_id is one row off from its margin",
                "Bắt đầu từ products!A3 -> mỗi product_id lệch một dòng so với lãi của nó",
                {f"A{r}": f"=products!A{r + 1}" for r in P_ROWS} | {f"B{r}": f"=products!E{r}-products!D{r}" for r in P_ROWS},
            ),
            "reversed": (
                "Subtracts the price from the cost -> every margin has the wrong sign",
                "Lấy giá vốn trừ giá bán -> mọi giá trị lãi bị sai dấu",
                per_row(P_ROWS, A="=products!A{r}", B="=products!D{r}-products!E{r}"),
            ),
            "row_anchored": (
                "Anchors the row (E$2 - D$2) -> every row shows the margin of the first product",
                "Cố định dòng (E$2 - D$2) -> mọi dòng đều hiện lãi của sản phẩm đầu tiên",
                per_row(P_ROWS, A="=products!A{r}", B="=products!E$2-products!D$2"),
            ),
        },
        reference=lambda f: pd.DataFrame(
            {"product_id": f["products"].product_id, "unit_margin": f["products"].unit_price - f["products"].unit_cost}
        ),
        context_en=CONTEXT_EN + " The owner wants to see, product by product, how much each unit earns before costs like rent.",
        context_vi=CONTEXT_VI + " Chủ cửa hàng muốn xem từng sản phẩm, mỗi đơn vị lãi bao nhiêu trước các chi phí như tiền thuê.",
        layout_en='One answer row per product, in the order of the `products` sheet (Answer row 2 = `products` row 2); `product_id` is a reference to `products` (do not type the IDs).',
        layout_vi='Mỗi sản phẩm một dòng đáp án, theo thứ tự của sheet `products` (dòng 2 của Answer = dòng 2 của `products`); `product_id` là tham chiếu tới `products` (không gõ tay mã).',
        rules=[
            ('`product_id` comes from the **same row** of `products`: Answer row 2 shows `products!A2`, row 3 shows `products!A3`, and so on.', '`product_id` lấy từ **cùng dòng** của `products`: dòng 2 của Answer hiện `products!A2`, dòng 3 hiện `products!A3`, cứ thế tiếp.', 'ids_offset'),
            ('`unit_margin` = `unit_price` − `unit_cost` (price minus cost, so a profitable product is positive).', '`unit_margin` = `unit_price` − `unit_cost` (giá bán trừ giá vốn, sản phẩm có lãi thì dương).', 'reversed'),
            ('Write the formulas in row 2 and **fill them down** to row 11 with **relative** references, so every row uses its own product.', 'Viết công thức ở dòng 2 rồi **kéo xuống** tới dòng 11 bằng tham chiếu **tương đối**, để mỗi dòng dùng đúng sản phẩm của nó.', 'row_anchored'),
        ],
        approach_en=[
            "In `A2` type `=products!A2`: the cell shows the first product ID.",
            "In `B2` type `=products!E2-products!D2` (price minus cost of the same row).",
            "Select `A2:B11` and fill down. References without `$` are **relative**: in row 3 they become `products!A3`, `products!E3-products!D3`, and so on.",
        ],
        approach_vi=[
            "Ở `A2` gõ `=products!A2`: ô hiện mã sản phẩm đầu tiên.",
            "Ở `B2` gõ `=products!E2-products!D2` (giá bán trừ giá vốn của cùng dòng).",
            "Chọn `A2:B11` rồi kéo xuống. Tham chiếu không có `$` là **tương đối**: sang dòng 3 chúng thành `products!A3`, `products!E3-products!D3`, cứ thế tiếp.",
        ],
        insight_en="Which product earns the most per unit, and which the least? Would you promote the one with the biggest margin or the one with the most stock?",
        insight_vi="Sản phẩm nào lãi nhiều nhất trên mỗi đơn vị, sản phẩm nào ít nhất? Bạn sẽ đẩy mạnh sản phẩm lãi cao nhất hay sản phẩm tồn kho nhiều nhất?",
    )
)

# 103 ------------------------------------------------------------------------------------------------
P.append(
    ExcelProblem(
        slug="excel-103-price-with-vat",
        title="Shelf Price with VAT",
        title_vi="Giá niêm yết đã gồm VAT",
        difficulty="easy",
        tags=["absolute-reference", "round"],
        sheets=[PRODUCTS, SETTINGS],
        build=b_products_settings,
        template=tpl(["product_id", "price_with_vat"], f"A2:B{LAST_P}", {"B": {"format": "number", "decimals": 2}}),
        target=f"A1:B{LAST_P}",
        answer_cols=[PID, Col("price_with_vat", "number", "`unit_price` × (1 + `vat_rate`), rounded to 2 decimals", "`unit_price` × (1 + `vat_rate`), làm tròn 2 chữ số thập phân")],
        solution=per_row(P_ROWS, A="=products!A{r}", B="=ROUND(products!E{r}*(1+settings!$A$2),2)"),
        wrong={
            "rounds_before_tax": (
                "Rounds the price before adding the tax -> ROUND must wrap the whole calculation",
                "Làm tròn giá trước khi cộng thuế -> ROUND phải bao cả phép tính",
                per_row(P_ROWS, A="=products!A{r}", B="=ROUND(products!E{r},2)*(1+settings!$A$2)"),
            ),
            "rate_not_anchored": (
                "Writes settings!A2 without $ -> after filling down the rate points to empty cells (A3, A4...) and VAT disappears",
                "Viết settings!A2 không có $ -> khi kéo xuống, thuế suất trỏ vào ô trống (A3, A4...) nên mất VAT",
                per_row(P_ROWS, A="=products!A{r}", B="=ROUND(products!E{r}*(1+settings!A{r}),2)"),
            ),
            "tax_only": (
                "Multiplies by the VAT rate only -> that is the tax amount, not the price with tax (use 1 + rate)",
                "Chỉ nhân với thuế suất -> đó là tiền thuế, không phải giá đã gồm thuế (dùng 1 + thuế suất)",
                per_row(P_ROWS, A="=products!A{r}", B="=ROUND(products!E{r}*settings!$A$2,2)"),
            ),
        },
        reference=lambda f: pd.DataFrame(
            {
                "product_id": f["products"].product_id,
                "price_with_vat": [xround(p * (1 + f["settings"].vat_rate[0]), 2) for p in f["products"].unit_price],
            }
        ),
        round_inputs=lambda f: [(p * (1 + f["settings"].vat_rate[0]), 2) for p in f["products"].unit_price],
        context_en=CONTEXT_EN + " Shelf labels must show the price **including VAT**. The VAT rate lives in one cell of the `settings` sheet so the owner can change it once for the whole shop.",
        context_vi=CONTEXT_VI + " Nhãn trên kệ phải ghi giá **đã gồm VAT**. Thuế suất nằm ở một ô của sheet `settings` để chủ cửa hàng chỉ cần sửa một lần cho cả cửa hàng.",
        layout_en='One answer row per product, in the order of the `products` sheet (Answer row 2 = `products` row 2); `product_id` is a reference to `products` (do not type the IDs).',
        layout_vi='Mỗi sản phẩm một dòng đáp án, theo thứ tự của sheet `products` (dòng 2 của Answer = dòng 2 của `products`); `product_id` là tham chiếu tới `products` (không gõ tay mã).',
        rules=[
            ('`price_with_vat` = `unit_price` × (1 + `vat_rate`): the price **including** the tax, not the tax amount.', '`price_with_vat` = `unit_price` × (1 + `vat_rate`): giá **đã gồm** thuế, không phải tiền thuế.', 'tax_only'),
            ('Read the rate from `settings!A2` with an **absolute** reference (`settings!$A$2`) so it does not move when you fill down. Do not type the rate.', 'Lấy thuế suất từ `settings!A2` bằng tham chiếu **tuyệt đối** (`settings!$A$2`) để nó không dịch chuyển khi kéo xuống. Không gõ tay thuế suất.', 'rate_not_anchored'),
            ('Round the **final** price to **2 decimals** with `ROUND(..., 2)` (round the result, not the price before the tax).', 'Làm tròn giá **cuối cùng** tới **2 chữ số thập phân** bằng `ROUND(..., 2)` (làm tròn kết quả, không làm tròn giá trước khi cộng thuế).', 'rounds_before_tax'),
        ],
        approach_en=[
            "`$` freezes what follows it: `$A$2` keeps both the column and the row when the formula is copied.",
            "`B2`: `=ROUND(products!E2*(1+settings!$A$2),2)`. The parentheses make Excel add 1 + rate first.",
            "Fill `A2:B2` down to row 11: `products!E2` moves to E3, E4… while `settings!$A$2` stays.",
        ],
        approach_vi=[
            "`$` khóa phần đứng sau nó: `$A$2` giữ nguyên cả cột lẫn dòng khi chép công thức.",
            "`B2`: `=ROUND(products!E2*(1+settings!$A$2),2)`. Dấu ngoặc giúp Excel cộng 1 + thuế suất trước.",
            "Kéo `A2:B2` xuống dòng 11: `products!E2` dịch thành E3, E4… còn `settings!$A$2` đứng yên.",
        ],
        insight_en="If the government raised VAT by 2 points, which cell would you change, and how many shelf labels would need reprinting?",
        insight_vi="Nếu thuế VAT tăng thêm 2 điểm phần trăm, bạn sẽ sửa ô nào, và bao nhiêu nhãn giá phải in lại?",
        required_functions=["ROUND"],
    )
)

# 104 ------------------------------------------------------------------------------------------------
P.append(
    ExcelProblem(
        slug="excel-104-stock-value-in-vnd",
        title="Stock Value in VND",
        title_vi="Giá trị tồn kho quy đổi sang VND",
        difficulty="medium",
        tags=["absolute-reference", "round"],
        sheets=[PRODUCTS, SETTINGS],
        build=b_products_settings,
        template=tpl(
            ["product_id", "stock_value_usd", "stock_value_vnd"],
            f"A2:C{LAST_P}",
            {"B": {"format": "number", "decimals": 2}, "C": {"format": "number", "decimals": 0, "width": 130}},
        ),
        target=f"A1:C{LAST_P}",
        answer_cols=[
            PID,
            Col("stock_value_usd", "number", "`stock_qty` × `unit_cost` (not rounded)", "`stock_qty` × `unit_cost` (không làm tròn)"),
            Col("stock_value_vnd", "number", "`stock_value_usd` × `fx_rate`, rounded to the nearest thousand VND", "`stock_value_usd` × `fx_rate`, làm tròn tới hàng nghìn VND"),
        ],
        solution=per_row(
            P_ROWS, A="=products!A{r}", B="=products!F{r}*products!D{r}", C="=ROUND(B{r}*settings!$B$2,-3)"
        ),
        wrong={
            "valued_at_price": (
                "Values the stock at the selling price (unit_price) -> stock is valued at cost",
                "Định giá tồn kho theo giá bán (unit_price) -> tồn kho phải tính theo giá vốn",
                per_row(P_ROWS, A="=products!A{r}", B="=products!F{r}*products!E{r}", C="=ROUND(B{r}*settings!$B$2,-3)"),
            ),
            "fx_not_anchored": (
                "Writes settings!B2 without $ -> from row 3 on the rate cell is empty and the VND value becomes 0",
                "Viết settings!B2 không có $ -> từ dòng 3 ô tỷ giá trống nên giá trị VND bằng 0",
                per_row(P_ROWS, A="=products!A{r}", B="=products!F{r}*products!D{r}", C="=ROUND(B{r}*settings!B{r},-3)"),
            ),
            "rounded_to_units": (
                "Rounds with ROUND(..., 0) -> the task asks for the nearest thousand: ROUND(..., -3)",
                "Làm tròn bằng ROUND(..., 0) -> đề yêu cầu làm tròn tới hàng nghìn: ROUND(..., -3)",
                per_row(P_ROWS, A="=products!A{r}", B="=products!F{r}*products!D{r}", C="=ROUND(B{r}*settings!$B$2,0)"),
            ),
        },
        reference=lambda f: pd.DataFrame(
            {
                "product_id": f["products"].product_id,
                "stock_value_usd": f["products"].stock_qty * f["products"].unit_cost,
                "stock_value_vnd": [
                    xround(q * c * f["settings"].fx_rate[0], -3) for q, c in zip(f["products"].stock_qty, f["products"].unit_cost)
                ],
            }
        ),
        round_inputs=lambda f: [
            (q * c * f["settings"].fx_rate[0], -3) for q, c in zip(f["products"].stock_qty, f["products"].unit_cost)
        ] + [(q * c * f["settings"].fx_rate[0], 0) for q, c in zip(f["products"].stock_qty, f["products"].unit_cost)],
        context_en=CONTEXT_EN + " The accountant reports inventory in VND. Stock is valued **at cost**, and VND amounts are rounded to the nearest thousand.",
        context_vi=CONTEXT_VI + " Kế toán báo cáo tồn kho bằng VND. Tồn kho được định giá **theo giá vốn**, số tiền VND làm tròn tới hàng nghìn.",
        layout_en='One answer row per product, in the order of the `products` sheet (Answer row 2 = `products` row 2); `product_id` is a reference to `products` (do not type the IDs).',
        layout_vi='Mỗi sản phẩm một dòng đáp án, theo thứ tự của sheet `products` (dòng 2 của Answer = dòng 2 của `products`); `product_id` là tham chiếu tới `products` (không gõ tay mã).',
        rules=[
            ('`stock_value_usd` = `stock_qty` × `unit_cost`: stock is valued **at cost**, not at the selling price (no rounding).', '`stock_value_usd` = `stock_qty` × `unit_cost`: tồn kho định giá **theo giá vốn**, không theo giá bán (không làm tròn).', 'valued_at_price'),
            ('`stock_value_vnd` = `stock_value_usd` × `fx_rate`, reading the rate from `settings!B2` with an **absolute** reference.', '`stock_value_vnd` = `stock_value_usd` × `fx_rate`, lấy tỷ giá từ `settings!B2` bằng tham chiếu **tuyệt đối**.', 'fx_not_anchored'),
            ('Round `stock_value_vnd` to the **nearest thousand** VND with `ROUND(x, -3)`.', 'Làm tròn `stock_value_vnd` tới **hàng nghìn** VND bằng `ROUND(x, -3)`.', 'rounded_to_units'),
        ],
        approach_en=[
            "`B2`: `=products!F2*products!D2` (units × cost).",
            "`C2`: reuse `B2` instead of repeating the calculation: `=ROUND(B2*settings!$B$2,-3)`. A negative number of digits rounds to the left of the decimal point (-3 = thousands).",
            "Fill `A2:C2` down to row 11.",
        ],
        approach_vi=[
            "`B2`: `=products!F2*products!D2` (số lượng × giá vốn).",
            "`C2`: dùng lại `B2` thay vì tính lại: `=ROUND(B2*settings!$B$2,-3)`. Số chữ số âm làm tròn về bên trái dấu thập phân (-3 = hàng nghìn).",
            "Kéo `A2:C2` xuống dòng 11.",
        ],
        insight_en="Which two products tie up the most money in the warehouse? What would you tell the buyer before the next order?",
        insight_vi="Hai sản phẩm nào đang giam nhiều tiền nhất trong kho? Bạn sẽ nói gì với người mua hàng trước đợt nhập tiếp theo?",
        required_functions=["ROUND"],
    )
)

# 105 ------------------------------------------------------------------------------------------------
P.append(
    ExcelProblem(
        slug="excel-105-online-sales-stats",
        title="Online Sales Statistics",
        title_vi="Thống kê doanh thu online",
        difficulty="easy",
        tags=["average", "min-max", "count", "blank-cells"],
        sheets=[
            Sheet(
                WEEKLY.name,
                [
                    WEEKLY.columns[0],
                    Col("online", "NUMERIC(10,2)", "Online shop revenue (USD); **blank** when the online shop was closed that week", "Doanh thu online (USD); **trống** khi tuần đó cửa hàng online đóng cửa"),
                    *WEEKLY.columns[2:],
                ],
                WEEKLY.rows_note_en,
                WEEKLY.rows_note_vi,
            )
        ],
        build=b_weekly_blanks,
        template=tpl(["avg_online", "max_online", "min_online", "weeks_open"], "A2:D2", {"A": {"format": "number", "decimals": 2}}),
        target="A1:D2",
        answer_cols=[
            Col("avg_online", "number", "Average weekly online revenue over the weeks the shop was open, 2 decimals", "Doanh thu online trung bình mỗi tuần trong các tuần mở cửa, 2 chữ số thập phân"),
            Col("max_online", "number", "Best online week", "Tuần online cao nhất"),
            Col("min_online", "number", "Weakest online week (closed weeks do not count)", "Tuần online thấp nhất (không tính tuần đóng cửa)"),
            Col("weeks_open", "number", "Number of weeks with an online revenue", "Số tuần có doanh thu online"),
        ],
        solution={
            "A2": f"=ROUND(AVERAGE(weekly_sales!B2:B{LAST_W}),2)",
            "B2": f"=MAX(weekly_sales!B2:B{LAST_W})",
            "C2": f"=MIN(weekly_sales!B2:B{LAST_W})",
            "D2": f"=COUNT(weekly_sales!B2:B{LAST_W})",
        },
        wrong={
            "minmax_misses_last_week": (
                f"Uses rows 2-{LAST_W - 1} for MAX / MIN -> the last week (row {LAST_W}) is ignored",
                f"Dùng dòng 2-{LAST_W - 1} cho MAX / MIN -> bỏ qua tuần cuối (dòng {LAST_W})",
                {"A2": f"=ROUND(AVERAGE(weekly_sales!B2:B{LAST_W}),2)", "B2": f"=MAX(weekly_sales!B2:B{LAST_W - 1})",
                 "C2": f"=MIN(weekly_sales!B2:B{LAST_W - 1})", "D2": f"=COUNT(weekly_sales!B2:B{LAST_W})"},
            ),
            "divides_by_8": (
                "Divides the total by 8 -> closed weeks (blank cells) drag the average down; AVERAGE skips blanks",
                "Chia tổng cho 8 -> tuần đóng cửa (ô trống) kéo trung bình xuống; AVERAGE tự bỏ qua ô trống",
                {"A2": f"=ROUND(SUM(weekly_sales!B2:B{LAST_W})/8,2)", "B2": f"=MAX(weekly_sales!B2:B{LAST_W})",
                 "C2": f"=MIN(weekly_sales!B2:B{LAST_W})", "D2": f"=COUNT(weekly_sales!B2:B{LAST_W})"},
            ),
            "counta_from_header": (
                "Counts with COUNTA from row 1 -> the header is counted as a week",
                "Đếm bằng COUNTA từ dòng 1 -> header bị đếm như một tuần",
                {"A2": f"=ROUND(AVERAGE(weekly_sales!B2:B{LAST_W}),2)", "B2": f"=MAX(weekly_sales!B2:B{LAST_W})",
                 "C2": f"=MIN(weekly_sales!B2:B{LAST_W})", "D2": f"=COUNTA(weekly_sales!B1:B{LAST_W})"},
            ),
        },
        reference=lambda f: pd.DataFrame(
            [[
                xround(f["weekly_sales"].online.mean(), 2), f["weekly_sales"].online.max(),
                f["weekly_sales"].online.min(), int(f["weekly_sales"].online.count()),
            ]],
            columns=["avg_online", "max_online", "min_online", "weeks_open"],
        ),
        round_inputs=lambda f: [(f["weekly_sales"].online.mean(), 2), (f["weekly_sales"].online.sum() / 8, 2)],
        context_en=CONTEXT_EN + " The online shop closed for maintenance in some weeks: those weeks have a **blank** `online` cell (not 0).",
        context_vi=CONTEXT_VI + " Cửa hàng online đóng cửa bảo trì vài tuần: các tuần đó có ô `online` **trống** (không phải 0).",
        rules=[
            ('`avg_online`: average of `online` with `AVERAGE`, rounded to 2 decimals. **Blank (closed) weeks are not part of the average.**', '`avg_online`: trung bình `online` bằng `AVERAGE`, làm tròn 2 chữ số thập phân. **Tuần trống (đóng cửa) không được tính vào trung bình.**', 'divides_by_8'),
            ('`max_online` / `min_online`: highest and lowest `online` value over **all 8 weeks** (`MAX`, `MIN` on rows 2-9).', '`max_online` / `min_online`: giá trị `online` cao nhất và thấp nhất qua **cả 8 tuần** (`MAX`, `MIN` trên dòng 2-9).', 'minmax_misses_last_week'),
            ('`weeks_open`: number of weeks **with an online revenue** (`COUNT` counts numbers only; the header and blank cells are not weeks).', '`weeks_open`: số tuần **có doanh thu online** (`COUNT` chỉ đếm ô chứa số; header và ô trống không phải là tuần).', 'counta_from_header'),
        ],
        approach_en=[
            f"All four answers use the same range `weekly_sales!B2:B{LAST_W}`.",
            "`AVERAGE`, `MAX`, `MIN` and `COUNT` ignore blank cells, which is exactly what the owner wants here.",
            "`COUNTA` counts any non-empty cell (text too), so it would also count the header if the range started at row 1.",
        ],
        approach_vi=[
            f"Cả bốn đáp án dùng cùng vùng `weekly_sales!B2:B{LAST_W}`.",
            "`AVERAGE`, `MAX`, `MIN` và `COUNT` bỏ qua ô trống, đúng điều chủ cửa hàng muốn ở đây.",
            "`COUNTA` đếm mọi ô không trống (kể cả chữ), nên sẽ đếm cả header nếu vùng bắt đầu từ dòng 1.",
        ],
        insight_en="How far apart are the best and the weakest online weeks? What could explain such a gap, and what would you check next?",
        insight_vi="Tuần online tốt nhất và kém nhất chênh nhau bao nhiêu? Điều gì có thể giải thích khoảng chênh đó, và bạn sẽ kiểm tra gì tiếp theo?",
        required_functions=["AVERAGE", "MAX", "MIN", "COUNT"],
        order_note_en=ONE_ROW_EN,
        order_note_vi=ONE_ROW_VI,
    )
)

# 106 ------------------------------------------------------------------------------------------------
P.append(
    ExcelProblem(
        slug="excel-106-online-share-by-week",
        title="Each Week's Share of Online Revenue",
        title_vi="Tỷ trọng doanh thu online của từng tuần",
        difficulty="medium",
        tags=["absolute-reference", "share-of-total", "round"],
        sheets=[WEEKLY],
        build=b_weekly,
        template=tpl(["week", "online_share"], f"A2:B{LAST_W}", {"B": {"format": "percent", "decimals": 2}}),
        target=f"A1:B{LAST_W}",
        answer_cols=[WEEK, Col("online_share", "number", "`online` of the week ÷ total `online` of the 8 weeks, 4 decimals (0.1234 = 12.34%)", "`online` của tuần ÷ tổng `online` 8 tuần, 4 chữ số thập phân (0.1234 = 12.34%)")],
        solution=per_row(W_ROWS, A="=weekly_sales!A{r}", B=f"=ROUND(weekly_sales!B{{r}}/SUM(weekly_sales!$B$2:$B${LAST_W}),4)"),
        wrong={
            "percent_times_100": (
                "Multiplies by 100 -> keep the decimal (0.1234); the % format is only how the cell is displayed",
                "Nhân với 100 -> giữ số thập phân (0.1234); định dạng % chỉ là cách hiển thị",
                per_row(W_ROWS, A="=weekly_sales!A{r}", B=f"=ROUND(weekly_sales!B{{r}}/SUM(weekly_sales!$B$2:$B${LAST_W})*100,2)"),
            ),
            "total_not_anchored": (
                "Forgets the $ on the total range -> SUM(B2:B9) slides to B3:B10, B4:B11... and the shares do not add up to 100%",
                "Quên $ ở vùng tổng -> SUM(B2:B9) trượt thành B3:B10, B4:B11... nên các tỷ trọng không cộng lại thành 100%",
                {f"A{r}": f"=weekly_sales!A{r}" for r in W_ROWS}
                | {f"B{r}": f"=ROUND(weekly_sales!B{r}/SUM(weekly_sales!B{r}:B{r + N_WEEKS - 1}),4)" for r in W_ROWS},
            ),
            "share_of_all_channels": (
                "Divides by the online + in-store total -> the task asks for the share of online revenue only",
                "Chia cho tổng online + trực tiếp -> đề hỏi tỷ trọng trong doanh thu online thôi",
                per_row(W_ROWS, A="=weekly_sales!A{r}", B=f"=ROUND(weekly_sales!B{{r}}/SUM(weekly_sales!$B$2:$C${LAST_W}),4)"),
            ),
        },
        reference=lambda f: pd.DataFrame(
            {
                "week": f["weekly_sales"].week,
                "online_share": [xround(v / f["weekly_sales"].online.sum(), 4) for v in f["weekly_sales"].online],
            }
        ),
        round_inputs=lambda f: [(v / f["weekly_sales"].online.sum(), 4) for v in f["weekly_sales"].online],
        context_en=CONTEXT_EN + " To spot the weeks that carried the quarter, the owner wants each week's share of the total online revenue.",
        context_vi=CONTEXT_VI + " Để tìm ra những tuần gánh cả quý, chủ cửa hàng muốn biết tỷ trọng của từng tuần trong tổng doanh thu online.",
        layout_en='One answer row per week, in the order of `weekly_sales`; `week` is a reference to `weekly_sales`.',
        layout_vi='Mỗi tuần một dòng đáp án, theo thứ tự của `weekly_sales`; `week` là tham chiếu tới `weekly_sales`.',
        rules=[
            ("`online_share` = week's `online` ÷ total **online** revenue of the 8 weeks (not the total of every channel).", '`online_share` = `online` của tuần ÷ tổng doanh thu **online** của 8 tuần (không phải tổng mọi kênh).', 'share_of_all_channels'),
            ('The total range must not move when you fill down: anchor it with `$` (`$B$2:$B$9`). The 8 shares add up to 1.', 'Vùng tính tổng không được dịch chuyển khi kéo xuống: khóa bằng `$` (`$B$2:$B$9`). 8 tỷ trọng cộng lại bằng 1.', 'total_not_anchored'),
            ('Keep the share as a **decimal** rounded to **4 places** (0.1234, shown as 12.34%): do not multiply by 100.', 'Giữ tỷ trọng ở dạng **số thập phân** làm tròn **4 chữ số** (0.1234, hiển thị 12.34%): không nhân với 100.', 'percent_times_100'),
        ],
        approach_en=[
            f"`B2`: `=ROUND(weekly_sales!B2/SUM(weekly_sales!$B$2:$B${LAST_W}),4)`.",
            "`weekly_sales!B2` stays relative (it must follow the row), the total range is absolute.",
            "Fill down; the 8 shares add up to 1 (100%), give or take the rounding.",
        ],
        approach_vi=[
            f"`B2`: `=ROUND(weekly_sales!B2/SUM(weekly_sales!$B$2:$B${LAST_W}),4)`.",
            "`weekly_sales!B2` để tương đối (phải đi theo dòng), vùng tổng để tuyệt đối.",
            "Kéo xuống; 8 tỷ trọng cộng lại bằng 1 (100%), xê dịch chút do làm tròn.",
        ],
        insight_en="Do a few weeks carry most of the online revenue, or is it spread evenly? What would you do with that information?",
        insight_vi="Doanh thu online tập trung ở vài tuần hay trải đều? Bạn sẽ làm gì với thông tin đó?",
        required_functions=["SUM", "ROUND"],
    )
)

# 107 ------------------------------------------------------------------------------------------------
P.append(
    ExcelProblem(
        slug="excel-107-cumulative-online-revenue",
        title="Cumulative Online Revenue",
        title_vi="Doanh thu online lũy kế",
        difficulty="medium",
        tags=["mixed-reference", "running-total"],
        sheets=[WEEKLY],
        build=b_weekly,
        template=tpl(["week", "cumulative_online"], f"A2:B{LAST_W}", {"B": {"format": "number", "decimals": 2}}),
        target=f"A1:B{LAST_W}",
        answer_cols=[WEEK, Col("cumulative_online", "number", "Total `online` from week 1 up to and including this week", "Tổng `online` từ tuần 1 đến hết tuần này")],
        solution=per_row(W_ROWS, A="=weekly_sales!A{r}", B="=SUM(weekly_sales!$B$2:B{r})"),
        wrong={
            "previous_weeks_only": (
                "Sums up to the previous row ($B$1:B1) -> each week misses its own revenue and week 1 shows 0",
                "Cộng tới dòng trước ($B$1:B1) -> tuần nào cũng thiếu doanh thu của chính nó, tuần 1 ra 0",
                {f"A{r}": f"=weekly_sales!A{r}" for r in W_ROWS} | {f"B{r}": f"=SUM(weekly_sales!$B$1:B{r - 1})" for r in W_ROWS},
            ),
            "start_not_anchored": (
                "Does not anchor the start (B2:B2) -> after filling down each row sums only its own week",
                "Không khóa điểm đầu (B2:B2) -> khi kéo xuống, mỗi dòng chỉ cộng tuần của chính nó",
                per_row(W_ROWS, A="=weekly_sales!A{r}", B="=SUM(weekly_sales!B{r}:B{r})"),
            ),
            "both_ends_anchored": (
                f"Anchors both ends ($B$2:$B${LAST_W}) -> every row shows the quarter total",
                f"Khóa cả hai đầu ($B$2:$B${LAST_W}) -> dòng nào cũng hiện tổng cả quý",
                per_row(W_ROWS, A="=weekly_sales!A{r}", B=f"=SUM(weekly_sales!$B$2:$B${LAST_W})"),
            ),
        },
        reference=lambda f: pd.DataFrame(
            {"week": f["weekly_sales"].week, "cumulative_online": f["weekly_sales"].online.cumsum()}
        ),
        context_en=CONTEXT_EN + " The quarterly online target is tracked week by week: the owner wants the running total of online revenue.",
        context_vi=CONTEXT_VI + " Mục tiêu online của quý được theo dõi từng tuần: chủ cửa hàng muốn xem doanh thu online lũy kế.",
        layout_en='One answer row per week, in the order of `weekly_sales`; `week` is a reference to `weekly_sales`.',
        layout_vi='Mỗi tuần một dòng đáp án, theo thứ tự của `weekly_sales`; `week` là tham chiếu tới `weekly_sales`.',
        rules=[
            ('`cumulative_online` of week *n* = sum of `online` of weeks 1…*n*: it grows week by week and the last row is the quarter total.', '`cumulative_online` của tuần *n* = tổng `online` của tuần 1…*n*: tăng dần theo tuần và dòng cuối là tổng cả quý.', 'both_ends_anchored'),
            ('Use **one** formula filled down whose range **starts at a fixed cell** (`$B$2`) and ends on the current row.', 'Dùng **một** công thức kéo xuống, vùng của nó **bắt đầu ở một ô cố định** (`$B$2`) và kết thúc ở dòng hiện tại.', 'start_not_anchored'),
            ('The current week is **included**: week 1 shows its own revenue, not 0.', 'Tuần hiện tại **được tính**: tuần 1 hiện doanh thu của chính nó, không phải 0.', 'previous_weeks_only'),
        ],
        approach_en=[
            "`B2`: `=SUM(weekly_sales!$B$2:B2)`. The start `$B$2` is absolute, the end `B2` is relative.",
            "Filled down to row 3 the formula becomes `SUM(weekly_sales!$B$2:B3)`: the range grows by one week per row.",
            "Check: the last row must equal `SUM` of the whole column.",
        ],
        approach_vi=[
            "`B2`: `=SUM(weekly_sales!$B$2:B2)`. Điểm đầu `$B$2` tuyệt đối, điểm cuối `B2` tương đối.",
            "Kéo xuống dòng 3, công thức thành `SUM(weekly_sales!$B$2:B3)`: mỗi dòng vùng dài thêm một tuần.",
            "Kiểm tra: dòng cuối phải bằng `SUM` của cả cột.",
        ],
        insight_en="If the quarterly online target were 40,000 USD, in which week would the shop have reached it (or how far is it from the target)?",
        insight_vi="Nếu mục tiêu online của quý là 40,000 USD, cửa hàng đạt mục tiêu vào tuần nào (hoặc còn cách mục tiêu bao xa)?",
        required_functions=["SUM"],
    )
)

# 108 ------------------------------------------------------------------------------------------------
P.append(
    ExcelProblem(
        slug="excel-108-markup-vs-margin",
        title="Markup vs Margin",
        title_vi="Markup và margin",
        difficulty="medium",
        tags=["operators", "percent", "round"],
        sheets=[PRODUCTS],
        build=b_products,
        template=tpl(
            ["product_id", "markup_pct", "margin_pct"],
            f"A2:C{LAST_P}",
            {"B": {"format": "percent", "decimals": 2}, "C": {"format": "percent", "decimals": 2}},
        ),
        target=f"A1:C{LAST_P}",
        answer_cols=[
            PID,
            Col("markup_pct", "number", "(`unit_price` − `unit_cost`) ÷ `unit_cost`, 4 decimals", "(`unit_price` − `unit_cost`) ÷ `unit_cost`, 4 chữ số thập phân"),
            Col("margin_pct", "number", "(`unit_price` − `unit_cost`) ÷ `unit_price`, 4 decimals", "(`unit_price` − `unit_cost`) ÷ `unit_price`, 4 chữ số thập phân"),
        ],
        solution=per_row(
            P_ROWS,
            A="=products!A{r}",
            B="=ROUND((products!E{r}-products!D{r})/products!D{r},4)",
            C="=ROUND((products!E{r}-products!D{r})/products!E{r},4)",
        ),
        wrong={
            "percent_times_100": (
                "Multiplies by 100 -> keep the decimal (0.4250); the % format is only how the cell is displayed",
                "Nhân với 100 -> giữ số thập phân (0.4250); định dạng % chỉ là cách hiển thị",
                per_row(
                    P_ROWS, A="=products!A{r}", B="=ROUND((products!E{r}-products!D{r})/products!D{r}*100,2)",
                    C="=ROUND((products!E{r}-products!D{r})/products!E{r}*100,2)",
                ),
            ),
            "swapped_denominators": (
                "Swaps the denominators -> markup divides the profit by the cost, margin divides it by the price",
                "Đảo mẫu số -> markup chia lợi nhuận cho giá vốn, biên lợi nhuận chia cho giá bán",
                per_row(
                    P_ROWS, A="=products!A{r}", B="=ROUND((products!E{r}-products!D{r})/products!E{r},4)",
                    C="=ROUND((products!E{r}-products!D{r})/products!D{r},4)",
                ),
            ),
            "missing_parentheses": (
                "Forgets the parentheses: E2-D2/D2 divides first -> (E2-D2)/D2",
                "Quên dấu ngoặc: E2-D2/D2 thực hiện phép chia trước -> (E2-D2)/D2",
                per_row(
                    P_ROWS, A="=products!A{r}", B="=ROUND(products!E{r}-products!D{r}/products!D{r},4)",
                    C="=ROUND(products!E{r}-products!D{r}/products!E{r},4)",
                ),
            ),
        },
        reference=lambda f: pd.DataFrame(
            {
                "product_id": f["products"].product_id,
                "markup_pct": [xround((p - c) / c, 4) for p, c in zip(f["products"].unit_price, f["products"].unit_cost)],
                "margin_pct": [xround((p - c) / p, 4) for p, c in zip(f["products"].unit_price, f["products"].unit_cost)],
            }
        ),
        round_inputs=lambda f: [((p - c) / c, 4) for p, c in zip(f["products"].unit_price, f["products"].unit_cost)]
        + [((p - c) / p, 4) for p, c in zip(f["products"].unit_price, f["products"].unit_cost)],
        context_en=CONTEXT_EN + " Suppliers talk about **markup** (profit on cost), the owner about **margin** (profit on the selling price). You show both side by side.",
        context_vi=CONTEXT_VI + " Nhà cung cấp nói về **markup** (lợi nhuận trên giá vốn), chủ cửa hàng nói về **biên lợi nhuận** (lợi nhuận trên giá bán). Bạn đặt hai chỉ số cạnh nhau.",
        layout_en='One answer row per product, in the order of the `products` sheet (Answer row 2 = `products` row 2); `product_id` is a reference to `products` (do not type the IDs).',
        layout_vi='Mỗi sản phẩm một dòng đáp án, theo thứ tự của sheet `products` (dòng 2 của Answer = dòng 2 của `products`); `product_id` là tham chiếu tới `products` (không gõ tay mã).',
        rules=[
            ('`markup_pct` divides the profit by the **cost**, `margin_pct` divides it by the **price**.', '`markup_pct` chia lợi nhuận cho **giá vốn**, `margin_pct` chia lợi nhuận cho **giá bán**.', 'swapped_denominators'),
            ('The profit is (`unit_price` − `unit_cost`): put it in **parentheses** before dividing.', 'Lợi nhuận là (`unit_price` − `unit_cost`): đặt trong **dấu ngoặc** trước khi chia.', 'missing_parentheses'),
            ('Both as **decimals** rounded to **4 places** (0.4250 is shown as 42.50%): do not multiply by 100.', 'Cả hai ở dạng **số thập phân** làm tròn **4 chữ số** (0.4250 hiển thị 42.50%): không nhân với 100.', 'percent_times_100'),
        ],
        approach_en=[
            "Excel follows the usual order of operations: `*` and `/` before `+` and `−`. Put the profit in parentheses: `(products!E2-products!D2)`.",
            "`B2`: `=ROUND((products!E2-products!D2)/products!D2,4)`; `C2`: same profit divided by `products!E2`.",
            "Fill down. Margin is always smaller than markup for a profitable product.",
        ],
        approach_vi=[
            "Excel tính theo thứ tự thông thường: `*` và `/` trước `+` và `−`. Đặt lợi nhuận trong ngoặc: `(products!E2-products!D2)`.",
            "`B2`: `=ROUND((products!E2-products!D2)/products!D2,4)`; `C2`: cùng lợi nhuận chia cho `products!E2`.",
            "Kéo xuống. Với sản phẩm có lãi, biên lợi nhuận luôn nhỏ hơn markup.",
        ],
        insight_en="A supplier offers a deal with a 50% markup. What margin does that give the shop, and is it above or below most current products?",
        insight_vi="Một nhà cung cấp đề nghị mức markup 50%. Mức đó cho cửa hàng biên lợi nhuận bao nhiêu, cao hay thấp hơn đa số sản phẩm hiện tại?",
        required_functions=["ROUND"],
    )
)

# 109 ------------------------------------------------------------------------------------------------
P.append(
    ExcelProblem(
        slug="excel-109-target-price-gap",
        title="Target Price and Price Gap",
        title_vi="Giá mục tiêu và chênh lệch giá",
        difficulty="hard",
        tags=["absolute-reference", "operators", "round"],
        sheets=[PRODUCTS, SETTINGS],
        build=b_products_settings,
        template=tpl(
            ["product_id", "target_price", "price_gap"],
            f"A2:C{LAST_P}",
            {"B": {"format": "number", "decimals": 2}, "C": {"format": "number", "decimals": 2}},
        ),
        target=f"A1:C{LAST_P}",
        answer_cols=[
            PID,
            Col("target_price", "number", "Price that gives exactly the target margin: `unit_cost` ÷ (1 − `target_margin`), 2 decimals", "Giá cho đúng biên lợi nhuận mục tiêu: `unit_cost` ÷ (1 − `target_margin`), 2 chữ số thập phân"),
            Col("price_gap", "number", "`unit_price` − `target_price`, 2 decimals (negative = priced below target)", "`unit_price` − `target_price`, 2 chữ số thập phân (âm = giá đang thấp hơn mục tiêu)"),
        ],
        solution=per_row(
            P_ROWS,
            A="=products!A{r}",
            B="=ROUND(products!D{r}/(1-settings!$C$2),2)",
            C="=ROUND(products!E{r}-B{r},2)",
        ),
        wrong={
            "markup_formula": (
                "Uses cost × (1 + margin) -> that is a markup on cost; a margin on the price needs cost ÷ (1 − margin)",
                "Dùng giá vốn × (1 + biên) -> đó là markup trên giá vốn; biên trên giá bán cần giá vốn ÷ (1 − biên)",
                per_row(P_ROWS, A="=products!A{r}", B="=ROUND(products!D{r}*(1+settings!$C$2),2)", C="=ROUND(products!E{r}-B{r},2)"),
            ),
            "margin_not_anchored": (
                "Writes settings!C2 without $ -> from row 3 the margin cell is empty and the target equals the cost",
                "Viết settings!C2 không có $ -> từ dòng 3 ô biên lợi nhuận trống nên giá mục tiêu bằng giá vốn",
                per_row(P_ROWS, A="=products!A{r}", B="=ROUND(products!D{r}/(1-settings!C{r}),2)", C="=ROUND(products!E{r}-B{r},2)"),
            ),
            "gap_reversed": (
                "Computes target − price -> the gap is price − target (negative when the product is too cheap)",
                "Tính giá mục tiêu − giá bán -> chênh lệch là giá bán − giá mục tiêu (âm khi sản phẩm đang quá rẻ)",
                per_row(P_ROWS, A="=products!A{r}", B="=ROUND(products!D{r}/(1-settings!$C$2),2)", C="=ROUND(B{r}-products!E{r},2)"),
            ),
        },
        reference=lambda f: _target_gap(f),
        round_inputs=lambda f: [(c / (1 - f["settings"].target_margin[0]), 2) for c in f["products"].unit_cost],
        context_en=CONTEXT_EN + " The owner wants every product to reach the **target margin** of `settings!C2` and asks which prices are too low.",
        context_vi=CONTEXT_VI + " Chủ cửa hàng muốn mọi sản phẩm đạt **biên lợi nhuận mục tiêu** ở `settings!C2` và hỏi giá nào đang quá thấp.",
        layout_en='One answer row per product, in the order of the `products` sheet (Answer row 2 = `products` row 2); `product_id` is a reference to `products` (do not type the IDs).',
        layout_vi='Mỗi sản phẩm một dòng đáp án, theo thứ tự của sheet `products` (dòng 2 của Answer = dòng 2 của `products`); `product_id` là tham chiếu tới `products` (không gõ tay mã).',
        rules=[
            ('`target_price` = `unit_cost` ÷ (1 − `target_margin`), rounded to 2 decimals (a margin is profit on the **price**, not a markup on cost).', '`target_price` = `unit_cost` ÷ (1 − `target_margin`), làm tròn 2 chữ số thập phân (biên lợi nhuận tính trên **giá bán**, không phải markup trên giá vốn).', 'markup_formula'),
            ('Read the margin from `settings!C2` with an **absolute** reference (`settings!$C$2`).', 'Lấy biên lợi nhuận từ `settings!C2` bằng tham chiếu **tuyệt đối** (`settings!$C$2`).', 'margin_not_anchored'),
            ('`price_gap` = `unit_price` − `target_price` (use the rounded `target_price` cell), 2 decimals: **negative** means priced below target.', '`price_gap` = `unit_price` − `target_price` (dùng ô `target_price` đã làm tròn), 2 chữ số thập phân: **âm** nghĩa là giá thấp hơn mục tiêu.', 'gap_reversed'),
        ],
        approach_en=[
            "Margin is profit ÷ price, so price = cost ÷ (1 − margin). Example: cost 60 and margin 40% give 60 ÷ 0.6 = 100.",
            "`B2`: `=ROUND(products!D2/(1-settings!$C$2),2)`; the parentheses make the subtraction happen before the division.",
            "`C2`: `=ROUND(products!E2-B2,2)`, then fill `A2:C2` down to row 11.",
        ],
        approach_vi=[
            "Biên lợi nhuận = lợi nhuận ÷ giá bán, nên giá bán = giá vốn ÷ (1 − biên). Ví dụ: giá vốn 60, biên 40% cho 60 ÷ 0.6 = 100.",
            "`B2`: `=ROUND(products!D2/(1-settings!$C$2),2)`; dấu ngoặc để phép trừ chạy trước phép chia.",
            "`C2`: `=ROUND(products!E2-B2,2)`, rồi kéo `A2:C2` xuống dòng 11.",
        ],
        insight_en="How many products are priced below their target price? Which one would you reprice first, and what risk comes with raising its price?",
        insight_vi="Bao nhiêu sản phẩm đang có giá thấp hơn giá mục tiêu? Bạn sẽ điều chỉnh giá sản phẩm nào trước, và việc tăng giá có rủi ro gì?",
        required_functions=["ROUND"],
    )
)


def _target_gap(f: dict[str, pd.DataFrame]) -> pd.DataFrame:
    m = f["settings"].target_margin[0]
    target = [xround(c / (1 - m), 2) for c in f["products"].unit_cost]
    gap = [xround(p - t, 2) for p, t in zip(f["products"].unit_price, target)]
    return pd.DataFrame({"product_id": f["products"].product_id, "target_price": target, "price_gap": gap})


# 110 ------------------------------------------------------------------------------------------------
P.append(
    ExcelProblem(
        slug="excel-110-inventory-snapshot",
        title="Inventory Snapshot",
        title_vi="Báo cáo nhanh tồn kho",
        difficulty="hard",
        tags=["sumproduct", "weighted-average", "round"],
        sheets=[PRODUCTS],
        build=b_products_uneven,
        template=tpl(
            ["total_units", "inventory_cost", "avg_unit_price", "weighted_unit_cost"],
            "A2:D2",
            {"B": {"format": "number", "decimals": 2, "width": 130}, "C": {"format": "number", "decimals": 2, "width": 130},
             "D": {"format": "number", "decimals": 2, "width": 150}},
        ),
        target="A1:D2",
        answer_cols=[
            Col("total_units", "number", "Sum of `stock_qty`", "Tổng `stock_qty`"),
            Col("inventory_cost", "number", "Σ `stock_qty` × `unit_cost` over all products (not rounded)", "Σ `stock_qty` × `unit_cost` trên mọi sản phẩm (không làm tròn)"),
            Col("avg_unit_price", "number", "Simple average of `unit_price`, 2 decimals", "Trung bình cộng `unit_price`, 2 chữ số thập phân"),
            Col("weighted_unit_cost", "number", "`inventory_cost` ÷ `total_units`: average cost of one unit in stock, 2 decimals", "`inventory_cost` ÷ `total_units`: giá vốn bình quân của một đơn vị tồn kho, 2 chữ số thập phân"),
        ],
        solution={
            "A2": f"=SUM(products!F2:F{LAST_P})",
            "B2": f"=SUMPRODUCT(products!F2:F{LAST_P},products!D2:D{LAST_P})",
            "C2": f"=ROUND(AVERAGE(products!E2:E{LAST_P}),2)",
            "D2": "=ROUND(B2/A2,2)",
        },
        wrong={
            "weighted_price": (
                "Weights the average price by stock -> avg_unit_price is the simple average of the price list",
                "Lấy trung bình giá có trọng số theo tồn kho -> avg_unit_price là trung bình cộng của bảng giá",
                {"A2": f"=SUM(products!F2:F{LAST_P})", "B2": f"=SUMPRODUCT(products!F2:F{LAST_P},products!D2:D{LAST_P})",
                 "C2": f"=ROUND(SUMPRODUCT(products!F2:F{LAST_P},products!E2:E{LAST_P})/SUM(products!F2:F{LAST_P}),2)",
                 "D2": "=ROUND(B2/A2,2)"},
            ),
            "simple_average_cost": (
                "Averages unit_cost directly -> products with more units must weigh more: inventory_cost ÷ total_units",
                "Lấy trung bình cộng unit_cost -> sản phẩm nhiều hàng phải nặng ký hơn: inventory_cost ÷ total_units",
                {"A2": f"=SUM(products!F2:F{LAST_P})", "B2": f"=SUMPRODUCT(products!F2:F{LAST_P},products!D2:D{LAST_P})",
                 "C2": f"=ROUND(AVERAGE(products!E2:E{LAST_P}),2)", "D2": f"=ROUND(AVERAGE(products!D2:D{LAST_P}),2)"},
            ),
            "product_of_totals": (
                "Multiplies the two totals (SUM × SUM) -> quantities and costs must be multiplied row by row: SUMPRODUCT",
                "Nhân hai tổng (SUM × SUM) -> số lượng và giá vốn phải nhân theo từng dòng: SUMPRODUCT",
                {"A2": f"=SUM(products!F2:F{LAST_P})",
                 "B2": f"=SUMPRODUCT(products!F2:F{LAST_P})*SUM(products!D2:D{LAST_P})",
                 "C2": f"=ROUND(AVERAGE(products!E2:E{LAST_P}),2)", "D2": "=ROUND(B2/A2,2)"},
            ),
        },
        reference=lambda f: _snapshot(f),
        round_inputs=lambda f: [
            (f["products"].unit_price.mean(), 2),
            ((f["products"].stock_qty * f["products"].unit_cost).sum() / f["products"].stock_qty.sum(), 2),
            (f["products"].unit_cost.mean(), 2),
        ],
        context_en=CONTEXT_EN + " Before a bank meeting the owner wants four numbers that summarise the warehouse.",
        context_vi=CONTEXT_VI + " Trước buổi gặp ngân hàng, chủ cửa hàng muốn bốn con số tóm tắt tình hình kho.",
        rules=[
            ('`total_units` = sum of `stock_qty`; `inventory_cost` = Σ (`stock_qty` × `unit_cost`) **row by row**, in one `SUMPRODUCT` formula (no helper column).', '`total_units` = tổng `stock_qty`; `inventory_cost` = Σ (`stock_qty` × `unit_cost`) **theo từng dòng**, bằng một công thức `SUMPRODUCT` (không cột phụ).', 'product_of_totals'),
            ('`weighted_unit_cost` = `inventory_cost` ÷ `total_units`, rounded to 2 decimals: products with more units weigh more.', '`weighted_unit_cost` = `inventory_cost` ÷ `total_units`, làm tròn 2 chữ số thập phân: sản phẩm nhiều hàng nặng ký hơn.', 'simple_average_cost'),
            ('`avg_unit_price` = **simple** average of `unit_price` (the price list, not weighted by stock), rounded to 2 decimals.', '`avg_unit_price` = trung bình **cộng** của `unit_price` (bảng giá, không theo số lượng tồn), làm tròn 2 chữ số thập phân.', 'weighted_price'),
        ],
        approach_en=[
            f"`SUMPRODUCT(range1, range2)` multiplies the two ranges row by row and adds the products: `=SUMPRODUCT(products!F2:F{LAST_P},products!D2:D{LAST_P})`.",
            "A weighted average divides that total by the total weight (units): `=ROUND(B2/A2,2)`.",
            "Compare with the simple `AVERAGE` of costs: they differ as soon as products have different stock levels.",
        ],
        approach_vi=[
            f"`SUMPRODUCT(vùng1, vùng2)` nhân hai vùng theo từng dòng rồi cộng lại: `=SUMPRODUCT(products!F2:F{LAST_P},products!D2:D{LAST_P})`.",
            "Trung bình có trọng số lấy tổng đó chia cho tổng trọng số (số đơn vị): `=ROUND(B2/A2,2)`.",
            "So với `AVERAGE` giản đơn của giá vốn: hai số khác nhau ngay khi các sản phẩm có lượng tồn khác nhau.",
        ],
        insight_en="Why is the weighted unit cost different from the simple average of unit costs? What does the difference say about where the stock money sits?",
        insight_vi="Vì sao giá vốn bình quân có trọng số khác trung bình cộng giá vốn? Chênh lệch đó cho biết tiền tồn kho đang nằm ở đâu?",
        required_functions=["SUMPRODUCT"],
        order_note_en=ONE_ROW_EN,
        order_note_vi=ONE_ROW_VI,
    )
)


def _snapshot(f: dict[str, pd.DataFrame]) -> pd.DataFrame:
    pr = f["products"]
    units = int(pr.stock_qty.sum())
    cost = float((pr.stock_qty * pr.unit_cost).sum())
    return pd.DataFrame(
        [[units, cost, xround(pr.unit_price.mean(), 2), xround(cost / units, 2)]],
        columns=["total_units", "inventory_cost", "avg_unit_price", "weighted_unit_cost"],
    )


if __name__ == "__main__":
    raise SystemExit(main(TOPIC["slug"], TOPIC, P))
