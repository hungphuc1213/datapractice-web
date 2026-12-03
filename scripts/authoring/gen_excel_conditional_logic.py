# scripts/authoring/gen_excel_conditional_logic.py
# ruff: noqa: E501  (problem texts: long EN/VI strings are kept on one line)
"""Generate the Excel topic `excel-conditional-logic` (excel-201..210): Conditional Logic.

    python scripts/authoring/gen_excel_conditional_logic.py            # write problems/excel-conditional-logic/
    python scripts/authoring/gen_excel_conditional_logic.py --check    # Univer vs pandas + traps (tools container)

Dataset: FreshCart, an invented grocery-delivery start-up. 12 orders (rows 2-13) and one settings row on every
test; each test plants the case that exposes its requirement's usual mistake (a value exactly on a threshold,
a blank rating, a cancelled order…).
"""

from __future__ import annotations

import random
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from excel_authoring import TOPIC_TITLE, Col, Sheet, Tables, main, money, rowwise, xround

TOPIC = {
    "slug": "excel-conditional-logic",
    "title": "Conditional Logic",
    "order": 202,
    "course": "excel",
    "description": "IF, nested IF, IFS, AND, OR, NOT, SWITCH, IFERROR: turn business rules into formulas, handle thresholds, blanks and errors.",
    "title_vi": "Logic điều kiện",
    "description_vi": "IF, IF lồng nhau, IFS, AND, OR, NOT, SWITCH, IFERROR: biến quy tắc kinh doanh thành công thức, xử lý ngưỡng, ô trống và lỗi.",
}
TOPIC_TITLE.update(en=TOPIC["title"], vi=TOPIC["title_vi"])

N = 12
ROWS = range(2, N + 2)
LAST = N + 1

ORDERS = Sheet(
    "orders",
    [
        Col("order_id", "INTEGER", "Order ID", "Mã đơn hàng"),
        Col("customer_tier", "TEXT", "Loyalty tier: Gold, Silver or Basic", "Hạng khách hàng: Gold, Silver hoặc Basic"),
        Col("order_value", "NUMERIC(8,2)", "Basket value (USD)", "Giá trị giỏ hàng (USD)"),
        Col("items", "INTEGER", "Number of items (0 = gift card only)", "Số món hàng (0 = chỉ mua thẻ quà tặng)"),
        Col("delivery_km", "NUMERIC(8,2)", "Distance from the warehouse (km)", "Khoảng cách từ kho (km)"),
        Col("rating", "INTEGER", "Customer rating 1-5 (blank = not rated)", "Đánh giá của khách 1-5 (trống = chưa đánh giá)"),
        Col("status", "TEXT", "Delivered, Late or Cancelled", "Delivered, Late hoặc Cancelled"),
        Col("promised_min", "INTEGER", "Delivery time promised (minutes)", "Thời gian giao đã hứa (phút)"),
        Col("actual_min", "INTEGER", "Actual delivery time (minutes)", "Thời gian giao thực tế (phút)"),
    ],
    f"{N} orders in rows 2-{LAST} on every test",
    f"{N} đơn hàng ở dòng 2-{LAST} trên mọi test",
)
SETTINGS = Sheet(
    "settings",
    [
        Col("free_ship_min", "NUMERIC(8,2)", "Basket value from which delivery is free (USD)", "Giá trị giỏ hàng từ đó được miễn phí giao (USD)"),
        Col("big_order_min", "NUMERIC(8,2)", "Basket value of a big order (USD)", "Giá trị giỏ hàng của một đơn lớn (USD)"),
    ],
    "one row (row 2): current business rules",
    "một dòng (dòng 2): các quy tắc kinh doanh hiện tại",
)

CONTEXT_EN = (
    "You are the Data Analyst of **FreshCart**, a (fictional) grocery-delivery start-up. Operations export the "
    "day's orders to a workbook and ask you to turn their business rules into formulas."
)
CONTEXT_VI = (
    "Bạn là Data Analyst của **FreshCart**, một start-up giao hàng tạp hóa (hư cấu). Bộ phận vận hành xuất các đơn "
    "trong ngày ra workbook và nhờ bạn biến các quy tắc kinh doanh thành công thức."
)
LAYOUT_EN = "One answer row per order, in the order of the `orders` sheet (Answer row 2 = `orders` row 2); `order_id` is a reference to `orders!A2`, `orders!A3`… (do not type the IDs)."
LAYOUT_VI = "Mỗi đơn hàng một dòng đáp án, theo thứ tự của sheet `orders` (dòng 2 của Answer = dòng 2 của `orders`); `order_id` là tham chiếu tới `orders!A2`, `orders!A3`… (không gõ tay mã)."
OID = Col("order_id", "number", "`order_id` of the same row of `orders`", "`order_id` ở cùng dòng của `orders`")
OID_F = "=orders!A{r}"

# --- data ------------------------------------------------------------------------------------------


def orders(rng: random.Random) -> list[dict[str, object]]:
    first = rng.randrange(5000, 9000)
    rows = []
    for i in range(N):
        promised = rng.choice([30, 35, 40, 45, 50, 60])
        actual = promised + rng.choice([-8, -5, -3, -1, 2, 4, 7, 12, 18, 25])
        status = rng.choices(["Delivered", "Late", "Cancelled"], [7, 2, 1])[0]
        if status == "Late" and actual <= promised:
            actual = promised + rng.randint(3, 25)
        rows.append(
            {
                "order_id": first + i,
                "customer_tier": rng.choices(["Gold", "Silver", "Basic"], [2, 3, 4])[0],
                "order_value": money(rng, 8, 180),
                "items": rng.randint(1, 9),
                "delivery_km": round(rng.uniform(0.6, 14.8), 1),
                "rating": None if rng.random() < 0.15 else rng.randint(1, 5),
                "status": status,
                "promised_min": promised,
                "actual_min": actual,
            }
        )
    return rows


def settings(rng: random.Random) -> list[dict[str, object]]:
    return [{"free_ship_min": rng.choice([50.0, 60.0, 75.0]), "big_order_min": rng.choice([100.0, 120.0, 150.0])}]


def pick(rng: random.Random, rows: list[dict[str, object]], start: int = 0, avoid: set[int] | None = None) -> dict[str, object]:
    """A random order (index >= start, not in avoid); the index is remembered in avoid."""
    avoid = avoid if avoid is not None else set()
    i = rng.choice([k for k in range(start, len(rows)) if k not in avoid])
    avoid.add(i)
    return rows[i]


def data(rng: random.Random) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    return orders(rng), settings(rng)


# 201: equal to threshold / small orders after row 2 / cancelled
def b201(rng: random.Random, idx: int) -> Tables:
    o, s = data(rng)
    free = float(s[0]["free_ship_min"])  # type: ignore[arg-type]
    used: set[int] = set()
    for r in o:
        if r["status"] == "Cancelled":
            r["status"] = "Delivered"
    if idx == 0:
        r = pick(rng, o, 0, used)
        r["order_value"] = free
    for _ in range(3):  # small baskets after row 2 (a relative settings!A2 would compare them with a blank)
        pick(rng, o, 1, used)["order_value"] = money(rng, 8, free - 5)
    if idx == 2:
        for _ in range(2):
            r = pick(rng, o, 0, used)
            r["status"] = "Cancelled"
            r["order_value"] = money(rng, free + 5, 170)
    return {"orders": o, "settings": s}


# 202: big order close by / exactly 5 km / far small orders
def b202(rng: random.Random, idx: int) -> Tables:
    o, s = data(rng)
    free = float(s[0]["free_ship_min"])  # type: ignore[arg-type]
    used: set[int] = set()
    if idx == 0:
        r = pick(rng, o, 0, used)
        r["order_value"], r["delivery_km"] = money(rng, free + 5, 170), round(rng.uniform(0.8, 4.5), 1)
    if idx == 1:
        r = pick(rng, o, 0, used)
        r["order_value"], r["delivery_km"] = money(rng, 8, free - 5), 5.0
    for _ in range(2):
        r = pick(rng, o, 0, used)
        r["order_value"], r["delivery_km"] = money(rng, 8, free - 5), round(rng.uniform(6, 14), 1)
    return {"orders": o, "settings": s}


# 203: gold small + basic big / gold exactly on threshold / gold small after row 2
def b203(rng: random.Random, idx: int) -> Tables:
    o, s = data(rng)
    big = float(s[0]["big_order_min"])  # type: ignore[arg-type]
    used: set[int] = set()
    r = pick(rng, o, 0, used)
    r["customer_tier"], r["order_value"] = "Gold", money(rng, big + 5, 190)
    if idx == 0:
        r = pick(rng, o, 0, used)
        r["customer_tier"], r["order_value"] = "Gold", money(rng, 10, big - 20)
        r = pick(rng, o, 0, used)
        r["customer_tier"], r["order_value"] = "Basic", money(rng, big + 5, 190)
    if idx == 1:
        r = pick(rng, o, 0, used)
        r["customer_tier"], r["order_value"] = "Gold", big
    if idx == 2:
        for _ in range(2):
            r = pick(rng, o, 1, used)
            r["customer_tier"], r["order_value"] = "Gold", money(rng, 10, big - 20)
    return {"orders": o, "settings": s}


# 204: cancelled with a good rating / rating exactly 2 / blank ratings
def b204(rng: random.Random, idx: int) -> Tables:
    o, s = data(rng)
    used: set[int] = set()
    for r in o:
        if r["status"] == "Cancelled":
            r["status"] = "Delivered"
    r = pick(rng, o, 0, used)
    r["status"], r["rating"] = "Cancelled", rng.randint(4, 5) if idx == 0 else None
    if idx == 1:
        r = pick(rng, o, 0, used)
        r["status"], r["rating"] = "Delivered", 2
    if idx == 2:
        for _ in range(2):
            r = pick(rng, o, 0, used)
            r["status"], r["rating"] = rng.choice(["Delivered", "Late"]), None
    return {"orders": o, "settings": s}


def b_ratings(rng: random.Random, idx: int) -> Tables:
    o, s = data(rng)
    used: set[int] = set()
    plan = {0: [None, None, 5, 3], 1: [5, 4, 4, None], 2: [1, 2, 4, None]}[idx]
    for v in plan:
        pick(rng, o, 0, used)["rating"] = v
    return {"orders": o, "settings": s}


def b206(rng: random.Random, idx: int) -> Tables:
    o, s = data(rng)
    used: set[int] = set()
    for t in ["Gold", "Silver", "Basic", "Basic"]:
        pick(rng, o, 0, used)["customer_tier"] = t
    return {"orders": o, "settings": s}


def b207(rng: random.Random, idx: int) -> Tables:
    o, s = data(rng)
    used: set[int] = set()
    for r in o:
        r["items"] = rng.choice([3, 6, 7, 9, 11, 13])
    if idx == 1:
        for _ in range(2):
            pick(rng, o, 0, used)["items"] = 0
    return {"orders": o, "settings": s}


def b208(rng: random.Random, idx: int) -> Tables:
    o, s = data(rng)
    used: set[int] = set()
    for tier in ["Gold", "Silver"]:
        r = pick(rng, o, 0, used)
        r["status"], r["customer_tier"] = "Late", tier
        r["actual_min"] = int(r["promised_min"]) + rng.randint(5, 25)  # type: ignore[call-overload]
    if idx == 2:
        for _ in range(2):
            pick(rng, o, 0, used)["status"] = "Cancelled"
    return {"orders": o, "settings": s}


def b209(rng: random.Random, idx: int) -> Tables:
    o, s = data(rng)
    used: set[int] = set()
    if idx == 0:
        r = pick(rng, o, 0, used)
        r["actual_min"] = r["promised_min"]
    if idx == 1:
        r = pick(rng, o, 0, used)
        r["actual_min"] = int(r["promised_min"]) + 10  # type: ignore[call-overload]
    for _ in range(2):
        r = pick(rng, o, 0, used)
        r["actual_min"] = int(r["promised_min"]) + rng.randint(14, 30)  # type: ignore[call-overload]
    return {"orders": o, "settings": s}


def b210(rng: random.Random, idx: int) -> Tables:
    o, s = data(rng)
    used: set[int] = set()
    if idx == 0:
        for _ in range(2):
            pick(rng, o, 0, used)["delivery_km"] = None
    if idx == 1:
        pick(rng, o, 0, used)["order_value"] = 0.0
        pick(rng, o, 0, used)["order_value"] = -money(rng, 5, 40)
    if idx == 2:
        pick(rng, o, 0, used)["order_value"] = None
        pick(rng, o, 0, used)["items"] = None
    return {"orders": o, "settings": s}


# --- pandas references -----------------------------------------------------------------------------


def ref(col: str, fn) -> callable:  # type: ignore[valid-type]
    def run(f: dict[str, pd.DataFrame]) -> pd.DataFrame:
        o = f["orders"]
        s = f["settings"].iloc[0]
        return pd.DataFrame({"order_id": o.order_id, col: [fn(r, s) for r in o.itertuples(index=False)]})

    return run


def blank(v: object) -> bool:
    return v is None or (isinstance(v, float) and pd.isna(v))


def rating_label(r) -> str:  # type: ignore[no-untyped-def]
    if blank(r.rating):
        return "No rating"
    return "Excellent" if r.rating >= 5 else "Good" if r.rating >= 4 else "Fair" if r.rating >= 3 else "Poor"


def ref206(f: dict[str, pd.DataFrame]) -> pd.DataFrame:
    o = f["orders"]
    rate = o.customer_tier.map({"Gold": 0.1, "Silver": 0.05}).fillna(0)
    return pd.DataFrame({"order_id": o.order_id, "discount": [xround(v * k, 2) for v, k in zip(o.order_value, rate, strict=True)]})


def ref207(f: dict[str, pd.DataFrame]) -> pd.DataFrame:
    o = f["orders"]
    return pd.DataFrame(
        {"order_id": o.order_id, "value_per_item": [xround(v / n, 2) if n else 0 for v, n in zip(o.order_value, o["items"], strict=True)]}
    )


def ref210(f: dict[str, pd.DataFrame]) -> pd.DataFrame:
    o = f["orders"]
    out = []
    for r in o.itertuples(index=False):
        if any(blank(v) for v in (r.order_value, r.items, r.delivery_km)):
            out.append("Incomplete")
        elif r.order_value <= 0:
            out.append("Invalid")
        else:
            out.append("OK")
    return pd.DataFrame({"order_id": o.order_id, "quality": out})


# --- problems --------------------------------------------------------------------------------------

COMMON = {"sheets": [ORDERS, SETTINGS], "rows": ROWS, "layout_en": LAYOUT_EN, "layout_vi": LAYOUT_VI}
TEXT = {"width": 130}
P = []

P.append(
    rowwise(
        **COMMON,
        slug="excel-201-free-shipping-flag",
        title="Free Shipping Flag",
        title_vi="Đánh dấu đơn miễn phí giao",
        difficulty="easy",
        tags=["if", "absolute-reference"],
        build=b201,
        cols=[
            (OID, OID_F),
            (Col("shipping", "text", '"Free", "Paid", or "N/A" for a cancelled order', '"Free", "Paid", hoặc "N/A" với đơn bị hủy'), '=IF(orders!G{r}="Cancelled","N/A",IF(orders!C{r}>=settings!$A$2,"Free","Paid"))'),
        ],
        wrong={
            "strictly_greater": ("Uses > instead of >= -> a basket exactly at the threshold must be free", "Dùng > thay cho >= -> giỏ hàng đúng bằng ngưỡng cũng phải được miễn phí", {"B": '=IF(orders!G{r}="Cancelled","N/A",IF(orders!C{r}>settings!$A$2,"Free","Paid"))'}),
            "threshold_not_anchored": ("Writes settings!A2 without $ -> after filling down the threshold points to empty cells and every order looks free", "Viết settings!A2 không có $ -> khi kéo xuống ngưỡng trỏ vào ô trống nên đơn nào cũng thành miễn phí", {"B": '=IF(orders!G{r}="Cancelled","N/A",IF(orders!C{r}>=settings!A{r},"Free","Paid"))'}),
            "ignores_cancelled": ("Does not check the status first -> a cancelled order is not shipped, it must show N/A", "Không kiểm tra trạng thái trước -> đơn bị hủy không giao nên phải hiện N/A", {"B": '=IF(orders!C{r}>=settings!$A$2,"Free","Paid")'}),
        },
        reference=ref("shipping", lambda r, s: "N/A" if r.status == "Cancelled" else "Free" if r.order_value >= s.free_ship_min else "Paid"),
        formats={"B": TEXT},
        context_en=CONTEXT_EN + " The courier app needs to know which orders ship for free.",
        context_vi=CONTEXT_VI + " Ứng dụng giao hàng cần biết đơn nào được miễn phí giao.",
        rules=[
            ('A basket **equal to or above** `settings!A2` (`free_ship_min`) is `"Free"`, otherwise `"Paid"` (use `>=`).', 'Giỏ hàng **bằng hoặc lớn hơn** `settings!A2` (`free_ship_min`) là `"Free"`, ngược lại `"Paid"` (dùng `>=`).', "strictly_greater"),
            ("Read the threshold with an **absolute** reference `settings!$A$2` so it stays put when you fill down.", "Đọc ngưỡng bằng tham chiếu **tuyệt đối** `settings!$A$2` để nó đứng yên khi kéo xuống.", "threshold_not_anchored"),
            ('A **Cancelled** order shows `"N/A"` whatever its value: test the status **before** the value (nested `IF`).', 'Đơn **Cancelled** hiện `"N/A"` bất kể giá trị: kiểm tra trạng thái **trước** giá trị (`IF` lồng nhau).', "ignores_cancelled"),
        ],
        approach_en=[
            '`IF(test, value_if_true, value_if_false)`: `=IF(orders!C2>=settings!$A$2,"Free","Paid")`. Text results go in double quotes.',
            'Wrap it in a first test on the status: `=IF(orders!G2="Cancelled","N/A", <the IF above>)`. The first TRUE test wins, so the special case comes first.',
            "Add `=orders!A2` in A2 and fill both cells down to row 13: `C2` and `G2` move, `$A$2` stays.",
        ],
        approach_vi=[
            '`IF(điều kiện, giá trị nếu đúng, giá trị nếu sai)`: `=IF(orders!C2>=settings!$A$2,"Free","Paid")`. Kết quả dạng chữ đặt trong ngoặc kép.',
            'Bọc nó trong một phép thử trạng thái: `=IF(orders!G2="Cancelled","N/A", <IF ở trên>)`. Điều kiện đúng đầu tiên thắng nên trường hợp đặc biệt đi trước.',
            "Thêm `=orders!A2` ở A2 rồi kéo cả hai ô xuống tới dòng 13: `C2` và `G2` dịch theo, `$A$2` đứng yên.",
        ],
        insight_en="How many orders are just below the free-shipping threshold (within 5 USD)? What would raising or lowering the threshold do to basket sizes?",
        insight_vi="Có bao nhiêu đơn chỉ thiếu dưới 5 USD là được miễn phí giao? Tăng hoặc giảm ngưỡng sẽ ảnh hưởng thế nào tới giá trị giỏ hàng?",
        required_functions=["IF"],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-202-shipping-fee-tiers",
        title="Shipping Fee Tiers",
        title_vi="Phí giao theo bậc",
        difficulty="medium",
        tags=["ifs", "order-of-tests"],
        build=b202,
        cols=[
            (OID, OID_F),
            (Col("shipping_fee", "number", "0, 2.5 or 4.5 USD", "0, 2.5 hoặc 4.5 USD"), "=IFS(orders!C{r}>=settings!$A$2,0,orders!E{r}<=5,2.5,TRUE,4.5)"),
        ],
        wrong={
            "distance_first": ("Tests the distance before the free-shipping rule -> a big basket close by gets charged 2.5", "Kiểm tra khoảng cách trước quy tắc miễn phí -> giỏ hàng lớn ở gần bị tính 2.5", {"B": "=IFS(orders!E{r}<=5,2.5,orders!C{r}>=settings!$A$2,0,TRUE,4.5)"}),
            "strict_distance": ("Uses < 5 -> an address exactly 5 km away is still in the near zone", "Dùng < 5 -> địa chỉ cách đúng 5 km vẫn thuộc vùng gần", {"B": "=IFS(orders!C{r}>=settings!$A$2,0,orders!E{r}<5,2.5,TRUE,4.5)"}),
            "no_default": ("Has no final TRUE branch -> far, small orders match no test and show #N/A", "Thiếu nhánh TRUE cuối -> đơn nhỏ ở xa không khớp điều kiện nào và hiện #N/A", {"B": "=IFS(orders!C{r}>=settings!$A$2,0,orders!E{r}<=5,2.5)"}),
        },
        reference=ref("shipping_fee", lambda r, s: 0 if r.order_value >= s.free_ship_min else 2.5 if r.delivery_km <= 5 else 4.5),
        context_en=CONTEXT_EN + " The fee rule: free from `free_ship_min`; otherwise 2.5 USD up to 5 km and 4.5 USD beyond.",
        context_vi=CONTEXT_VI + " Quy tắc phí: miễn phí từ `free_ship_min`; ngược lại 2.5 USD trong phạm vi 5 km và 4.5 USD nếu xa hơn.",
        rules=[
            ("The free-shipping rule (`order_value` >= `settings!$A$2` -> 0) wins over the distance: test it **first**.", "Quy tắc miễn phí (`order_value` >= `settings!$A$2` -> 0) được ưu tiên hơn khoảng cách: kiểm tra nó **trước tiên**.", "distance_first"),
            ("Otherwise 2.5 when `delivery_km` is **at most 5** (`<= 5`, 5 km included).", "Ngược lại 2.5 khi `delivery_km` **tối đa 5** (`<= 5`, tính cả 5 km).", "strict_distance"),
            ("Every other order pays 4.5: end the `IFS` with `TRUE, 4.5` so no order is left without a fee.", "Mọi đơn còn lại trả 4.5: kết thúc `IFS` bằng `TRUE, 4.5` để không đơn nào thiếu phí.", "no_default"),
        ],
        approach_en=[
            "`IFS(test1, value1, test2, value2, …)` returns the value of the **first** TRUE test, so put the strongest rule first.",
            "`=IFS(orders!C2>=settings!$A$2,0,orders!E2<=5,2.5,TRUE,4.5)`: `TRUE` as the last test is the 'else'.",
            "Fill down to row 13 with `=orders!A2` beside it.",
        ],
        approach_vi=[
            "`IFS(đk1, giá trị1, đk2, giá trị2, …)` trả về giá trị của điều kiện TRUE **đầu tiên**, nên quy tắc mạnh nhất đặt trước.",
            "`=IFS(orders!C2>=settings!$A$2,0,orders!E2<=5,2.5,TRUE,4.5)`: `TRUE` ở cuối đóng vai 'ngược lại'.",
            "Kéo xuống tới dòng 13, bên cạnh là `=orders!A2`.",
        ],
        insight_en="Which zone (free, near, far) brings in the most fee revenue today? Does the far fee cover the extra distance?",
        insight_vi="Vùng nào (miễn phí, gần, xa) mang về nhiều phí giao nhất hôm nay? Phí vùng xa có bù được quãng đường thêm không?",
        required_functions=["IFS"],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-203-priority-gold-orders",
        title="Priority for Big Gold Orders",
        title_vi="Ưu tiên đơn lớn của khách Gold",
        difficulty="easy",
        tags=["and", "if"],
        build=b203,
        cols=[
            (OID, OID_F),
            (Col("handling", "text", '"Priority" or "Normal"', '"Priority" hoặc "Normal"'), '=IF(AND(orders!B{r}="Gold",orders!C{r}>=settings!$B$2),"Priority","Normal")'),
        ],
        wrong={
            "or_instead_of_and": ("Uses OR -> every Gold order and every big order would be Priority; both conditions are required", "Dùng OR -> mọi đơn Gold và mọi đơn lớn đều thành Priority; cần cả hai điều kiện", {"B": '=IF(OR(orders!B{r}="Gold",orders!C{r}>=settings!$B$2),"Priority","Normal")'}),
            "strictly_greater": ("Uses > -> a Gold basket exactly at big_order_min is a big order", "Dùng > -> giỏ hàng Gold đúng bằng big_order_min vẫn là đơn lớn", {"B": '=IF(AND(orders!B{r}="Gold",orders!C{r}>settings!$B$2),"Priority","Normal")'}),
            "threshold_not_anchored": ("Writes settings!B2 without $ -> below row 2 the threshold is an empty cell and every Gold order passes", "Viết settings!B2 không có $ -> dưới dòng 2 ngưỡng là ô trống nên mọi đơn Gold đều đạt", {"B": '=IF(AND(orders!B{r}="Gold",orders!C{r}>=settings!B{r}),"Priority","Normal")'}),
        },
        reference=ref("handling", lambda r, s: "Priority" if r.customer_tier == "Gold" and r.order_value >= s.big_order_min else "Normal"),
        formats={"B": TEXT},
        context_en=CONTEXT_EN + " Gold customers with a big basket get a priority picker.",
        context_vi=CONTEXT_VI + " Khách Gold có giỏ hàng lớn được ưu tiên người soạn hàng.",
        rules=[
            ("`Priority` needs **both** conditions: tier is Gold **and** the basket is big (`AND`).", "`Priority` cần **cả hai** điều kiện: hạng Gold **và** giỏ hàng lớn (`AND`).", "or_instead_of_and"),
            ("A big basket is `order_value` **>=** `big_order_min` (the threshold itself counts).", "Giỏ hàng lớn là `order_value` **>=** `big_order_min` (bằng ngưỡng cũng tính).", "strictly_greater"),
            ("Read `big_order_min` from `settings!$B$2` (absolute) so every row compares with the same threshold.", "Đọc `big_order_min` từ `settings!$B$2` (tuyệt đối) để mọi dòng so với cùng một ngưỡng.", "threshold_not_anchored"),
        ],
        approach_en=[
            '`AND(test1, test2)` is TRUE only when every test is TRUE: `AND(orders!B2="Gold",orders!C2>=settings!$B$2)`.',
            'Use it as the test of an IF: `=IF(AND(…),"Priority","Normal")`. Text comparison is not case-sensitive in Excel.',
            "Fill down to row 13.",
        ],
        approach_vi=[
            '`AND(đk1, đk2)` chỉ TRUE khi mọi điều kiện đều TRUE: `AND(orders!B2="Gold",orders!C2>=settings!$B$2)`.',
            'Dùng nó làm điều kiện của IF: `=IF(AND(…),"Priority","Normal")`. So sánh chữ trong Excel không phân biệt hoa thường.',
            "Kéo xuống tới dòng 13.",
        ],
        insight_en="How many orders are Priority today, and what share of the revenue do they carry?",
        insight_vi="Hôm nay có bao nhiêu đơn Priority và chúng chiếm bao nhiêu phần doanh thu?",
        required_functions=["AND"],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-204-orders-to-review",
        title="Orders to Review",
        title_vi="Đơn cần xem lại",
        difficulty="medium",
        tags=["or", "and", "blank-cells"],
        build=b204,
        cols=[
            (OID, OID_F),
            (Col("review", "text", '"Review" or "OK"', '"Review" hoặc "OK"'), '=IF(OR(orders!G{r}="Cancelled",AND(orders!F{r}<>"",orders!F{r}<=2)),"Review","OK")'),
        ],
        wrong={
            "and_instead_of_or": ("Requires a cancellation AND a low rating -> either reason alone is enough", "Đòi vừa bị hủy VÀ vừa đánh giá thấp -> chỉ một lý do là đủ", {"B": '=IF(AND(orders!G{r}="Cancelled",orders!F{r}<>"",orders!F{r}<=2),"Review","OK")'}),
            "strict_low_rating": ("Uses rating < 2 -> a rating of 2 is a low rating too", "Dùng rating < 2 -> đánh giá 2 cũng là thấp", {"B": '=IF(OR(orders!G{r}="Cancelled",AND(orders!F{r}<>"",orders!F{r}<2)),"Review","OK")'}),
            "blank_is_low": ("Does not exclude blank ratings -> Excel treats a blank as 0, so unrated orders look like bad ratings", "Không loại đánh giá trống -> Excel coi ô trống là 0 nên đơn chưa đánh giá trông như bị chê", {"B": '=IF(OR(orders!G{r}="Cancelled",orders!F{r}<=2),"Review","OK")'}),
        },
        reference=ref("review", lambda r, s: "Review" if r.status == "Cancelled" or (not blank(r.rating) and r.rating <= 2) else "OK"),
        formats={"B": TEXT},
        context_en=CONTEXT_EN + " Customer care calls back every cancelled order and every order with a low rating (1 or 2 stars).",
        context_vi=CONTEXT_VI + " Bộ phận CSKH gọi lại mọi đơn bị hủy và mọi đơn bị đánh giá thấp (1 hoặc 2 sao).",
        rules=[
            ("`Review` when the order is Cancelled **or** has a low rating: one reason is enough (`OR`).", "`Review` khi đơn bị Cancelled **hoặc** bị đánh giá thấp: một lý do là đủ (`OR`).", "and_instead_of_or"),
            ("A low rating is **1 or 2** stars (`<= 2`).", "Đánh giá thấp là **1 hoặc 2** sao (`<= 2`).", "strict_low_rating"),
            ('A **blank** rating is "not rated", not a low rating: `AND(orders!F2<>"",orders!F2<=2)`.', 'Đánh giá **trống** là "chưa đánh giá", không phải đánh giá thấp: `AND(orders!F2<>"",orders!F2<=2)`.', "blank_is_low"),
        ],
        approach_en=[
            "`OR(test1, test2)` is TRUE when at least one test is TRUE.",
            'In Excel a blank cell compares like 0, so `F2<=2` is TRUE for a blank. Guard it: `AND(orders!F2<>"",orders!F2<=2)`.',
            '`=IF(OR(orders!G2="Cancelled",AND(orders!F2<>"",orders!F2<=2)),"Review","OK")`, then fill down.',
        ],
        approach_vi=[
            "`OR(đk1, đk2)` TRUE khi có ít nhất một điều kiện TRUE.",
            'Trong Excel ô trống được so như số 0 nên `F2<=2` là TRUE với ô trống. Chặn lại: `AND(orders!F2<>"",orders!F2<=2)`.',
            '`=IF(OR(orders!G2="Cancelled",AND(orders!F2<>"",orders!F2<=2)),"Review","OK")`, rồi kéo xuống.',
        ],
        insight_en="Without the blank check, how many extra calls would customer care make today? Why is a blank not the same as a 0?",
        insight_vi="Nếu không kiểm tra ô trống, CSKH sẽ gọi thừa bao nhiêu cuộc hôm nay? Vì sao ô trống khác với số 0?",
        required_functions=["OR", "AND"],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-205-rating-labels",
        title="Rating Labels",
        title_vi="Nhãn đánh giá",
        difficulty="medium",
        tags=["ifs", "blank-cells"],
        build=b_ratings,
        cols=[
            (OID, OID_F),
            (Col("rating_label", "text", "Excellent / Good / Fair / Poor / No rating", "Excellent / Good / Fair / Poor / No rating"), '=IFS(orders!F{r}="","No rating",orders!F{r}>=5,"Excellent",orders!F{r}>=4,"Good",orders!F{r}>=3,"Fair",TRUE,"Poor")'),
        ],
        wrong={
            "blank_not_handled": ('Does not test the blank first -> an unrated order (blank = 0) is labelled "Poor"', 'Không kiểm tra ô trống trước -> đơn chưa đánh giá (trống = 0) bị gắn "Poor"', {"B": '=IFS(orders!F{r}>=5,"Excellent",orders!F{r}>=4,"Good",orders!F{r}>=3,"Fair",TRUE,"Poor")'}),
            "low_first": ('Tests >= 3 before >= 4 and >= 5 -> 4 and 5 stars stop at the first test and become "Fair"', 'Kiểm tra >= 3 trước >= 4 và >= 5 -> 4 và 5 sao dừng ở điều kiện đầu và thành "Fair"', {"B": '=IFS(orders!F{r}="","No rating",orders!F{r}>=3,"Fair",orders!F{r}>=4,"Good",orders!F{r}>=5,"Excellent",TRUE,"Poor")'}),
            "no_default": ("Has no final TRUE branch -> ratings 1 and 2 match nothing and show #N/A", "Thiếu nhánh TRUE cuối -> đánh giá 1 và 2 không khớp gì và hiện #N/A", {"B": '=IFS(orders!F{r}="","No rating",orders!F{r}>=5,"Excellent",orders!F{r}>=4,"Good",orders!F{r}>=3,"Fair")'}),
        },
        reference=ref("rating_label", lambda r, s: rating_label(r)),
        formats={"B": TEXT},
        context_en=CONTEXT_EN + ' The weekly report shows ratings as words: 5 = Excellent, 4 = Good, 3 = Fair, 1-2 = Poor, blank = "No rating".',
        context_vi=CONTEXT_VI + ' Báo cáo tuần hiển thị đánh giá bằng chữ: 5 = Excellent, 4 = Good, 3 = Fair, 1-2 = Poor, trống = "No rating".',
        rules=[
            ('A blank rating is `"No rating"`: test `orders!F2=""` **first**.', 'Đánh giá trống là `"No rating"`: kiểm tra `orders!F2=""` **đầu tiên**.', "blank_not_handled"),
            ("Then test the thresholds from **high to low** (>= 5, >= 4, >= 3): the first TRUE test wins.", "Sau đó kiểm tra ngưỡng từ **cao xuống thấp** (>= 5, >= 4, >= 3): điều kiện TRUE đầu tiên thắng.", "low_first"),
            ('Every remaining rating (1 or 2) is `"Poor"`: end with `TRUE,"Poor"`.', 'Mọi đánh giá còn lại (1 hoặc 2) là `"Poor"`: kết thúc bằng `TRUE,"Poor"`.', "no_default"),
        ],
        approach_en=[
            "`IFS` reads its tests from left to right and stops at the first TRUE one.",
            'Order the tests: blank, then `>=5`, `>=4`, `>=3`, then `TRUE` for the rest: `=IFS(orders!F2="","No rating",orders!F2>=5,"Excellent",orders!F2>=4,"Good",orders!F2>=3,"Fair",TRUE,"Poor")`.',
            "Fill down to row 13.",
        ],
        approach_vi=[
            "`IFS` đọc các điều kiện từ trái sang phải và dừng ở điều kiện TRUE đầu tiên.",
            'Sắp xếp điều kiện: trống, rồi `>=5`, `>=4`, `>=3`, rồi `TRUE` cho phần còn lại: `=IFS(orders!F2="","No rating",orders!F2>=5,"Excellent",orders!F2>=4,"Good",orders!F2>=3,"Fair",TRUE,"Poor")`.',
            "Kéo xuống tới dòng 13.",
        ],
        insight_en="What share of orders is not rated at all? Can you trust an average rating when many customers skip it?",
        insight_vi="Bao nhiêu phần trăm đơn không được đánh giá? Có tin được điểm trung bình khi nhiều khách bỏ qua không?",
        required_functions=["IFS"],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-206-tier-discount",
        title="Loyalty Discount by Tier",
        title_vi="Chiết khấu theo hạng khách",
        difficulty="medium",
        tags=["switch", "round"],
        build=b206,
        cols=[
            (OID, OID_F),
            (Col("discount", "number", "Discount in USD, rounded to 2 decimals", "Tiền chiết khấu (USD), làm tròn 2 chữ số thập phân"), '=ROUND(orders!C{r}*SWITCH(orders!B{r},"Gold",0.1,"Silver",0.05,0),2)'),
        ],
        wrong={
            "rates_swapped": ("Gives Gold 5% and Silver 10% -> Gold is the higher tier", "Cho Gold 5% và Silver 10% -> Gold là hạng cao hơn", {"B": '=ROUND(orders!C{r}*SWITCH(orders!B{r},"Gold",0.05,"Silver",0.1,0),2)'}),
            "no_default": ("Has no default value -> Basic customers match nothing and show #N/A instead of 0", "Thiếu giá trị mặc định -> khách Basic không khớp gì và hiện #N/A thay vì 0", {"B": '=ROUND(orders!C{r}*SWITCH(orders!B{r},"Gold",0.1,"Silver",0.05),2)'}),
            "no_round": ("Does not round -> money is shown to the cent (2 decimals)", "Không làm tròn -> tiền phải hiển thị tới cent (2 chữ số thập phân)", {"B": '=orders!C{r}*SWITCH(orders!B{r},"Gold",0.1,"Silver",0.05,0)'}),
        },
        reference=ref206,
        round_inputs=lambda f: [(v * {"Gold": 0.1, "Silver": 0.05}.get(t, 0), 2) for v, t in zip(f["orders"].order_value, f["orders"].customer_tier, strict=True)],
        formats={"B": {"format": "number", "decimals": 2}},
        context_en=CONTEXT_EN + " Loyalty discount: Gold 10%, Silver 5%, every other tier 0%.",
        context_vi=CONTEXT_VI + " Chiết khấu khách thân thiết: Gold 10%, Silver 5%, các hạng khác 0%.",
        rules=[
            ("Rate by tier: **Gold 10%**, **Silver 5%**; `discount` = `order_value` × rate (use `SWITCH` on `customer_tier`).", "Tỷ lệ theo hạng: **Gold 10%**, **Silver 5%**; `discount` = `order_value` × tỷ lệ (dùng `SWITCH` trên `customer_tier`).", "rates_swapped"),
            ("Any other tier (Basic…) gets **0**: give `SWITCH` a last default value.", "Mọi hạng khác (Basic…) được **0**: thêm giá trị mặc định cuối cùng cho `SWITCH`.", "no_default"),
            ("Round the discount to **2 decimals** with `ROUND(..., 2)`.", "Làm tròn chiết khấu tới **2 chữ số thập phân** bằng `ROUND(..., 2)`.", "no_round"),
        ],
        approach_en=[
            '`SWITCH(value, match1, result1, match2, result2, default)` compares one value with a list of exact matches: `SWITCH(orders!B2,"Gold",0.1,"Silver",0.05,0)`.',
            "Multiply the basket by that rate, then wrap everything in `ROUND(…,2)`.",
            "Fill down to row 13.",
        ],
        approach_vi=[
            '`SWITCH(giá trị, khớp1, kết quả1, khớp2, kết quả2, mặc định)` so một giá trị với danh sách giá trị chính xác: `SWITCH(orders!B2,"Gold",0.1,"Silver",0.05,0)`.',
            "Nhân giỏ hàng với tỷ lệ đó rồi bọc tất cả trong `ROUND(…,2)`.",
            "Kéo xuống tới dòng 13.",
        ],
        insight_en="How much discount does each tier receive today in total? Is the Gold discount paying for itself in basket size?",
        insight_vi="Hôm nay mỗi hạng nhận tổng cộng bao nhiêu chiết khấu? Chiết khấu Gold có được bù lại bằng giỏ hàng lớn hơn không?",
        required_functions=["SWITCH", "ROUND"],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-207-value-per-item",
        title="Value per Item without Errors",
        title_vi="Giá trị mỗi món không bị lỗi",
        difficulty="easy",
        tags=["iferror", "round"],
        build=b207,
        cols=[
            (OID, OID_F),
            (Col("value_per_item", "number", "order_value ÷ items, 2 decimals; 0 when items = 0", "order_value ÷ items, 2 chữ số thập phân; 0 khi items = 0"), "=IFERROR(ROUND(orders!C{r}/orders!D{r},2),0)"),
        ],
        wrong={
            "reversed": ("Divides items by the value -> it is the value divided by the number of items", "Lấy số món chia cho giá trị -> phải là giá trị chia cho số món", {"B": "=IFERROR(ROUND(orders!D{r}/orders!C{r},2),0)"}),
            "no_iferror": ("Does not catch the error -> a gift-card order (0 items) shows #DIV/0!", "Không bắt lỗi -> đơn thẻ quà tặng (0 món) hiện #DIV/0!", {"B": "=ROUND(orders!C{r}/orders!D{r},2)"}),
            "no_round": ("Does not round -> show the value per item to 2 decimals", "Không làm tròn -> giá trị mỗi món hiển thị 2 chữ số thập phân", {"B": "=IFERROR(orders!C{r}/orders!D{r},0)"}),
        },
        reference=ref207,
        round_inputs=lambda f: [(v / n, 2) for v, n in zip(f["orders"].order_value, f["orders"]["items"], strict=True) if n],
        formats={"B": {"format": "number", "decimals": 2}},
        context_en=CONTEXT_EN + " Marketing wants the average value of one item in each basket. Gift-card orders have 0 items.",
        context_vi=CONTEXT_VI + " Marketing muốn biết giá trị trung bình của một món trong mỗi giỏ hàng. Đơn thẻ quà tặng có 0 món.",
        rules=[
            ("`value_per_item` = `order_value` ÷ `items`.", "`value_per_item` = `order_value` ÷ `items`.", "reversed"),
            ("When `items` is 0 the division fails: show **0** instead of an error with `IFERROR(..., 0)`.", "Khi `items` bằng 0 phép chia bị lỗi: hiển thị **0** thay vì lỗi bằng `IFERROR(..., 0)`.", "no_iferror"),
            ("Round to **2 decimals** (`ROUND` inside `IFERROR`).", "Làm tròn **2 chữ số thập phân** (`ROUND` nằm trong `IFERROR`).", "no_round"),
        ],
        approach_en=[
            "`=ROUND(orders!C2/orders!D2,2)` works until a row has 0 items: then Excel returns `#DIV/0!`.",
            "`IFERROR(value, value_if_error)` returns the value, or the fallback when the value is an error: `=IFERROR(ROUND(orders!C2/orders!D2,2),0)`.",
            "Fill down to row 13.",
        ],
        approach_vi=[
            "`=ROUND(orders!C2/orders!D2,2)` chạy tốt cho tới khi gặp dòng 0 món: lúc đó Excel trả về `#DIV/0!`.",
            "`IFERROR(giá trị, giá trị nếu lỗi)` trả về giá trị, hoặc giá trị thay thế khi bị lỗi: `=IFERROR(ROUND(orders!C2/orders!D2,2),0)`.",
            "Kéo xuống tới dòng 13.",
        ],
        insight_en="Showing 0 for gift cards is convenient, but what happens if someone averages this column? What would be a better choice for a report?",
        insight_vi="Hiển thị 0 cho thẻ quà tặng thì tiện, nhưng chuyện gì xảy ra nếu ai đó lấy trung bình cột này? Lựa chọn nào tốt hơn cho báo cáo?",
        required_functions=["IFERROR", "ROUND"],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-208-late-delivery-voucher",
        title="Late Delivery Voucher",
        title_vi="Voucher bù giao trễ",
        difficulty="medium",
        tags=["nested-if"],
        build=b208,
        cols=[
            (OID, OID_F),
            (Col("voucher", "number", "10 (late, Gold), 5 (late, other tier) or 0", "10 (trễ, Gold), 5 (trễ, hạng khác) hoặc 0"), '=IF(orders!G{r}="Late",IF(orders!B{r}="Gold",10,5),0)'),
        ],
        wrong={
            "everyone": ("Gives a voucher to every order -> only late orders are compensated", "Tặng voucher cho mọi đơn -> chỉ đơn trễ mới được bù", {"B": '=IF(orders!B{r}="Gold",10,5)'}),
            "amounts_swapped": ("Swaps the amounts -> Gold customers get 10, the others 5", "Đổi chỗ hai mức -> khách Gold được 10, các hạng khác 5", {"B": '=IF(orders!G{r}="Late",IF(orders!B{r}="Gold",5,10),0)'}),
            "not_delivered": ('Tests status <> "Delivered" -> cancelled orders are not late deliveries and get nothing', 'Kiểm tra status <> "Delivered" -> đơn bị hủy không phải giao trễ nên không được gì', {"B": '=IF(orders!G{r}<>"Delivered",IF(orders!B{r}="Gold",10,5),0)'}),
        },
        reference=ref("voucher", lambda r, s: (10 if r.customer_tier == "Gold" else 5) if r.status == "Late" else 0),
        context_en=CONTEXT_EN + " Late orders receive a voucher for the next basket.",
        context_vi=CONTEXT_VI + " Đơn giao trễ được tặng voucher cho lần mua sau.",
        rules=[
            ('Only orders with status **"Late"** receive a voucher; every other order gets 0.', 'Chỉ đơn có trạng thái **"Late"** được voucher; mọi đơn khác được 0.', "everyone"),
            ("A late **Gold** order gets **10**, a late order of any other tier gets **5** (an `IF` inside the `IF`).", "Đơn trễ của khách **Gold** được **10**, đơn trễ của hạng khác được **5** (một `IF` nằm trong `IF`).", "amounts_swapped"),
            ('**Cancelled** orders were never delivered: they get 0 (test `= "Late"`, not `<> "Delivered"`).', 'Đơn **Cancelled** chưa từng được giao: được 0 (kiểm tra `= "Late"`, không phải `<> "Delivered"`).', "not_delivered"),
        ],
        approach_en=[
            'Outer test: is the order late? `=IF(orders!G2="Late", …, 0)`.',
            'Inner test, only for late orders: `IF(orders!B2="Gold",10,5)`.',
            'Together: `=IF(orders!G2="Late",IF(orders!B2="Gold",10,5),0)`, filled down.',
        ],
        approach_vi=[
            'Điều kiện ngoài: đơn có trễ không? `=IF(orders!G2="Late", …, 0)`.',
            'Điều kiện trong, chỉ cho đơn trễ: `IF(orders!B2="Gold",10,5)`.',
            'Ghép lại: `=IF(orders!G2="Late",IF(orders!B2="Gold",10,5),0)`, rồi kéo xuống.',
        ],
        insight_en="What is the total voucher cost today? Compare it with the shipping fees collected: is lateness expensive?",
        insight_vi="Tổng chi phí voucher hôm nay là bao nhiêu? So với phí giao thu được: giao trễ có tốn kém không?",
        required_functions=["IF"],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-209-delivery-sla",
        title="Delivery SLA Check",
        title_vi="Kiểm tra cam kết thời gian giao",
        difficulty="medium",
        tags=["nested-if", "boundaries"],
        build=b209,
        cols=[
            (OID, OID_F),
            (Col("sla", "text", '"On time", "Slightly late" or "Late"', '"On time", "Slightly late" hoặc "Late"'), '=IF(orders!I{r}<=orders!H{r},"On time",IF(orders!I{r}-orders!H{r}<=10,"Slightly late","Late"))'),
        ],
        wrong={
            "strict_on_time": ("Uses actual < promised -> arriving exactly at the promised minute is on time", "Dùng thực tế < cam kết -> giao đúng phút đã hứa vẫn là đúng hạn", {"B": '=IF(orders!I{r}<orders!H{r},"On time",IF(orders!I{r}-orders!H{r}<=10,"Slightly late","Late"))'}),
            "strict_slightly": ("Uses delay < 10 -> a delay of exactly 10 minutes is still slightly late", "Dùng độ trễ < 10 -> trễ đúng 10 phút vẫn là hơi trễ", {"B": '=IF(orders!I{r}<=orders!H{r},"On time",IF(orders!I{r}-orders!H{r}<10,"Slightly late","Late"))'}),
            "delay_reversed": ("Computes promised − actual -> for a late order that delay is negative, so every late order looks slightly late", "Tính cam kết − thực tế -> với đơn trễ hiệu này âm nên đơn trễ nào cũng thành hơi trễ", {"B": '=IF(orders!I{r}<=orders!H{r},"On time",IF(orders!H{r}-orders!I{r}<=10,"Slightly late","Late"))'}),
        },
        reference=ref("sla", lambda r, s: "On time" if r.actual_min <= r.promised_min else "Slightly late" if r.actual_min - r.promised_min <= 10 else "Late"),
        formats={"B": TEXT},
        context_en=CONTEXT_EN + " The courier contract defines three levels: on time, slightly late (up to 10 minutes late), late.",
        context_vi=CONTEXT_VI + " Hợp đồng với đơn vị giao hàng định nghĩa ba mức: đúng hạn, hơi trễ (trễ tối đa 10 phút), trễ.",
        rules=[
            ('`"On time"` when `actual_min` **<=** `promised_min` (arriving at the promised minute is on time).', '`"On time"` khi `actual_min` **<=** `promised_min` (giao đúng phút đã hứa là đúng hạn).', "strict_on_time"),
            ('Otherwise `"Slightly late"` when the delay is **at most 10** minutes (`<= 10`), else `"Late"`.', 'Ngược lại `"Slightly late"` khi độ trễ **tối đa 10** phút (`<= 10`), còn lại `"Late"`.', "strict_slightly"),
            ("The delay is `actual_min` − `promised_min` (positive when late).", "Độ trễ là `actual_min` − `promised_min` (dương khi trễ).", "delay_reversed"),
        ],
        approach_en=[
            'First level: `IF(orders!I2<=orders!H2,"On time", …)`.',
            'In the "else" part only late orders remain: `IF(orders!I2-orders!H2<=10,"Slightly late","Late")`.',
            "Combine, fill down, and check one row by hand: promised 40, actual 50 -> delay 10 -> Slightly late.",
        ],
        approach_vi=[
            'Mức đầu: `IF(orders!I2<=orders!H2,"On time", …)`.',
            'Ở phần "ngược lại" chỉ còn đơn trễ: `IF(orders!I2-orders!H2<=10,"Slightly late","Late")`.',
            "Ghép lại, kéo xuống và tự kiểm tra một dòng: cam kết 40, thực tế 50 -> trễ 10 -> Slightly late.",
        ],
        insight_en="Is the courier's on-time rate good enough? Do late orders cluster on long distances?",
        insight_vi="Tỷ lệ đúng hạn của đơn vị giao hàng có đủ tốt không? Các đơn trễ có tập trung ở quãng đường xa không?",
        required_functions=["IF"],
    )
)

P.append(
    rowwise(
        **COMMON,
        slug="excel-210-data-quality-flag",
        title="Data Quality Flag",
        title_vi="Cờ chất lượng dữ liệu",
        difficulty="hard",
        tags=["countblank", "nested-if", "data-quality"],
        build=b210,
        cols=[
            (OID, OID_F),
            (Col("quality", "text", '"Incomplete", "Invalid" or "OK"', '"Incomplete", "Invalid" hoặc "OK"'), '=IF(COUNTBLANK(orders!C{r}:E{r})>0,"Incomplete",IF(orders!C{r}<=0,"Invalid","OK"))'),
        ],
        wrong={
            "no_blank_check": ('Never checks for blanks -> a missing distance is reported as "OK"', 'Không kiểm tra ô trống -> thiếu khoảng cách vẫn báo "OK"', {"B": '=IF(orders!C{r}<=0,"Invalid","OK")'}),
            "zero_is_valid": ("Uses value < 0 -> a basket of 0 USD is not a valid order either", "Dùng giá trị < 0 -> giỏ hàng 0 USD cũng không hợp lệ", {"B": '=IF(COUNTBLANK(orders!C{r}:E{r})>0,"Incomplete",IF(orders!C{r}<0,"Invalid","OK"))'}),
            "value_first": ('Tests the value before the blanks -> a blank value counts as 0 and is reported "Invalid" instead of "Incomplete"', 'Kiểm tra giá trị trước ô trống -> giá trị trống bị coi là 0 và báo "Invalid" thay vì "Incomplete"', {"B": '=IF(orders!C{r}<=0,"Invalid",IF(COUNTBLANK(orders!C{r}:E{r})>0,"Incomplete","OK"))'}),
        },
        reference=ref210,
        formats={"B": TEXT},
        context_en=CONTEXT_EN + " Before the finance export, every order must be checked: some rows come from a buggy tablet app.",
        context_vi=CONTEXT_VI + " Trước khi xuất cho tài chính, mọi đơn phải được kiểm tra: một số dòng đến từ ứng dụng máy tính bảng bị lỗi.",
        rules=[
            ('`"Incomplete"` when any of `order_value`, `items`, `delivery_km` (columns C:E) is **blank**: `COUNTBLANK(orders!C2:E2)>0`. A blank rating is normal and is not checked.', '`"Incomplete"` khi một trong `order_value`, `items`, `delivery_km` (cột C:E) bị **trống**: `COUNTBLANK(orders!C2:E2)>0`. Đánh giá trống là bình thường và không kiểm tra.', "no_blank_check"),
            ('Otherwise `"Invalid"` when `order_value` **<= 0** (0 or negative), else `"OK"`.', 'Ngược lại `"Invalid"` khi `order_value` **<= 0** (bằng 0 hoặc âm), còn lại `"OK"`.', "zero_is_valid"),
            ("Check blanks **before** the value: a blank value is incomplete data, not an invalid value.", "Kiểm tra ô trống **trước** giá trị: giá trị trống là dữ liệu thiếu, không phải giá trị sai.", "value_first"),
        ],
        approach_en=[
            "`COUNTBLANK(range)` counts empty cells: `COUNTBLANK(orders!C2:E2)>0` is TRUE when a required field is missing.",
            'Nest the checks in the right order: `=IF(COUNTBLANK(orders!C2:E2)>0,"Incomplete",IF(orders!C2<=0,"Invalid","OK"))`.',
            "Fill down: `C2:E2` becomes `C3:E3`… (relative), one row checked at a time.",
        ],
        approach_vi=[
            "`COUNTBLANK(vùng)` đếm ô trống: `COUNTBLANK(orders!C2:E2)>0` là TRUE khi thiếu một trường bắt buộc.",
            'Lồng các phép kiểm tra đúng thứ tự: `=IF(COUNTBLANK(orders!C2:E2)>0,"Incomplete",IF(orders!C2<=0,"Invalid","OK"))`.',
            "Kéo xuống: `C2:E2` thành `C3:E3`… (tương đối), mỗi dòng kiểm tra riêng.",
        ],
        insight_en="Which problem is more frequent today, incomplete or invalid rows? Who should fix each kind (the app team, the warehouse)?",
        insight_vi="Hôm nay lỗi nào nhiều hơn, dòng thiếu dữ liệu hay dòng sai giá trị? Ai nên sửa từng loại (đội ứng dụng, kho)?",
        required_functions=["COUNTBLANK", "IF"],
    )
)


if __name__ == "__main__":
    raise SystemExit(main(TOPIC["slug"], TOPIC, P))
