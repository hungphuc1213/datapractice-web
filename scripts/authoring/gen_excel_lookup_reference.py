# scripts/authoring/gen_excel_lookup_reference.py
# ruff: noqa: E501  (problem texts: long EN/VI strings are kept on one line)
"""Generate the Excel topic `excel-lookup-and-reference` (excel-401..410): Lookup & Reference.

    python scripts/authoring/gen_excel_lookup_reference.py            # write problems/excel-lookup-and-reference/
    python scripts/authoring/gen_excel_lookup_reference.py --check    # Univer vs pandas + traps (tools container)

Dataset: DeskHub, an invented online store for office gear. 20 orders, 12 customers (not sorted by ID), 10 products,
a quantity-discount table, a shipping-rate matrix and 10 support tickets on every test.
"""

from __future__ import annotations

import datetime as dt
import random
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from excel_authoring import TOPIC_TITLE, Col, Sheet, Tables, main, money, rowwise, summary, xround

TOPIC = {
    "slug": "excel-lookup-and-reference",
    "title": "Lookup & Reference",
    "order": 204,
    "course": "excel",
    "description": "VLOOKUP, XLOOKUP, INDEX/MATCH, XMATCH: exact and approximate matches, missing keys, left and two-way lookups, last match, wildcards.",
    "title_vi": "Tra cứu & tham chiếu",
    "description_vi": "VLOOKUP, XLOOKUP, INDEX/MATCH, XMATCH: khớp chính xác và gần đúng, khóa không tồn tại, tra cứu sang trái và hai chiều, khớp cuối cùng, ký tự đại diện.",
}
TOPIC_TITLE.update(en=TOPIC["title"], vi=TOPIC["title_vi"])

N_ORD, N_CUS, N_PRO, N_TIX = 20, 12, 10, 10
O_ROWS = range(2, N_ORD + 2)
C_ROWS = range(2, N_CUS + 2)
T_ROWS = range(2, N_TIX + 2)
OL, CL, PL = N_ORD + 1, N_CUS + 1, N_PRO + 1

PRODUCT_NAMES = [
    ("Wireless Mouse", "Accessories"), ("Mechanical Keyboard", "Accessories"), ("USB-C Hub", "Accessories"),
    ("Laptop Stand", "Furniture"), ("Noise Cancelling Headphones", "Audio"), ("HD Webcam", "Video"),
    ("Portable SSD", "Storage"), ("LED Desk Lamp", "Furniture"), ("Monitor Arm", "Furniture"),
    ("Ergonomic Chair", "Furniture"), ("Bluetooth Speaker", "Audio"), ("Fast Phone Charger", "Accessories"),
]
FIRST = ["An", "Binh", "Chi", "Dung", "Giang", "Hai", "Khanh", "Lan", "Minh", "Nam", "Phuong", "Quan", "Thao", "Vy"]
LAST = ["Nguyen", "Tran", "Le", "Pham", "Hoang", "Vo", "Dang", "Bui"]
CITIES = ["Hanoi", "HCMC", "Da Nang", "Can Tho", "Hai Phong"]
SEGMENTS = ["Consumer", "Business", "Education"]
ZONES = ["Zone 1", "Zone 2", "Zone 3", "Zone 4"]
BANDS = ["w_0_1kg", "w_1_5kg", "w_5_20kg"]

ORDERS = Sheet(
    "orders",
    [
        Col("order_id", "INTEGER", "Order ID", "Mã đơn"),
        Col("customer_id", "INTEGER", "Customer ID (see `customers`)", "Mã khách hàng (xem `customers`)"),
        Col("product_code", "TEXT", "Product code (see `products`)", "Mã sản phẩm (xem `products`)"),
        Col("qty", "INTEGER", "Units ordered", "Số lượng đặt"),
        Col("zone", "TEXT", "Shipping zone (Zone 1-4)", "Vùng giao hàng (Zone 1-4)"),
        Col("weight_band", "TEXT", "Parcel weight band: w_0_1kg, w_1_5kg or w_5_20kg", "Nhóm cân nặng kiện hàng: w_0_1kg, w_1_5kg hoặc w_5_20kg"),
        Col("order_date", "DATE", "Order date (orders are sorted by date)", "Ngày đặt (đơn được sắp theo ngày)"),
    ],
    f"{N_ORD} orders in rows 2-{OL}, sorted by date",
    f"{N_ORD} đơn ở dòng 2-{OL}, sắp theo ngày",
)
CUSTOMERS = Sheet(
    "customers",
    [
        Col("customer_id", "INTEGER", "Customer ID (the list is **not** sorted)", "Mã khách hàng (danh sách **không** được sắp xếp)"),
        Col("customer_name", "TEXT", "Full name", "Họ tên"),
        Col("city", "TEXT", "City", "Thành phố"),
        Col("segment", "TEXT", "Consumer, Business or Education", "Consumer, Business hoặc Education"),
    ],
    f"{N_CUS} customers in rows 2-{CL}",
    f"{N_CUS} khách hàng ở dòng 2-{CL}",
)
PRODUCTS = Sheet(
    "products",
    [
        Col("product_code", "TEXT", "Product code", "Mã sản phẩm"),
        Col("product_name", "TEXT", "Product name", "Tên sản phẩm"),
        Col("category", "TEXT", "Category", "Nhóm hàng"),
        Col("unit_price", "NUMERIC(8,2)", "Price of one unit (USD)", "Giá một đơn vị (USD)"),
    ],
    f"{N_PRO} products in rows 2-{PL} (discontinued products are no longer listed)",
    f"{N_PRO} sản phẩm ở dòng 2-{PL} (sản phẩm ngừng bán không còn trong danh sách)",
)
DISCOUNTS = Sheet(
    "qty_discounts",
    [
        Col("min_qty", "INTEGER", "Smallest quantity of the tier (sorted ascending, first row 1)", "Số lượng nhỏ nhất của bậc (sắp tăng dần, dòng đầu là 1)"),
        Col("discount_pct", "NUMERIC(5,3)", "Discount of the tier (0.05 = 5%)", "Mức giảm của bậc (0.05 = 5%)"),
    ],
    "4 tiers in rows 2-5",
    "4 bậc ở dòng 2-5",
)
RATES = Sheet(
    "rates",
    [
        Col("zone", "TEXT", "Shipping zone", "Vùng giao hàng"),
        Col("w_0_1kg", "NUMERIC(8,2)", "Rate for parcels up to 1 kg (USD)", "Phí cho kiện tới 1 kg (USD)"),
        Col("w_1_5kg", "NUMERIC(8,2)", "Rate for 1-5 kg", "Phí cho 1-5 kg"),
        Col("w_5_20kg", "NUMERIC(8,2)", "Rate for 5-20 kg", "Phí cho 5-20 kg"),
    ],
    "4 zones in rows 2-5, weight bands as column headers in B1:D1",
    "4 vùng ở dòng 2-5, nhóm cân nặng là tiêu đề cột ở B1:D1",
)
TICKETS = Sheet(
    "tickets",
    [
        Col("ticket_id", "INTEGER", "Support ticket ID", "Mã yêu cầu hỗ trợ"),
        Col("customer_name", "TEXT", "Name typed by the support agent (matches `customers`)", "Tên do nhân viên hỗ trợ nhập (khớp với `customers`)"),
        Col("issue", "TEXT", "Issue type", "Loại vấn đề"),
    ],
    f"{N_TIX} tickets in rows 2-{N_TIX + 1}",
    f"{N_TIX} yêu cầu ở dòng 2-{N_TIX + 1}",
)
SETTINGS = Sheet(
    "settings",
    [Col("keyword", "TEXT", "Word to search in product names", "Từ cần tìm trong tên sản phẩm")],
    "one row (row 2)",
    "một dòng (dòng 2)",
)

CONTEXT_EN = (
    "You are the Data Analyst of **DeskHub**, a (fictional) online store selling office gear. Orders only store codes; "
    "names, prices and rates live on other sheets, so most reports start with a lookup."
)
CONTEXT_VI = (
    "Bạn là Data Analyst của **DeskHub**, một cửa hàng online bán đồ văn phòng (hư cấu). Đơn hàng chỉ lưu mã; "
    "tên, giá và biểu phí nằm ở các sheet khác, nên phần lớn báo cáo bắt đầu bằng một phép tra cứu."
)

# --- data ------------------------------------------------------------------------------------------


def make(rng: random.Random) -> dict[str, list[dict[str, object]]]:
    ids = rng.sample(range(100, 400), N_CUS)  # random order: NOT sorted
    names: set[str] = set()
    customers = []
    for cid in ids:
        while True:
            nm = f"{rng.choice(FIRST)} {rng.choice(LAST)}"
            if nm not in names:
                names.add(nm)
                break
        customers.append({"customer_id": cid, "customer_name": nm, "city": rng.choice(CITIES), "segment": rng.choice(SEGMENTS)})
    if [c["customer_id"] for c in customers] == sorted(ids):
        customers.reverse()
    cat = rng.sample(PRODUCT_NAMES, N_PRO)
    products = [
        {"product_code": f"P{rng.randrange(100, 999)}{chr(65 + i)}", "product_name": n, "category": c, "unit_price": money(rng, 9, 320)}
        for i, (n, c) in enumerate(cat)
    ]
    t1, t2, t3 = rng.choice([5, 6]), rng.choice([10, 12]), rng.choice([20, 25])
    discounts = [
        {"min_qty": 1, "discount_pct": 0.0},
        {"min_qty": t1, "discount_pct": 0.05},
        {"min_qty": t2, "discount_pct": rng.choice([0.08, 0.1])},
        {"min_qty": t3, "discount_pct": rng.choice([0.12, 0.15])},
    ]
    rates = []
    for k, z in enumerate(ZONES):
        base = 2 + k * rng.uniform(0.8, 1.6)
        rates.append({"zone": z, "w_0_1kg": round(base, 2), "w_1_5kg": round(base * 1.8, 2), "w_5_20kg": round(base * 3.1, 2)})
    start = dt.date(2026, 9, 1)
    days = sorted(rng.sample(range(0, 60), N_ORD))
    first = rng.randrange(70000, 79000)
    orders = [
        {
            "order_id": first + i,
            "customer_id": rng.choice(ids),
            "product_code": rng.choice(products)["product_code"],
            "qty": rng.choice([1, 1, 2, 3, 4, rng.randint(5, 30)]),
            "zone": rng.choice(ZONES),
            "weight_band": rng.choice(BANDS),
            "order_date": start + dt.timedelta(days=d),
        }
        for i, d in enumerate(days)
    ]
    tickets = [
        {"ticket_id": 900 + i, "customer_name": rng.choice(customers)["customer_name"], "issue": rng.choice(["Late delivery", "Broken item", "Invoice", "Return"])}
        for i in range(N_TIX)
    ]
    return {"orders": orders, "customers": customers, "products": products, "qty_discounts": discounts, "rates": rates, "tickets": tickets,
            "settings": [{"keyword": "Lamp"}]}


def b401(rng: random.Random, idx: int) -> Tables:
    t = make(rng)
    if idx == 1:  # orders below row 2 point to the first customers of the list
        top = [c["customer_id"] for c in t["customers"][:3]]
        for o in t["orders"][5:]:
            if rng.random() < 0.5:
                o["customer_id"] = rng.choice(top)
    return t


def b402(rng: random.Random, idx: int) -> Tables:
    t = make(rng)
    if idx == 1:
        for o in rng.sample(t["orders"], 3):
            o["product_code"] = f"X{rng.randrange(100, 999)}Z"  # discontinued
    if idx == 2:
        top = [p["product_code"] for p in t["products"][:3]]
        for o in t["orders"][6:]:
            if rng.random() < 0.5:
                o["product_code"] = rng.choice(top)
    return t


def b403(rng: random.Random, idx: int) -> Tables:
    t = make(rng)
    if idx in (0, 2):  # names sorted differently from the list order so approximate matching drifts
        top = [c["customer_name"] for c in t["customers"][:3]]
        for tk in t["tickets"][4:]:
            tk["customer_name"] = rng.choice(top)
    return t


def b404(rng: random.Random, idx: int) -> Tables:
    t = make(rng)
    th = [int(d["min_qty"]) for d in t["qty_discounts"]]  # type: ignore[call-overload]
    qs = [o for o in t["orders"]]
    rng.shuffle(qs)
    picks = {0: [th[1] + 1, th[2] + 1, th[3] + 3, 3], 1: [th[1] + 2, th[2] + 1, 3, th[3] + 2], 2: [th[1], th[2], th[3], 2]}[idx]
    for o, q in zip(qs, picks, strict=False):
        o["qty"] = q
    if idx == 2:
        for o in t["orders"][10:]:
            o["qty"] = rng.choice([1, 2, th[1] + 1, th[2] + 1])
    return t


def b405(rng: random.Random, idx: int) -> Tables:
    return make(rng)


def b406(rng: random.Random, idx: int) -> Tables:
    t = make(rng)
    ids = [c["customer_id"] for c in t["customers"]]
    for cid in rng.sample(ids, 4):  # repeat customers
        for o in rng.sample(t["orders"], 2):
            o["customer_id"] = cid
    if idx == 1:
        gone = rng.choice(ids)
        for o in t["orders"]:
            if o["customer_id"] == gone:
                o["customer_id"] = rng.choice([i for i in ids if i != gone])
    if idx == 2:  # a customer listed lower down whose only orders are in the first rows of `orders`
        cid = t["customers"][6]["customer_id"]
        others = [i for i in ids if i != cid]
        for o in t["orders"][2:]:
            if o["customer_id"] == cid:
                o["customer_id"] = rng.choice(others)
        for o in t["orders"][:2]:
            o["customer_id"] = cid
    return t


def b407(rng: random.Random, idx: int) -> Tables:
    t = make(rng)
    seg_rates = [{"segment": "Consumer", "discount_pct": 0.0}, {"segment": "Business", "discount_pct": rng.choice([0.07, 0.1])}, {"segment": "Education", "discount_pct": rng.choice([0.12, 0.15])}]
    t["segment_rates"] = seg_rates
    for c in t["customers"][:3]:
        c["segment"] = rng.choice(["Business", "Education"])
    if idx == 1:
        for o in rng.sample(t["orders"], 2):
            o["customer_id"] = rng.randrange(900, 999)  # guest checkout, unknown customer
    return t


def b408(rng: random.Random, idx: int) -> Tables:
    t = make(rng)
    names = [str(p["product_name"]) for p in t["products"]]
    if idx == 0:
        multi = [n for n in names if " " in n]
        kw = multi[0].split(" ")[-1]
    elif idx == 1:
        mids = [n for n in names if len(n.split(" ")) >= 3]
        if not mids:
            t["products"][0]["product_name"] = "Noise Cancelling Headphones"
            mids = ["Noise Cancelling Headphones"]
        kw = mids[0].split(" ")[1]
    else:
        kw = rng.choice(["Tablet", "Printer", "Router", "Scanner"])
    t["settings"] = [{"keyword": kw}]
    return t


def b409(rng: random.Random, idx: int) -> Tables:
    t = make(rng)
    if idx == 0:  # most expensive product not last, list not sorted by price
        t["products"].sort(key=lambda p: -float(p["unit_price"]))  # type: ignore[arg-type]
        t["products"].insert(rng.randrange(2, 6), t["products"].pop(0))
    return t


def b410(rng: random.Random, idx: int) -> Tables:
    t = make(rng)
    th = [int(d["min_qty"]) for d in t["qty_discounts"]]  # type: ignore[call-overload]
    if idx == 0:
        for o in rng.sample(t["orders"], 2):
            o["product_code"] = f"X{rng.randrange(100, 999)}Z"
    if idx == 1:
        for o, q in zip(rng.sample(t["orders"], 3), [th[1] + 1, th[2] + 2, th[3] + 1], strict=True):
            o["qty"] = q
    if idx == 2:
        for o, q in zip(rng.sample(t["orders"], 3), [th[1], th[2] + 1, th[3] + 4], strict=True):
            o["qty"] = q
    return t


# --- pandas helpers --------------------------------------------------------------------------------


def tier(q: int, d: pd.DataFrame) -> float:
    return float(d[d.min_qty <= q].discount_pct.iloc[-1])


def lk(df: pd.DataFrame, key_col: str, key: object, ret: str, default: object = None) -> object:
    hit = df[df[key_col] == key]
    return default if hit.empty else hit[ret].iloc[0]


# --- problems --------------------------------------------------------------------------------------

O_LAYOUT_EN = "One answer row per order, in the order of the `orders` sheet (Answer row 2 = `orders` row 2); `order_id` is a reference to `orders!A2`, `orders!A3`…"
O_LAYOUT_VI = "Mỗi đơn một dòng đáp án, theo thứ tự của sheet `orders` (dòng 2 của Answer = dòng 2 của `orders`); `order_id` là tham chiếu tới `orders!A2`, `orders!A3`…"
OID = (Col("order_id", "number", "`order_id` of the same row of `orders`", "`order_id` ở cùng dòng của `orders`"), "=orders!A{r}")
CUS = f"customers!$A$2:$D${CL}"
TEXT = {"width": 170}
P = []

# 401 ---
P.append(
    rowwise(
        rows=O_ROWS,
        sheets=[ORDERS, CUSTOMERS],
        slug="excel-401-customer-name-vlookup",
        title="Customer Name with VLOOKUP",
        title_vi="Tên khách hàng với VLOOKUP",
        difficulty="easy",
        tags=["vlookup", "exact-match"],
        build=b401,
        cols=[OID, (Col("customer_name", "text", "Name of the order's customer", "Tên khách hàng của đơn"), f"=VLOOKUP(orders!B{{r}},{CUS},2,FALSE)")],
        wrong={
            "approximate": ("Omits FALSE (approximate match) -> on a list that is not sorted VLOOKUP returns wrong names", "Bỏ FALSE (khớp gần đúng) -> trên danh sách không sắp xếp VLOOKUP trả về sai tên", {"B": f"=VLOOKUP(orders!B{{r}},{CUS},2,TRUE)"}),
            "table_not_anchored": ("Uses a relative table -> filled down it slides to customers!A3:D14… and loses the first customers (#N/A)", "Dùng bảng tương đối -> kéo xuống nó trượt thành customers!A3:D14… và mất các khách đầu danh sách (#N/A)", {"B": "=VLOOKUP(orders!B{r},customers!A{r}:D{r11},2,FALSE)"}),
            "wrong_column": ("Returns column 3 -> that is the city; the name is the 2nd column of the table", "Trả về cột 3 -> đó là thành phố; tên là cột thứ 2 của bảng", {"B": f"=VLOOKUP(orders!B{{r}},{CUS},3,FALSE)"}),
        },
        reference=lambda f: pd.DataFrame({"order_id": f["orders"].order_id, "customer_name": [lk(f["customers"], "customer_id", c, "customer_name") for c in f["orders"].customer_id]}),
        formats={"B": TEXT},
        layout_en=O_LAYOUT_EN,
        layout_vi=O_LAYOUT_VI,
        context_en=CONTEXT_EN + " The packing slips must show the customer's name.",
        context_vi=CONTEXT_VI + " Phiếu đóng gói phải in tên khách hàng.",
        rules=[
            ("Exact match: the 4th argument of VLOOKUP is **FALSE** (the customer list is not sorted).", "Khớp chính xác: đối số thứ 4 của VLOOKUP là **FALSE** (danh sách khách hàng không được sắp xếp).", "approximate"),
            (f"The table is **absolute**: `customers!$A$2:$D${CL}`, the same for every order.", f"Bảng tra là **tuyệt đối**: `customers!$A$2:$D${CL}`, giống nhau cho mọi đơn.", "table_not_anchored"),
            ("Return the **2nd** column of the table (`customer_name`).", "Trả về cột thứ **2** của bảng (`customer_name`).", "wrong_column"),
        ],
        approach_en=[
            "`VLOOKUP(key, table, column_number, FALSE)` finds the key in the **first** column of the table and returns the value of column n on that row.",
            f"`=VLOOKUP(orders!B2,{CUS},2,FALSE)`: key = customer_id of the order, column 2 = name.",
            "Fill down to row 21. Without FALSE, VLOOKUP assumes a sorted list and may return a neighbour's name.",
        ],
        approach_vi=[
            "`VLOOKUP(khóa, bảng, số_thứ_tự_cột, FALSE)` tìm khóa ở cột **đầu tiên** của bảng và trả về giá trị của cột thứ n trên dòng đó.",
            f"`=VLOOKUP(orders!B2,{CUS},2,FALSE)`: khóa = customer_id của đơn, cột 2 = tên.",
            "Kéo xuống dòng 21. Thiếu FALSE, VLOOKUP coi danh sách đã sắp xếp và có thể trả về tên của người bên cạnh.",
        ],
        insight_en="Which customer placed the most orders this period? Would you contact them for a business account?",
        insight_vi="Khách nào đặt nhiều đơn nhất kỳ này? Bạn có liên hệ mời họ mở tài khoản doanh nghiệp không?",
        required_functions=["VLOOKUP"],
    )
)
P[-1].wrong["table_not_anchored"] = (
    P[-1].wrong["table_not_anchored"][0], P[-1].wrong["table_not_anchored"][1],
    {f"A{r}": f"=orders!A{r}" for r in O_ROWS} | {f"B{r}": f"=VLOOKUP(orders!B{r},customers!A{r}:D{r + N_CUS - 1},2,FALSE)" for r in O_ROWS},
)

# 402 ---
PCODE, PNAME, PPRICE = f"products!$A$2:$A${PL}", f"products!$B$2:$B${PL}", f"products!$D$2:$D${PL}"
P.append(
    rowwise(
        rows=O_ROWS,
        sheets=[ORDERS, PRODUCTS],
        slug="excel-402-product-name-xlookup",
        title="Product Name with XLOOKUP",
        title_vi="Tên sản phẩm với XLOOKUP",
        difficulty="easy",
        tags=["xlookup", "if-not-found"],
        build=b402,
        cols=[OID, (Col("product_name", "text", 'Name of the product, or "Discontinued"', 'Tên sản phẩm, hoặc "Discontinued"'), f'=XLOOKUP(orders!C{{r}},{PCODE},{PNAME},"Discontinued")')],
        wrong={
            "wrong_return": ("Returns the category column -> the name is products!B", "Trả về cột nhóm hàng -> tên nằm ở products!B", {"B": f'=XLOOKUP(orders!C{{r}},{PCODE},products!$C$2:$C${PL},"Discontinued")'}),
            "no_if_not_found": ('Has no 4th argument -> a discontinued code shows #N/A instead of "Discontinued"', 'Thiếu đối số thứ 4 -> mã ngừng bán hiện #N/A thay vì "Discontinued"', {"B": f"=XLOOKUP(orders!C{{r}},{PCODE},{PNAME})"}),
            "ranges_not_anchored": ("Uses relative ranges -> filled down they slide and miss the first products", "Dùng vùng tương đối -> kéo xuống chúng bị trượt và bỏ sót các sản phẩm đầu", {}),
        },
        reference=lambda f: pd.DataFrame({"order_id": f["orders"].order_id, "product_name": [lk(f["products"], "product_code", c, "product_name", "Discontinued") for c in f["orders"].product_code]}),
        formats={"B": TEXT},
        layout_en=O_LAYOUT_EN,
        layout_vi=O_LAYOUT_VI,
        context_en=CONTEXT_EN + " Some old orders contain products that are no longer in the catalogue.",
        context_vi=CONTEXT_VI + " Một số đơn cũ chứa sản phẩm đã không còn trong danh mục.",
        rules=[
            ("Look up `product_code` in `products!A` and return `product_name` (`products!B`).", "Tra `product_code` trong `products!A` và trả về `product_name` (`products!B`).", "wrong_return"),
            ('A code that is not in the catalogue shows `"Discontinued"` (4th argument of XLOOKUP).', 'Mã không có trong danh mục hiện `"Discontinued"` (đối số thứ 4 của XLOOKUP).', "no_if_not_found"),
            ("Both ranges are **absolute** (`$A$2:$A$11`, `$B$2:$B$11`).", "Cả hai vùng đều **tuyệt đối** (`$A$2:$A$11`, `$B$2:$B$11`).", "ranges_not_anchored"),
        ],
        approach_en=[
            "`XLOOKUP(key, lookup_range, return_range, if_not_found)` searches one column and returns the same row of another; exact match by default.",
            f'`=XLOOKUP(orders!C2,{PCODE},{PNAME},"Discontinued")`.',
            "Fill down to row 21.",
        ],
        approach_vi=[
            "`XLOOKUP(khóa, vùng_tìm, vùng_trả, nếu_không_thấy)` tìm trong một cột và trả về cùng dòng của cột khác; mặc định khớp chính xác.",
            f'`=XLOOKUP(orders!C2,{PCODE},{PNAME},"Discontinued")`.',
            "Kéo xuống dòng 21.",
        ],
        insight_en="How many orders contain discontinued products? Should the catalogue keep them as 'archived' instead of deleting them?",
        insight_vi="Có bao nhiêu đơn chứa sản phẩm ngừng bán? Danh mục có nên giữ chúng ở trạng thái 'lưu trữ' thay vì xóa không?",
        required_functions=["XLOOKUP"],
    )
)
P[-1].wrong["ranges_not_anchored"] = (
    P[-1].wrong["ranges_not_anchored"][0], P[-1].wrong["ranges_not_anchored"][1],
    {f"A{r}": f"=orders!A{r}" for r in O_ROWS} | {f"B{r}": f'=XLOOKUP(orders!C{r},products!A{r}:A{r + N_PRO - 1},products!B{r}:B{r + N_PRO - 1},"Discontinued")' for r in O_ROWS},
)

# 403 ---
CID, CNAME = f"customers!$A$2:$A${CL}", f"customers!$B$2:$B${CL}"
P.append(
    rowwise(
        rows=T_ROWS,
        sheets=[TICKETS, CUSTOMERS],
        slug="excel-403-left-lookup-index-match",
        title="Left Lookup with INDEX / MATCH",
        title_vi="Tra cứu sang trái với INDEX / MATCH",
        difficulty="medium",
        tags=["index", "match", "left-lookup"],
        build=b403,
        cols=[
            (Col("ticket_id", "number", "`ticket_id` of the same row of `tickets`", "`ticket_id` ở cùng dòng của `tickets`"), "=tickets!A{r}"),
            (Col("customer_id", "number", "ID of the customer named on the ticket", "Mã của khách hàng có tên trên yêu cầu"), f"=INDEX({CID},MATCH(tickets!B{{r}},{CNAME},0))"),
        ],
        wrong={
            "returns_name": ("INDEX reads the name column -> it returns the name you searched for; the ID is customers!A", "INDEX đọc cột tên -> trả về chính cái tên vừa tìm; mã khách nằm ở customers!A", {"B": f"=INDEX({CNAME},MATCH(tickets!B{{r}},{CNAME},0))"}),
            "misaligned": (f"MATCH searches customers!B1:B{CL} (header included) while INDEX starts at row 2 -> every ID is one row off", f"MATCH tìm trong customers!B1:B{CL} (gồm cả tiêu đề) còn INDEX bắt đầu từ dòng 2 -> mọi mã lệch một dòng", {"B": f"=INDEX({CID},MATCH(tickets!B{{r}},customers!$B$1:$B${CL},0))"}),
            "ranges_not_anchored": ("Uses relative ranges -> filled down they slide and lose the first customers", "Dùng vùng tương đối -> kéo xuống chúng bị trượt và mất các khách đầu danh sách", {}),
        },
        reference=lambda f: pd.DataFrame({"ticket_id": f["tickets"].ticket_id, "customer_id": [lk(f["customers"], "customer_name", n, "customer_id") for n in f["tickets"].customer_name]}),
        layout_en="One answer row per ticket, in the order of the `tickets` sheet; `ticket_id` is a reference to `tickets!A2`, `tickets!A3`…",
        layout_vi="Mỗi yêu cầu một dòng đáp án, theo thứ tự của sheet `tickets`; `ticket_id` là tham chiếu tới `tickets!A2`, `tickets!A3`…",
        context_en=CONTEXT_EN + " Support agents type the customer's name; the CRM needs the customer ID, which sits to the **left** of the name.",
        context_vi=CONTEXT_VI + " Nhân viên hỗ trợ gõ tên khách hàng; hệ thống CRM cần mã khách hàng, nằm **bên trái** cột tên.",
        rules=[
            ("MATCH finds the row of the name (exact match, `0`); **INDEX returns the ID column** `customers!A`, to the left of the names.", "MATCH tìm dòng của tên (khớp chính xác, `0`); **INDEX trả về cột mã** `customers!A`, nằm bên trái cột tên.", "returns_name"),
            (f"The MATCH range and the INDEX range start on the **same row** (both `2:{CL}`), so position n points to the same customer.", f"Vùng của MATCH và vùng của INDEX bắt đầu ở **cùng một dòng** (cả hai `2:{CL}`), để vị trí n trỏ đúng cùng một khách.", "misaligned"),
            ("Both ranges are **absolute**.", "Cả hai vùng đều **tuyệt đối**.", "ranges_not_anchored"),
        ],
        approach_en=[
            "VLOOKUP can only return columns to the right of the key. INDEX/MATCH has no such limit.",
            f"`MATCH(tickets!B2,{CNAME},0)` gives the position of the name in the list (1, 2, 3…).",
            f"`INDEX({CID}, position)` returns the ID at that position: `=INDEX({CID},MATCH(tickets!B2,{CNAME},0))`.",
        ],
        approach_vi=[
            "VLOOKUP chỉ trả về được các cột bên phải khóa. INDEX/MATCH không bị giới hạn đó.",
            f"`MATCH(tickets!B2,{CNAME},0)` cho vị trí của tên trong danh sách (1, 2, 3…).",
            f"`INDEX({CID}, vị_trí)` trả về mã ở vị trí đó: `=INDEX({CID},MATCH(tickets!B2,{CNAME},0))`.",
        ],
        insight_en="Matching on names is fragile. What would break if two customers had the same name, or an agent typed an extra space?",
        insight_vi="Tra cứu theo tên rất dễ vỡ. Chuyện gì xảy ra nếu hai khách trùng tên, hoặc nhân viên gõ thừa một dấu cách?",
        required_functions=["INDEX", "MATCH"],
    )
)
P[-1].wrong["ranges_not_anchored"] = (
    P[-1].wrong["ranges_not_anchored"][0], P[-1].wrong["ranges_not_anchored"][1],
    {f"A{r}": f"=tickets!A{r}" for r in T_ROWS} | {f"B{r}": f"=INDEX(customers!A{r}:A{r + N_CUS - 1},MATCH(tickets!B{r},customers!B{r}:B{r + N_CUS - 1},0))" for r in T_ROWS},
)

# 404 ---
DT = "qty_discounts!$A$2:$B$5"
P.append(
    rowwise(
        rows=O_ROWS,
        sheets=[ORDERS, DISCOUNTS],
        slug="excel-404-quantity-discount-tiers",
        title="Quantity Discount Tiers (Approximate Match)",
        title_vi="Bậc chiết khấu theo số lượng (khớp gần đúng)",
        difficulty="medium",
        tags=["vlookup", "approximate-match", "tiers"],
        build=b404,
        cols=[OID, (Col("discount_pct", "number", "Rate of the tier the quantity falls in", "Mức giảm của bậc chứa số lượng đó"), f"=VLOOKUP(orders!D{{r}},{DT},2,TRUE)")],
        wrong={
            "exact": ("Uses FALSE (exact match) -> a quantity that is not exactly a threshold returns #N/A", "Dùng FALSE (khớp chính xác) -> số lượng không trùng đúng ngưỡng trả về #N/A", {"B": f"=VLOOKUP(orders!D{{r}},{DT},2,FALSE)"}),
            "next_larger": ("Takes the next larger threshold (XLOOKUP match_mode 1) -> a tier starts AT its threshold, use the largest threshold <= qty", "Lấy ngưỡng lớn hơn kế tiếp (XLOOKUP match_mode 1) -> một bậc bắt đầu TỪ ngưỡng của nó, phải lấy ngưỡng lớn nhất <= số lượng", {"B": "=XLOOKUP(orders!D{r},qty_discounts!$A$2:$A$5,qty_discounts!$B$2:$B$5,0,1)"}),
            "table_not_anchored": ("Uses a relative table -> filled down it slides off the tiers", "Dùng bảng tương đối -> kéo xuống nó trượt khỏi bảng bậc", {}),
        },
        reference=lambda f: pd.DataFrame({"order_id": f["orders"].order_id, "discount_pct": [tier(q, f["qty_discounts"]) for q in f["orders"].qty]}),
        formats={"B": {"format": "percent", "decimals": 0}},
        layout_en=O_LAYOUT_EN,
        layout_vi=O_LAYOUT_VI,
        context_en=CONTEXT_EN + " Bulk orders get a discount by tier: a tier applies **from** its `min_qty` up to the next tier.",
        context_vi=CONTEXT_VI + " Đơn số lượng lớn được giảm theo bậc: một bậc áp dụng **từ** `min_qty` của nó cho tới bậc kế tiếp.",
        rules=[
            ("Use an **approximate** match (`VLOOKUP(…, TRUE)`): most quantities are between two thresholds.", "Dùng khớp **gần đúng** (`VLOOKUP(…, TRUE)`): phần lớn số lượng nằm giữa hai ngưỡng.", "exact"),
            ("The tier is the **largest threshold <= qty** (a quantity exactly on a threshold gets that tier).", "Bậc là **ngưỡng lớn nhất <= số lượng** (số lượng đúng bằng ngưỡng thì thuộc bậc đó).", "next_larger"),
            ("The tier table `qty_discounts!$A$2:$B$5` is **absolute**.", "Bảng bậc `qty_discounts!$A$2:$B$5` là **tuyệt đối**.", "table_not_anchored"),
        ],
        approach_en=[
            "With TRUE, VLOOKUP walks down a list **sorted ascending** and stops at the last value <= the key.",
            f"`=VLOOKUP(orders!D2,{DT},2,TRUE)`: 7 units with thresholds 1 / 5 / 10 / 20 -> the 5 tier.",
            "Fill down. The XLOOKUP equivalent is `XLOOKUP(qty, thresholds, rates, , -1)` (exact or next smaller).",
        ],
        approach_vi=[
            "Với TRUE, VLOOKUP đi dọc một danh sách **sắp tăng dần** và dừng ở giá trị cuối cùng <= khóa.",
            f"`=VLOOKUP(orders!D2,{DT},2,TRUE)`: 7 đơn vị với các ngưỡng 1 / 5 / 10 / 20 -> bậc 5.",
            "Kéo xuống. Cách viết bằng XLOOKUP là `XLOOKUP(sl, ngưỡng, mức_giảm, , -1)` (khớp chính xác hoặc nhỏ hơn kế tiếp).",
        ],
        insight_en="How many orders sit just below a tier threshold? Would a 'buy 1 more to save 5%' message pay off?",
        insight_vi="Có bao nhiêu đơn chỉ thiếu một chút là lên bậc? Thông điệp 'mua thêm 1 để giảm 5%' có hiệu quả không?",
        required_functions=["VLOOKUP"],
    )
)
P[-1].wrong["table_not_anchored"] = (
    P[-1].wrong["table_not_anchored"][0], P[-1].wrong["table_not_anchored"][1],
    {f"A{r}": f"=orders!A{r}" for r in O_ROWS} | {f"B{r}": f"=VLOOKUP(orders!D{r},qty_discounts!A{r}:B{r + 3},2,TRUE)" for r in O_ROWS},
)

# 405 ---
P.append(
    rowwise(
        rows=O_ROWS,
        sheets=[ORDERS, RATES],
        slug="excel-405-shipping-rate-matrix",
        title="Shipping Rate from a Matrix",
        title_vi="Phí giao hàng từ bảng ma trận",
        difficulty="medium",
        tags=["index", "match", "two-way-lookup"],
        build=b405,
        cols=[OID, (Col("shipping_rate", "number", "Rate of the order's zone (row) and weight band (column)", "Phí theo vùng (dòng) và nhóm cân nặng (cột) của đơn"), "=INDEX(rates!$B$2:$D$5,MATCH(orders!E{r},rates!$A$2:$A$5,0),MATCH(orders!F{r},rates!$B$1:$D$1,0))")],
        wrong={
            "swapped": ("Swaps the two MATCH -> the zone position is used as a column and the band as a row", "Đổi chỗ hai MATCH -> vị trí vùng bị dùng làm cột và nhóm cân nặng làm dòng", {"B": "=INDEX(rates!$B$2:$D$5,MATCH(orders!F{r},rates!$B$1:$D$1,0),MATCH(orders!E{r},rates!$A$2:$A$5,0))"}),
            "header_misaligned": ("Matches the band in rates!A1:D1 while INDEX starts at column B -> every rate is one column to the left", "Tìm nhóm cân nặng trong rates!A1:D1 trong khi INDEX bắt đầu từ cột B -> mọi mức phí lệch sang trái một cột", {"B": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E{r},rates!$A$2:$A$5,0),MATCH(orders!F{r},rates!$A$1:$D$1,0))"}),
            "ranges_not_anchored": ("Uses relative ranges -> filled down, the matrix and the zone list slide", "Dùng vùng tương đối -> kéo xuống, ma trận và danh sách vùng bị trượt", {}),
        },
        reference=lambda f: pd.DataFrame({"order_id": f["orders"].order_id, "shipping_rate": [float(f["rates"].set_index("zone").loc[z, b]) for z, b in zip(f["orders"].zone, f["orders"].weight_band, strict=True)]}),
        formats={"B": {"format": "number", "decimals": 2}},
        layout_en=O_LAYOUT_EN,
        layout_vi=O_LAYOUT_VI,
        context_en=CONTEXT_EN + " The courier's price list is a matrix: zones down column A, weight bands across row 1.",
        context_vi=CONTEXT_VI + " Bảng giá của đơn vị giao hàng là một ma trận: vùng theo cột A, nhóm cân nặng theo dòng 1.",
        rules=[
            ("Row of the matrix = position of the order's **zone** in `rates!$A$2:$A$5`; column = position of its **weight band** in `rates!$B$1:$D$1`.", "Dòng của ma trận = vị trí **vùng** của đơn trong `rates!$A$2:$A$5`; cột = vị trí **nhóm cân nặng** trong `rates!$B$1:$D$1`.", "swapped"),
            ("The header range `B1:D1` covers exactly the columns of the matrix `B2:D5`, so column 1 of the MATCH is column 1 of INDEX.", "Vùng tiêu đề `B1:D1` phủ đúng các cột của ma trận `B2:D5`, để cột 1 của MATCH là cột 1 của INDEX.", "header_misaligned"),
            ("All ranges are **absolute**.", "Mọi vùng đều **tuyệt đối**.", "ranges_not_anchored"),
        ],
        approach_en=[
            "`INDEX(matrix, row_number, column_number)` returns one cell of a 2-D range.",
            "Find the row with `MATCH(orders!E2,rates!$A$2:$A$5,0)` and the column with `MATCH(orders!F2,rates!$B$1:$D$1,0)`.",
            "`=INDEX(rates!$B$2:$D$5,MATCH(…zone…),MATCH(…band…))`, filled down.",
        ],
        approach_vi=[
            "`INDEX(ma_trận, số_dòng, số_cột)` trả về một ô của vùng hai chiều.",
            "Tìm dòng bằng `MATCH(orders!E2,rates!$A$2:$A$5,0)` và cột bằng `MATCH(orders!F2,rates!$B$1:$D$1,0)`.",
            "`=INDEX(rates!$B$2:$D$5,MATCH(…vùng…),MATCH(…cân nặng…))`, rồi kéo xuống.",
        ],
        insight_en="Which zone × band combination costs the most in total this period? Is it worth negotiating that lane with the courier?",
        insight_vi="Tổ hợp vùng × cân nặng nào tốn tổng chi phí nhiều nhất kỳ này? Có đáng đàm phán tuyến đó với đơn vị giao hàng không?",
        required_functions=["INDEX", "MATCH"],
    )
)
P[-1].wrong["ranges_not_anchored"] = (
    P[-1].wrong["ranges_not_anchored"][0], P[-1].wrong["ranges_not_anchored"][1],
    {f"A{r}": f"=orders!A{r}" for r in O_ROWS}
    | {f"B{r}": f"=INDEX(rates!B{r}:D{r + 3},MATCH(orders!E{r},rates!A{r}:A{r + 3},0),MATCH(orders!F{r},rates!$B$1:$D$1,0))" for r in O_ROWS},
)

# 406 ---
OCUS, OIDS = f"orders!$B$2:$B${OL}", f"orders!$A$2:$A${OL}"


def last_order(f: dict[str, pd.DataFrame], cid: int) -> object:
    o = f["orders"][f["orders"].customer_id == cid]
    return 0 if o.empty else int(o.order_id.iloc[-1])


P.append(
    rowwise(
        rows=C_ROWS,
        sheets=[CUSTOMERS, ORDERS],
        slug="excel-406-last-order-per-customer",
        title="Latest Order per Customer",
        title_vi="Đơn gần nhất của mỗi khách hàng",
        difficulty="medium",
        tags=["xlookup", "search-mode", "last-match"],
        build=b406,
        cols=[
            (Col("customer_id", "number", "`customer_id` of the same row of `customers`", "`customer_id` ở cùng dòng của `customers`"), "=customers!A{r}"),
            (Col("last_order_id", "number", "order_id of the customer's most recent order, or 0", "order_id của đơn gần nhất của khách, hoặc 0"), f'=XLOOKUP(customers!A{{r}},{OCUS},{OIDS},0,0,-1)'),
        ],
        wrong={
            "first_match": ("Searches from the top -> returns the customer's FIRST order; the orders are sorted by date, the latest is the last match", "Tìm từ trên xuống -> trả về đơn ĐẦU TIÊN của khách; đơn được sắp theo ngày nên đơn gần nhất là kết quả khớp cuối cùng", {"B": f'=XLOOKUP(customers!A{{r}},{OCUS},{OIDS},0)'}),
            "no_if_not_found": ('Has no if_not_found -> a customer without orders shows #N/A instead of 0', 'Thiếu if_not_found -> khách chưa có đơn hiện #N/A thay vì 0', {"B": f"=XLOOKUP(customers!A{{r}},{OCUS},{OIDS},,0,-1)"}),
            "ranges_not_anchored": ("Uses relative ranges -> filled down they slide past the first orders", "Dùng vùng tương đối -> kéo xuống chúng trượt qua các đơn đầu", {}),
        },
        reference=lambda f: pd.DataFrame({"customer_id": f["customers"].customer_id, "last_order_id": [last_order(f, c) for c in f["customers"].customer_id]}),
        layout_en="One answer row per customer, in the order of the `customers` sheet; `customer_id` is a reference to `customers!A2`, `customers!A3`…",
        layout_vi="Mỗi khách hàng một dòng đáp án, theo thứ tự của sheet `customers`; `customer_id` là tham chiếu tới `customers!A2`, `customers!A3`…",
        context_en=CONTEXT_EN + " Account managers want each customer's most recent order. Orders are sorted by date.",
        context_vi=CONTEXT_VI + " Quản lý khách hàng muốn biết đơn gần nhất của từng khách. Các đơn được sắp theo ngày.",
        rules=[
            ("The orders are sorted by date, so the latest order is the **last** match: XLOOKUP with `search_mode` **-1** (from the bottom).", "Đơn được sắp theo ngày nên đơn gần nhất là kết quả khớp **cuối cùng**: XLOOKUP với `search_mode` **-1** (tìm từ dưới lên).", "first_match"),
            ("A customer with no order shows **0** (if_not_found).", "Khách chưa có đơn nào hiện **0** (if_not_found).", "no_if_not_found"),
            ("Both ranges are **absolute**.", "Cả hai vùng đều **tuyệt đối**.", "ranges_not_anchored"),
        ],
        approach_en=[
            "XLOOKUP's arguments: `XLOOKUP(key, lookup, return, if_not_found, match_mode, search_mode)`.",
            "`match_mode` 0 = exact, `search_mode` -1 = start from the last row.",
            f'`=XLOOKUP(customers!A2,{OCUS},{OIDS},0,0,-1)`, filled down to row 13.',
        ],
        approach_vi=[
            "Các đối số của XLOOKUP: `XLOOKUP(khóa, vùng_tìm, vùng_trả, nếu_không_thấy, match_mode, search_mode)`.",
            "`match_mode` 0 = chính xác, `search_mode` -1 = bắt đầu từ dòng cuối.",
            f'`=XLOOKUP(customers!A2,{OCUS},{OIDS},0,0,-1)`, kéo xuống dòng 13.',
        ],
        insight_en="Which customers have not ordered for the longest time? What would you send them?",
        insight_vi="Khách nào lâu nhất chưa quay lại mua? Bạn sẽ gửi gì cho họ?",
        required_functions=["XLOOKUP"],
    )
)
P[-1].wrong["ranges_not_anchored"] = (
    P[-1].wrong["ranges_not_anchored"][0], P[-1].wrong["ranges_not_anchored"][1],
    {f"A{r}": f"=customers!A{r}" for r in C_ROWS} | {f"B{r}": f'=XLOOKUP(customers!A{r},orders!B{r}:B{r + N_ORD - 1},orders!A{r}:A{r + N_ORD - 1},0,0,-1)' for r in C_ROWS},
)

# 407 ---
SEG_RATES = Sheet(
    "segment_rates",
    [
        Col("segment", "TEXT", "Customer segment", "Phân khúc khách hàng"),
        Col("discount_pct", "NUMERIC(5,3)", "Contract discount of the segment", "Chiết khấu hợp đồng của phân khúc"),
    ],
    "3 segments in rows 2-4",
    "3 phân khúc ở dòng 2-4",
)
SEG = f"XLOOKUP(orders!B{{r}},{CID},customers!$D$2:$D${CL})"
P.append(
    rowwise(
        rows=O_ROWS,
        sheets=[ORDERS, CUSTOMERS, SEG_RATES],
        slug="excel-407-segment-discount-two-step",
        title="Segment Discount (Two-step Lookup)",
        title_vi="Chiết khấu theo phân khúc (tra cứu hai bước)",
        difficulty="hard",
        tags=["xlookup", "nested-lookup", "ifna"],
        build=b407,
        cols=[OID, (Col("discount_pct", "number", "Contract discount of the customer's segment; 0 for unknown customers", "Chiết khấu hợp đồng theo phân khúc của khách; 0 với khách không có trong danh sách"), f"=IFNA(XLOOKUP({SEG},segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4),0)")],
        wrong={
            "one_step": ("Looks the customer ID up directly in segment_rates -> that table is keyed by segment, find the customer's segment first", "Tra trực tiếp mã khách trong segment_rates -> bảng đó dùng khóa là phân khúc, phải tìm phân khúc của khách trước", {"B": "=IFNA(XLOOKUP(orders!B{r},segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4),0)"}),
            "no_ifna": ("Does not catch #N/A -> guest orders (customer not in the list) must get 0", "Không bắt #N/A -> đơn khách vãng lai (không có trong danh sách) phải được 0", {"B": f"=XLOOKUP({SEG},segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4)"}),
            "wrong_inner_column": ("Returns the city in the first step -> the segment is customers!D", "Trả về thành phố ở bước đầu -> phân khúc nằm ở customers!D", {"B": f"=IFNA(XLOOKUP(XLOOKUP(orders!B{{r}},{CID},customers!$C$2:$C${CL}),segment_rates!$A$2:$A$4,segment_rates!$B$2:$B$4),0)"}),
        },
        reference=lambda f: pd.DataFrame(
            {"order_id": f["orders"].order_id, "discount_pct": [float(lk(f["segment_rates"], "segment", lk(f["customers"], "customer_id", c, "segment"), "discount_pct", 0)) for c in f["orders"].customer_id]}
        ),
        formats={"B": {"format": "percent", "decimals": 0}},
        layout_en=O_LAYOUT_EN,
        layout_vi=O_LAYOUT_VI,
        context_en=CONTEXT_EN + " Business and Education customers have a contract discount by segment. Guest orders use an ID that is not in `customers`.",
        context_vi=CONTEXT_VI + " Khách Business và Education có chiết khấu hợp đồng theo phân khúc. Đơn khách vãng lai dùng mã không có trong `customers`.",
        rules=[
            ("Two steps: customer_id -> `segment` (customers), then segment -> `discount_pct` (segment_rates). Nest the first XLOOKUP inside the second.", "Hai bước: customer_id -> `segment` (customers), rồi segment -> `discount_pct` (segment_rates). Lồng XLOOKUP thứ nhất vào trong XLOOKUP thứ hai.", "one_step"),
            ("An unknown customer gets **0**: wrap everything in `IFNA(…, 0)`.", "Khách không có trong danh sách được **0**: bọc tất cả trong `IFNA(…, 0)`.", "no_ifna"),
            ("The first step returns `customers!D` (segment).", "Bước thứ nhất trả về `customers!D` (phân khúc).", "wrong_inner_column"),
        ],
        approach_en=[
            f"Step 1: `{SEG.replace('{{r}}', '2')}` returns the segment of the order's customer.".replace("{r}", "2"),
            "Step 2: use that result as the key of a second XLOOKUP in segment_rates.",
            "`IFNA(…, 0)` replaces the #N/A of guest orders by 0 (but leaves other errors visible).",
        ],
        approach_vi=[
            f"Bước 1: `{SEG.replace('{{r}}', '2')}` trả về phân khúc của khách đặt đơn.".replace("{r}", "2"),
            "Bước 2: dùng kết quả đó làm khóa cho XLOOKUP thứ hai trong segment_rates.",
            "`IFNA(…, 0)` thay #N/A của đơn khách vãng lai bằng 0 (nhưng vẫn để lộ các lỗi khác).",
        ],
        insight_en="Why is IFNA safer than IFERROR here? Which mistake would IFERROR hide?",
        insight_vi="Vì sao IFNA an toàn hơn IFERROR ở đây? IFERROR sẽ che lỗi nào?",
        required_functions=["XLOOKUP", "IFNA"],
    )
)

# 408 ---


def ref408(f: dict[str, pd.DataFrame]) -> pd.DataFrame:
    p, kw = f["products"], str(f["settings"].iloc[0].keyword)
    hit = p[p.product_name.str.lower().str.contains(kw.lower(), regex=False)]
    if hit.empty:
        return pd.DataFrame([["Not found", "Not found"]], columns=["product_code", "unit_price"])
    return pd.DataFrame([[hit.product_code.iloc[0], float(hit.unit_price.iloc[0])]], columns=["product_code", "unit_price"])


P.append(
    summary(
        sheets=[PRODUCTS, SETTINGS],
        slug="excel-408-product-search-wildcards",
        title="Product Search with Wildcards",
        title_vi="Tìm sản phẩm với ký tự đại diện",
        difficulty="medium",
        tags=["xlookup", "wildcards"],
        build=b408,
        cols=[
            (Col("product_code", "text", 'Code of the first product whose name contains the keyword, or "Not found"', 'Mã của sản phẩm đầu tiên có tên chứa từ khóa, hoặc "Not found"'), f'=XLOOKUP("*"&settings!$A$2&"*",{PNAME},{PCODE},"Not found",2)'),
            (Col("unit_price", "text", 'Its unit_price, or "Not found"', 'unit_price của sản phẩm đó, hoặc "Not found"'), f'=XLOOKUP("*"&settings!$A$2&"*",{PNAME},{PPRICE},"Not found",2)'),
        ],
        wrong={
            "exact": ('Uses an exact match -> "Keyboard" never equals "Mechanical Keyboard"; use match_mode 2 with *', 'Dùng khớp chính xác -> "Keyboard" không bao giờ bằng "Mechanical Keyboard"; dùng match_mode 2 với *', {"A": f'=XLOOKUP(settings!$A$2,{PNAME},{PCODE},"Not found")', "B": f'=XLOOKUP(settings!$A$2,{PNAME},{PPRICE},"Not found")'}),
            "starts_with": ("Puts * only after the keyword -> that means 'starts with'; a word in the middle of the name is missed", "Chỉ đặt * sau từ khóa -> nghĩa là 'bắt đầu bằng'; từ nằm giữa tên bị bỏ sót", {"A": f'=XLOOKUP(settings!$A$2&"*",{PNAME},{PCODE},"Not found",2)', "B": f'=XLOOKUP(settings!$A$2&"*",{PNAME},{PPRICE},"Not found",2)'}),
            "no_if_not_found": ('Has no if_not_found -> an unknown keyword shows #N/A instead of "Not found"', 'Thiếu if_not_found -> từ khóa không có hiện #N/A thay vì "Not found"', {"A": f'=XLOOKUP("*"&settings!$A$2&"*",{PNAME},{PCODE},,2)', "B": f'=XLOOKUP("*"&settings!$A$2&"*",{PNAME},{PPRICE},,2)'}),
        },
        reference=lambda f: ref408(f),
        context_en=CONTEXT_EN + " The sales team types a word in `settings!A2` and wants the first matching product.",
        context_vi=CONTEXT_VI + " Đội bán hàng gõ một từ vào `settings!A2` và muốn biết sản phẩm đầu tiên khớp.",
        rules=[
            ("Search with **wildcards**: XLOOKUP `match_mode` **2**.", "Tìm bằng **ký tự đại diện**: XLOOKUP `match_mode` **2**.", "exact"),
            ('"Contains" = `*` on **both** sides: `"*"&settings!$A$2&"*"`.', '"Chứa" = `*` ở **cả hai** phía: `"*"&settings!$A$2&"*"`.', "starts_with"),
            ('When nothing matches, both cells show `"Not found"`.', 'Khi không có gì khớp, cả hai ô hiện `"Not found"`.', "no_if_not_found"),
        ],
        approach_en=[
            "In wildcard mode `*` = any characters (even none), `?` = one character.",
            '`"*"&settings!$A$2&"*"` turns "Lamp" into "*Lamp*": any name containing Lamp.',
            f'`=XLOOKUP("*"&settings!$A$2&"*",{PNAME},{PCODE},"Not found",2)` and the same with the price column.',
        ],
        approach_vi=[
            "Ở chế độ ký tự đại diện `*` = ký tự bất kỳ (kể cả không có), `?` = một ký tự.",
            '`"*"&settings!$A$2&"*"` biến "Lamp" thành "*Lamp*": mọi tên có chứa Lamp.',
            f'`=XLOOKUP("*"&settings!$A$2&"*",{PNAME},{PCODE},"Not found",2)` và làm tương tự với cột giá.',
        ],
        insight_en="XLOOKUP returns only the first match. How would you know whether several products contain the keyword?",
        insight_vi="XLOOKUP chỉ trả về kết quả khớp đầu tiên. Làm sao biết có nhiều sản phẩm cùng chứa từ khóa?",
        required_functions=["XLOOKUP"],
    )
)

# 409 ---
P.append(
    summary(
        sheets=[PRODUCTS],
        slug="excel-409-most-and-least-expensive",
        title="Most and Least Expensive Products",
        title_vi="Sản phẩm đắt nhất và rẻ nhất",
        difficulty="medium",
        tags=["index", "match", "max", "min"],
        build=b409,
        cols=[
            (Col("top_product", "text", "Name of the most expensive product", "Tên sản phẩm đắt nhất"), f"=INDEX({PNAME},MATCH(MAX({PPRICE}),{PPRICE},0))"),
            (Col("top_price", "number", "Its unit_price", "unit_price của nó"), f"=MAX({PPRICE})"),
            (Col("cheapest_product", "text", "Name of the cheapest product", "Tên sản phẩm rẻ nhất"), f"=INDEX({PNAME},MATCH(MIN({PPRICE}),{PPRICE},0))"),
        ],
        wrong={
            "max_as_position": ("Uses MAX(prices) as the row number -> MAX gives a price, not a position; find the position with MATCH", "Dùng MAX(giá) làm số dòng -> MAX cho ra một mức giá, không phải vị trí; hãy tìm vị trí bằng MATCH", {"A": f"=INDEX({PNAME},MAX({PPRICE}))"}),
            "index_misaligned": (f"INDEX starts at products!B1 (header) while MATCH starts at row 2 -> the name is one row above", f"INDEX bắt đầu từ products!B1 (tiêu đề) trong khi MATCH bắt đầu ở dòng 2 -> tên bị lệch lên một dòng", {"A": f"=INDEX(products!$B$1:$B${PL},MATCH(MAX({PPRICE}),{PPRICE},0))", "C": f"=INDEX(products!$B$1:$B${PL},MATCH(MIN({PPRICE}),{PPRICE},0))"}),
            "max_for_cheapest": ("Uses MAX for the cheapest product -> the cheapest is MIN", "Dùng MAX cho sản phẩm rẻ nhất -> rẻ nhất là MIN", {"C": f"=INDEX({PNAME},MATCH(MAX({PPRICE}),{PPRICE},0))"}),
        },
        reference=lambda f: (
            lambda p: pd.DataFrame(
                [[p.loc[p.unit_price.idxmax(), "product_name"], float(p.unit_price.max()), p.loc[p.unit_price.idxmin(), "product_name"]]],
                columns=["top_product", "top_price", "cheapest_product"],
            )
        )(f["products"]),
        formats={"B": {"format": "number", "decimals": 2}},
        context_en=CONTEXT_EN + " The newsletter features the most and the least expensive products of the catalogue.",
        context_vi=CONTEXT_VI + " Bản tin giới thiệu sản phẩm đắt nhất và rẻ nhất của danh mục.",
        rules=[
            ("`MAX` gives the highest **price**; its **position** comes from `MATCH(MAX(prices), prices, 0)`, and only then `INDEX` returns the name.", "`MAX` cho **mức giá** cao nhất; **vị trí** của nó lấy bằng `MATCH(MAX(giá), giá, 0)`, rồi `INDEX` mới trả về tên.", "max_as_position"),
            ("INDEX on the names uses the same rows as the prices (`2:11`).", "INDEX trên cột tên dùng đúng các dòng của cột giá (`2:11`).", "index_misaligned"),
            ("`cheapest_product` uses **MIN**.", "`cheapest_product` dùng **MIN**.", "max_for_cheapest"),
        ],
        approach_en=[
            "`MAX(prices)` gives the highest price but not the product.",
            "`MATCH(MAX(prices), prices, 0)` gives its position; `INDEX(names, position)` gives the name.",
            "Same pattern with MIN for the cheapest product.",
        ],
        approach_vi=[
            "`MAX(giá)` cho giá cao nhất nhưng không cho biết là sản phẩm nào.",
            "`MATCH(MAX(giá), giá, 0)` cho vị trí của nó; `INDEX(tên, vị_trí)` cho tên.",
            "Làm tương tự với MIN cho sản phẩm rẻ nhất.",
        ],
        insight_en="What happens with this formula if two products share the top price? Is that acceptable for a newsletter?",
        insight_vi="Công thức này xử lý thế nào nếu hai sản phẩm cùng có giá cao nhất? Điều đó có chấp nhận được cho bản tin không?",
        required_functions=["INDEX", "MATCH"],
    )
)

# 410 ---
PRICE_F = f"IFNA(XLOOKUP(orders!C{{r}},{PCODE},{PPRICE}),0)"


def ref410(f: dict[str, pd.DataFrame]) -> pd.DataFrame:
    o, p, d = f["orders"], f["products"], f["qty_discounts"]
    prices = [float(lk(p, "product_code", c, "unit_price", 0)) for c in o.product_code]
    totals = [xround(q * pr * (1 - tier(q, d)), 2) for q, pr in zip(o.qty, prices, strict=True)]
    return pd.DataFrame({"order_id": o.order_id, "unit_price": prices, "line_total": totals})


P.append(
    rowwise(
        rows=O_ROWS,
        sheets=[ORDERS, PRODUCTS, DISCOUNTS],
        slug="excel-410-order-line-totals",
        title="Order Line Totals (Case Study)",
        title_vi="Thành tiền từng đơn (tình huống tổng hợp)",
        difficulty="hard",
        tags=["xlookup", "vlookup", "approximate-match", "ifna"],
        build=b410,
        cols=[
            OID,
            (Col("unit_price", "number", "Price of the product; 0 if discontinued", "Giá sản phẩm; 0 nếu ngừng bán"), "=" + PRICE_F),
            (Col("line_total", "number", "qty × unit_price × (1 − tier discount), 2 decimals", "qty × unit_price × (1 − chiết khấu theo bậc), 2 chữ số thập phân"), f"=ROUND(orders!D{{r}}*B{{r}}*(1-VLOOKUP(orders!D{{r}},{DT},2,TRUE)),2)"),
        ],
        wrong={
            "no_ifna": ("Does not catch #N/A -> discontinued products must have a price of 0", "Không bắt #N/A -> sản phẩm ngừng bán phải có giá 0", {"B": f"=XLOOKUP(orders!C{{r}},{PCODE},{PPRICE})"}),
            "exact_tier": ("Looks the tier up with FALSE -> quantities between two thresholds return #N/A", "Tra bậc với FALSE -> số lượng nằm giữa hai ngưỡng trả về #N/A", {"C": f"=ROUND(orders!D{{r}}*B{{r}}*(1-VLOOKUP(orders!D{{r}},{DT},2,FALSE)),2)"}),
            "subtracts_rate": ("Subtracts the rate from the amount (qty × price − 0.05) -> a discount multiplies: × (1 − rate)", "Lấy thành tiền trừ đi tỷ lệ (qty × giá − 0.05) -> chiết khấu phải nhân: × (1 − tỷ lệ)", {"C": f"=ROUND(orders!D{{r}}*B{{r}}-VLOOKUP(orders!D{{r}},{DT},2,TRUE),2)"}),
        },
        reference=ref410,
        round_inputs=lambda f: [
            (q * float(lk(f["products"], "product_code", c, "unit_price", 0)) * (1 - tier(q, f["qty_discounts"])), 2) for q, c in zip(f["orders"].qty, f["orders"].product_code, strict=True)
        ],
        formats={"B": {"format": "number", "decimals": 2}, "C": {"format": "number", "decimals": 2}},
        layout_en=O_LAYOUT_EN,
        layout_vi=O_LAYOUT_VI,
        context_en=CONTEXT_EN + " Finance needs the amount of every order line: price from the catalogue, quantity discount by tier.",
        context_vi=CONTEXT_VI + " Tài chính cần thành tiền của từng dòng đơn: giá lấy từ danh mục, chiết khấu theo bậc số lượng.",
        rules=[
            ("`unit_price` from `products` by `product_code`; a discontinued product (not found) has price **0** (`IFNA`).", "`unit_price` lấy từ `products` theo `product_code`; sản phẩm ngừng bán (không tìm thấy) có giá **0** (`IFNA`).", "no_ifna"),
            ("The discount rate comes from `qty_discounts` with an **approximate** match on `qty`.", "Tỷ lệ chiết khấu lấy từ `qty_discounts` bằng khớp **gần đúng** trên `qty`.", "exact_tier"),
            ("`line_total` = `qty` × `unit_price` × (1 − rate), rounded to 2 decimals.", "`line_total` = `qty` × `unit_price` × (1 − tỷ lệ), làm tròn 2 chữ số thập phân.", "subtracts_rate"),
        ],
        approach_en=[
            f"B2: `={PRICE_F}`".replace("{r}", "2").replace("{{r}}", "2"),
            f"The tier rate: `VLOOKUP(orders!D2,{DT},2,TRUE)`.",
            "C2: `=ROUND(orders!D2*B2*(1-rate),2)` reusing B2. Fill B2:C2 down to row 21.",
        ],
        approach_vi=[
            f"B2: `={PRICE_F}`".replace("{r}", "2").replace("{{r}}", "2"),
            f"Tỷ lệ theo bậc: `VLOOKUP(orders!D2,{DT},2,TRUE)`.",
            "C2: `=ROUND(orders!D2*B2*(1-tỷ_lệ),2)` dùng lại B2. Kéo B2:C2 xuống dòng 21.",
        ],
        insight_en="How much revenue did quantity discounts cost this period? Compare it with the extra units bulk buyers ordered.",
        insight_vi="Chiết khấu số lượng làm mất bao nhiêu doanh thu kỳ này? So sánh với số đơn vị tăng thêm mà khách mua sỉ đã đặt.",
        required_functions=["XLOOKUP", "VLOOKUP"],
    )
)


if __name__ == "__main__":
    raise SystemExit(main(TOPIC["slug"], TOPIC, P))
