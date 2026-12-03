# scripts/authoring/gen_excel_dynamic_arrays.py
# ruff: noqa: E501  (problem texts: long EN/VI strings are kept on one line)
"""Generate the Excel topic `excel-dynamic-arrays` (excel-701..710): Dynamic Arrays.

    python scripts/authoring/gen_excel_dynamic_arrays.py            # write problems/excel-dynamic-arrays/
    python scripts/authoring/gen_excel_dynamic_arrays.py --check    # Univer vs pandas + traps (tools container)

Dataset: TicketBox, an invented event-ticket platform. 20 orders (rows 2-21) and a settings row on every test.
Answers are ONE formula in A2 (and sometimes B2) that spills; the answer range is larger than the result and the
grader drops the empty rows below it, so the number of rows may differ between tests.
"""

from __future__ import annotations

import datetime as dt
import random
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from excel_authoring import TOPIC_TITLE, Col, Sheet, Tables, main, money, serial, summary, table, xround

TOPIC = {
    "slug": "excel-dynamic-arrays",
    "title": "Dynamic Arrays",
    "order": 207,
    "course": "excel",
    "description": "One formula, many results: UNIQUE, SORT, SORTBY, FILTER, SEQUENCE, TAKE, LET and HSTACK.",
    "title_vi": "Mảng động",
    "description_vi": "Một công thức, nhiều kết quả: UNIQUE, SORT, SORTBY, FILTER, SEQUENCE, TAKE, LET và HSTACK.",
}
TOPIC_TITLE.update(en=TOPIC["title"], vi=TOPIC["title_vi"])

N = 20
LAST = N + 1
EVENTS = ["Jazz Night", "Rock Fest", "Comedy Show", "Ballet Gala", "Film Premiere", "Food Expo", "Kpop Live"]
CITIES = ["Hanoi", "HCMC", "Da Nang", "Hue"]
OUT_ROWS = range(2, LAST + 1)  # answer rows 2-21 (room for every order)


def r_(col: str) -> str:
    return f"sales!{col}2:{col}{LAST}"


ID, EV, CITY, TIX, AMT, DT_ = (r_(c) for c in "ABCDEF")
TABLE5 = f"sales!A2:E{LAST}"

SALES = Sheet(
    "sales",
    [
        Col("order_id", "INTEGER", "Order ID", "Mã đơn"),
        Col("event", "TEXT", "Event name", "Tên sự kiện"),
        Col("city", "TEXT", "City of the event", "Thành phố tổ chức"),
        Col("tickets", "INTEGER", "Tickets in the order", "Số vé trong đơn"),
        Col("amount", "NUMERIC(10,2)", "Amount paid (USD)", "Số tiền đã trả (USD)"),
        Col("order_date", "DATE", "Order date", "Ngày đặt"),
    ],
    f"{N} orders in rows 2-{LAST} on every test",
    f"{N} đơn ở dòng 2-{LAST} trên mọi test",
)
SETTINGS = Sheet(
    "settings",
    [
        Col("city", "TEXT", "City to analyse", "Thành phố cần phân tích"),
        Col("min_tickets", "INTEGER", "Smallest order size of interest", "Quy mô đơn nhỏ nhất cần quan tâm"),
        Col("top_n", "INTEGER", "How many orders to show in the top list", "Số đơn hiển thị trong danh sách top"),
        Col("start_date", "DATE", "First day of the daily table", "Ngày đầu của bảng theo ngày"),
        Col("days", "INTEGER", "Number of days in the daily table", "Số ngày trong bảng theo ngày"),
    ],
    "one row (row 2)",
    "một dòng (dòng 2)",
)

CONTEXT_EN = (
    "You are the Data Analyst of **TicketBox**, a (fictional) event-ticket platform. Here every answer is **one formula** that "
    "spills: type it in A2 and Excel fills the cells below by itself. The number of result rows changes with the data."
)
CONTEXT_VI = (
    "Bạn là Data Analyst của **TicketBox**, một nền tảng bán vé sự kiện (hư cấu). Ở đây mỗi đáp án là **một công thức** tràn ra: "
    "gõ nó ở A2, Excel tự điền các ô bên dưới. Số dòng kết quả thay đổi theo dữ liệu."
)
SPILL_EN = "Write **one** formula in A2; it spills down (and right). Leave the other cells empty: a value in the way gives #SPILL!."
SPILL_VI = "Viết **một** công thức ở A2; nó tự tràn xuống (và sang phải). Để trống các ô còn lại: có giá trị chắn đường sẽ gây #SPILL!."
ORDER_EN = "The rows are the spilled result, top to bottom; empty rows below it are ignored."
ORDER_VI = "Các dòng là kết quả tràn ra, từ trên xuống; các dòng trống bên dưới được bỏ qua."

# --- data ------------------------------------------------------------------------------------------


def sales(rng: random.Random, events: list[str] | None = None, cities: list[str] | None = None) -> list[dict[str, object]]:
    events = events or rng.sample(EVENTS, 5)
    cities = cities or CITIES[:3]
    first = rng.randrange(40000, 49000)
    start = dt.date(2026, 10, 1)
    rows = []
    used: set[float] = set()
    for i in range(N):
        tickets = rng.randint(1, 8)
        while True:
            amount = round(tickets * money(rng, 15, 90), 2)
            if amount not in used:
                used.add(amount)
                break
        rows.append(
            {"order_id": first + i, "event": rng.choice(events), "city": rng.choice(cities), "tickets": tickets, "amount": amount, "order_date": start + dt.timedelta(days=rng.randrange(0, 14))}
        )
    return rows


def settings(**kw: object) -> list[dict[str, object]]:
    base = {"city": "Hanoi", "min_tickets": 4, "top_n": 3, "start_date": dt.date(2026, 10, 3), "days": 7}
    base.update(kw)
    return [base]


def not_alphabetical(rows: list[dict[str, object]]) -> bool:
    order = list(dict.fromkeys(r["event"] for r in rows))
    return order != sorted(order)  # type: ignore[type-var]


def totals_order(rows: list[dict[str, object]]) -> list[str]:
    t: dict[str, float] = {}
    for r in rows:
        t[r["event"]] = t.get(r["event"], 0) + r["amount"]  # type: ignore[index, operator]
    return sorted(t, key=lambda e: -t[e])


def draw(rng: random.Random, ok, **kw) -> list[dict[str, object]]:  # type: ignore[no-untyped-def]
    for _ in range(500):
        rows = sales(rng, **kw)
        if ok(rows):
            return rows
    raise RuntimeError("could not draw data")


def b701(rng: random.Random, idx: int) -> Tables:
    return {"sales": draw(rng, not_alphabetical), "settings": settings()}


def b702(rng: random.Random, idx: int) -> Tables:
    city = ["Hanoi", "Da Nang", "Hue"][idx]
    rows = sales(rng)
    if idx < 2:
        for r in rng.sample(rows, 4):
            r["city"] = city
    return {"sales": rows, "settings": settings(city=city)}


def b703(rng: random.Random, idx: int) -> Tables:
    return {"sales": sales(rng), "settings": settings()}


def b704(rng: random.Random, idx: int) -> Tables:
    return {"sales": sales(rng), "settings": settings()}


def b705(rng: random.Random, idx: int) -> Tables:
    return {"sales": draw(rng, not_alphabetical), "settings": settings()}


def b706(rng: random.Random, idx: int) -> Tables:
    rows = sales(rng)
    city, mn = "HCMC", 4
    for r in rng.sample(rows, 4):
        r["city"], r["tickets"] = city, rng.randint(5, 8)
    if idx == 0:  # big orders in other cities
        for r in rng.sample([x for x in rows if x["city"] != city], 3):
            r["tickets"] = rng.randint(5, 8)
    if idx == 1:
        rng.choice([x for x in rows if x["city"] == city])["tickets"] = mn
    if idx == 2:
        for r in rows:
            if r["city"] == city:
                r["tickets"] = rng.randint(1, mn - 1)
    return {"sales": rows, "settings": settings(city=city, min_tickets=mn)}


def b707(rng: random.Random, idx: int) -> Tables:
    n = [3, 5, 4][idx]

    def ok(rows: list[dict[str, object]]) -> bool:
        top = sorted(rows, key=lambda r: -float(r["amount"]))[:n]  # type: ignore[arg-type]
        return any(rows.index(t) >= n for t in top)

    return {"sales": draw(rng, ok), "settings": settings(top_n=n)}


def b708(rng: random.Random, idx: int) -> Tables:
    days = [7, 10, 5][idx]
    start = dt.date(2026, 10, [3, 2, 5][idx])
    rows = sales(rng)
    for r in rows:
        if rng.random() < 0.8:
            r["order_date"] = start + dt.timedelta(days=rng.randrange(0, days))
    return {"sales": rows, "settings": settings(start_date=start, days=days)}


def b709(rng: random.Random, idx: int) -> Tables:
    city = ["Hanoi", "HCMC", "Da Nang"][idx]
    rows = sales(rng)
    for r in rng.sample(rows, 5):
        r["city"] = city
    return {"sales": rows, "settings": settings(city=city)}


def b710(rng: random.Random, idx: int) -> Tables:
    def ok(rows: list[dict[str, object]]) -> bool:
        first = list(dict.fromkeys(r["event"] for r in rows))
        by_total = totals_order(rows)
        return first != by_total and sorted(first) != by_total  # type: ignore[type-var]

    return {"sales": draw(rng, ok), "settings": settings()}


# --- references ------------------------------------------------------------------------------------


def s(f: dict[str, pd.DataFrame]) -> pd.DataFrame:
    return f["sales"]


def none_row(cols: list[str]) -> pd.DataFrame:
    return pd.DataFrame([["None"] + [None] * (len(cols) - 1)], columns=cols)


def ref702(f: dict[str, pd.DataFrame]) -> pd.DataFrame:
    cols = ["order_id", "event", "city", "tickets", "amount"]
    out = s(f)[s(f).city == f["settings"].iloc[0].city][cols]
    return out.reset_index(drop=True) if len(out) else none_row(cols)


def ref706(f: dict[str, pd.DataFrame]) -> pd.DataFrame:
    cols = ["order_id", "event", "city", "tickets"]
    st = f["settings"].iloc[0]
    out = s(f)[(s(f).city == st.city) & (s(f).tickets >= st.min_tickets)][cols]
    return out.reset_index(drop=True) if len(out) else none_row(cols)


def ref708(f: dict[str, pd.DataFrame]) -> pd.DataFrame:
    st = f["settings"].iloc[0]
    days = [st.start_date + dt.timedelta(days=i) for i in range(int(st.days))]
    return pd.DataFrame({"day": [serial(d) for d in days], "revenue": [s(f)[s(f).order_date == d].amount.sum() for d in days]})


def ref709(f: dict[str, pd.DataFrame]) -> pd.DataFrame:
    c = f["settings"].iloc[0].city
    x = s(f)[s(f).city == c]
    return pd.DataFrame([[c, xround(x.amount.sum() / x.tickets.sum(), 2)]], columns=["city", "avg_ticket_price"])


def ref710(f: dict[str, pd.DataFrame]) -> pd.DataFrame:
    t = s(f).groupby("event", sort=False).amount.sum()
    t = t.sort_values(ascending=False, kind="stable")
    return pd.DataFrame({"event": list(t.index), "revenue": list(t.values)})


# --- problems --------------------------------------------------------------------------------------

COMMON = {"sheets": [SALES, SETTINGS], "rows": OUT_ROWS, "layout_en": SPILL_EN, "layout_vi": SPILL_VI, "order_note_en": ORDER_EN, "order_note_vi": ORDER_VI}
C_ID = Col("order_id", "number", "Order ID", "Mã đơn")
C_EV = Col("event", "text", "Event name", "Tên sự kiện")
C_CITY = Col("city", "text", "City", "Thành phố")
C_TIX = Col("tickets", "number", "Tickets", "Số vé")
C_AMT = Col("amount", "number", "Amount (USD)", "Số tiền (USD)")
MONEY = {"format": "number", "decimals": 2}
P = []

P.append(
    table(
        **COMMON,
        slug="excel-701-sorted-unique-events",
        title="Sorted Unique List of Events",
        title_vi="Danh sách sự kiện duy nhất đã sắp xếp",
        difficulty="easy",
        tags=["unique", "sort", "spill"],
        build=b701,
        cols=[C_EV],
        solution={"A2": f"=SORT(UNIQUE({EV}))"},
        wrong={
            "no_unique": ("Sorts the column without UNIQUE -> every event appears once per order", "Sắp xếp cột mà không có UNIQUE -> mỗi sự kiện xuất hiện một lần cho mỗi đơn", {"A2": f"=SORT({EV})"}),
            "header_included": (f"Uses sales!B1:B{LAST} -> the header 'event' becomes one of the events", f"Dùng sales!B1:B{LAST} -> tiêu đề 'event' trở thành một sự kiện", {"A2": f"=SORT(UNIQUE(sales!B1:B{LAST}))"}),
            "not_sorted": ("Does not sort -> UNIQUE keeps the order of first appearance; the list must be A→Z", "Không sắp xếp -> UNIQUE giữ thứ tự xuất hiện đầu tiên; danh sách phải theo A→Z", {"A2": f"=UNIQUE({EV})"}),
        },
        reference=lambda f: pd.DataFrame({"event": sorted(s(f).event.unique(), key=str.lower)}),
        formats={"A": {"width": 170}},
        context_en=CONTEXT_EN + " The website needs the list of events, each once, in alphabetical order.",
        context_vi=CONTEXT_VI + " Website cần danh sách sự kiện, mỗi sự kiện một lần, theo thứ tự chữ cái.",
        rules=[
            ("Each event appears **once** (`UNIQUE`).", "Mỗi sự kiện xuất hiện **một lần** (`UNIQUE`).", "no_unique"),
            (f"The source range is the data only, `sales!B2:B{LAST}` (no header).", f"Vùng nguồn chỉ gồm dữ liệu, `sales!B2:B{LAST}` (không có tiêu đề).", "header_included"),
            ("The list is sorted A→Z (`SORT` around `UNIQUE`).", "Danh sách được sắp A→Z (`SORT` bọc ngoài `UNIQUE`).", "not_sorted"),
        ],
        approach_en=[
            f"`UNIQUE({EV})` returns each distinct value once, in order of first appearance, and **spills** down.",
            "`SORT(array)` sorts any array, including the result of another function.",
            f"Type `=SORT(UNIQUE({EV}))` in A2 only. The blue border shows the spill range.",
        ],
        approach_vi=[
            f"`UNIQUE({EV})` trả về mỗi giá trị khác nhau một lần, theo thứ tự xuất hiện đầu tiên, và **tràn** xuống.",
            "`SORT(mảng)` sắp xếp mọi mảng, kể cả kết quả của một hàm khác.",
            f"Chỉ gõ `=SORT(UNIQUE({EV}))` ở A2. Viền xanh cho thấy vùng tràn.",
        ],
        insight_en="When a new event is added to the sales sheet, what happens to this list? Compare with a list typed by hand.",
        insight_vi="Khi có sự kiện mới trong sheet sales, danh sách này thay đổi thế nào? So với danh sách gõ tay.",
        required_functions=["UNIQUE", "SORT"],
    )
)

P.append(
    table(
        **COMMON,
        slug="excel-702-filter-orders-by-city",
        title="Filter Orders by City",
        title_vi="Lọc đơn theo thành phố",
        difficulty="easy",
        tags=["filter", "spill"],
        build=b702,
        cols=[C_ID, C_EV, C_CITY, C_TIX, C_AMT],
        solution={"A2": f'=FILTER({TABLE5},{CITY}=settings!$A$2,"None")'},
        wrong={
            "misaligned": (f"Tests sales!C1:C{LAST - 1} -> the condition is one row above the data, so the wrong orders come out", f"Kiểm tra sales!C1:C{LAST - 1} -> điều kiện lệch lên một dòng so với dữ liệu nên lọc ra sai đơn", {"A2": f'=FILTER({TABLE5},sales!C1:C{LAST - 1}=settings!$A$2,"None")'}),
            "typed_city": ('Types "Hanoi" -> the city to show is the one in settings!A2 and changes between tests', 'Gõ tay "Hanoi" -> thành phố cần hiển thị nằm ở settings!A2 và thay đổi giữa các test', {"A2": f'=FILTER({TABLE5},{CITY}="Hanoi","None")'}),
            "no_if_empty": ('Has no 3rd argument -> when no order matches FILTER returns #CALC! instead of "None"', 'Thiếu đối số thứ 3 -> khi không có đơn nào khớp FILTER trả về #CALC! thay vì "None"', {"A2": f"=FILTER({TABLE5},{CITY}=settings!$A$2)"}),
        },
        reference=ref702,
        formats={"E": MONEY},
        context_en=CONTEXT_EN + " The city manager of `settings!A2` wants the list of their orders.",
        context_vi=CONTEXT_VI + " Quản lý thành phố ở `settings!A2` muốn danh sách các đơn của mình.",
        rules=[
            (f"Keep the rows of `sales!A2:E{LAST}` whose `city` (`sales!C2:C{LAST}`, **same rows**) equals the city.", f"Giữ các dòng của `sales!A2:E{LAST}` có `city` (`sales!C2:C{LAST}`, **cùng các dòng**) bằng thành phố đó.", "misaligned"),
            ("The city comes from `settings!$A$2`.", "Thành phố lấy từ `settings!$A$2`.", "typed_city"),
            ('If no order matches, show `"None"` (3rd argument of FILTER).', 'Nếu không có đơn nào khớp, hiển thị `"None"` (đối số thứ 3 của FILTER).', "no_if_empty"),
        ],
        approach_en=[
            "`FILTER(array, include, if_empty)`: `include` is a column of TRUE/FALSE with the same rows as `array`.",
            f"`{CITY}=settings!$A$2` compares every city with the setting at once and returns 20 TRUE/FALSE.",
            f'`=FILTER({TABLE5},{CITY}=settings!$A$2,"None")` in A2; the matching rows spill with all 5 columns.',
        ],
        approach_vi=[
            "`FILTER(mảng, điều_kiện, nếu_rỗng)`: `điều_kiện` là một cột TRUE/FALSE có cùng các dòng với `mảng`.",
            f"`{CITY}=settings!$A$2` so mọi thành phố với giá trị cài đặt cùng lúc và trả về 20 giá trị TRUE/FALSE.",
            f'`=FILTER({TABLE5},{CITY}=settings!$A$2,"None")` ở A2; các dòng khớp tràn ra với đủ 5 cột.',
        ],
        insight_en="FILTER updates by itself when the setting changes. How could the city manager use this as a mini-dashboard?",
        insight_vi="FILTER tự cập nhật khi giá trị cài đặt đổi. Quản lý thành phố có thể dùng nó như một dashboard nhỏ thế nào?",
        required_functions=["FILTER"],
    )
)

P.append(
    table(
        **COMMON,
        slug="excel-703-sort-orders-by-amount",
        title="Sort Orders by Amount",
        title_vi="Sắp xếp đơn theo số tiền",
        difficulty="easy",
        tags=["sort", "spill"],
        build=b703,
        cols=[C_ID, C_EV, C_CITY, C_TIX, C_AMT],
        solution={"A2": f"=SORT({TABLE5},5,-1)"},
        wrong={
            "wrong_column": ("Sorts by column 4 -> that is tickets; amount is the 5th column of A:E", "Sắp theo cột 4 -> đó là số vé; số tiền là cột thứ 5 của A:E", {"A2": f"=SORT({TABLE5},4,-1)"}),
            "ascending": ("Sorts ascending -> the biggest orders must come first (-1)", "Sắp tăng dần -> đơn lớn nhất phải đứng đầu (-1)", {"A2": f"=SORT({TABLE5},5)"}),
            "missing_id": (f"Sorts sales!B2:E{LAST} -> the order_id column is lost and every column shifts left", f"Sắp sales!B2:E{LAST} -> mất cột order_id và mọi cột bị lệch sang trái", {"A2": f"=SORT(sales!B2:E{LAST},4,-1)"}),
        },
        reference=lambda f: s(f).sort_values("amount", ascending=False, kind="stable")[["order_id", "event", "city", "tickets", "amount"]].reset_index(drop=True),
        formats={"E": MONEY},
        context_en=CONTEXT_EN + " Finance reviews orders from the biggest to the smallest.",
        context_vi=CONTEXT_VI + " Bộ phận tài chính xem lại các đơn từ lớn nhất tới nhỏ nhất.",
        rules=[
            ("Sort by `amount`, the **5th** column of the range `A:E`.", "Sắp theo `amount`, cột thứ **5** của vùng `A:E`.", "wrong_column"),
            ("Biggest first: sort order **-1** (descending).", "Lớn nhất đứng đầu: thứ tự sắp **-1** (giảm dần).", "ascending"),
            (f"Keep all 5 columns, starting with `order_id` (`sales!A2:E{LAST}`).", f"Giữ đủ 5 cột, bắt đầu bằng `order_id` (`sales!A2:E{LAST}`).", "missing_id"),
        ],
        approach_en=[
            "`SORT(array, sort_index, sort_order)`: `sort_index` is the column number **inside the array**, `sort_order` 1 = ascending, -1 = descending.",
            f"`=SORT({TABLE5},5,-1)` in A2.",
            "The source data is not changed: the sorted copy lives on the Answer sheet.",
        ],
        approach_vi=[
            "`SORT(mảng, cột_sắp, thứ_tự)`: `cột_sắp` là số thứ tự cột **trong mảng**, `thứ_tự` 1 = tăng dần, -1 = giảm dần.",
            f"`=SORT({TABLE5},5,-1)` ở A2.",
            "Dữ liệu gốc không bị thay đổi: bản sao đã sắp xếp nằm ở sheet Answer.",
        ],
        insight_en="What share of revenue comes from the top 5 orders? Is the platform dependent on a few big buyers?",
        insight_vi="5 đơn lớn nhất chiếm bao nhiêu phần doanh thu? Nền tảng có phụ thuộc vào vài người mua lớn không?",
        required_functions=["SORT"],
    )
)

P.append(
    table(
        **COMMON,
        slug="excel-704-sort-by-two-keys",
        title="Sort by City, then by Amount",
        title_vi="Sắp theo thành phố rồi theo số tiền",
        difficulty="medium",
        tags=["sortby", "multi-key-sort"],
        build=b704,
        cols=[C_ID, C_EV],
        solution={"A2": f"=SORTBY(sales!A2:B{LAST},{CITY},1,{AMT},-1)"},
        wrong={
            "amount_only": ("Sorts by amount only -> the list must be grouped by city first", "Chỉ sắp theo số tiền -> danh sách phải được nhóm theo thành phố trước", {"A2": f"=SORTBY(sales!A2:B{LAST},{AMT},-1)"}),
            "amount_ascending": ("Sorts the amounts ascending inside each city -> the biggest order of each city comes first", "Sắp số tiền tăng dần trong mỗi thành phố -> đơn lớn nhất của mỗi thành phố phải đứng đầu", {"A2": f"=SORTBY(sales!A2:B{LAST},{CITY},1,{AMT},1)"}),
            "size_mismatch": (f"Uses sales!C2:C{LAST - 1} as a key -> every by_array must have the same rows as the data (#VALUE!)", f"Dùng sales!C2:C{LAST - 1} làm khóa -> mọi by_array phải có cùng số dòng với dữ liệu (#VALUE!)", {"A2": f"=SORTBY(sales!A2:B{LAST},sales!C2:C{LAST - 1},1,{AMT},-1)"}),
        },
        # Excel (and Univer) sort text case-insensitively: "Hanoi" comes before "HCMC".
        reference=lambda f: s(f).assign(key=s(f).city.str.lower(), neg=-s(f).amount).sort_values(["key", "neg"], kind="stable")[["order_id", "event"]].reset_index(drop=True),
        context_en=CONTEXT_EN + " The operations sheet lists orders city by city (A→Z), biggest first inside each city. Only the ID and the event are shown.",
        context_vi=CONTEXT_VI + " Bảng vận hành liệt kê đơn theo từng thành phố (A→Z), đơn lớn nhất đứng đầu trong mỗi thành phố. Chỉ hiển thị mã đơn và sự kiện.",
        rules=[
            ("First key: `city`, A→Z. The city is **not** shown, so use `SORTBY` (sort by a column outside the result).", "Khóa thứ nhất: `city`, A→Z. Thành phố **không** được hiển thị, nên dùng `SORTBY` (sắp theo một cột nằm ngoài kết quả).", "amount_only"),
            ("Second key: `amount`, **descending**, inside each city.", "Khóa thứ hai: `amount`, **giảm dần**, trong mỗi thành phố.", "amount_ascending"),
            (f"Every key range covers the same rows as the data: `2:{LAST}`.", f"Mọi vùng khóa phủ đúng các dòng của dữ liệu: `2:{LAST}`.", "size_mismatch"),
        ],
        approach_en=[
            "`SORTBY(array, by_array1, order1, by_array2, order2…)` sorts by other ranges, which do not have to be part of the result.",
            f"`=SORTBY(sales!A2:B{LAST},{CITY},1,{AMT},-1)`: city ascending, then amount descending.",
            "Ties on the first key are broken by the second key.",
        ],
        approach_vi=[
            "`SORTBY(mảng, khóa1, thứ_tự1, khóa2, thứ_tự2…)` sắp theo các vùng khác, không bắt buộc nằm trong kết quả.",
            f"`=SORTBY(sales!A2:B{LAST},{CITY},1,{AMT},-1)`: thành phố tăng dần, rồi số tiền giảm dần.",
            "Các dòng trùng khóa thứ nhất được phân thứ tự bằng khóa thứ hai.",
        ],
        insight_en="Is the biggest order of each city for the same event? What does that suggest for marketing?",
        insight_vi="Đơn lớn nhất của mỗi thành phố có cùng một sự kiện không? Điều đó gợi ý gì cho marketing?",
        required_functions=["SORTBY"],
    )
)

# Univer computes a formula that reads a spill range (B2 = SUMIFS(…, A2#)) before the spill exists, so the
# reports below build every column in ONE formula with LET + HSTACK instead of A2#.
E705 = f"SORT(UNIQUE({EV}))"
P.append(
    table(
        **COMMON,
        slug="excel-705-event-totals-in-one-formula",
        title="Event Totals in One Formula",
        title_vi="Tổng theo sự kiện trong một công thức",
        difficulty="medium",
        tags=["unique", "sumifs", "let", "hstack"],
        build=b705,
        cols=[C_EV, Col("revenue", "number", "Total amount of the event", "Tổng số tiền của sự kiện")],
        solution={"A2": f"=LET(e,{E705},HSTACK(e,SUMIFS({AMT},{EV},e)))"},
        wrong={
            "not_sorted": ("Does not sort the events -> the report is A→Z", "Không sắp xếp sự kiện -> báo cáo theo A→Z", {"A2": f"=LET(e,UNIQUE({EV}),HSTACK(e,SUMIFS({AMT},{EV},e)))"}),
            "misaligned": ("Computes the totals on a second, unsorted UNIQUE list -> each total sits next to the wrong event; reuse e", "Tính tổng trên một danh sách UNIQUE khác chưa sắp xếp -> mỗi tổng nằm cạnh sai sự kiện; hãy dùng lại e", {"A2": f"=LET(e,{E705},HSTACK(e,SUMIFS({AMT},{EV},UNIQUE({EV}))))"}),
            "sums_tickets": ("Adds the tickets -> revenue is the amount column", "Cộng số vé -> doanh thu là cột số tiền", {"A2": f"=LET(e,{E705},HSTACK(e,SUMIFS({TIX},{EV},e)))"}),
        },
        reference=lambda f: (lambda ev: pd.DataFrame({"event": ev, "revenue": [s(f)[s(f).event == e].amount.sum() for e in ev]}))(sorted(s(f).event.unique(), key=str.lower)),
        formats={"A": {"width": 170}, "B": MONEY},
        context_en=CONTEXT_EN + " A revenue report with one row per event that grows by itself when a new event appears, written as a single formula in A2.",
        context_vi=CONTEXT_VI + " Báo cáo doanh thu mỗi sự kiện một dòng, tự mở rộng khi có sự kiện mới, viết bằng một công thức duy nhất ở A2.",
        rules=[
            ("Column A: every event once, A→Z (`SORT(UNIQUE(…))`).", "Cột A: mỗi sự kiện một lần, A→Z (`SORT(UNIQUE(…))`).", "not_sorted"),
            ("Name that list with `LET` and compute the totals **on the same list**: `SUMIFS(…, e)` returns one total per item of `e`, in the same order.", "Đặt tên cho danh sách đó bằng `LET` và tính tổng **trên chính danh sách đó**: `SUMIFS(…, e)` trả về mỗi phần tử của `e` một tổng, cùng thứ tự.", "misaligned"),
            ("The total is the sum of `amount`; `HSTACK(e, totals)` puts the two columns side by side.", "Tổng là tổng của `amount`; `HSTACK(e, tổng)` đặt hai cột cạnh nhau.", "sums_tickets"),
        ],
        approach_en=[
            f"`LET(e, {E705}, …)` names the sorted list once.",
            f"`SUMIFS({AMT},{EV},e)` with an array as criteria gives one total per event, in the order of `e`.",
            f"`HSTACK` glues the columns: `=LET(e,{E705},HSTACK(e,SUMIFS({AMT},{EV},e)))` in A2 only.",
        ],
        approach_vi=[
            f"`LET(e, {E705}, …)` đặt tên cho danh sách đã sắp xếp một lần.",
            f"`SUMIFS({AMT},{EV},e)` với điều kiện là một mảng cho mỗi sự kiện một tổng, theo thứ tự của `e`.",
            f"`HSTACK` ghép các cột: `=LET(e,{E705},HSTACK(e,SUMIFS({AMT},{EV},e)))`, chỉ gõ ở A2.",
        ],
        insight_en="Why is one spilling formula safer than a list of formulas filled down to row 21 when new events appear?",
        insight_vi="Vì sao một công thức tràn an toàn hơn một dãy công thức kéo xuống tới dòng 21 khi có sự kiện mới?",
        required_functions=["UNIQUE", "SUMIFS", "LET", "HSTACK"],
    )
)

P.append(
    table(
        **COMMON,
        slug="excel-706-filter-with-two-conditions",
        title="Filter with Two Conditions",
        title_vi="Lọc với hai điều kiện",
        difficulty="medium",
        tags=["filter", "boolean-logic"],
        build=b706,
        cols=[C_ID, C_EV, C_CITY, C_TIX],
        solution={"A2": f'=FILTER(sales!A2:D{LAST},({CITY}=settings!$A$2)*({TIX}>=settings!$B$2),"None")'},
        wrong={
            "plus_is_or": ("Adds the two conditions -> + means OR; AND is a multiplication", "Cộng hai điều kiện -> + nghĩa là HOẶC; VÀ là phép nhân", {"A2": f'=FILTER(sales!A2:D{LAST},({CITY}=settings!$A$2)+({TIX}>=settings!$B$2),"None")'}),
            "strict": ("Uses > min_tickets -> an order of exactly min_tickets is included", "Dùng > min_tickets -> đơn có đúng min_tickets vé vẫn được tính", {"A2": f'=FILTER(sales!A2:D{LAST},({CITY}=settings!$A$2)*({TIX}>settings!$B$2),"None")'}),
            "no_if_empty": ('Has no 3rd argument -> no match gives #CALC! instead of "None"', 'Thiếu đối số thứ 3 -> không có dòng khớp sẽ cho #CALC! thay vì "None"', {"A2": f"=FILTER(sales!A2:D{LAST},({CITY}=settings!$A$2)*({TIX}>=settings!$B$2))"}),
        },
        reference=ref706,
        context_en=CONTEXT_EN + " Group sales: orders of the city of `settings!A2` with at least `settings!B2` tickets.",
        context_vi=CONTEXT_VI + " Bán vé theo nhóm: các đơn ở thành phố `settings!A2` có ít nhất `settings!B2` vé.",
        rules=[
            ("Both conditions must hold: multiply them, `(city test)*(tickets test)` (TRUE×TRUE = 1).", "Phải thỏa cả hai điều kiện: nhân chúng với nhau, `(điều kiện thành phố)*(điều kiện số vé)` (TRUE×TRUE = 1).", "plus_is_or"),
            ("`tickets` **>=** `settings!$B$2` (the minimum itself counts).", "`tickets` **>=** `settings!$B$2` (bằng mức tối thiểu cũng tính).", "strict"),
            ('No match -> `"None"`.', 'Không có dòng khớp -> `"None"`.', "no_if_empty"),
        ],
        approach_en=[
            "Inside FILTER, AND/OR do not work row by row. Use arithmetic on the TRUE/FALSE arrays: `*` = AND, `+` = OR.",
            f"`({CITY}=settings!$A$2)*({TIX}>=settings!$B$2)` is 1 only where both are TRUE.",
            f'`=FILTER(sales!A2:D{LAST}, …,"None")` in A2.',
        ],
        approach_vi=[
            "Bên trong FILTER, AND/OR không tính theo từng dòng. Hãy dùng phép tính trên các mảng TRUE/FALSE: `*` = VÀ, `+` = HOẶC.",
            f"`({CITY}=settings!$A$2)*({TIX}>=settings!$B$2)` chỉ bằng 1 ở những dòng cả hai đều TRUE.",
            f'`=FILTER(sales!A2:D{LAST}, …,"None")` ở A2.',
        ],
        insight_en="Why does AND(cond1, cond2) inside FILTER return a single TRUE/FALSE instead of one per row?",
        insight_vi="Vì sao AND(đk1, đk2) bên trong FILTER chỉ trả về một giá trị TRUE/FALSE thay vì một giá trị cho mỗi dòng?",
        required_functions=["FILTER"],
    )
)

P.append(
    table(
        **COMMON,
        slug="excel-707-top-n-orders",
        title="Top N Orders",
        title_vi="Top N đơn lớn nhất",
        difficulty="medium",
        tags=["take", "sort"],
        build=b707,
        cols=[C_ID, C_EV, C_CITY, C_TIX, C_AMT],
        solution={"A2": f"=TAKE(SORT({TABLE5},5,-1),settings!$C$2)"},
        wrong={
            "ascending": ("Sorts ascending -> TAKE then returns the smallest orders", "Sắp tăng dần -> TAKE sẽ lấy các đơn nhỏ nhất", {"A2": f"=TAKE(SORT({TABLE5},5),settings!$C$2)"}),
            "typed_n": ("Types 3 -> the number of orders to show is settings!C2 and changes between tests", "Gõ tay 3 -> số đơn cần hiển thị là settings!C2 và thay đổi giữa các test", {"A2": f"=TAKE(SORT({TABLE5},5,-1),3)"}),
            "take_then_sort": ("Takes the first rows before sorting -> those are the first orders of the sheet, not the biggest", "Lấy các dòng đầu trước khi sắp xếp -> đó là các đơn đầu sheet, không phải đơn lớn nhất", {"A2": f"=SORT(TAKE({TABLE5},settings!$C$2),5,-1)"}),
        },
        reference=lambda f: s(f).sort_values("amount", ascending=False, kind="stable")[["order_id", "event", "city", "tickets", "amount"]].head(int(f["settings"].iloc[0].top_n)).reset_index(drop=True),
        formats={"E": MONEY},
        context_en=CONTEXT_EN + " The weekly e-mail shows the `settings!C2` biggest orders.",
        context_vi=CONTEXT_VI + " Email hằng tuần hiển thị `settings!C2` đơn lớn nhất.",
        rules=[
            ("Sort by `amount` **descending** first.", "Sắp theo `amount` **giảm dần** trước.", "ascending"),
            ("Keep the number of rows given in `settings!$C$2` (`TAKE`).", "Giữ số dòng ghi ở `settings!$C$2` (`TAKE`).", "typed_n"),
            ("Sort **then** take: `TAKE(SORT(…), n)`.", "Sắp **rồi mới** lấy: `TAKE(SORT(…), n)`.", "take_then_sort"),
        ],
        approach_en=[
            "`TAKE(array, rows)` keeps the first n rows of an array (negative n = the last rows).",
            "Functions nest: the inner `SORT` runs first, `TAKE` cuts its result.",
            f"`=TAKE(SORT({TABLE5},5,-1),settings!$C$2)` in A2.",
        ],
        approach_vi=[
            "`TAKE(mảng, số_dòng)` giữ n dòng đầu của mảng (n âm = các dòng cuối).",
            "Các hàm lồng nhau: `SORT` bên trong chạy trước, `TAKE` cắt kết quả của nó.",
            f"`=TAKE(SORT({TABLE5},5,-1),settings!$C$2)` ở A2.",
        ],
        insight_en="Two orders with the same amount at the cut-off: which one does TAKE keep? Is that fair for a 'top buyers' reward?",
        insight_vi="Hai đơn bằng số tiền ngay tại điểm cắt: TAKE giữ đơn nào? Điều đó có công bằng cho phần thưởng 'người mua top' không?",
        required_functions=["TAKE", "SORT"],
    )
)

P.append(
    table(
        sheets=[SALES, SETTINGS],
        rows=range(2, 13),
        layout_en=SPILL_EN,
        layout_vi=SPILL_VI,
        order_note_en="One row per day, from start_date; empty rows below are ignored.",
        order_note_vi="Mỗi ngày một dòng, bắt đầu từ start_date; các dòng trống bên dưới được bỏ qua.",
        slug="excel-708-daily-table-with-sequence",
        title="Daily Revenue Table with SEQUENCE",
        title_vi="Bảng doanh thu theo ngày với SEQUENCE",
        difficulty="medium",
        tags=["sequence", "sumifs", "let", "hstack"],
        build=b708,
        cols=[Col("day", "date", "Each day from start_date, `days` days", "Từng ngày từ start_date, trong `days` ngày"), Col("revenue", "number", "Amount of the orders of that day (0 if none)", "Số tiền các đơn của ngày đó (0 nếu không có)")],
        solution={"A2": f"=LET(d,SEQUENCE(settings!$E$2,1,settings!$D$2,1),HSTACK(d,SUMIFS({AMT},{DT_},d)))"},
        wrong={
            "starts_at_one": ("Uses SEQUENCE(days) -> it counts 1, 2, 3…; start at the date in settings!D2", "Dùng SEQUENCE(days) -> nó đếm 1, 2, 3…; phải bắt đầu từ ngày ở settings!D2", {"A2": f"=LET(d,SEQUENCE(settings!$E$2),HSTACK(d,SUMIFS({AMT},{DT_},d)))"}),
            "typed_length": ("Types 7 days -> the number of days is settings!E2 and changes between tests", "Gõ tay 7 ngày -> số ngày là settings!E2 và thay đổi giữa các test", {"A2": f"=LET(d,SEQUENCE(7,1,settings!$D$2,1),HSTACK(d,SUMIFS({AMT},{DT_},d)))"}),
            "counts_orders": ("Counts the orders (COUNTIFS) -> the table shows revenue, the sum of amount", "Đếm số đơn (COUNTIFS) -> bảng hiển thị doanh thu, tức tổng số tiền", {"A2": f"=LET(d,SEQUENCE(settings!$E$2,1,settings!$D$2,1),HSTACK(d,COUNTIFS({DT_},d)))"}),
        },
        reference=ref708,
        formats={"A": {"format": "date"}, "B": MONEY},
        context_en=CONTEXT_EN + " The daily chart needs one row per calendar day, including days without orders.",
        context_vi=CONTEXT_VI + " Biểu đồ theo ngày cần mỗi ngày lịch một dòng, kể cả ngày không có đơn.",
        rules=[
            ("Column A starts at `settings!$D$2` (a date) and goes up by 1 day: `SEQUENCE(rows, 1, start, 1)`.", "Cột A bắt đầu từ `settings!$D$2` (một ngày) và tăng mỗi lần 1 ngày: `SEQUENCE(số_dòng, 1, bắt_đầu, 1)`.", "starts_at_one"),
            ("The number of rows is `settings!$E$2`.", "Số dòng là `settings!$E$2`.", "typed_length"),
            ("Column B = revenue: `SUMIFS` of `amount` for each day of the list (one formula: `LET` + `HSTACK`).", "Cột B = doanh thu: `SUMIFS` của `amount` cho từng ngày trong danh sách (một công thức: `LET` + `HSTACK`).", "counts_orders"),
        ],
        approach_en=[
            "`SEQUENCE(rows, columns, start, step)` generates numbers; dates are numbers, so it generates days.",
            "`LET(d, SEQUENCE(settings!$E$2,1,settings!$D$2,1), …)` names the list of days.",
            f"`=LET(d,SEQUENCE(settings!$E$2,1,settings!$D$2,1),HSTACK(d,SUMIFS({AMT},{DT_},d)))` in A2: one revenue per day (0 when there was no order).",
        ],
        approach_vi=[
            "`SEQUENCE(số_dòng, số_cột, bắt_đầu, bước)` tạo dãy số; ngày là số nên nó tạo ra các ngày.",
            "`LET(d, SEQUENCE(settings!$E$2,1,settings!$D$2,1), …)` đặt tên cho danh sách ngày.",
            f"`=LET(d,SEQUENCE(settings!$E$2,1,settings!$D$2,1),HSTACK(d,SUMIFS({AMT},{DT_},d)))` ở A2: mỗi ngày một doanh thu (0 nếu ngày đó không có đơn).",
        ],
        insight_en="Why would a chart built only from days that have orders be misleading?",
        insight_vi="Vì sao biểu đồ chỉ dựng từ những ngày có đơn sẽ gây hiểu lầm?",
        required_functions=["SEQUENCE", "SUMIFS", "HSTACK"],
    )
)

LET_F = f"=LET(f,{CITY}=settings!$A$2,ROUND(SUM(FILTER({AMT},f))/SUM(FILTER({TIX},f)),2))"
P.append(
    summary(
        sheets=[SALES, SETTINGS],
        slug="excel-709-average-ticket-price-with-let",
        title="Average Ticket Price with LET",
        title_vi="Giá vé trung bình với LET",
        difficulty="hard",
        tags=["let", "filter", "weighted-average"],
        build=b709,
        cols=[
            (Col("city", "text", "The city of settings!A2", "Thành phố ở settings!A2"), "=settings!$A$2"),
            (Col("avg_ticket_price", "number", "Total amount ÷ total tickets of the city, 2 decimals", "Tổng số tiền ÷ tổng số vé của thành phố, 2 chữ số thập phân"), LET_F),
        ],
        wrong={
            "average_of_ratios": ("Averages amount/tickets order by order -> a 1-ticket order weighs as much as an 8-ticket order; divide the totals", "Lấy trung bình amount/tickets theo từng đơn -> đơn 1 vé nặng ký như đơn 8 vé; phải chia hai tổng", {"B": f"=LET(f,{CITY}=settings!$A$2,ROUND(AVERAGE(FILTER({AMT}/{TIX},f)),2))"}),
            "not_filtered": ("Uses every order -> only the orders of the city count", "Dùng mọi đơn -> chỉ tính các đơn của thành phố đó", {"B": f"=ROUND(SUM({AMT})/SUM({TIX}),2)"}),
            "no_round": ("Does not round -> the price is shown to the cent", "Không làm tròn -> giá hiển thị tới cent", {"B": f"=LET(f,{CITY}=settings!$A$2,SUM(FILTER({AMT},f))/SUM(FILTER({TIX},f)))"}),
        },
        reference=ref709,
        round_inputs=lambda f: [(s(f)[s(f).city == f["settings"].iloc[0].city].amount.sum() / s(f)[s(f).city == f["settings"].iloc[0].city].tickets.sum(), 2)],
        formats={"B": MONEY},
        context_en=CONTEXT_EN + " What did one ticket cost on average in the city of `settings!A2`?",
        context_vi=CONTEXT_VI + " Trung bình một vé ở thành phố `settings!A2` có giá bao nhiêu?",
        rules=[
            ("Average ticket price = **total amount ÷ total tickets** (weighted), not the average of each order's price.", "Giá vé trung bình = **tổng số tiền ÷ tổng số vé** (có trọng số), không phải trung bình giá của từng đơn.", "average_of_ratios"),
            ("Only the orders of the city of `settings!$A$2` (`FILTER`).", "Chỉ các đơn của thành phố ở `settings!$A$2` (`FILTER`).", "not_filtered"),
            ("Round to **2 decimals**. Use `LET` to compute the city test once and reuse it.", "Làm tròn **2 chữ số thập phân**. Dùng `LET` để tính điều kiện thành phố một lần rồi dùng lại.", "no_round"),
        ],
        approach_en=[
            "`LET(name, value, calculation)` gives a name to an intermediate result inside one formula.",
            f"`f` = the TRUE/FALSE array `{CITY}=settings!$A$2`; then `SUM(FILTER({AMT},f))` and `SUM(FILTER({TIX},f))`.",
            f"B2: `{LET_F}`.",
        ],
        approach_vi=[
            "`LET(tên, giá_trị, phép_tính)` đặt tên cho một kết quả trung gian bên trong một công thức.",
            f"`f` = mảng TRUE/FALSE `{CITY}=settings!$A$2`; rồi `SUM(FILTER({AMT},f))` và `SUM(FILTER({TIX},f))`.",
            f"B2: `{LET_F}`.",
        ],
        insight_en="Compute both averages (weighted and per order). Which one would you show to a sponsor, and why?",
        insight_vi="Tính cả hai giá trị trung bình (có trọng số và theo từng đơn). Bạn sẽ đưa con số nào cho nhà tài trợ, vì sao?",
        required_functions=["LET", "FILTER"],
    )
)

UQ = f"UNIQUE({EV})"
P.append(
    table(
        **COMMON,
        slug="excel-710-event-leaderboard",
        title="Event Leaderboard (Case Study)",
        title_vi="Bảng xếp hạng sự kiện (tình huống tổng hợp)",
        difficulty="hard",
        tags=["sortby", "unique", "sumifs", "let", "hstack"],
        build=b710,
        cols=[C_EV, Col("revenue", "number", "Total amount of the event", "Tổng số tiền của sự kiện")],
        solution={"A2": f"=LET(e,{UQ},t,SUMIFS({AMT},{EV},e),SORTBY(HSTACK(e,t),t,-1))"},
        wrong={
            "duplicates": ("Uses the raw event column instead of UNIQUE -> each event appears once per order", "Dùng cột sự kiện gốc thay vì UNIQUE -> mỗi sự kiện xuất hiện một lần cho mỗi đơn", {"A2": f"=LET(e,{EV},t,SUMIFS({AMT},{EV},e),SORTBY(HSTACK(e,t),t,-1))"}),
            "alphabetical": ("Sorts A→Z -> a leaderboard is sorted by total revenue, highest first", "Sắp A→Z -> bảng xếp hạng được sắp theo tổng doanh thu, cao nhất đứng đầu", {"A2": f"=LET(e,{UQ},t,SUMIFS({AMT},{EV},e),SORT(HSTACK(e,t)))"}),
            "misaligned_totals": ("Sorts the events but not the totals -> each total sits next to the wrong event; sort the two columns together", "Sắp sự kiện nhưng không sắp tổng -> mỗi tổng nằm cạnh sai sự kiện; phải sắp hai cột cùng nhau", {"A2": f"=LET(e,{UQ},t,SUMIFS({AMT},{EV},e),HSTACK(SORTBY(e,t,-1),t))"}),
        },
        reference=ref710,
        formats={"A": {"width": 170}, "B": MONEY},
        context_en=CONTEXT_EN + " The homepage shows a leaderboard: events by total revenue, best first.",
        context_vi=CONTEXT_VI + " Trang chủ hiển thị bảng xếp hạng: sự kiện theo tổng doanh thu, cao nhất đứng đầu.",
        rules=[
            ("One row per event: sort the **UNIQUE** list, not the raw column.", "Mỗi sự kiện một dòng: sắp danh sách **UNIQUE**, không phải cột gốc.", "duplicates"),
            ("Order by total revenue, highest first (`SORTBY(…, totals, -1)`), not alphabetically.", "Thứ tự theo tổng doanh thu, cao nhất đứng đầu (`SORTBY(…, tổng, -1)`), không theo chữ cái.", "alphabetical"),
            ("Sort the two columns **together**: `SORTBY(HSTACK(e, t), t, -1)`, so each total stays next to its event.", "Sắp hai cột **cùng nhau**: `SORTBY(HSTACK(e, t), t, -1)`, để mỗi tổng luôn nằm cạnh sự kiện của nó.", "misaligned_totals"),
        ],
        approach_en=[
            f"`{UQ}` is the list; `SUMIFS({AMT},{EV},{UQ})` is the total of each item of that list, in the same order.",
            "`LET(e, …, t, …)` names the list and its totals; `HSTACK(e, t)` builds the 2-column table.",
            f"A2: `=LET(e,{UQ},t,SUMIFS({AMT},{EV},e),SORTBY(HSTACK(e,t),t,-1))` sorts the whole table by the totals.",
        ],
        approach_vi=[
            f"`{UQ}` là danh sách; `SUMIFS({AMT},{EV},{UQ})` là tổng của từng phần tử trong danh sách đó, cùng thứ tự.",
            "`LET(e, …, t, …)` đặt tên cho danh sách và tổng của nó; `HSTACK(e, t)` dựng bảng 2 cột.",
            f"A2: `=LET(e,{UQ},t,SUMIFS({AMT},{EV},e),SORTBY(HSTACK(e,t),t,-1))` sắp cả bảng theo tổng.",
        ],
        insight_en="Which events bring most of the revenue? Would you add more dates for them or promote the weaker ones?",
        insight_vi="Sự kiện nào mang về phần lớn doanh thu? Bạn sẽ tăng suất diễn cho chúng hay quảng bá các sự kiện yếu hơn?",
        required_functions=["SORTBY", "UNIQUE", "SUMIFS", "LET", "HSTACK"],
    )
)


if __name__ == "__main__":
    raise SystemExit(main(TOPIC["slug"], TOPIC, P))
