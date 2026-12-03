# scripts/authoring/gen_excel_kpi_case_studies.py
# ruff: noqa: E501  (problem texts: long EN/VI strings are kept on one line)
"""Generate the Excel topic `excel-kpi-reporting-case-studies` (excel-801..810): KPI Reporting & Business Case Studies.

    python scripts/authoring/gen_excel_kpi_case_studies.py            # write problems/excel-kpi-reporting-case-studies/
    python scripts/authoring/gen_excel_kpi_case_studies.py --check    # Univer vs pandas + traps (tools container)

Dataset: BrewBox, an invented coffee brand with a web shop and 8 stores. 12 months of funnel / customer / marketing
figures, a store table with targets and last year's revenue, and a settings row with the KPI thresholds.
"""

from __future__ import annotations

import datetime as dt
import random
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from excel_authoring import TOPIC_TITLE, Col, Sheet, Tables, main, money, rowwise, serial, summary, table, xround

TOPIC = {
    "slug": "excel-kpi-reporting-case-studies",
    "title": "KPI Reporting & Business Case Studies",
    "order": 208,
    "course": "excel",
    "description": "Business KPIs end to end: conversion, AOV, growth, target attainment, ranking, Pareto share, margins, churn, CAC and ROAS, and a one-line KPI summary.",
    "title_vi": "Báo cáo KPI & tình huống kinh doanh",
    "description_vi": "KPI kinh doanh từ đầu tới cuối: tỷ lệ chuyển đổi, AOV, tăng trưởng, mức hoàn thành chỉ tiêu, xếp hạng, tỷ trọng Pareto, biên lợi nhuận, churn, CAC và ROAS, và một dòng tổng hợp KPI.",
}
TOPIC_TITLE.update(en=TOPIC["title"], vi=TOPIC["title_vi"])

M_ROWS = range(2, 14)  # 12 months
S_ROWS = range(2, 10)  # 8 stores
STORE_NAMES = ["Old Quarter", "West Lake", "District 1", "Thao Dien", "Han Market", "My Khe", "Ninh Kieu", "Hue Citadel"]
REGIONS = {"Old Quarter": "North", "West Lake": "North", "District 1": "South", "Thao Dien": "South", "Han Market": "Central", "My Khe": "Central", "Ninh Kieu": "South", "Hue Citadel": "Central"}

MONTHLY = Sheet(
    "monthly",
    [
        Col("month", "DATE", "First day of the month (2026)", "Ngày đầu tháng (2026)"),
        Col("visitors", "INTEGER", "Web-shop visitors", "Lượt truy cập web shop"),
        Col("orders", "INTEGER", "Web-shop orders", "Số đơn web shop"),
        Col("revenue", "NUMERIC(10,2)", "Web-shop revenue (USD)", "Doanh thu web shop (USD)"),
        Col("marketing_cost", "NUMERIC(10,2)", "Online marketing spend (USD)", "Chi phí marketing online (USD)"),
        Col("new_customers", "INTEGER", "New subscribers acquired", "Số thuê bao mới"),
        Col("active_start", "INTEGER", "Subscribers at the start of the month", "Số thuê bao đầu tháng"),
        Col("churned", "INTEGER", "Subscribers who cancelled during the month", "Số thuê bao hủy trong tháng"),
    ],
    "12 months in rows 2-13",
    "12 tháng ở dòng 2-13",
)
STORES = Sheet(
    "stores",
    [
        Col("store", "TEXT", "Store name", "Tên cửa hàng"),
        Col("region", "TEXT", "North, Central or South", "North, Central hoặc South"),
        Col("revenue", "NUMERIC(10,2)", "Revenue this year (USD)", "Doanh thu năm nay (USD)"),
        Col("target", "NUMERIC(10,2)", "Revenue target this year (USD)", "Chỉ tiêu doanh thu năm nay (USD)"),
        Col("cost", "NUMERIC(10,2)", "Operating cost this year (USD)", "Chi phí vận hành năm nay (USD)"),
        Col("last_year_revenue", "NUMERIC(10,2)", "Revenue last year (blank = store opened this year)", "Doanh thu năm ngoái (trống = cửa hàng mới mở năm nay)"),
    ],
    "8 stores in rows 2-9",
    "8 cửa hàng ở dòng 2-9",
)
SETTINGS = Sheet(
    "settings",
    [
        Col("target_margin", "NUMERIC(5,3)", "Healthy store margin (0.25 = 25%)", "Biên lợi nhuận lành mạnh của cửa hàng (0.25 = 25%)"),
        Col("max_cac", "NUMERIC(8,2)", "Highest acceptable cost per new customer (USD)", "Chi phí tối đa chấp nhận được cho một khách mới (USD)"),
        Col("min_roas", "NUMERIC(8,2)", "Lowest acceptable revenue per USD of marketing", "Doanh thu tối thiểu chấp nhận được trên mỗi USD marketing"),
    ],
    "one row (row 2)",
    "một dòng (dòng 2)",
)

CONTEXT_EN = (
    "You are the Data Analyst of **BrewBox**, a (fictional) coffee brand with a subscription web shop and 8 stores. "
    "The leadership team reviews a KPI pack every month; you build its formulas."
)
CONTEXT_VI = (
    "Bạn là Data Analyst của **BrewBox**, một thương hiệu cà phê (hư cấu) có web shop bán gói thuê bao và 8 cửa hàng. "
    "Ban lãnh đạo xem bộ báo cáo KPI mỗi tháng; bạn xây các công thức cho nó."
)
M_LAYOUT_EN = "One answer row per month, in the order of the `monthly` sheet; `month` is a reference to `monthly!A2`, `monthly!A3`…"
M_LAYOUT_VI = "Mỗi tháng một dòng đáp án, theo thứ tự của sheet `monthly`; `month` là tham chiếu tới `monthly!A2`, `monthly!A3`…"
S_LAYOUT_EN = "One answer row per store, in the order of the `stores` sheet; `store` is a reference to `stores!A2`, `stores!A3`…"
S_LAYOUT_VI = "Mỗi cửa hàng một dòng đáp án, theo thứ tự của sheet `stores`; `store` là tham chiếu tới `stores!A2`, `stores!A3`…"
MONTH = (Col("month", "date", "`month` of the same row of `monthly`", "`month` ở cùng dòng của `monthly`"), "=monthly!A{r}")
STORE = (Col("store", "text", "`store` of the same row of `stores`", "`store` ở cùng dòng của `stores`"), "=stores!A{r}")
PCT = {"format": "percent", "decimals": 2}
MONEY = {"format": "number", "decimals": 2}
DATE_FMT = {"format": "date"}

# --- data ------------------------------------------------------------------------------------------


def monthly(rng: random.Random) -> list[dict[str, object]]:
    rows = []
    active = rng.randint(800, 1500)
    for m in range(1, 13):
        visitors = rng.randint(18000, 42000)
        orders = int(visitors * rng.uniform(0.012, 0.035))
        new = rng.randint(60, 220)
        churned = int(active * rng.uniform(0.03, 0.09))
        rows.append(
            {
                "month": dt.date(2026, m, 1),
                "visitors": visitors,
                "orders": orders,
                "revenue": round(orders * rng.uniform(18, 34), 2),
                "marketing_cost": money(rng, 2500, 9000),
                "new_customers": new,
                "active_start": active,
                "churned": churned,
            }
        )
        active = active + new - churned
    return rows


def stores(rng: random.Random) -> list[dict[str, object]]:
    rows = []
    for name in STORE_NAMES:
        rev = round(rng.uniform(80, 260)) * 1000.0
        rows.append(
            {
                "store": name,
                "region": REGIONS[name],
                "revenue": rev,
                "target": round(rev * rng.uniform(0.85, 1.2) / 100) * 100.0,
                "cost": round(rev * rng.uniform(0.6, 0.85) / 100) * 100.0,
                "last_year_revenue": round(rev * rng.uniform(0.75, 1.15) / 100) * 100.0,
            }
        )
    return rows


def settings(rng: random.Random) -> list[dict[str, object]]:
    return [{"target_margin": rng.choice([0.2, 0.25, 0.3]), "max_cac": float(rng.choice([35, 40, 45])), "min_roas": float(rng.choice([2.5, 3.0, 3.5]))}]


def tables(rng: random.Random) -> dict[str, list[dict[str, object]]]:
    return {"monthly": monthly(rng), "stores": stores(rng), "settings": settings(rng)}


def b_plain(rng: random.Random, idx: int) -> Tables:
    return tables(rng)


def b802(rng: random.Random, idx: int) -> Tables:
    return tables(rng)


def b803(rng: random.Random, idx: int) -> Tables:
    t = tables(rng)
    s = t["stores"]
    if idx == 1:
        a = rng.choice(s)
        a["target"] = a["revenue"]
    if idx == 2:
        a = rng.choice(s)
        k = round(float(a["revenue"]) / 9000)  # type: ignore[arg-type]
        a["revenue"], a["target"] = 9000.0 * k, 10000.0 * k
    return t


def b804(rng: random.Random, idx: int) -> Tables:
    t = tables(rng)
    if idx == 2:
        for r in rng.sample(t["stores"], 2):
            r["last_year_revenue"] = None
    return t


def b805(rng: random.Random, idx: int) -> Tables:
    t = tables(rng)
    s = t["stores"]
    revs = rng.sample(range(80, 260), len(s))
    for r, v in zip(s, revs, strict=True):
        r["revenue"] = v * 1000.0
    if idx == 1:  # the biggest stores at the top of the list (a relative range would shrink below them)
        s.sort(key=lambda r: -float(r["revenue"]))  # type: ignore[arg-type]
    return t


def b806(rng: random.Random, idx: int) -> Tables:
    t = tables(rng)
    s = t["stores"]
    if idx == 0:  # the three first rows are not the three biggest
        s.sort(key=lambda r: float(r["revenue"]))  # type: ignore[arg-type]
        s.insert(0, s.pop())
    return t


def b807(rng: random.Random, idx: int) -> Tables:
    t = tables(rng)
    if idx == 1:  # stores below row 2 under the target: a relative settings!A2 reads 0 there and calls them healthy
        tm = float(t["settings"][0]["target_margin"])  # type: ignore[arg-type]
        for r in rng.sample(t["stores"][1:], 2):
            r["cost"] = round(float(r["revenue"]) * (1 - tm + rng.choice([0.06, 0.08, 0.1])) / 100) * 100.0  # type: ignore[arg-type]
    if idx == 2:
        tm = float(t["settings"][0]["target_margin"])  # type: ignore[arg-type]
        r = rng.choice(t["stores"])
        r["cost"] = round(float(r["revenue"]) * (1 - tm), 2)  # type: ignore[arg-type]
    return t


def b808(rng: random.Random, idx: int) -> Tables:
    return tables(rng)


def b809(rng: random.Random, idx: int) -> Tables:
    t = tables(rng)
    st = t["settings"][0]
    if idx == 2:  # months good on one KPI only
        m1, m2 = rng.sample(t["monthly"], 2)
        m1["marketing_cost"] = round(float(st["max_cac"]) * int(m1["new_customers"]) * 0.8, 2)  # type: ignore[arg-type, call-overload]
        m1["revenue"] = round(float(m1["marketing_cost"]) * (float(st["min_roas"]) - 0.6), 2)  # type: ignore[arg-type]
        m2["marketing_cost"] = round(float(st["max_cac"]) * int(m2["new_customers"]) * 1.3, 2)  # type: ignore[arg-type, call-overload]
        m2["revenue"] = round(float(m2["marketing_cost"]) * (float(st["min_roas"]) + 1.2), 2)  # type: ignore[arg-type]
    return t


def b810(rng: random.Random, idx: int) -> Tables:
    return tables(rng)


# --- references ------------------------------------------------------------------------------------


def mf(f: dict[str, pd.DataFrame]) -> pd.DataFrame:
    return f["monthly"]


def sf(f: dict[str, pd.DataFrame]) -> pd.DataFrame:
    return f["stores"]


def months(f: dict[str, pd.DataFrame]) -> list[int]:
    return [serial(d) for d in mf(f).month]


def blank(v: object) -> bool:
    return v is None or (isinstance(v, float) and pd.isna(v))


def status803(a: float) -> str:
    return "On target" if a >= 1 else "Close" if a >= 0.9 else "Behind"


def ranks(values: list[float]) -> list[int]:
    return [1 + sum(1 for w in values if w > v) for v in values]


# --- problems --------------------------------------------------------------------------------------

M = {"sheets": [MONTHLY], "rows": M_ROWS, "layout_en": M_LAYOUT_EN, "layout_vi": M_LAYOUT_VI}
S = {"sheets": [STORES], "rows": S_ROWS, "layout_en": S_LAYOUT_EN, "layout_vi": S_LAYOUT_VI}
P = []

P.append(
    rowwise(
        **M,
        slug="excel-801-conversion-and-aov",
        title="Conversion Rate and Average Order Value",
        title_vi="Tỷ lệ chuyển đổi và giá trị đơn trung bình",
        difficulty="easy",
        tags=["kpi", "ratios"],
        build=b_plain,
        cols=[
            MONTH,
            (Col("conversion", "number", "orders ÷ visitors, 4 decimals", "orders ÷ visitors, 4 chữ số thập phân"), "=ROUND(monthly!C{r}/monthly!B{r},4)"),
            (Col("aov", "number", "revenue ÷ orders, 2 decimals", "revenue ÷ orders, 2 chữ số thập phân"), "=ROUND(monthly!D{r}/monthly!C{r},2)"),
        ],
        wrong={
            "conversion_reversed": ("Divides visitors by orders -> conversion is the share of visitors who order (orders ÷ visitors)", "Lấy lượt truy cập chia số đơn -> tỷ lệ chuyển đổi là phần khách truy cập có đặt hàng (orders ÷ visitors)", {"B": "=ROUND(monthly!B{r}/monthly!C{r},4)"}),
            "revenue_per_visitor": ("Divides revenue by visitors -> that is revenue per visitor; AOV divides by orders", "Lấy doanh thu chia lượt truy cập -> đó là doanh thu trên mỗi lượt truy cập; AOV chia cho số đơn", {"C": "=ROUND(monthly!D{r}/monthly!B{r},2)"}),
            "rounds_2": ("Rounds the conversion to 2 decimals -> a rate of 2.37% (0.0237) needs 4 decimals", "Làm tròn tỷ lệ chuyển đổi 2 chữ số -> tỷ lệ 2.37% (0.0237) cần 4 chữ số thập phân", {"B": "=ROUND(monthly!C{r}/monthly!B{r},2)"}),
        },
        reference=lambda f: pd.DataFrame(
            {"month": months(f), "conversion": [xround(o / v, 4) for o, v in zip(mf(f).orders, mf(f).visitors, strict=True)], "aov": [xround(r / o, 2) for r, o in zip(mf(f).revenue, mf(f).orders, strict=True)]}
        ),
        round_inputs=lambda f: [(o / v, 4) for o, v in zip(mf(f).orders, mf(f).visitors, strict=True)] + [(o / v, 2) for o, v in zip(mf(f).orders, mf(f).visitors, strict=True)] + [(r / o, 2) for r, o in zip(mf(f).revenue, mf(f).orders, strict=True)],
        formats={"A": DATE_FMT, "B": PCT, "C": MONEY},
        context_en=CONTEXT_EN + " Page one of the pack: the web-shop funnel, month by month.",
        context_vi=CONTEXT_VI + " Trang đầu của báo cáo: phễu web shop theo từng tháng.",
        rules=[
            ("`conversion` = `orders` ÷ `visitors` (share of visitors who order).", "`conversion` = `orders` ÷ `visitors` (phần khách truy cập có đặt hàng).", "conversion_reversed"),
            ("`aov` (average order value) = `revenue` ÷ `orders`, 2 decimals.", "`aov` (giá trị đơn trung bình) = `revenue` ÷ `orders`, 2 chữ số thập phân.", "revenue_per_visitor"),
            ("Round `conversion` to **4 decimals** (it displays as a percentage with 2 decimals).", "Làm tròn `conversion` tới **4 chữ số thập phân** (hiển thị dạng phần trăm 2 chữ số).", "rounds_2"),
        ],
        approach_en=[
            "Write each KPI as 'what ÷ out of what': conversion = orders out of visitors.",
            "`=ROUND(monthly!C2/monthly!B2,4)` and `=ROUND(monthly!D2/monthly!C2,2)`.",
            "Format B as a percentage: 0.0237 displays as 2.37%. Fill A2:C2 down to row 13.",
        ],
        approach_vi=[
            "Viết mỗi KPI theo dạng 'cái gì ÷ trên tổng nào': chuyển đổi = số đơn trên số lượt truy cập.",
            "`=ROUND(monthly!C2/monthly!B2,4)` và `=ROUND(monthly!D2/monthly!C2,2)`.",
            "Định dạng cột B là phần trăm: 0.0237 hiển thị thành 2.37%. Kéo A2:C2 xuống dòng 13.",
        ],
        insight_en="In the best revenue month, was it more visitors, a better conversion, or a bigger AOV? Revenue = visitors × conversion × AOV.",
        insight_vi="Trong tháng doanh thu cao nhất, nguyên nhân là nhiều lượt truy cập hơn, chuyển đổi tốt hơn hay AOV lớn hơn? Doanh thu = lượt truy cập × tỷ lệ chuyển đổi × AOV.",
        required_functions=["ROUND"],
    )
)

# 802: growth from month 2 on
G_ROWS = range(2, 13)
p802 = table(
    sheets=[MONTHLY],
    rows=G_ROWS,
    slug="excel-802-month-over-month-growth",
    title="Month-over-Month Growth",
    title_vi="Tăng trưởng so với tháng trước",
    difficulty="easy",
    tags=["growth", "relative-reference"],
    build=b802,
    cols=[Col("month", "date", "Months 2 to 12 (`monthly!A3`…)", "Tháng 2 tới 12 (`monthly!A3`…)"), Col("mom_growth", "number", "revenue ÷ previous month's revenue − 1, 4 decimals", "revenue ÷ doanh thu tháng trước − 1, 4 chữ số thập phân")],
    solution={**{f"A{r}": f"=monthly!A{r + 1}" for r in G_ROWS}, **{f"B{r}": f"=ROUND(monthly!D{r + 1}/monthly!D{r}-1,4)" for r in G_ROWS}},
    wrong={
        "divides_by_current": ("Divides the change by the current month -> growth is measured against the previous month", "Chia phần thay đổi cho tháng hiện tại -> tăng trưởng được đo so với tháng trước", {f"B{r}": f"=ROUND((monthly!D{r + 1}-monthly!D{r})/monthly!D{r + 1},4)" for r in G_ROWS}),
        "anchored_to_january": ("Anchors the previous month ($D$2) -> every month is compared with January", "Cố định tháng trước ($D$2) -> tháng nào cũng bị so với tháng 1", {f"B{r}": f"=ROUND(monthly!D{r + 1}/monthly!$D$2-1,4)" for r in G_ROWS}),
        "rounds_2": ("Rounds to 2 decimals -> a growth of 3.47% (0.0347) needs 4 decimals", "Làm tròn 2 chữ số -> tăng trưởng 3.47% (0.0347) cần 4 chữ số thập phân", {f"B{r}": f"=ROUND(monthly!D{r + 1}/monthly!D{r}-1,2)" for r in G_ROWS}),
    },
    reference=lambda f: pd.DataFrame({"month": months(f)[1:], "mom_growth": [xround(mf(f).revenue[i] / mf(f).revenue[i - 1] - 1, 4) for i in range(1, 12)]}),
    round_inputs=lambda f: [(mf(f).revenue[i] / mf(f).revenue[i - 1] - 1, 4) for i in range(1, 12)] + [(mf(f).revenue[i] / mf(f).revenue[i - 1] - 1, 2) for i in range(1, 12)],
    formats={"A": DATE_FMT, "B": PCT},
    layout_en="One answer row per month **from February** (January has no previous month): Answer row 2 = `monthly` row 3 (February), and so on.",
    layout_vi="Mỗi tháng một dòng đáp án **từ tháng 2** (tháng 1 không có tháng trước): dòng 2 của Answer = dòng 3 của `monthly` (tháng 2), cứ thế tiếp.",
    order_note_en="February to December.",
    order_note_vi="Tháng 2 tới tháng 12.",
    context_en=CONTEXT_EN + " Is the web shop growing? Compare each month with the one before.",
    context_vi=CONTEXT_VI + " Web shop có đang tăng trưởng không? So mỗi tháng với tháng liền trước.",
    rules=[
        ("Growth = current ÷ **previous** − 1 (the base is the previous month).", "Tăng trưởng = tháng hiện tại ÷ **tháng trước** − 1 (gốc so sánh là tháng trước).", "divides_by_current"),
        ("The previous month is the **row above** (relative reference), not a fixed month.", "Tháng trước là **dòng ngay trên** (tham chiếu tương đối), không phải một tháng cố định.", "anchored_to_january"),
        ("Round to **4 decimals**.", "Làm tròn **4 chữ số thập phân**.", "rounds_2"),
    ],
    approach_en=[
        "Answer row 2 is February: `=monthly!A3` and `=ROUND(monthly!D3/monthly!D2-1,4)`.",
        "Both references are relative, so filled down they become D4/D3, D5/D4…",
        "A negative growth is a decline: −0.05 = −5%.",
    ],
    approach_vi=[
        "Dòng 2 của Answer là tháng 2: `=monthly!A3` và `=ROUND(monthly!D3/monthly!D2-1,4)`.",
        "Cả hai tham chiếu đều tương đối, nên khi kéo xuống chúng thành D4/D3, D5/D4…",
        "Tăng trưởng âm là sụt giảm: −0.05 = −5%.",
    ],
    insight_en="Month-over-month growth is noisy. Would a 3-month moving average tell the leadership team a clearer story?",
    insight_vi="Tăng trưởng theo tháng rất nhiễu. Trung bình trượt 3 tháng có giúp ban lãnh đạo thấy câu chuyện rõ hơn không?",
    required_functions=["ROUND"],
)
P.append(p802)

P.append(
    rowwise(
        **S,
        slug="excel-803-target-attainment",
        title="Target Attainment by Store",
        title_vi="Tỷ lệ hoàn thành chỉ tiêu theo cửa hàng",
        difficulty="easy",
        tags=["kpi", "nested-if", "boundaries"],
        build=b803,
        cols=[
            STORE,
            (Col("attainment", "number", "revenue ÷ target, 4 decimals", "revenue ÷ target, 4 chữ số thập phân"), "=ROUND(stores!C{r}/stores!D{r},4)"),
            (Col("status", "text", '"On target" (>= 100%), "Close" (>= 90%) or "Behind"', '"On target" (>= 100%), "Close" (>= 90%) hoặc "Behind"'), '=IF(B{r}>=1,"On target",IF(B{r}>=0.9,"Close","Behind"))'),
        ],
        wrong={
            "reversed": ("Divides the target by the revenue -> attainment is revenue as a share of the target", "Lấy chỉ tiêu chia doanh thu -> mức hoàn thành là doanh thu tính theo phần trăm chỉ tiêu", {"B": "=ROUND(stores!D{r}/stores!C{r},4)"}),
            "strict_target": ('Uses > 1 -> a store exactly at 100% has reached its target', 'Dùng > 1 -> cửa hàng đạt đúng 100% là đã hoàn thành chỉ tiêu', {"C": '=IF(B{r}>1,"On target",IF(B{r}>=0.9,"Close","Behind"))'}),
            "strict_close": ('Uses > 0.9 -> exactly 90% is "Close"', 'Dùng > 0.9 -> đúng 90% vẫn là "Close"', {"C": '=IF(B{r}>=1,"On target",IF(B{r}>0.9,"Close","Behind"))'}),
        },
        reference=lambda f: (lambda a: pd.DataFrame({"store": sf(f).store, "attainment": a, "status": [status803(x) for x in a]}))([xround(r / t, 4) for r, t in zip(sf(f).revenue, sf(f).target, strict=True)]),
        round_inputs=lambda f: [(r / t, 4) for r, t in zip(sf(f).revenue, sf(f).target, strict=True)],
        formats={"B": PCT},
        context_en=CONTEXT_EN + " Store managers are reviewed on their annual target.",
        context_vi=CONTEXT_VI + " Quản lý cửa hàng được đánh giá theo chỉ tiêu năm.",
        rules=[
            ("`attainment` = `revenue` ÷ `target` (1 = 100%).", "`attainment` = `revenue` ÷ `target` (1 = 100%).", "reversed"),
            ('`"On target"` from **100%** included (`>= 1`).', '`"On target"` từ **100%** trở lên (`>= 1`).', "strict_target"),
            ('`"Close"` from **90%** included (`>= 0.9`), else `"Behind"`.', '`"Close"` từ **90%** trở lên (`>= 0.9`), còn lại `"Behind"`.', "strict_close"),
        ],
        approach_en=[
            "`=ROUND(stores!C2/stores!D2,4)`: 0.9732 = 97.32% of the target.",
            'Status from the highest band down, reusing B2: `=IF(B2>=1,"On target",IF(B2>=0.9,"Close","Behind"))`.',
            "Fill A2:C2 down to row 9.",
        ],
        approach_vi=[
            "`=ROUND(stores!C2/stores!D2,4)`: 0.9732 = 97.32% chỉ tiêu.",
            'Trạng thái từ mức cao nhất xuống, dùng lại B2: `=IF(B2>=1,"On target",IF(B2>=0.9,"Close","Behind"))`.',
            "Kéo A2:C2 xuống dòng 9.",
        ],
        insight_en="Were the targets realistic? Compare attainment with last year's revenue growth of each store.",
        insight_vi="Chỉ tiêu có thực tế không? So mức hoàn thành với tăng trưởng doanh thu so với năm ngoái của từng cửa hàng.",
        required_functions=["IF", "ROUND"],
    )
)

P.append(
    rowwise(
        **S,
        slug="excel-804-year-over-year",
        title="Year-over-Year Variance and Growth",
        title_vi="Chênh lệch và tăng trưởng so với năm trước",
        difficulty="medium",
        tags=["yoy", "iferror"],
        build=b804,
        cols=[
            STORE,
            (Col("variance", "number", "revenue − last_year_revenue (blank last year counts as 0)", "revenue − last_year_revenue (năm ngoái trống tính là 0)"), "=stores!C{r}-stores!F{r}"),
            (Col("yoy", "text", 'revenue ÷ last_year_revenue − 1, 4 decimals; "New" for stores without last year', 'revenue ÷ last_year_revenue − 1, 4 chữ số thập phân; "New" với cửa hàng không có năm ngoái'), '=IFERROR(ROUND(stores!C{r}/stores!F{r}-1,4),"New")'),
        ],
        wrong={
            "variance_reversed": ("Subtracts this year from last year -> a growing store must show a positive variance", "Lấy năm ngoái trừ năm nay -> cửa hàng tăng trưởng phải có chênh lệch dương", {"B": "=stores!F{r}-stores!C{r}"}),
            "wrong_base": ("Divides the change by this year's revenue -> growth is measured against last year", "Chia phần thay đổi cho doanh thu năm nay -> tăng trưởng được đo so với năm ngoái", {"C": '=IFERROR(ROUND((stores!C{r}-stores!F{r})/stores!C{r},4),"New")'}),
            "no_iferror": ('Does not handle new stores -> a blank last year gives #DIV/0! instead of "New"', 'Không xử lý cửa hàng mới -> năm ngoái trống cho #DIV/0! thay vì "New"', {"C": "=ROUND(stores!C{r}/stores!F{r}-1,4)"}),
        },
        reference=lambda f: pd.DataFrame(
            {
                "store": sf(f).store,
                "variance": [r - (0 if blank(ly) else ly) for r, ly in zip(sf(f).revenue, sf(f).last_year_revenue, strict=True)],
                "yoy": ["New" if blank(ly) else xround(r / ly - 1, 4) for r, ly in zip(sf(f).revenue, sf(f).last_year_revenue, strict=True)],
            }
        ),
        round_inputs=lambda f: [(r / ly - 1, 4) for r, ly in zip(sf(f).revenue, sf(f).last_year_revenue, strict=True) if not blank(ly)],
        formats={"B": MONEY},
        context_en=CONTEXT_EN + " The board compares each store with last year. Stores opened this year have no last-year revenue.",
        context_vi=CONTEXT_VI + " Hội đồng quản trị so sánh mỗi cửa hàng với năm ngoái. Cửa hàng mới mở năm nay không có doanh thu năm ngoái.",
        rules=[
            ("`variance` = `revenue` − `last_year_revenue` (positive = growth).", "`variance` = `revenue` − `last_year_revenue` (dương = tăng trưởng).", "variance_reversed"),
            ("`yoy` = `revenue` ÷ `last_year_revenue` − 1: the base is **last year**.", "`yoy` = `revenue` ÷ `last_year_revenue` − 1: gốc so sánh là **năm ngoái**.", "wrong_base"),
            ('A store without last-year revenue shows `"New"` (`IFERROR`).', 'Cửa hàng không có doanh thu năm ngoái hiện `"New"` (`IFERROR`).', "no_iferror"),
        ],
        approach_en=[
            "Variance (absolute) and growth (relative) answer different questions: how much vs how fast.",
            "`=stores!C2-stores!F2` and `=ROUND(stores!C2/stores!F2-1,4)`.",
            'A blank last year makes the division fail: `=IFERROR(ROUND(stores!C2/stores!F2-1,4),"New")`.',
        ],
        approach_vi=[
            "Chênh lệch (tuyệt đối) và tăng trưởng (tương đối) trả lời hai câu hỏi khác nhau: bao nhiêu và nhanh tới đâu.",
            "`=stores!C2-stores!F2` và `=ROUND(stores!C2/stores!F2-1,4)`.",
            'Năm ngoái trống làm phép chia bị lỗi: `=IFERROR(ROUND(stores!C2/stores!F2-1,4),"New")`.',
        ],
        insight_en="Which store has the biggest variance and which the biggest growth? Why are they not the same store?",
        insight_vi="Cửa hàng nào có chênh lệch lớn nhất và cửa hàng nào tăng trưởng nhanh nhất? Vì sao đó không phải cùng một cửa hàng?",
        required_functions=["IFERROR", "ROUND"],
    )
)

P.append(
    rowwise(
        **S,
        slug="excel-805-store-ranking",
        title="Store Ranking",
        title_vi="Xếp hạng cửa hàng",
        difficulty="medium",
        tags=["rank", "absolute-reference"],
        build=b805,
        cols=[
            STORE,
            (Col("rank", "number", "1 = highest revenue", "1 = doanh thu cao nhất"), "=RANK.EQ(stores!C{r},stores!$C$2:$C$9,0)"),
            (Col("league", "text", '"Top 3" for ranks 1-3, else "Others"', '"Top 3" cho hạng 1-3, còn lại "Others"'), '=IF(B{r}<=3,"Top 3","Others")'),
        ],
        wrong={
            "ascending": ("Ranks ascending (order 1) -> rank 1 must be the highest revenue", "Xếp hạng tăng dần (order 1) -> hạng 1 phải là doanh thu cao nhất", {"B": "=RANK.EQ(stores!C{r},stores!$C$2:$C$9,1)"}),
            "range_not_anchored": ("Uses a relative range -> filled down it shrinks to C3:C10, C4:C11… and drops the stores above", "Dùng vùng tương đối -> kéo xuống nó co lại thành C3:C10, C4:C11… và bỏ mất các cửa hàng phía trên", {}),
            "top_two": ('Uses < 3 -> rank 3 is in the top 3', 'Dùng < 3 -> hạng 3 vẫn thuộc top 3', {"C": '=IF(B{r}<3,"Top 3","Others")'}),
        },
        reference=lambda f: (lambda rk: pd.DataFrame({"store": sf(f).store, "rank": rk, "league": ["Top 3" if x <= 3 else "Others" for x in rk]}))(ranks(list(sf(f).revenue))),
        context_en=CONTEXT_EN + " The store league table is shown at the monthly meeting.",
        context_vi=CONTEXT_VI + " Bảng xếp hạng cửa hàng được trình chiếu ở cuộc họp tháng.",
        rules=[
            ("Rank 1 = **highest** revenue: `RANK.EQ(value, range, 0)`.", "Hạng 1 = doanh thu **cao nhất**: `RANK.EQ(giá_trị, vùng, 0)`.", "ascending"),
            ("The ranking range is **absolute** (`stores!$C$2:$C$9`): every store is ranked among all 8.", "Vùng xếp hạng là **tuyệt đối** (`stores!$C$2:$C$9`): mỗi cửa hàng được xếp trong cả 8 cửa hàng.", "range_not_anchored"),
            ('`league` = "Top 3" for ranks **1 to 3**.', '`league` = "Top 3" cho hạng **1 tới 3**.', "top_two"),
        ],
        approach_en=[
            "`RANK.EQ(number, ref, order)`: order 0 (or omitted) ranks the biggest as 1.",
            "`=RANK.EQ(stores!C2,stores!$C$2:$C$9,0)`.",
            'Then `=IF(B2<=3,"Top 3","Others")`; fill down to row 9.',
        ],
        approach_vi=[
            "`RANK.EQ(số, vùng, thứ_tự)`: thứ tự 0 (hoặc bỏ trống) xếp số lớn nhất là hạng 1.",
            "`=RANK.EQ(stores!C2,stores!$C$2:$C$9,0)`.",
            'Rồi `=IF(B2<=3,"Top 3","Others")`; kéo xuống dòng 9.',
        ],
        insight_en="Is ranking by revenue fair to small stores in small cities? Which KPI would you rank them on instead?",
        insight_vi="Xếp hạng theo doanh thu có công bằng với cửa hàng nhỏ ở thành phố nhỏ không? Bạn sẽ xếp hạng theo KPI nào thay thế?",
        required_functions=["RANK.EQ"],
    )
)
P[-1].wrong["range_not_anchored"] = (
    P[-1].wrong["range_not_anchored"][0], P[-1].wrong["range_not_anchored"][1],
    {f"A{r}": f"=stores!A{r}" for r in S_ROWS} | {f"B{r}": f"=RANK.EQ(stores!C{r},stores!C{r}:C{r + 7},0)" for r in S_ROWS} | {f"C{r}": f'=IF(B{r}<=3,"Top 3","Others")' for r in S_ROWS},
)

REV_S = "stores!$C$2:$C$9"
TOP3 = f"LARGE({REV_S},1)+LARGE({REV_S},2)+LARGE({REV_S},3)"
P.append(
    summary(
        sheets=[STORES],
        slug="excel-806-pareto-top-three-share",
        title="Pareto: Share of the Top 3 Stores",
        title_vi="Pareto: tỷ trọng của 3 cửa hàng lớn nhất",
        difficulty="medium",
        tags=["large", "pareto", "concentration"],
        build=b806,
        cols=[
            (Col("top3_revenue", "number", "Revenue of the 3 biggest stores", "Doanh thu của 3 cửa hàng lớn nhất"), "=" + TOP3),
            (Col("total_revenue", "number", "Revenue of all stores", "Doanh thu của mọi cửa hàng"), f"=SUM({REV_S})"),
            (Col("top3_share", "number", "top3_revenue ÷ total_revenue, 4 decimals", "top3_revenue ÷ total_revenue, 4 chữ số thập phân"), "=ROUND(A2/B2,4)"),
        ],
        wrong={
            "first_three_rows": ("Adds the first three rows -> the list is not sorted; use LARGE(…, 1), (…, 2), (…, 3)", "Cộng ba dòng đầu -> danh sách không được sắp xếp; hãy dùng LARGE(…, 1), (…, 2), (…, 3)", {"A": "=SUM(stores!$C$2:$C$4)"}),
            "share_reversed": ("Divides the total by the top 3 -> the share is top 3 ÷ total (below 1)", "Lấy tổng chia cho top 3 -> tỷ trọng là top 3 ÷ tổng (nhỏ hơn 1)", {"C": "=ROUND(B2/A2,4)"}),
            "rounds_2": ("Rounds to 2 decimals -> keep 4 decimals (0.4731 = 47.31%)", "Làm tròn 2 chữ số -> giữ 4 chữ số thập phân (0.4731 = 47.31%)", {"C": "=ROUND(A2/B2,2)"}),
        },
        reference=lambda f: (lambda v: pd.DataFrame([[sum(v[:3]), sum(v), xround(sum(v[:3]) / sum(v), 4)]], columns=["top3_revenue", "total_revenue", "top3_share"]))(sorted(sf(f).revenue, reverse=True)),
        round_inputs=lambda f: (lambda v: [(sum(v[:3]) / sum(v), 4), (sum(v[:3]) / sum(v), 2)])(sorted(sf(f).revenue, reverse=True)),
        formats={"A": MONEY, "B": MONEY, "C": PCT},
        context_en=CONTEXT_EN + " How concentrated is store revenue? The board wants the share of the three biggest stores.",
        context_vi=CONTEXT_VI + " Doanh thu cửa hàng tập trung tới mức nào? Hội đồng muốn biết tỷ trọng của ba cửa hàng lớn nhất.",
        rules=[
            ("`top3_revenue` = the **three largest** revenues (`LARGE(range, k)` for k = 1, 2, 3), wherever they are in the list.", "`top3_revenue` = **ba doanh thu lớn nhất** (`LARGE(vùng, k)` với k = 1, 2, 3), dù chúng nằm ở đâu trong danh sách.", "first_three_rows"),
            ("`top3_share` = `top3_revenue` ÷ `total_revenue`.", "`top3_share` = `top3_revenue` ÷ `total_revenue`.", "share_reversed"),
            ("Round the share to **4 decimals**.", "Làm tròn tỷ trọng tới **4 chữ số thập phân**.", "rounds_2"),
        ],
        approach_en=[
            "`LARGE(range, k)` returns the k-th largest value (`SMALL` the k-th smallest).",
            f"A2: `={TOP3}`; B2: `=SUM({REV_S})`.",
            "C2: `=ROUND(A2/B2,4)`, formatted as a percentage.",
        ],
        approach_vi=[
            "`LARGE(vùng, k)` trả về giá trị lớn thứ k (`SMALL` là nhỏ thứ k).",
            f"A2: `={TOP3}`; B2: `=SUM({REV_S})`.",
            "C2: `=ROUND(A2/B2,4)`, định dạng phần trăm.",
        ],
        insight_en="3 stores out of 8 is 37.5% of the network. If they bring much more than 37.5% of revenue, what does that mean for risk and investment?",
        insight_vi="3 trên 8 cửa hàng là 37.5% hệ thống. Nếu chúng mang về nhiều hơn hẳn 37.5% doanh thu, điều đó có ý nghĩa gì về rủi ro và đầu tư?",
        required_functions=["LARGE"],
    )
)

P.append(
    rowwise(
        **S,
        slug="excel-807-store-margin-health",
        title="Store Margin Health",
        title_vi="Sức khỏe biên lợi nhuận theo cửa hàng",
        difficulty="medium",
        tags=["margin", "absolute-reference"],
        build=b807,
        cols=[
            STORE,
            (Col("margin_pct", "number", "(revenue − cost) ÷ revenue, 4 decimals", "(revenue − cost) ÷ revenue, 4 chữ số thập phân"), "=ROUND((stores!C{r}-stores!E{r})/stores!C{r},4)"),
            (Col("health", "text", '"Healthy" when margin_pct >= target_margin, else "Review"', '"Healthy" khi margin_pct >= target_margin, ngược lại "Review"'), '=IF(B{r}>=settings!$A$2,"Healthy","Review")'),
        ],
        wrong={
            "markup": ("Divides the profit by the cost -> that is the markup; the margin divides by revenue", "Chia lợi nhuận cho chi phí -> đó là markup; biên lợi nhuận chia cho doanh thu", {"B": "=ROUND((stores!C{r}-stores!E{r})/stores!E{r},4)"}),
            "target_not_anchored": ("Writes settings!A2 without $ -> below row 2 the target is an empty cell (0) and every store looks healthy", "Viết settings!A2 không có $ -> dưới dòng 2 mục tiêu là ô trống (0) nên cửa hàng nào cũng trông lành mạnh", {"C": '=IF(B{r}>=settings!A{r},"Healthy","Review")'}),
            "strict": ('Uses > target -> a store exactly at the target margin is healthy', 'Dùng > mục tiêu -> cửa hàng đúng bằng biên mục tiêu vẫn lành mạnh', {"C": '=IF(B{r}>settings!$A$2,"Healthy","Review")'}),
        },
        reference=lambda f: (
            lambda m: pd.DataFrame({"store": sf(f).store, "margin_pct": m, "health": ["Healthy" if x >= f["settings"].iloc[0].target_margin else "Review" for x in m]})
        )([xround((r - c) / r, 4) for r, c in zip(sf(f).revenue, sf(f).cost, strict=True)]),
        round_inputs=lambda f: [((r - c) / r, 4) for r, c in zip(sf(f).revenue, sf(f).cost, strict=True)],
        formats={"B": PCT},
        context_en=CONTEXT_EN + " Finance flags stores whose margin is below the healthy level of `settings!A2`.",
        context_vi=CONTEXT_VI + " Tài chính đánh dấu các cửa hàng có biên lợi nhuận dưới mức lành mạnh ở `settings!A2`.",
        rules=[
            ("`margin_pct` = (`revenue` − `cost`) ÷ **`revenue`**.", "`margin_pct` = (`revenue` − `cost`) ÷ **`revenue`**.", "markup"),
            ("Compare with `settings!$A$2` (absolute).", "So với `settings!$A$2` (tuyệt đối).", "target_not_anchored"),
            ('`"Healthy"` from the target **included** (`>=`).', '`"Healthy"` tính cả mức bằng mục tiêu (`>=`).', "strict"),
        ],
        approach_en=[
            "Margin answers 'how much of each dollar of sales is left'; markup answers 'how much is added on top of cost'. Same profit, different base.",
            "`=ROUND((stores!C2-stores!E2)/stores!C2,4)`.",
            '`=IF(B2>=settings!$A$2,"Healthy","Review")`; fill down.',
        ],
        approach_vi=[
            "Biên lợi nhuận trả lời 'mỗi đồng doanh thu còn lại bao nhiêu'; markup trả lời 'cộng thêm bao nhiêu trên chi phí'. Cùng lợi nhuận, khác gốc.",
            "`=ROUND((stores!C2-stores!E2)/stores!C2,4)`.",
            '`=IF(B2>=settings!$A$2,"Healthy","Review")`; kéo xuống.',
        ],
        insight_en="Do the stores to review share something (region, size)? What would you investigate first: revenue or cost?",
        insight_vi="Các cửa hàng cần xem lại có điểm chung gì (vùng, quy mô)? Bạn sẽ điều tra gì trước: doanh thu hay chi phí?",
        required_functions=["ROUND", "IF"],
    )
)
P[-1].sheets = [STORES, SETTINGS]


def ref808(f: dict[str, pd.DataFrame]) -> pd.DataFrame:
    m = mf(f)
    return pd.DataFrame(
        {
            "month": months(f),
            "churn_rate": [xround(c / a, 4) for c, a in zip(m.churned, m.active_start, strict=True)],
            "net_change": list(m.new_customers - m.churned),
            "customers_end": list(m.active_start + m.new_customers - m.churned),
        }
    )


P.append(
    rowwise(
        **M,
        slug="excel-808-subscriber-churn",
        title="Subscriber Churn and Net Change",
        title_vi="Churn và biến động thuê bao ròng",
        difficulty="medium",
        tags=["churn", "kpi"],
        build=b808,
        cols=[
            MONTH,
            (Col("churn_rate", "number", "churned ÷ active_start, 4 decimals", "churned ÷ active_start, 4 chữ số thập phân"), "=ROUND(monthly!H{r}/monthly!G{r},4)"),
            (Col("net_change", "number", "new_customers − churned", "new_customers − churned"), "=monthly!F{r}-monthly!H{r}"),
            (Col("customers_end", "number", "active_start + new_customers − churned", "active_start + new_customers − churned"), "=monthly!G{r}+monthly!F{r}-monthly!H{r}"),
        ],
        wrong={
            "end_base": ("Divides by the customers at the END of the month -> churn rate is measured on the customers at the start", "Chia cho số thuê bao CUỐI tháng -> tỷ lệ rời bỏ đo trên số thuê bao đầu tháng", {"B": "=ROUND(monthly!H{r}/(monthly!G{r}+monthly!F{r}-monthly!H{r}),4)"}),
            "net_reversed": ("Computes churned − new -> a growing base must show a positive net change", "Tính churned − new -> cơ sở khách tăng phải có biến động dương", {"C": "=monthly!H{r}-monthly!F{r}"}),
            "adds_churn": ("Adds the churned subscribers -> they left, subtract them", "Cộng số thuê bao rời bỏ -> họ đã rời đi, phải trừ", {"D": "=monthly!G{r}+monthly!F{r}+monthly!H{r}"}),
        },
        reference=ref808,
        round_inputs=lambda f: [(c / a, 4) for c, a in zip(mf(f).churned, mf(f).active_start, strict=True)],
        formats={"A": DATE_FMT, "B": PCT},
        context_en=CONTEXT_EN + " The subscription business lives or dies by churn: how many subscribers leave each month.",
        context_vi=CONTEXT_VI + " Mảng thuê bao sống hay chết nhờ tỷ lệ rời bỏ: mỗi tháng có bao nhiêu thuê bao rời đi.",
        rules=[
            ("`churn_rate` = `churned` ÷ `active_start` (the base is the start of the month).", "`churn_rate` = `churned` ÷ `active_start` (gốc là đầu tháng).", "end_base"),
            ("`net_change` = `new_customers` − `churned`.", "`net_change` = `new_customers` − `churned`.", "net_reversed"),
            ("`customers_end` = `active_start` + `new_customers` − `churned`.", "`customers_end` = `active_start` + `new_customers` − `churned`.", "adds_churn"),
        ],
        approach_en=[
            "Churn rate = leavers ÷ the customers who could leave, i.e. those at the start of the month.",
            "`=ROUND(monthly!H2/monthly!G2,4)`, `=monthly!F2-monthly!H2`, `=monthly!G2+monthly!F2-monthly!H2`.",
            "Check: customers_end of one month equals active_start of the next.",
        ],
        approach_vi=[
            "Tỷ lệ rời bỏ = số người rời đi ÷ số khách có thể rời đi, tức là khách ở đầu tháng.",
            "`=ROUND(monthly!H2/monthly!G2,4)`, `=monthly!F2-monthly!H2`, `=monthly!G2+monthly!F2-monthly!H2`.",
            "Kiểm tra: customers_end của tháng này bằng active_start của tháng sau.",
        ],
        insight_en="With the average churn rate, how long does a subscriber stay on average (1 ÷ churn)? What is that worth at the current AOV?",
        insight_vi="Với tỷ lệ rời bỏ trung bình, một thuê bao ở lại trung bình bao lâu (1 ÷ churn)? Giá trị đó là bao nhiêu theo AOV hiện tại?",
        required_functions=["ROUND"],
    )
)

P.append(
    rowwise(
        **M,
        slug="excel-809-cac-and-roas",
        title="CAC, ROAS and the Scale Decision",
        title_vi="CAC, ROAS và quyết định mở rộng",
        difficulty="hard",
        tags=["cac", "roas", "and"],
        build=b809,
        cols=[
            MONTH,
            (Col("cac", "number", "marketing_cost ÷ new_customers, 2 decimals", "marketing_cost ÷ new_customers, 2 chữ số thập phân"), "=ROUND(monthly!E{r}/monthly!F{r},2)"),
            (Col("roas", "number", "revenue ÷ marketing_cost, 2 decimals", "revenue ÷ marketing_cost, 2 chữ số thập phân"), "=ROUND(monthly!D{r}/monthly!E{r},2)"),
            (Col("decision", "text", '"Scale" when CAC <= max_cac AND ROAS >= min_roas, else "Fix"', '"Scale" khi CAC <= max_cac VÀ ROAS >= min_roas, ngược lại "Fix"'), '=IF(AND(B{r}<=settings!$B$2,C{r}>=settings!$C$2),"Scale","Fix")'),
        ],
        wrong={
            "per_order": ("Divides the cost by orders -> CAC is the cost per NEW customer", "Chia chi phí cho số đơn -> CAC là chi phí cho mỗi khách MỚI", {"B": "=ROUND(monthly!E{r}/monthly!C{r},2)"}),
            "roas_reversed": ("Divides the cost by the revenue -> ROAS is revenue earned per USD spent", "Lấy chi phí chia doanh thu -> ROAS là doanh thu thu về trên mỗi USD chi ra", {"C": "=ROUND(monthly!E{r}/monthly!D{r},2)"}),
            "or_instead_of_and": ('Uses OR -> scaling needs BOTH a cheap acquisition and a good return', 'Dùng OR -> mở rộng cần CẢ chi phí thu hút thấp VÀ hiệu quả tốt', {"D": '=IF(OR(B{r}<=settings!$B$2,C{r}>=settings!$C$2),"Scale","Fix")'}),
        },
        reference=lambda f: (
            lambda cac, roas, st: pd.DataFrame({"month": months(f), "cac": cac, "roas": roas, "decision": ["Scale" if c <= st.max_cac and r >= st.min_roas else "Fix" for c, r in zip(cac, roas, strict=True)]})
        )(
            [xround(c / n, 2) for c, n in zip(mf(f).marketing_cost, mf(f).new_customers, strict=True)],
            [xround(r / c, 2) for r, c in zip(mf(f).revenue, mf(f).marketing_cost, strict=True)],
            f["settings"].iloc[0],
        ),
        round_inputs=lambda f: [(c / n, 2) for c, n in zip(mf(f).marketing_cost, mf(f).new_customers, strict=True)] + [(r / c, 2) for r, c in zip(mf(f).revenue, mf(f).marketing_cost, strict=True)],
        formats={"A": DATE_FMT, "B": MONEY, "C": MONEY},
        context_en=CONTEXT_EN + " Marketing asks for a bigger budget. The rule: scale only in months where acquisition is cheap enough **and** the return is high enough.",
        context_vi=CONTEXT_VI + " Marketing xin tăng ngân sách. Quy tắc: chỉ mở rộng ở những tháng chi phí thu hút đủ thấp **và** hiệu quả đủ cao.",
        rules=[
            ("`cac` (customer acquisition cost) = `marketing_cost` ÷ **`new_customers`**.", "`cac` (chi phí thu hút khách) = `marketing_cost` ÷ **`new_customers`**.", "per_order"),
            ("`roas` (return on ad spend) = `revenue` ÷ `marketing_cost`.", "`roas` (doanh thu trên chi phí quảng cáo) = `revenue` ÷ `marketing_cost`.", "roas_reversed"),
            ('`"Scale"` only when **both** `cac` <= `settings!$B$2` **and** `roas` >= `settings!$C$2`.', '`"Scale"` chỉ khi **cả hai**: `cac` <= `settings!$B$2` **và** `roas` >= `settings!$C$2`.', "or_instead_of_and"),
        ],
        approach_en=[
            "`=ROUND(monthly!E2/monthly!F2,2)` and `=ROUND(monthly!D2/monthly!E2,2)`.",
            "Both thresholds live in `settings`, referenced with `$`.",
            '`=IF(AND(B2<=settings!$B$2,C2>=settings!$C$2),"Scale","Fix")`; fill A2:D2 down.',
        ],
        approach_vi=[
            "`=ROUND(monthly!E2/monthly!F2,2)` và `=ROUND(monthly!D2/monthly!E2,2)`.",
            "Cả hai ngưỡng nằm ở `settings`, tham chiếu có `$`.",
            '`=IF(AND(B2<=settings!$B$2,C2>=settings!$C$2),"Scale","Fix")`; kéo A2:D2 xuống.',
        ],
        insight_en="ROAS uses all web revenue, even from old subscribers. Why does that flatter marketing, and what would be a fairer KPI?",
        insight_vi="ROAS dùng toàn bộ doanh thu web, kể cả từ thuê bao cũ. Vì sao điều đó làm marketing trông tốt hơn thực tế, và KPI nào công bằng hơn?",
        required_functions=["AND", "ROUND"],
    )
)
P[-1].sheets = [MONTHLY, SETTINGS]

MREV, MMON = "monthly!$D$2:$D$13", "monthly!$A$2:$A$13"
P.append(
    summary(
        sheets=[MONTHLY],
        slug="excel-810-kpi-summary-line",
        title="One-line KPI Summary (Case Study)",
        title_vi="Dòng tóm tắt KPI (tình huống tổng hợp)",
        difficulty="hard",
        tags=["index", "match", "weighted-average", "kpi"],
        build=b810,
        cols=[
            (Col("total_revenue", "number", "Revenue of the 12 months", "Doanh thu 12 tháng"), f"=SUM({MREV})"),
            (Col("q4_revenue", "number", "Revenue of October-December (rows 11-13)", "Doanh thu tháng 10-12 (dòng 11-13)"), "=SUM(monthly!$D$11:$D$13)"),
            (Col("best_month", "date", "Month with the highest revenue", "Tháng có doanh thu cao nhất"), f"=INDEX({MMON},MATCH(MAX({MREV}),{MREV},0))"),
            (Col("year_conversion", "number", "Total orders ÷ total visitors, 4 decimals", "Tổng số đơn ÷ tổng lượt truy cập, 4 chữ số thập phân"), "=ROUND(SUM(monthly!$C$2:$C$13)/SUM(monthly!$B$2:$B$13),4)"),
        ],
        wrong={
            "first_quarter": ("Adds rows 2-4 -> those are January-March; Q4 is rows 11-13", "Cộng dòng 2-4 -> đó là tháng 1-3; quý 4 là dòng 11-13", {"B": "=SUM(monthly!$D$2:$D$4)"}),
            "max_value": ("Returns MAX(revenue) -> that is the best revenue, not the month it happened", "Trả về MAX(revenue) -> đó là doanh thu cao nhất, không phải tháng xảy ra", {"C": f"=MAX({MREV})"}),
            "average_of_rates": ("Averages the 12 monthly rates -> a quiet month weighs as much as a busy one; divide the yearly totals", "Lấy trung bình 12 tỷ lệ tháng -> tháng vắng nặng ký như tháng đông; phải chia các tổng cả năm", {"D": "=ROUND(AVERAGE(monthly!$C$2:$C$13/monthly!$B$2:$B$13),4)"}),
        },
        reference=lambda f: (
            lambda m: pd.DataFrame(
                [[m.revenue.sum(), m.revenue.iloc[9:12].sum(), serial(m.month.iloc[int(m.revenue.values.argmax())]), xround(m.orders.sum() / m.visitors.sum(), 4)]],
                columns=["total_revenue", "q4_revenue", "best_month", "year_conversion"],
            )
        )(mf(f)),
        round_inputs=lambda f: [(mf(f).orders.sum() / mf(f).visitors.sum(), 4)],
        formats={"A": MONEY, "B": MONEY, "C": DATE_FMT, "D": PCT},
        context_en=CONTEXT_EN + " The CEO's one-line summary of the year: total, last quarter, best month and the year's conversion rate.",
        context_vi=CONTEXT_VI + " Dòng tóm tắt năm cho CEO: tổng doanh thu, quý cuối, tháng tốt nhất và tỷ lệ chuyển đổi của cả năm.",
        rules=[
            ("`q4_revenue` = October to December, rows **11-13**.", "`q4_revenue` = tháng 10 tới tháng 12, dòng **11-13**.", "first_quarter"),
            ("`best_month` = the **month** (column A) of the highest revenue: `INDEX(months, MATCH(MAX(revenue), revenue, 0))`.", "`best_month` = **tháng** (cột A) có doanh thu cao nhất: `INDEX(tháng, MATCH(MAX(doanh_thu), doanh_thu, 0))`.", "max_value"),
            ("`year_conversion` = total orders ÷ total visitors (weighted), not the average of the monthly rates.", "`year_conversion` = tổng số đơn ÷ tổng lượt truy cập (có trọng số), không phải trung bình các tỷ lệ tháng.", "average_of_rates"),
        ],
        approach_en=[
            "Totals: `SUM` of the right rows. Q4 = the last three rows of the year.",
            f"Best month: `MATCH(MAX({MREV}),{MREV},0)` finds the row, `INDEX({MMON}, …)` returns the month (format it as a date).",
            "A yearly rate is the ratio of yearly totals: `=ROUND(SUM(orders)/SUM(visitors),4)`.",
        ],
        approach_vi=[
            "Các tổng: `SUM` đúng các dòng cần. Quý 4 = ba dòng cuối của năm.",
            f"Tháng tốt nhất: `MATCH(MAX({MREV}),{MREV},0)` tìm dòng, `INDEX({MMON}, …)` trả về tháng (định dạng là ngày).",
            "Tỷ lệ cả năm là tỷ số giữa các tổng cả năm: `=ROUND(SUM(orders)/SUM(visitors),4)`.",
        ],
        insight_en="What share of the year's revenue came in Q4? Is the business seasonal, and how should that change next year's targets?",
        insight_vi="Quý 4 chiếm bao nhiêu phần doanh thu năm? Việc kinh doanh có tính mùa vụ không, và điều đó nên thay đổi chỉ tiêu năm sau thế nào?",
        required_functions=["INDEX", "MATCH", "MAX"],
    )
)


if __name__ == "__main__":
    raise SystemExit(main(TOPIC["slug"], TOPIC, P))
