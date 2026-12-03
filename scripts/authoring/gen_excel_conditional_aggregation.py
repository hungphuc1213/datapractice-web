# scripts/authoring/gen_excel_conditional_aggregation.py
# ruff: noqa: E501  (problem texts: long EN/VI strings are kept on one line)
"""Generate the Excel topic `excel-conditional-aggregation` (excel-301..310): Conditional Aggregation.

    python scripts/authoring/gen_excel_conditional_aggregation.py            # write problems/excel-conditional-aggregation/
    python scripts/authoring/gen_excel_conditional_aggregation.py --check    # Univer vs pandas + traps (tools container)

Dataset: PeakForm, an invented sportswear retailer. 30 sales (rows 2-31) of Q1 2026 and one settings row on every
test. Reports have fixed labels in column A (regions, channels, product lines, months).
"""

from __future__ import annotations

import datetime as dt
import random
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from excel_authoring import TOPIC_TITLE, Col, Sheet, Tables, by_label, main, money, serial, summary, table, xround

TOPIC = {
    "slug": "excel-conditional-aggregation",
    "title": "Conditional Aggregation",
    "order": 203,
    "course": "excel",
    "description": "SUMIFS, COUNTIFS, AVERAGEIFS, MAXIFS, MINIFS: totals by segment, date windows, wildcards, cross-tabs with mixed references.",
    "title_vi": "Tổng hợp có điều kiện",
    "description_vi": "SUMIFS, COUNTIFS, AVERAGEIFS, MAXIFS, MINIFS: tổng theo nhóm, khoảng thời gian, ký tự đại diện, bảng chéo với tham chiếu hỗn hợp.",
}
TOPIC_TITLE.update(en=TOPIC["title"], vi=TOPIC["title_vi"])

N = 30
LAST = N + 1
REGIONS = ["North", "South", "East", "West"]
CHANNELS = ["Online", "Store"]
LINES = ["Apparel", "Shoes", "Gear"]
BRANDS = ["NOVA-", "PEAK-", "TRX-", "ZEN-"]
Q1 = dt.date(2026, 1, 1)
MONTHS = [dt.date(2026, 1, 1), dt.date(2026, 2, 1), dt.date(2026, 3, 1)]


def rng_(col: str) -> str:
    """Absolute range of a sales column: rng_("H") -> sales!$H$2:$H$31."""
    return f"sales!${col}$2:${col}${LAST}"


REV, DATE, REG, CH, LINE, SKU, DISC, RET = (rng_(c) for c in "HBCDEFIJ")
KEPT = f'{RET},"No"'

SALES = Sheet(
    "sales",
    [
        Col("sale_id", "INTEGER", "Sale ID", "Mã giao dịch"),
        Col("sale_date", "DATE", "Date of the sale (Q1 2026)", "Ngày bán (quý 1/2026)"),
        Col("region", "TEXT", "North, South, East or West", "North, South, East hoặc West"),
        Col("channel", "TEXT", "Online or Store", "Online hoặc Store"),
        Col("product_line", "TEXT", "Apparel, Shoes or Gear", "Apparel, Shoes hoặc Gear"),
        Col("sku", "TEXT", "Article code: brand prefix + number (e.g. NOVA-1042)", "Mã hàng: tiền tố thương hiệu + số (vd. NOVA-1042)"),
        Col("units", "INTEGER", "Units sold", "Số đơn vị bán"),
        Col("revenue", "NUMERIC(10,2)", "Revenue of the sale (USD)", "Doanh thu của giao dịch (USD)"),
        Col("discount_pct", "NUMERIC(5,3)", "Discount granted (0.1 = 10%; blank = no discount)", "Mức giảm giá (0.1 = 10%; trống = không giảm)"),
        Col("returned", "TEXT", "Yes if the goods came back, else No", "Yes nếu hàng bị trả lại, ngược lại No"),
    ],
    f"{N} sales in rows 2-{LAST} on every test",
    f"{N} giao dịch ở dòng 2-{LAST} trên mọi test",
)
SETTINGS = Sheet(
    "settings",
    [
        Col("start_date", "DATE", "First day of the report window", "Ngày đầu của khoảng báo cáo"),
        Col("end_date", "DATE", "Last day of the report window (included)", "Ngày cuối của khoảng báo cáo (tính cả ngày này)"),
        Col("big_sale_min", "NUMERIC(10,2)", "Revenue from which a sale counts as big (USD)", "Doanh thu từ đó một giao dịch được coi là lớn (USD)"),
        Col("sku_prefix", "TEXT", "Brand prefix to analyse (e.g. NOVA-)", "Tiền tố thương hiệu cần phân tích (vd. NOVA-)"),
    ],
    "one row (row 2): parameters of the report",
    "một dòng (dòng 2): tham số của báo cáo",
)

CONTEXT_EN = (
    "You are the Data Analyst of **PeakForm**, a (fictional) sportswear retailer with stores and a web shop in four regions. "
    "The quarterly sales export sits on the `sales` sheet; returned sales (`returned` = Yes) do not count as revenue."
)
CONTEXT_VI = (
    "Bạn là Data Analyst của **PeakForm**, một chuỗi bán lẻ đồ thể thao (hư cấu) có cửa hàng và web shop ở bốn vùng. "
    "Dữ liệu bán hàng của quý nằm ở sheet `sales`; giao dịch bị trả hàng (`returned` = Yes) không được tính vào doanh thu."
)

# --- data ------------------------------------------------------------------------------------------


def sales(rng: random.Random) -> list[dict[str, object]]:
    first = rng.randrange(10000, 19000)
    days = sorted(rng.randrange(0, 90) for _ in range(N))
    rows = []
    for i, d in enumerate(days):
        units = rng.randint(1, 6)
        rows.append(
            {
                "sale_id": first + i,
                "sale_date": Q1 + dt.timedelta(days=d),
                "region": rng.choice(REGIONS),
                "channel": rng.choice(CHANNELS),
                "product_line": rng.choice(LINES),
                "sku": rng.choice(BRANDS) + str(rng.randrange(1000, 9999)),
                "units": units,
                "revenue": round(units * money(rng, 18, 140), 2),
                "discount_pct": None if rng.random() < 0.55 else rng.choice([0.05, 0.1, 0.15, 0.2]),
                "returned": "Yes" if rng.random() < 0.12 else "No",
            }
        )
    return rows


def settings(rng: random.Random, rows: list[dict[str, object]], prefix: str | None = None) -> list[dict[str, object]]:
    a, b = sorted(rng.sample(range(5, N - 5), 2))
    if b - a < 6:
        b = min(N - 2, a + 8)
    return [
        {
            "start_date": rows[a]["sale_date"],
            "end_date": rows[b]["sale_date"],
            "big_sale_min": float(rng.choice([300, 350, 400])),
            "sku_prefix": prefix or rng.choice(BRANDS),
        }
    ]


def mk(rng: random.Random, prefix: str | None = None) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    rows = sales(rng)
    return rows, settings(rng, rows, prefix)


def returns_everywhere(rng: random.Random, rows: list[dict[str, object]], key: str, values: list[str]) -> None:
    """At least one returned sale for each value of `key` (region, channel…)."""
    for v in values:
        cand = [r for r in rows if r[key] == v and r["returned"] == "No"]
        if cand:
            rng.choice(cand)["returned"] = "Yes"


def set_rows(rng: random.Random, rows: list[dict[str, object]], n: int, **values: object) -> list[dict[str, object]]:
    picked = rng.sample(rows, n)
    for r in picked:
        r.update(values)
    return picked


def b301(rng: random.Random, idx: int) -> Tables:
    s, st = mk(rng)
    returns_everywhere(rng, s, "region", REGIONS)
    if idx == 1:  # big kept sales in the first rows, from regions listed after North
        for r, reg in zip(s[:3], ["South", "East", "West"], strict=True):
            r.update(region=reg, returned="No", revenue=money(rng, 500, 800))
    return {"sales": s, "settings": st}


def b302(rng: random.Random, idx: int) -> Tables:
    s, st = mk(rng)
    returns_everywhere(rng, s, "channel", CHANNELS)
    return {"sales": s, "settings": st}


def b303(rng: random.Random, idx: int) -> Tables:
    s, st = mk(rng)
    start, end = st[0]["start_date"], st[0]["end_date"]
    for r in s:
        if r["sale_date"] in (start, end):
            r["returned"] = "No"
    inside = [r for r in s if start < r["sale_date"] < end]  # type: ignore[operator]
    if idx == 2:
        for r in rng.sample(inside, min(2, len(inside))):
            r["returned"] = "Yes"
    if idx == 0:
        for r in s:
            if r["sale_date"] == end:
                r["revenue"] = money(rng, 300, 600)
    return {"sales": s, "settings": st}


def b304(rng: random.Random, idx: int) -> Tables:
    s, st = mk(rng)
    for line in LINES:
        for reg in REGIONS:
            if not any(r["product_line"] == line and r["region"] == reg for r in s):
                rng.choice(s).update(product_line=line, region=reg)
    returns_everywhere(rng, s, "product_line", LINES)
    return {"sales": s, "settings": st}


def b305(rng: random.Random, idx: int) -> Tables:
    s, st = mk(rng)
    big = st[0]["big_sale_min"]
    if idx == 1:  # the smallest sale of each line is a returned one
        for line in LINES:
            r = rng.choice([x for x in s if x["product_line"] == line] or s)
            r.update(product_line=line, returned="Yes", revenue=money(rng, 5, 12), units=1)
    if idx == 2:
        r = rng.choice([x for x in s if x["returned"] == "No"])
        r["revenue"] = big
    return {"sales": s, "settings": st}


def b306(rng: random.Random, idx: int) -> Tables:
    s, st = mk(rng)
    returns_everywhere(rng, s, "region", REGIONS)
    return {"sales": s, "settings": st}


def b307(rng: random.Random, idx: int) -> Tables:
    prefix = ["NOVA-", "PEAK-", "TRX-"][idx]
    s, st = mk(rng, prefix)
    mine = [r for r in s if str(r["sku"]).startswith(prefix)]
    while len(mine) < 5:
        r = rng.choice([x for x in s if x not in mine])
        r["sku"] = prefix + str(rng.randrange(1000, 9999))
        mine.append(r)
    for r in mine:
        r["returned"] = "No"
    if idx == 2:
        for r in rng.sample(mine, 2):
            r["returned"] = "Yes"
    return {"sales": s, "settings": st}


def b308(rng: random.Random, idx: int) -> Tables:
    s, st = mk(rng)
    set_rows(rng, s, 3, region="North", channel="Online", returned="No")
    set_rows(rng, s, 3, region="East", channel="Online", returned="No")
    set_rows(rng, s, 2, region=rng.choice(["North", "East"]), channel="Store", returned="No")
    if idx == 2:
        set_rows(rng, s, 2, region=rng.choice(["North", "East"]), channel="Online", returned="Yes")
    return {"sales": s, "settings": st}


def b309(rng: random.Random, idx: int) -> Tables:
    s, st = mk(rng)
    for line in LINES:  # every line has discounted and full-price sales
        set_rows(rng, s, 2, product_line=line, discount_pct=rng.choice([0.05, 0.1, 0.15, 0.2]))
        set_rows(rng, s, 2, product_line=line, discount_pct=None)
    if idx == 2:
        empty = rng.choice(LINES)
        for r in s:
            if r["product_line"] == empty:
                r["discount_pct"] = None
    return {"sales": s, "settings": st}


def b310(rng: random.Random, idx: int) -> Tables:
    s, st = mk(rng)
    if idx == 0:  # kept sales on the first day of each month
        for r, m in zip(s[:1] + rng.sample(s[1:], 2), MONTHS, strict=True):
            r.update(sale_date=m, returned="No")
    if idx == 1:  # kept sales on the last day of each month
        for r, d in zip(rng.sample(s, 3), [dt.date(2026, 1, 31), dt.date(2026, 2, 28), dt.date(2026, 3, 31)], strict=True):
            r.update(sale_date=d, returned="No")
    if idx == 2:
        returns_everywhere(rng, s, "region", REGIONS)
    s.sort(key=lambda r: r["sale_date"])  # type: ignore[arg-type, return-value]
    for i, r in enumerate(s):
        r["sale_id"] = int(s[0]["sale_id"]) + i  # type: ignore[call-overload]
    return {"sales": s, "settings": st}


# --- pandas helpers --------------------------------------------------------------------------------


def kept(f: dict[str, pd.DataFrame]) -> pd.DataFrame:
    s = f["sales"]
    return s[s.returned == "No"]


def labels_frame(label: str, labels: list[object], **cols: list[object]) -> pd.DataFrame:
    return pd.DataFrame({label: labels, **cols})


# --- problems --------------------------------------------------------------------------------------

COMMON = {"sheets": [SALES, SETTINGS]}
REGION = Col("region", "text", "Region (already filled in)", "Vùng (đã điền sẵn)")
MONEY = {"format": "number", "decimals": 2}
P = []

# 301 ---
P.append(
    by_label(
        **COMMON,
        slug="excel-301-revenue-by-region",
        title="Revenue by Region",
        title_vi="Doanh thu theo vùng",
        difficulty="easy",
        tags=["sumifs", "absolute-reference"],
        build=b301,
        labels=REGIONS,
        label_col=REGION,
        cols=[(Col("revenue", "number", "Revenue of the region's kept sales (returned = No)", "Doanh thu các giao dịch không bị trả của vùng (returned = No)"), f"=SUMIFS({REV},{REG},$A{{r}},{KEPT})")],
        wrong={
            "sums_units": ("Adds the units column -> revenue is column H", "Cộng cột units -> doanh thu là cột H", {"B": f"=SUMIFS({rng_('G')},{REG},$A{{r}},{KEPT})"}),
            "ranges_not_anchored": ("Uses relative ranges (sales!H2:H31) -> filled down they slide to H3:H32… and miss the first sales", "Dùng vùng tương đối (sales!H2:H31) -> khi kéo xuống chúng trượt thành H3:H32… và bỏ sót các giao dịch đầu", {"B": f'=SUMIFS(sales!H{{r}}:H{{r30}},sales!C{{r}}:C{{r30}},$A{{r}},sales!J{{r}}:J{{r30}},"No")'}),
            "includes_returns": ("Keeps returned sales -> returned goods are not revenue", "Giữ cả giao dịch bị trả -> hàng bị trả lại không phải doanh thu", {"B": f"=SUMIFS({REV},{REG},$A{{r}})"}),
        },
        reference=lambda f: labels_frame("region", REGIONS, revenue=[kept(f)[kept(f).region == g].revenue.sum() for g in REGIONS]),
        formats={"B": MONEY},
        context_en=CONTEXT_EN + " The regional managers want their quarter's revenue.",
        context_vi=CONTEXT_VI + " Các quản lý vùng muốn biết doanh thu quý của vùng mình.",
        rules=[
            ("`revenue` = sum of the `revenue` column (H) for the region of column A: `SUMIFS(sum_range, criteria_range, criteria)`, sum range first.", "`revenue` = tổng cột `revenue` (H) của vùng ở cột A: `SUMIFS(vùng_tổng, vùng_điều_kiện, điều_kiện)`, vùng tổng đứng đầu.", "sums_units"),
            ("Use **absolute** ranges (`sales!$H$2:$H$31`…) and `$A2` so the formula of B2 fills down to B5 unchanged.", "Dùng vùng **tuyệt đối** (`sales!$H$2:$H$31`…) và `$A2` để công thức ở B2 kéo xuống B5 mà không bị lệch.", "ranges_not_anchored"),
            ('Only sales with `returned` = **"No"** count: add a second condition pair.', 'Chỉ tính giao dịch có `returned` = **"No"**: thêm một cặp điều kiện thứ hai.', "includes_returns"),
        ],
        approach_en=[
            f'`SUMIFS` starts with the range to add, then (criteria_range, criteria) pairs: `=SUMIFS({REV},{REG},$A2,{KEPT})`.',
            "The criteria `$A2` is the label already written in column A, so one formula serves every region.",
            "Fill B2 down to B5. The `$` keep the data ranges fixed while `$A2` moves to `$A3`, `$A4`…",
        ],
        approach_vi=[
            f'`SUMIFS` bắt đầu bằng vùng cần cộng, sau đó là các cặp (vùng điều kiện, điều kiện): `=SUMIFS({REV},{REG},$A2,{KEPT})`.',
            "Điều kiện `$A2` là nhãn đã có ở cột A nên một công thức dùng được cho mọi vùng.",
            "Kéo B2 xuống B5. Các dấu `$` giữ vùng dữ liệu cố định còn `$A2` dịch thành `$A3`, `$A4`…",
        ],
        insight_en="Which region leads, and by how much? Would the ranking change if returns were counted?",
        insight_vi="Vùng nào dẫn đầu và hơn bao nhiêu? Thứ hạng có đổi không nếu tính cả hàng bị trả?",
        required_functions=["SUMIFS"],
    )
)
# relative-range wrong solution needs the end row of each answer row
P[-1].wrong["ranges_not_anchored"] = (
    P[-1].wrong["ranges_not_anchored"][0],
    P[-1].wrong["ranges_not_anchored"][1],
    {f"B{r}": f'=SUMIFS(sales!H{r}:H{r + N - 1},sales!C{r}:C{r + N - 1},$A{r},sales!J{r}:J{r + N - 1},"No")' for r in range(2, 6)},
)

# 302 ---
P.append(
    by_label(
        **COMMON,
        slug="excel-302-orders-and-average-by-channel",
        title="Orders and Average Order Value by Channel",
        title_vi="Số đơn và AOV theo kênh",
        difficulty="easy",
        tags=["countifs", "averageifs"],
        build=b302,
        labels=CHANNELS,
        label_col=Col("channel", "text", "Channel (already filled in)", "Kênh (đã điền sẵn)"),
        cols=[
            (Col("orders", "number", "Number of kept sales of the channel", "Số giao dịch không bị trả của kênh"), f"=COUNTIFS({CH},$A{{r}},{KEPT})"),
            (Col("avg_ticket", "number", "Average revenue of those sales, 2 decimals", "Doanh thu trung bình của các giao dịch đó, 2 chữ số thập phân"), f"=ROUND(AVERAGEIFS({REV},{CH},$A{{r}},{KEPT}),2)"),
        ],
        wrong={
            "count_includes_returns": ("Counts returned sales too -> only kept sales are orders", "Đếm cả giao dịch bị trả -> chỉ giao dịch được giữ mới là đơn hàng", {"B": f"=COUNTIF({CH},$A{{r}})"}),
            "overall_average": ("Averages every sale of the sheet -> the average must be per channel (AVERAGEIFS)", "Lấy trung bình toàn bộ sheet -> trung bình phải theo từng kênh (AVERAGEIFS)", {"C": f"=ROUND(AVERAGE({REV}),2)"}),
            "no_round": ("Does not round -> the average ticket is shown to the cent", "Không làm tròn -> giá trị trung bình hiển thị tới cent", {"C": f"=AVERAGEIFS({REV},{CH},$A{{r}},{KEPT})"}),
        },
        reference=lambda f: labels_frame(
            "channel", CHANNELS,
            orders=[int((kept(f).channel == c).sum()) for c in CHANNELS],
            avg_ticket=[xround(kept(f)[kept(f).channel == c].revenue.mean(), 2) for c in CHANNELS],
        ),
        round_inputs=lambda f: [(kept(f)[kept(f).channel == c].revenue.mean(), 2) for c in CHANNELS],
        formats={"C": MONEY},
        context_en=CONTEXT_EN + " Is the web shop bringing many small orders or fewer big ones?",
        context_vi=CONTEXT_VI + " Web shop mang về nhiều đơn nhỏ hay ít đơn lớn?",
        rules=[
            ('`orders` = number of sales of the channel with `returned` = "No" (`COUNTIFS` with two conditions).', '`orders` = số giao dịch của kênh có `returned` = "No" (`COUNTIFS` với hai điều kiện).', "count_includes_returns"),
            ("`avg_ticket` = average `revenue` of the **same** sales (channel + kept): `AVERAGEIFS`.", "`avg_ticket` = `revenue` trung bình của **chính** các giao dịch đó (kênh + không bị trả): `AVERAGEIFS`.", "overall_average"),
            ("Round `avg_ticket` to **2 decimals**.", "Làm tròn `avg_ticket` tới **2 chữ số thập phân**.", "no_round"),
        ],
        approach_en=[
            f'`COUNTIFS(range1, criteria1, range2, criteria2)` counts rows meeting every condition: `=COUNTIFS({CH},$A2,{KEPT})`.',
            f"`AVERAGEIFS` has the same shape as `SUMIFS` (average range first): `=ROUND(AVERAGEIFS({REV},{CH},$A2,{KEPT}),2)`.",
            "Fill B2:C2 down to row 3.",
        ],
        approach_vi=[
            f'`COUNTIFS(vùng1, đk1, vùng2, đk2)` đếm các dòng thỏa mọi điều kiện: `=COUNTIFS({CH},$A2,{KEPT})`.',
            f"`AVERAGEIFS` có cùng dạng với `SUMIFS` (vùng lấy trung bình đứng đầu): `=ROUND(AVERAGEIFS({REV},{CH},$A2,{KEPT}),2)`.",
            "Kéo B2:C2 xuống dòng 3.",
        ],
        insight_en="Which channel has the higher average ticket? Does it also have more orders, or is it a trade-off?",
        insight_vi="Kênh nào có giá trị đơn trung bình cao hơn? Kênh đó có nhiều đơn hơn không, hay phải đánh đổi?",
        required_functions=["COUNTIFS", "AVERAGEIFS"],
    )
)

# 303 ---
P.append(
    summary(
        **COMMON,
        slug="excel-303-revenue-in-a-date-window",
        title="Revenue in a Date Window",
        title_vi="Doanh thu trong một khoảng ngày",
        difficulty="medium",
        tags=["sumifs", "dates", "criteria-concatenation"],
        build=b303,
        cols=[
            (Col("window_revenue", "number", "Revenue of kept sales from start_date to end_date (both included)", "Doanh thu giao dịch không bị trả từ start_date tới end_date (tính cả hai đầu)"), f'=SUMIFS({REV},{DATE},">="&settings!$A$2,{DATE},"<="&settings!$B$2,{KEPT})'),
            (Col("window_orders", "number", "Number of those sales", "Số giao dịch đó"), f'=COUNTIFS({DATE},">="&settings!$A$2,{DATE},"<="&settings!$B$2,{KEPT})'),
        ],
        wrong={
            "end_excluded": ('Uses "<"&end_date -> sales made on the last day of the window are left out', 'Dùng "<"&end_date -> giao dịch vào ngày cuối của khoảng bị bỏ sót', {"A": f'=SUMIFS({REV},{DATE},">="&settings!$A$2,{DATE},"<"&settings!$B$2,{KEPT})', "B": f'=COUNTIFS({DATE},">="&settings!$A$2,{DATE},"<"&settings!$B$2,{KEPT})'}),
            "start_excluded": ('Uses ">"&start_date -> sales made on the first day of the window are left out', 'Dùng ">"&start_date -> giao dịch vào ngày đầu của khoảng bị bỏ sót', {"A": f'=SUMIFS({REV},{DATE},">"&settings!$A$2,{DATE},"<="&settings!$B$2,{KEPT})', "B": f'=COUNTIFS({DATE},">"&settings!$A$2,{DATE},"<="&settings!$B$2,{KEPT})'}),
            "includes_returns": ("Keeps returned sales -> returned goods are not revenue", "Giữ cả giao dịch bị trả -> hàng bị trả lại không phải doanh thu", {"A": f'=SUMIFS({REV},{DATE},">="&settings!$A$2,{DATE},"<="&settings!$B$2)', "B": f'=COUNTIFS({DATE},">="&settings!$A$2,{DATE},"<="&settings!$B$2)'}),
        },
        reference=lambda f: (
            lambda k, s: pd.DataFrame(
                [[k[(k.sale_date >= s.start_date) & (k.sale_date <= s.end_date)].revenue.sum(), int(((k.sale_date >= s.start_date) & (k.sale_date <= s.end_date)).sum())]],
                columns=["window_revenue", "window_orders"],
            )
        )(kept(f), f["settings"].iloc[0]),
        formats={"A": MONEY},
        context_en=CONTEXT_EN + " Marketing ran a campaign between `start_date` and `end_date` and wants the sales of that window.",
        context_vi=CONTEXT_VI + " Marketing chạy một chiến dịch từ `start_date` tới `end_date` và muốn biết doanh số trong khoảng đó.",
        rules=[
            ('The window **includes** `end_date`: `"<="&settings!$B$2`.', 'Khoảng thời gian **bao gồm** `end_date`: `"<="&settings!$B$2`.', "end_excluded"),
            ('The window **includes** `start_date`: `">="&settings!$A$2` (the operator is text joined to the date with `&`).', 'Khoảng thời gian **bao gồm** `start_date`: `">="&settings!$A$2` (toán tử là chữ, nối với ngày bằng `&`).', "start_excluded"),
            ('Only kept sales (`returned` = "No") count, in both cells.', 'Chỉ tính giao dịch không bị trả (`returned` = "No"), ở cả hai ô.', "includes_returns"),
        ],
        approach_en=[
            'A criteria with an operator is text: `">="&settings!$A$2` builds `">=46030"` from the date in the cell.',
            f'Use the date column twice, once per bound: `=SUMIFS({REV},{DATE},">="&settings!$A$2,{DATE},"<="&settings!$B$2,{KEPT})`.',
            "`COUNTIFS` takes the same pairs without the sum range.",
        ],
        approach_vi=[
            'Điều kiện có toán tử là chuỗi chữ: `">="&settings!$A$2` tạo ra `">=46030"` từ ngày trong ô.',
            f'Dùng cột ngày hai lần, mỗi lần cho một đầu mút: `=SUMIFS({REV},{DATE},">="&settings!$A$2,{DATE},"<="&settings!$B$2,{KEPT})`.',
            "`COUNTIFS` nhận đúng các cặp đó, không có vùng tổng.",
        ],
        insight_en="Compare the daily revenue of the campaign window with the rest of the quarter. Was the campaign worth it?",
        insight_vi="So doanh thu mỗi ngày trong thời gian chiến dịch với phần còn lại của quý. Chiến dịch có đáng không?",
        required_functions=["SUMIFS", "COUNTIFS"],
    )
)

# 304 --- cross-tab region x product line with mixed references
XT_COLS = [REGION] + [Col(line, "number", f"Revenue of {line} (kept sales)", f"Doanh thu {line} (không bị trả)") for line in LINES]
XT_ROWS = range(2, 6)


def xt(region_ref: str, line_ref: str, kept_only: bool = True) -> str:
    tail = f",{KEPT}" if kept_only else ""
    return f"=SUMIFS({REV},{REG},{region_ref},{LINE},{line_ref}{tail})"


XT_SOL = {f"{c}{r}": xt(f"$A{r}", f"{c}$1") for r in XT_ROWS for c in "BCD"}
XT_TPL_CELLS = {f"A{r}": reg for r, reg in zip(XT_ROWS, REGIONS, strict=True)}
p304 = table(
    **COMMON,
    slug="excel-304-region-by-product-crosstab",
    title="Region × Product Line Cross-tab",
    title_vi="Bảng chéo vùng × dòng sản phẩm",
    difficulty="medium",
    tags=["sumifs", "mixed-reference", "crosstab"],
    build=b304,
    rows=XT_ROWS,
    cols=XT_COLS,
    solution=XT_SOL,
    wrong={
        "region_col_moves": ("Writes A2 instead of $A2 -> filled to the right the region criteria becomes B2, C2 (numbers)", "Viết A2 thay vì $A2 -> khi kéo sang phải điều kiện vùng thành B2, C2 (là số)", {f"{c}{r}": xt(f"{chr(ord(c) - 1)}{r}", f"{c}$1") for r in XT_ROWS for c in "BCD"}),
        "line_row_moves": ("Writes B1 instead of B$1 -> filled down the product-line criteria becomes B2, B3 (numbers)", "Viết B1 thay vì B$1 -> khi kéo xuống điều kiện dòng sản phẩm thành B2, B3 (là số)", {f"{c}{r}": xt(f"$A{r}", f"{c}{r - 1}") for r in XT_ROWS for c in "BCD"}),
        "includes_returns": ("Keeps returned sales -> returned goods are not revenue", "Giữ cả giao dịch bị trả -> hàng bị trả lại không phải doanh thu", {f"{c}{r}": xt(f"$A{r}", f"{c}$1", False) for r in XT_ROWS for c in "BCD"}),
    },
    reference=lambda f: pd.DataFrame(
        {"region": REGIONS, **{line: [kept(f)[(kept(f).region == g) & (kept(f).product_line == line)].revenue.sum() for g in REGIONS] for line in LINES}}
    ),
    formats={c: MONEY for c in "BCD"},
    context_en=CONTEXT_EN + " The buying team wants one table: regions down, product lines across.",
    context_vi=CONTEXT_VI + " Bộ phận mua hàng muốn một bảng: vùng theo dòng, dòng sản phẩm theo cột.",
    layout_en="Column A (regions) and row 1 (product lines) are filled in: write **one** formula in B2 and fill it right and down to D5.",
    layout_vi="Cột A (vùng) và dòng 1 (dòng sản phẩm) đã điền sẵn: viết **một** công thức ở B2 rồi kéo sang phải và xuống tới D5.",
    order_note_en="One row per region of column A (already filled in).",
    order_note_vi="Mỗi vùng ở cột A một dòng (đã điền sẵn).",
    rules=[
        ("The region criteria is `$A2`: the **column** is fixed so it still points to column A when filled right.", "Điều kiện vùng là `$A2`: **cột** được cố định để vẫn trỏ về cột A khi kéo sang phải.", "region_col_moves"),
        ("The product-line criteria is `B$1`: the **row** is fixed so it still points to the labels of row 1 when filled down.", "Điều kiện dòng sản phẩm là `B$1`: **dòng** được cố định để vẫn trỏ về nhãn ở dòng 1 khi kéo xuống.", "line_row_moves"),
        ('Only kept sales (`returned` = "No") count.', 'Chỉ tính giao dịch không bị trả (`returned` = "No").', "includes_returns"),
    ],
    approach_en=[
        "A cross-tab needs two moving labels: the region (left, column A) and the product line (top, row 1).",
        f'`$A2` fixes the column, `B$1` fixes the row: `=SUMIFS({REV},{REG},$A2,{LINE},B$1,{KEPT})`.',
        "Fill B2 right to D2, then B2:D2 down to row 5. Click C4 to check: it should read `$A4` and `C$1`.",
    ],
    approach_vi=[
        "Bảng chéo cần hai nhãn di chuyển: vùng (bên trái, cột A) và dòng sản phẩm (phía trên, dòng 1).",
        f'`$A2` cố định cột, `B$1` cố định dòng: `=SUMIFS({REV},{REG},$A2,{LINE},B$1,{KEPT})`.',
        "Kéo B2 sang phải tới D2, rồi kéo B2:D2 xuống dòng 5. Bấm vào C4 để kiểm tra: phải thấy `$A4` và `C$1`.",
    ],
    insight_en="Which region × line cell is the largest? Is any line weak in only one region (a local problem) or everywhere?",
    insight_vi="Ô vùng × dòng sản phẩm nào lớn nhất? Có dòng sản phẩm nào yếu chỉ ở một vùng (vấn đề cục bộ) hay yếu ở mọi nơi?",
    required_functions=["SUMIFS"],
)
p304.template["cells"].update(XT_TPL_CELLS)
p304.template["editable"] = ["B2:D5"]
P.append(p304)

# 305 ---
P.append(
    by_label(
        **COMMON,
        slug="excel-305-biggest-and-smallest-sales",
        title="Biggest and Smallest Sales per Line",
        title_vi="Giao dịch lớn nhất và nhỏ nhất theo dòng sản phẩm",
        difficulty="medium",
        tags=["maxifs", "minifs", "countifs"],
        build=b305,
        labels=LINES,
        label_col=Col("product_line", "text", "Product line (already filled in)", "Dòng sản phẩm (đã điền sẵn)"),
        cols=[
            (Col("max_sale", "number", "Largest kept sale of the line", "Giao dịch không bị trả lớn nhất của dòng"), f"=MAXIFS({REV},{LINE},$A{{r}},{KEPT})"),
            (Col("min_sale", "number", "Smallest kept sale of the line", "Giao dịch không bị trả nhỏ nhất của dòng"), f"=MINIFS({REV},{LINE},$A{{r}},{KEPT})"),
            (Col("big_sales", "number", "Number of kept sales of the line with revenue >= big_sale_min", "Số giao dịch không bị trả của dòng có doanh thu >= big_sale_min"), f'=COUNTIFS({LINE},$A{{r}},{REV},">="&settings!$C$2,{KEPT})'),
        ],
        wrong={
            "max_overall": ("Uses MAX over the whole sheet -> the maximum must be per product line (MAXIFS)", "Dùng MAX cho cả sheet -> giá trị lớn nhất phải theo từng dòng sản phẩm (MAXIFS)", {"B": f"=MAX({REV})"}),
            "min_includes_returns": ("Does not exclude returns in MINIFS -> a small returned sale becomes the minimum", "Không loại hàng trả trong MINIFS -> một giao dịch nhỏ bị trả trở thành giá trị nhỏ nhất", {"C": f"=MINIFS({REV},{LINE},$A{{r}})"}),
            "big_strict": ('Uses ">"&big_sale_min -> a sale exactly at the threshold is a big sale', 'Dùng ">"&big_sale_min -> giao dịch đúng bằng ngưỡng cũng là giao dịch lớn', {"D": f'=COUNTIFS({LINE},$A{{r}},{REV},">"&settings!$C$2,{KEPT})'}),
        },
        reference=lambda f: labels_frame(
            "product_line", LINES,
            max_sale=[kept(f)[kept(f).product_line == x].revenue.max() for x in LINES],
            min_sale=[kept(f)[kept(f).product_line == x].revenue.min() for x in LINES],
            big_sales=[int(((kept(f).product_line == x) & (kept(f).revenue >= f["settings"].iloc[0].big_sale_min)).sum()) for x in LINES],
        ),
        formats={"B": MONEY, "C": MONEY},
        context_en=CONTEXT_EN + " The finance team checks the spread of sale sizes per product line.",
        context_vi=CONTEXT_VI + " Bộ phận tài chính kiểm tra độ chênh của quy mô giao dịch theo từng dòng sản phẩm.",
        rules=[
            ("`max_sale` = largest kept revenue **of the line** (`MAXIFS`), not of the whole sheet.", "`max_sale` = doanh thu lớn nhất **của dòng sản phẩm** (`MAXIFS`), không phải của cả sheet.", "max_overall"),
            ('`min_sale` = smallest revenue among **kept** sales of the line (`MINIFS` with `returned` = "No").', '`min_sale` = doanh thu nhỏ nhất trong các giao dịch **không bị trả** của dòng (`MINIFS` với `returned` = "No").', "min_includes_returns"),
            ('`big_sales` counts kept sales of the line with `revenue` **>=** `settings!$C$2`.', '`big_sales` đếm giao dịch không bị trả của dòng có `revenue` **>=** `settings!$C$2`.', "big_strict"),
        ],
        approach_en=[
            f"`MAXIFS` and `MINIFS` work like `SUMIFS`: `=MAXIFS({REV},{LINE},$A2,{KEPT})`.",
            f'A number condition on the revenue itself: `{REV},">="&settings!$C$2` inside `COUNTIFS`.',
            "Fill B2:D2 down to row 4.",
        ],
        approach_vi=[
            f"`MAXIFS` và `MINIFS` dùng giống `SUMIFS`: `=MAXIFS({REV},{LINE},$A2,{KEPT})`.",
            f'Điều kiện số trên chính cột doanh thu: `{REV},">="&settings!$C$2` bên trong `COUNTIFS`.',
            "Kéo B2:D2 xuống dòng 4.",
        ],
        insight_en="Which line depends most on a few big sales? What happens to its quarter if one big customer leaves?",
        insight_vi="Dòng sản phẩm nào phụ thuộc nhiều nhất vào vài giao dịch lớn? Chuyện gì xảy ra nếu một khách lớn bỏ đi?",
        required_functions=["MAXIFS", "MINIFS", "COUNTIFS"],
    )
)

# 306 ---
P.append(
    by_label(
        **COMMON,
        slug="excel-306-revenue-share-by-region",
        title="Revenue Share by Region",
        title_vi="Tỷ trọng doanh thu theo vùng",
        difficulty="medium",
        tags=["sumifs", "share-of-total"],
        build=b306,
        labels=REGIONS,
        label_col=REGION,
        cols=[(Col("share", "number", "Kept revenue of the region ÷ total kept revenue, 4 decimals", "Doanh thu không bị trả của vùng ÷ tổng doanh thu không bị trả, 4 chữ số thập phân"), f"=ROUND(SUMIFS({REV},{REG},$A{{r}},{KEPT})/SUMIFS({REV},{KEPT}),4)")],
        wrong={
            "denominator_all": ("Divides by the revenue of every sale -> the total must also exclude returns, otherwise the shares do not add up to 1", "Chia cho doanh thu của mọi giao dịch -> tổng cũng phải loại hàng trả, nếu không các tỷ trọng cộng lại không bằng 1", {"B": f"=ROUND(SUMIFS({REV},{REG},$A{{r}},{KEPT})/SUM({REV}),4)"}),
            "numerator_includes_returns": ("Keeps returns in the region's revenue -> numerator and denominator must use the same sales", "Giữ hàng trả trong doanh thu của vùng -> tử số và mẫu số phải dùng cùng một tập giao dịch", {"B": f"=ROUND(SUMIFS({REV},{REG},$A{{r}})/SUMIFS({REV},{KEPT}),4)"}),
            "rounds_2": ("Rounds to 2 decimals -> the share is kept to 4 decimals (0.1234 = 12.34%)", "Làm tròn 2 chữ số -> tỷ trọng giữ 4 chữ số thập phân (0.1234 = 12.34%)", {"B": f"=ROUND(SUMIFS({REV},{REG},$A{{r}},{KEPT})/SUMIFS({REV},{KEPT}),2)"}),
        },
        reference=lambda f: labels_frame("region", REGIONS, share=[xround(kept(f)[kept(f).region == g].revenue.sum() / kept(f).revenue.sum(), 4) for g in REGIONS]),
        round_inputs=lambda f: [(kept(f)[kept(f).region == g].revenue.sum() / kept(f).revenue.sum(), 4) for g in REGIONS]
        + [(kept(f)[kept(f).region == g].revenue.sum() / kept(f).revenue.sum(), 2) for g in REGIONS],
        formats={"B": {"format": "percent", "decimals": 2}},
        context_en=CONTEXT_EN + " The board wants each region's share of the quarter's revenue.",
        context_vi=CONTEXT_VI + " Ban giám đốc muốn biết tỷ trọng doanh thu quý của từng vùng.",
        rules=[
            ("Divide by the **total kept revenue** (`SUMIFS` over `returned` = \"No\"), so the four shares add up to 1.", "Chia cho **tổng doanh thu không bị trả** (`SUMIFS` với `returned` = \"No\"), để bốn tỷ trọng cộng lại bằng 1.", "denominator_all"),
            ("The region's revenue (numerator) also counts kept sales only.", "Doanh thu của vùng (tử số) cũng chỉ tính giao dịch không bị trả.", "numerator_includes_returns"),
            ("Round the share to **4 decimals** (it displays as a percentage with 2 decimals).", "Làm tròn tỷ trọng tới **4 chữ số thập phân** (hiển thị dạng phần trăm 2 chữ số).", "rounds_2"),
        ],
        approach_en=[
            f"Numerator: the region's kept revenue, as in the revenue-by-region problem: `SUMIFS({REV},{REG},$A2,{KEPT})`.",
            f'Denominator: the same without the region condition: `SUMIFS({REV},{KEPT})`. It has no relative reference, so it is identical on every row.',
            "`=ROUND(numerator/denominator,4)`, filled down to B5; check that the shares add up to 1.",
        ],
        approach_vi=[
            f"Tử số: doanh thu không bị trả của vùng, như bài doanh thu theo vùng: `SUMIFS({REV},{REG},$A2,{KEPT})`.",
            f'Mẫu số: như trên nhưng bỏ điều kiện vùng: `SUMIFS({REV},{KEPT})`. Nó không có tham chiếu tương đối nên giống nhau ở mọi dòng.',
            "`=ROUND(tử/mẫu,4)`, kéo xuống B5; kiểm tra tổng các tỷ trọng bằng 1.",
        ],
        insight_en="Is the revenue concentrated in one region? What risk does that create?",
        insight_vi="Doanh thu có tập trung vào một vùng không? Điều đó tạo ra rủi ro gì?",
        required_functions=["SUMIFS", "ROUND"],
    )
)

# 307 ---
P.append(
    summary(
        **COMMON,
        slug="excel-307-brand-sales-with-wildcards",
        title="Brand Sales with Wildcards",
        title_vi="Doanh số thương hiệu với ký tự đại diện",
        difficulty="medium",
        tags=["sumifs", "wildcards"],
        build=b307,
        cols=[
            (Col("brand_revenue", "number", "Kept revenue of SKUs starting with sku_prefix", "Doanh thu không bị trả của các SKU bắt đầu bằng sku_prefix"), f'=SUMIFS({REV},{SKU},settings!$D$2&"*",{KEPT})'),
            (Col("brand_orders", "number", "Number of those sales", "Số giao dịch đó"), f'=COUNTIFS({SKU},settings!$D$2&"*",{KEPT})'),
        ],
        wrong={
            "exact_match": ("Compares the SKU with the prefix exactly -> no SKU equals NOVA-, add the wildcard *", "So khớp SKU với tiền tố một cách chính xác -> không SKU nào bằng đúng NOVA-, cần thêm ký tự đại diện *", {"A": f"=SUMIFS({REV},{SKU},settings!$D$2,{KEPT})", "B": f"=COUNTIFS({SKU},settings!$D$2,{KEPT})"}),
            "typed_prefix": ('Types "NOVA-*" -> the brand to analyse is the one in settings!D2 and changes from one test to another', 'Gõ tay "NOVA-*" -> thương hiệu cần phân tích nằm ở settings!D2 và thay đổi giữa các test', {"A": f'=SUMIFS({REV},{SKU},"NOVA-*",{KEPT})', "B": f'=COUNTIFS({SKU},"NOVA-*",{KEPT})'}),
            "includes_returns": ("Keeps returned sales -> returned goods are not revenue", "Giữ cả giao dịch bị trả -> hàng bị trả lại không phải doanh thu", {"A": f'=SUMIFS({REV},{SKU},settings!$D$2&"*")', "B": f'=COUNTIFS({SKU},settings!$D$2&"*")'}),
        },
        reference=lambda f: (
            lambda k, p: pd.DataFrame([[k[k.sku.str.startswith(p)].revenue.sum(), int(k.sku.str.startswith(p).sum())]], columns=["brand_revenue", "brand_orders"])
        )(kept(f), f["settings"].iloc[0].sku_prefix),
        formats={"A": MONEY},
        context_en=CONTEXT_EN + " A brand representative visits tomorrow: the SKU starts with the brand prefix, written in `settings!D2`.",
        context_vi=CONTEXT_VI + " Ngày mai đại diện một thương hiệu tới làm việc: SKU bắt đầu bằng tiền tố của thương hiệu, ghi ở `settings!D2`.",
        rules=[
            ('"Starts with" needs a **wildcard**: the criteria is the prefix followed by `*` (any characters).', '"Bắt đầu bằng" cần **ký tự đại diện**: điều kiện là tiền tố theo sau bởi `*` (ký tự bất kỳ).', "exact_match"),
            ('Build the criteria from the cell: `settings!$D$2&"*"` (do not type the brand: it changes between tests).', 'Tạo điều kiện từ ô: `settings!$D$2&"*"` (không gõ tay thương hiệu: nó thay đổi giữa các test).', "typed_prefix"),
            ('Only kept sales (`returned` = "No") count.', 'Chỉ tính giao dịch không bị trả (`returned` = "No").', "includes_returns"),
        ],
        approach_en=[
            'In SUMIFS/COUNTIFS criteria, `*` means "any characters" and `?` means "one character": `"NOVA-*"` matches NOVA-1042.',
            f'Join the wildcard to the cell: `=SUMIFS({REV},{SKU},settings!$D$2&"*",{KEPT})`.',
            "Same criteria in `COUNTIFS` for the number of sales.",
        ],
        approach_vi=[
            'Trong điều kiện của SUMIFS/COUNTIFS, `*` nghĩa là "ký tự bất kỳ" và `?` là "một ký tự": `"NOVA-*"` khớp NOVA-1042.',
            f'Nối ký tự đại diện vào ô: `=SUMIFS({REV},{SKU},settings!$D$2&"*",{KEPT})`.',
            "Dùng cùng điều kiện trong `COUNTIFS` để đếm số giao dịch.",
        ],
        insight_en="What share of the quarter's revenue does this brand bring? Is that enough to negotiate better buying prices?",
        insight_vi="Thương hiệu này mang về bao nhiêu phần trăm doanh thu quý? Như vậy có đủ để đàm phán giá nhập tốt hơn không?",
        required_functions=["SUMIFS", "COUNTIFS"],
    )
)

# 308 ---
COAST = ("North", "East")


def coast(fn: str, tail: str, channel: bool = True, kept_only: bool = True) -> str:
    parts = []
    for reg in COAST:
        crit = f'{REG},"{reg}"' + (f',{CH},"Online"' if channel else "") + (f",{KEPT}" if kept_only else "")
        parts.append(f"{fn}({tail}{crit})")
    return "=" + "+".join(parts)


P.append(
    summary(
        **COMMON,
        slug="excel-308-coastal-online-sales",
        title="Coastal Online Sales (OR Conditions)",
        title_vi="Doanh số online vùng ven biển (điều kiện HOẶC)",
        difficulty="hard",
        tags=["sumifs", "or-conditions"],
        build=b308,
        cols=[
            (Col("coastal_online_revenue", "number", "Kept Online revenue of North + East", "Doanh thu Online không bị trả của North + East"), coast("SUMIFS", f"{REV},")),
            (Col("coastal_online_orders", "number", "Number of those sales", "Số giao dịch đó"), coast("COUNTIFS", "")),
        ],
        wrong={
            "and_on_same_column": ('Puts "North" and "East" as two conditions on the region column -> a sale cannot be in both regions, the result is 0', 'Đặt "North" và "East" thành hai điều kiện trên cùng cột vùng -> một giao dịch không thể thuộc cả hai vùng, kết quả bằng 0', {"A": f'=SUMIFS({REV},{REG},"North",{REG},"East",{CH},"Online",{KEPT})', "B": f'=COUNTIFS({REG},"North",{REG},"East",{CH},"Online",{KEPT})'}),
            "no_channel": ("Forgets the channel condition -> store sales of the coastal regions are added", "Quên điều kiện kênh -> doanh số cửa hàng của các vùng ven biển bị cộng vào", {"A": coast("SUMIFS", f"{REV},", channel=False), "B": coast("COUNTIFS", "", channel=False)}),
            "includes_returns": ("Keeps returned sales -> returned goods are not revenue", "Giữ cả giao dịch bị trả -> hàng bị trả lại không phải doanh thu", {"A": coast("SUMIFS", f"{REV},", kept_only=False), "B": coast("COUNTIFS", "", kept_only=False)}),
        },
        reference=lambda f: (
            lambda k: pd.DataFrame(
                [[k[k.region.isin(COAST) & (k.channel == "Online")].revenue.sum(), int((k.region.isin(COAST) & (k.channel == "Online")).sum())]],
                columns=["coastal_online_revenue", "coastal_online_orders"],
            )
        )(kept(f)),
        formats={"A": MONEY},
        context_en=CONTEXT_EN + " The coastal regions are **North** and **East**; the logistics partner wants their **Online** sales.",
        context_vi=CONTEXT_VI + " Các vùng ven biển là **North** và **East**; đối tác logistics muốn biết doanh số **Online** của chúng.",
        rules=[
            ('North **or** East: conditions inside one SUMIFS are combined with AND, so add **two** SUMIFS, one per region.', 'North **hoặc** East: các điều kiện trong một SUMIFS được ghép bằng AND, nên cộng **hai** SUMIFS, mỗi vùng một cái.', "and_on_same_column"),
            ('Each part also requires `channel` = "Online".', 'Mỗi phần còn cần `channel` = "Online".', "no_channel"),
            ('And `returned` = "No" in every part.', 'Và `returned` = "No" trong mọi phần.', "includes_returns"),
        ],
        approach_en=[
            "All criteria of one `SUMIFS` must be TRUE together, so two values of the same column can never match at once.",
            f'OR = one SUMIFS per value, added: `=SUMIFS({REV},{REG},"North",{CH},"Online",{KEPT})+SUMIFS(…"East"…)`.',
            "Same pattern with `COUNTIFS` for the number of sales.",
        ],
        approach_vi=[
            "Mọi điều kiện trong một `SUMIFS` phải cùng TRUE, nên hai giá trị khác nhau của cùng một cột không bao giờ khớp cùng lúc.",
            f'HOẶC = mỗi giá trị một SUMIFS rồi cộng lại: `=SUMIFS({REV},{REG},"North",{CH},"Online",{KEPT})+SUMIFS(…"East"…)`.',
            "Làm tương tự với `COUNTIFS` để đếm số giao dịch.",
        ],
        insight_en="What share of all Online revenue comes from the coast? Would a coastal warehouse make sense?",
        insight_vi="Bao nhiêu phần trăm doanh thu Online đến từ vùng ven biển? Một kho ở ven biển có hợp lý không?",
        required_functions=["SUMIFS", "COUNTIFS"],
    )
)

# 309 ---
P.append(
    by_label(
        **COMMON,
        slug="excel-309-average-discount-per-line",
        title="Average Discount per Line",
        title_vi="Mức giảm giá trung bình theo dòng sản phẩm",
        difficulty="medium",
        tags=["averageifs", "blank-cells", "iferror"],
        build=b309,
        labels=LINES,
        label_col=Col("product_line", "text", "Product line (already filled in)", "Dòng sản phẩm (đã điền sẵn)"),
        cols=[(Col("avg_discount", "number", "Average discount_pct of the line's discounted sales, 4 decimals; 0 if none", "discount_pct trung bình của các giao dịch có giảm giá của dòng, 4 chữ số thập phân; 0 nếu không có"), f"=IFERROR(ROUND(AVERAGEIFS({DISC},{LINE},$A{{r}}),4),0)")],
        wrong={
            "blanks_as_zero": ("Divides by every sale of the line -> blank means no discount was given, it must not pull the average down", "Chia cho mọi giao dịch của dòng -> ô trống nghĩa là không giảm giá, không được kéo trung bình xuống", {"B": f"=IFERROR(ROUND(SUMIFS({DISC},{LINE},$A{{r}})/COUNTIFS({LINE},$A{{r}}),4),0)"}),
            "overall": ("Averages the whole column -> the average is per product line", "Lấy trung bình cả cột -> trung bình phải theo từng dòng sản phẩm", {"B": f"=IFERROR(ROUND(AVERAGE({DISC}),4),0)"}),
            "no_iferror": ("Does not catch the error -> a line without any discount shows #DIV/0! instead of 0", "Không bắt lỗi -> dòng không có giảm giá nào hiện #DIV/0! thay vì 0", {"B": f"=ROUND(AVERAGEIFS({DISC},{LINE},$A{{r}}),4)"}),
        },
        reference=lambda f: labels_frame(
            "product_line", LINES,
            avg_discount=[(lambda d: xround(d.mean(), 4) if len(d) else 0)(f["sales"][f["sales"].product_line == x].discount_pct.dropna()) for x in LINES],
        ),
        round_inputs=lambda f: [(d.mean(), 4) for x in LINES if len(d := f["sales"][f["sales"].product_line == x].discount_pct.dropna())],
        formats={"B": {"format": "percent", "decimals": 2}},
        context_en=CONTEXT_EN + " How deep are the discounts when a discount is given? All sales count here, returned or not.",
        context_vi=CONTEXT_VI + " Khi có giảm giá thì giảm sâu tới đâu? Ở bài này tính mọi giao dịch, kể cả bị trả.",
        rules=[
            ("Average `discount_pct` over the sales that **have** a discount: blank cells (no discount) are ignored, as `AVERAGEIFS` does.", "Lấy trung bình `discount_pct` trên các giao dịch **có** giảm giá: ô trống (không giảm) bị bỏ qua, như `AVERAGEIFS` vẫn làm.", "blanks_as_zero"),
            ("One average per product line (criteria `$A2`), rounded to 4 decimals.", "Mỗi dòng sản phẩm một giá trị trung bình (điều kiện `$A2`), làm tròn 4 chữ số thập phân.", "overall"),
            ("A line with **no** discounted sale shows **0** (`IFERROR`), not `#DIV/0!`.", "Dòng **không có** giao dịch giảm giá nào hiện **0** (`IFERROR`), không phải `#DIV/0!`.", "no_iferror"),
        ],
        approach_en=[
            "`AVERAGEIFS` skips blank cells of the average range, so it averages only the discounted sales.",
            f"`=ROUND(AVERAGEIFS({DISC},{LINE},$A2),4)`.",
            "When nothing matches, AVERAGEIFS divides by 0: wrap it in `IFERROR(…,0)` and fill down.",
        ],
        approach_vi=[
            "`AVERAGEIFS` bỏ qua ô trống của vùng lấy trung bình, nên chỉ tính các giao dịch có giảm giá.",
            f"`=ROUND(AVERAGEIFS({DISC},{LINE},$A2),4)`.",
            "Khi không có dòng nào khớp, AVERAGEIFS chia cho 0: bọc trong `IFERROR(…,0)` rồi kéo xuống.",
        ],
        insight_en="Discount depth is only half the story: what share of each line's sales is discounted at all?",
        insight_vi="Độ sâu giảm giá chỉ là một nửa câu chuyện: bao nhiêu phần trăm giao dịch của mỗi dòng có giảm giá?",
        required_functions=["AVERAGEIFS", "IFERROR"],
    )
)

# 310 ---
MONTH_SERIALS = [serial(m) for m in MONTHS]


def month_ref(f: dict[str, pd.DataFrame], col: str) -> list[object]:
    k = kept(f)
    out = []
    for m in MONTHS:
        end = (pd.Timestamp(m) + pd.offsets.MonthEnd(0)).date()
        sel = k[(k.sale_date >= m) & (k.sale_date <= end)]
        out.append(sel.revenue.sum() if col == "revenue" else len(sel))
    return out


def mon(fn: str, start: str, end: str, kept_only: bool = True) -> str:
    head = f"{REV}," if fn == "SUMIFS" else ""
    tail = f",{KEPT}" if kept_only else ""
    return f'={fn}({head}{DATE},"{start}"&$A{{r}},{DATE},"{end}"&EOMONTH($A{{r}},0){tail})'


P.append(
    by_label(
        **COMMON,
        slug="excel-310-monthly-sales-summary",
        title="Monthly Sales Summary",
        title_vi="Tổng hợp doanh số theo tháng",
        difficulty="hard",
        tags=["sumifs", "dates", "eomonth"],
        build=b310,
        labels=MONTH_SERIALS,
        label_col=Col("month", "date", "First day of the month (already filled in, an Excel date)", "Ngày đầu tháng (đã điền sẵn, là một ngày Excel)"),
        cols=[
            (Col("revenue", "number", "Kept revenue of the month", "Doanh thu không bị trả của tháng"), mon("SUMIFS", ">=", "<=")),
            (Col("orders", "number", "Number of kept sales of the month", "Số giao dịch không bị trả của tháng"), mon("COUNTIFS", ">=", "<=")),
        ],
        wrong={
            "first_day_excluded": ('Uses ">"&$A2 -> sales made on the 1st of the month are left out', 'Dùng ">"&$A2 -> giao dịch ngày mùng 1 bị bỏ sót', {"B": mon("SUMIFS", ">", "<="), "C": mon("COUNTIFS", ">", "<=")}),
            "last_day_excluded": ('Uses "<"&EOMONTH(...) -> sales made on the last day of the month are left out', 'Dùng "<"&EOMONTH(...) -> giao dịch ngày cuối tháng bị bỏ sót', {"B": mon("SUMIFS", ">=", "<"), "C": mon("COUNTIFS", ">=", "<")}),
            "includes_returns": ("Keeps returned sales -> returned goods are not revenue", "Giữ cả giao dịch bị trả -> hàng bị trả lại không phải doanh thu", {"B": mon("SUMIFS", ">=", "<=", False), "C": mon("COUNTIFS", ">=", "<=", False)}),
        },
        reference=lambda f: pd.DataFrame({"month": MONTH_SERIALS, "revenue": month_ref(f, "revenue"), "orders": month_ref(f, "orders")}),
        formats={"A": {"format": "date"}, "B": MONEY},
        context_en=CONTEXT_EN + " The monthly report needs revenue and number of sales per month; column A holds the first day of each month.",
        context_vi=CONTEXT_VI + " Báo cáo tháng cần doanh thu và số giao dịch mỗi tháng; cột A chứa ngày đầu của từng tháng.",
        rules=[
            ('A month starts **on** its first day: `">="&$A2`.', 'Một tháng bắt đầu **từ** ngày đầu tiên: `">="&$A2`.', "first_day_excluded"),
            ('It ends **on** its last day, included: `"<="&EOMONTH($A2,0)`.', 'Và kết thúc **vào** ngày cuối cùng, tính cả ngày đó: `"<="&EOMONTH($A2,0)`.', "last_day_excluded"),
            ('Only kept sales (`returned` = "No") count.', 'Chỉ tính giao dịch không bị trả (`returned` = "No").', "includes_returns"),
        ],
        approach_en=[
            "Dates are numbers in Excel, so a month is a range of numbers: from the 1st to the last day.",
            "`EOMONTH(date, 0)` returns the last day of that date's month (28, 30 or 31 handled for you).",
            f'`=SUMIFS({REV},{DATE},">="&$A2,{DATE},"<="&EOMONTH($A2,0),{KEPT})`, then the same pairs in COUNTIFS; fill down to row 4.',
        ],
        approach_vi=[
            "Trong Excel ngày là số, nên một tháng là một khoảng số: từ ngày 1 tới ngày cuối tháng.",
            "`EOMONTH(ngày, 0)` trả về ngày cuối của tháng chứa ngày đó (tự lo 28, 30 hay 31 ngày).",
            f'`=SUMIFS({REV},{DATE},">="&$A2,{DATE},"<="&EOMONTH($A2,0),{KEPT})`, rồi dùng cùng các cặp trong COUNTIFS; kéo xuống dòng 4.',
        ],
        insight_en="Is revenue growing month after month? Is the change driven by more orders or by bigger orders?",
        insight_vi="Doanh thu có tăng qua từng tháng không? Thay đổi đến từ nhiều đơn hơn hay đơn lớn hơn?",
        required_functions=["SUMIFS", "COUNTIFS", "EOMONTH"],
    )
)


if __name__ == "__main__":
    raise SystemExit(main(TOPIC["slug"], TOPIC, P))
