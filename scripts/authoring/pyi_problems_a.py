# scripts/authoring/pyi_problems_a.py
"""Python for Intermediate, topics 1-4 (python-81n .. python-84n): comprehensions, functions in depth,
errors & validation, dates & regex."""

from __future__ import annotations

from pyb_problems_a import lst, pick, ri, scalar
from pyfunc_authoring import Arg, P, Wrong, code

T1, T2, T3, T4 = "pyi-comprehensions", "pyi-functions", "pyi-errors", "pyi-datetime-regex"

BRANDS = ["Nova", "Pixel", "Zento", "Orbi", "Kiwi"]
GADGETS = ["Earbuds", "Charger", "Smartwatch", "Power Bank", "Speaker", "Keyboard", "Mouse", "Webcam", "Router", "Tablet Stand"]


def _products(rng, n=(8, 12), missing_price=False, dup=False):
    rows = []
    names = list(rng.choice(GADGETS, size=min(ri(rng, *n), len(GADGETS)), replace=False))
    for i, nm in enumerate(names):
        price = ri(rng, 19, 499) * 10000
        if missing_price and rng.random() < 0.25:
            price = None
        rows.append((f"G{i + 1:03d}", str(pick(rng, BRANDS)), f"{nm}", price, round(float(rng.uniform(2.5, 5.0)), 1), int(pick(rng, [0, 0, 3, 8, 15, 40]))))
    if dup and len(rows) > 3:
        r = rows[2]
        rows.append((f"G{len(rows) + 1:03d}", r[1], r[2], r[3], r[4], r[5]))
    return rows


PRODUCT_COLS = [("sku", "TEXT", "product code", "mã sản phẩm"), ("brand", "TEXT", "brand", "thương hiệu"),
                ("name", "TEXT", "product name", "tên sản phẩm"), ("price", "INTEGER", "price (VND), may be missing", "giá (VND), có thể thiếu"),
                ("rating", "NUMERIC", "average rating 1-5", "điểm đánh giá trung bình 1-5"), ("stock", "INTEGER", "units in stock", "số lượng tồn kho")]

# ============================================================ Topic 1: comprehensions (GadgetHub)

P811 = P(
    "811", "prices-with-vat", "Prices With VAT in One Line", "Giá có VAT trong một dòng code", "easy", "R", "with_vat",
    [lst("prices", "INTEGER", "price before VAT (VND)", "giá trước VAT (VND)")],
    lambda rng, t: {"prices": [(ri(rng, 99, 4999) * 1000 + ri(rng, 1, 999),) for _ in range(ri(rng, 6, 10))]},
    "The starter code builds the list with a loop. Rewrite it as a single list comprehension.",
    "Code mẫu tạo list bằng vòng lặp. Hãy viết lại thành một list comprehension duy nhất.",
    ["Price with 10% VAT, rounded to whole đồng, for every price.", "Use a list comprehension; `for` loops are not allowed."],
    ["Giá đã cộng 10% VAT, làm tròn đến đồng, cho mọi giá.", "Dùng list comprehension; không được dùng vòng lặp `for`."],
    "A list of ints.", "List các số nguyên.",
    code("""
        def with_vat(prices):
            return [round(p * 1.1) for p in prices]
    """),
    [Wrong("no_round", "forgets to round", "quên làm tròn",
           code("""
               def with_vat(prices):
                   return [p * 1.1 for p in prices]
           """)),
     Wrong("vat_amount", "returns only the VAT amount (p * 0.1)", "chỉ trả về tiền thuế (p * 0.1)",
           code("""
               def with_vat(prices):
                   return [round(p * 0.1) for p in prices]
           """))],
    ["Pattern: `[expression for item in items]`.", "The expression is `round(p * 1.1)`."],
    ["Mẫu: `[biểu_thức for phần_tử in danh_sách]`.", "Biểu thức là `round(p * 1.1)`."],
    tags=["comprehension", "refactor"],
    required=["list_comprehension"], forbidden=["for"],
    starter=code("""
        def with_vat(prices):
            result = []
            for p in prices:
                result.append(round(p * 1.1))
            return result
    """),
)


def _zip(rng, t):
    n = ri(rng, 5, 8)
    skus = [f"G{i:03d}" for i in rng.choice(range(1, 60), size=n, replace=False)]
    return {"skus": [(s,) for s in skus], "prices": [(ri(rng, 19, 499) * 10000,) for _ in range(n)]}


P812 = P(
    "812", "sku-price-map", "SKU-to-Price Lookup", "Bảng tra cứu SKU → giá", "easy", "W", "price_map",
    [Arg("skus", "list", [("sku", "TEXT", "product code", "mã sản phẩm")]), Arg("prices", "list", [("price", "INTEGER", "price at the same position", "giá ở cùng vị trí")])],
    _zip,
    "Two lists from the pricing tool: codes and prices at the same positions. Build a lookup dict.",
    "Hai list từ công cụ định giá: mã và giá ở cùng vị trí. Hãy tạo dict tra cứu.",
    ["`{sku: price}` pairing item i of `skus` with item i of `prices`.", "Use `zip` (in a dict comprehension or `dict(zip(...))`)."],
    ["`{sku: price}` ghép phần tử thứ i của `skus` với phần tử thứ i của `prices`.", "Dùng `zip` (trong dict comprehension hoặc `dict(zip(...))`)."],
    "A dict.", "Một dict.",
    code("""
        def price_map(skus, prices):
            return {s: p for s, p in zip(skus, prices)}
    """),
    [Wrong("nested", "two `for` clauses pair every sku with every price: each sku keeps the last price",
           "hai mệnh đề `for` ghép mọi sku với mọi giá: mỗi sku giữ giá cuối cùng",
           code("""
               def price_map(skus, prices):
                   return {s: p for s in skus for p in prices}
           """)),
     Wrong("swapped", "keys and values swapped", "đảo khóa và giá trị",
           code("""
               def price_map(skus, prices):
                   return dict(zip(prices, skus))
           """))],
    ["`zip(a, b)` walks both lists together: (a[0], b[0]), (a[1], b[1])...", "Turn the pairs into a dict."],
    ["`zip(a, b)` đi song song hai list: (a[0], b[0]), (a[1], b[1])...", "Biến các cặp thành dict."],
    tags=["zip", "dict-comprehension"],
)


def _rank(rng, t):
    rows = _products(rng)
    r0 = rows[0]
    rows[1] = (rows[1][0], rows[1][1], rows[1][2], r0[3] + 10000 if r0[3] else 50000, r0[4], rows[1][5])  # same rating
    return {"products": rows}


P813 = P(
    "813", "sort-by-two-keys", "Sort by Two Keys", "Sắp xếp theo hai tiêu chí", "medium", "W", "ranked_names",
    [Arg("products", "records", PRODUCT_COLS)], _rank,
    "The \"best rated\" page lists products by rating, and the cheaper one first when ratings tie.",
    "Trang \"đánh giá cao nhất\" liệt kê sản phẩm theo điểm, cùng điểm thì sản phẩm rẻ hơn đứng trước.",
    ["Sort by rating (high → low), then price (low → high).", "Return the product names."],
    ["Sắp theo điểm (cao → thấp), rồi theo giá (thấp → cao).", "Trả về tên sản phẩm."],
    "A list of names.", "List tên sản phẩm.",
    code("""
        def ranked_names(products):
            ordered = sorted(products, key=lambda p: (-p["rating"], p["price"]))
            return [p["name"] for p in ordered]
    """),
    [Wrong("reverse_both", "reverse=True on (rating, price): ties put the expensive product first",
           "reverse=True trên (rating, price): khi bằng điểm sản phẩm đắt đứng trước",
           code("""
               def ranked_names(products):
                   return [p["name"] for p in sorted(products, key=lambda p: (p["rating"], p["price"]), reverse=True)]
           """)),
     Wrong("rating_only", "sorts by rating only", "chỉ sắp theo điểm",
           code("""
               def ranked_names(products):
                   return [p["name"] for p in sorted(products, key=lambda p: -p["rating"])]
           """))],
    ["A key returning a tuple sorts by several criteria in order.", "Negate the number you want descending."],
    ["Khóa trả về tuple sẽ sắp theo nhiều tiêu chí lần lượt.", "Đặt dấu trừ trước số muốn sắp giảm dần."],
    tags=["sorted", "lambda"],
)


def _audit(rng, t):
    rows = [(f"O{i:04d}", bool(rng.random() < 0.85), bool(rng.random() < 0.7)) for i in range(1, ri(rng, 8, 12))]
    if t == "sample_3":
        rows = [(r[0], True, True) for r in rows]
    return {"orders": rows}


P814 = P(
    "814", "order-audit", "Order Audit With any / all", "Kiểm tra đơn hàng với any / all", "medium", "W", "audit",
    [Arg("orders", "records", [("order_id", "TEXT", "order id", "mã đơn"), ("paid", "BOOLEAN", "paid", "đã thanh toán"),
                              ("shipped", "BOOLEAN", "shipped", "đã giao cho vận chuyển")])],
    _audit,
    "The end-of-day audit answers three questions about today's orders.",
    "Kiểm tra cuối ngày trả lời ba câu hỏi về đơn hàng hôm nay.",
    ["`all_paid`: every order is paid (`all`).", "`any_unshipped`: at least one order is not shipped (`any`).",
     "`paid_not_shipped`: ids of paid orders that are not shipped, in order.", "Return a dict with the three keys in this order."],
    ["`all_paid`: mọi đơn đã thanh toán (`all`).", "`any_unshipped`: có ít nhất một đơn chưa giao (`any`).",
     "`paid_not_shipped`: mã các đơn đã thanh toán nhưng chưa giao, theo thứ tự.", "Trả về dict với ba khóa theo đúng thứ tự."],
    "A dict `{'all_paid': bool, 'any_unshipped': bool, 'paid_not_shipped': [ids]}`.", "Một dict `{'all_paid': bool, 'any_unshipped': bool, 'paid_not_shipped': [mã]}`.",
    code("""
        def audit(orders):
            return {
                "all_paid": all(o["paid"] for o in orders),
                "any_unshipped": any(not o["shipped"] for o in orders),
                "paid_not_shipped": [o["order_id"] for o in orders if o["paid"] and not o["shipped"]],
            }
    """),
    [Wrong("any_for_all", "uses any() for all_paid", "dùng any() cho all_paid",
           code("""
               def audit(orders):
                   return {"all_paid": any(o["paid"] for o in orders), "any_unshipped": any(not o["shipped"] for o in orders),
                           "paid_not_shipped": [o["order_id"] for o in orders if o["paid"] and not o["shipped"]]}
           """)),
     Wrong("all_shipped", "any_unshipped computed as not any(shipped)", "any_unshipped tính bằng not any(shipped)",
           code("""
               def audit(orders):
                   return {"all_paid": all(o["paid"] for o in orders), "any_unshipped": not any(o["shipped"] for o in orders),
                           "paid_not_shipped": [o["order_id"] for o in orders if o["paid"] and not o["shipped"]]}
           """))],
    ["`all(cond for x in xs)` / `any(cond for x in xs)` take a generator of booleans.", "A filtered comprehension gives the ids."],
    ["`all(đk for x in xs)` / `any(đk for x in xs)` nhận một generator các giá trị bool.", "Comprehension có điều kiện cho danh sách mã."],
    tags=["any-all", "comprehension"],
)


def _lines(rng, t):
    skus = ["EB1", "CH2", "SW3", "PB4", "SP5", "KB6"]
    rows = []
    for i in range(1, ri(rng, 4, 7)):
        items = [f"{s}:{ri(rng, 1, 4)}" for s in rng.choice(skus, size=ri(rng, 1, 3), replace=False)]
        rows.append((f"O{i:03d}", ";".join(items)))
    return {"orders": rows}


P815 = P(
    "815", "flatten-order-lines", "Flatten Order Lines", "Tách dòng sản phẩm của đơn hàng", "medium", "W", "order_lines",
    [Arg("orders", "records", [("order_id", "TEXT", "order id", "mã đơn"), ("items", "TEXT", "items as 'SKU:qty;SKU:qty'", "các món dạng 'SKU:sl;SKU:sl'")])],
    _lines,
    "The shop exports each order's items in a single text field. Analysis needs one row per item.",
    "Shop xuất các món của mỗi đơn trong một ô chữ. Phân tích cần mỗi món một dòng.",
    ["For `'O001'` with `'EB1:2;CH2:1'` produce `('O001', 'EB1', 2)` and `('O001', 'CH2', 1)`.", "Quantities as int; keep the order of orders and items.",
     "Try a nested comprehension."],
    ["Với `'O001'` và `'EB1:2;CH2:1'` tạo `('O001', 'EB1', 2)` và `('O001', 'CH2', 1)`.", "Số lượng là int; giữ thứ tự đơn và món.",
     "Thử dùng comprehension lồng nhau."],
    "A list of tuples `(order_id, sku, qty)`.", "List các tuple `(mã_đơn, sku, số_lượng)`.",
    code("""
        def order_lines(orders):
            return [
                (o["order_id"], item.split(":")[0], int(item.split(":")[1]))
                for o in orders
                for item in o["items"].split(";")
            ]
    """),
    [Wrong("qty_text", "keeps the quantity as text", "giữ số lượng dạng chữ",
           code("""
               def order_lines(orders):
                   return [(o["order_id"], *item.split(":")) for o in orders for item in o["items"].split(";")]
           """)),
     Wrong("first_item", "keeps only the first item of each order", "chỉ giữ món đầu tiên của mỗi đơn",
           code("""
               def order_lines(orders):
                   out = []
                   for o in orders:
                       sku, qty = o["items"].split(";")[0].split(":")
                       out.append((o["order_id"], sku, int(qty)))
                   return out
           """))],
    ["Outer loop over orders, inner loop over `items.split(';')`.", "In a comprehension the `for` clauses appear in the same order as nested loops."],
    ["Vòng ngoài duyệt đơn, vòng trong duyệt `items.split(';')`.", "Trong comprehension, các mệnh đề `for` xuất hiện theo đúng thứ tự như vòng lặp lồng."],
    tags=["nested-comprehension", "split"],
)

P816 = P(
    "816", "refactor-brand-report", "Refactor the Brand Report", "Viết gọn báo cáo theo thương hiệu", "medium", "R", "brand_report",
    [Arg("products", "records", PRODUCT_COLS)], lambda rng, t: {"products": [r if r[3] else (*r[:3], 99000, *r[4:]) for r in _products(rng)]},
    "The report works but is 20 lines of loops. Rewrite it with comprehensions only (no `for` statement).",
    "Báo cáo chạy đúng nhưng dài 20 dòng vòng lặp. Hãy viết lại chỉ bằng comprehension (không dùng câu lệnh `for`).",
    ["For each brand that has at least one product rated 4.0 or more: average price of those products, rounded to 0 decimals.",
     "Return `{brand: average}` with brands A→Z.", "`for` statements are not allowed; comprehensions are."],
    ["Với mỗi thương hiệu có ít nhất một sản phẩm điểm từ 4.0: giá trung bình của các sản phẩm đó, làm tròn 0 chữ số.",
     "Trả về `{thương hiệu: giá trung bình}`, thương hiệu sắp A→Z.", "Không được dùng câu lệnh `for`; được dùng comprehension."],
    "A dict.", "Một dict.",
    code("""
        def brand_report(products):
            good = [p for p in products if p["rating"] >= 4.0]
            brands = sorted({p["brand"] for p in good})
            return {b: round(sum(p["price"] for p in good if p["brand"] == b) / sum(1 for p in good if p["brand"] == b))
                    for b in brands}
    """),
    [Wrong("all_ratings", "averages every product, not only those rated 4.0+", "lấy trung bình mọi sản phẩm, không chỉ sản phẩm từ 4.0",
           code("""
               def brand_report(products):
                   brands = sorted({p["brand"] for p in products if p["rating"] >= 4.0})
                   return {b: round(sum(p["price"] for p in products if p["brand"] == b) / sum(1 for p in products if p["brand"] == b))
                           for b in brands}
           """)),
     Wrong("strict", "uses > 4.0 instead of >= 4.0", "dùng > 4.0 thay vì >= 4.0",
           code("""
               def brand_report(products):
                   good = [p for p in products if p["rating"] > 4.0]
                   return {b: round(sum(p["price"] for p in good if p["brand"] == b) / sum(1 for p in good if p["brand"] == b))
                           for b in sorted({p["brand"] for p in good})}
           """))],
    ["Filter once into `good`.", "A set comprehension gives the brands; a dict comprehension builds the result."],
    ["Lọc một lần vào `good`.", "Set comprehension cho danh sách thương hiệu; dict comprehension tạo kết quả."],
    tags=["comprehension", "refactor"],
    required=["comprehension"], forbidden=["for"],
    starter=code("""
        def brand_report(products):
            totals = {}
            counts = {}
            for p in products:
                if p["rating"] >= 4.0:
                    if p["brand"] not in totals:
                        totals[p["brand"]] = 0
                        counts[p["brand"]] = 0
                    totals[p["brand"]] += p["price"]
                    counts[p["brand"]] += 1
            result = {}
            for b in sorted(totals):
                result[b] = round(totals[b] / counts[b])
            return result
    """),
)


P817 = P(
    "817", "catalog-health-check", "Catalog Health Check", "Kiểm tra chất lượng dữ liệu danh mục", "hard", "C", "catalog_health",
    [Arg("products", "records", PRODUCT_COLS)], lambda rng, t: {"products": _products(rng, (8, 10), missing_price=True, dup=True)},
    "Before a sale campaign, the catalog team runs a quick health check.",
    "Trước chiến dịch giảm giá, đội danh mục chạy một bước kiểm tra nhanh.",
    ["`missing_price`: SKUs whose price is missing, in order.", "`duplicate_names`: names that appear more than once, sorted A→Z.",
     "`top_rated`: the 3 highest-rated names (ties: name A→Z).", "`in_stock_pct`: % of products with stock > 0, rounded to 1 decimal.",
     "Return a dict with these keys in this order."],
    ["`missing_price`: các SKU thiếu giá, theo thứ tự.", "`duplicate_names`: tên xuất hiện hơn một lần, sắp A→Z.",
     "`top_rated`: 3 tên có điểm cao nhất (bằng điểm: tên A→Z).", "`in_stock_pct`: % sản phẩm có stock > 0, làm tròn 1 chữ số.",
     "Trả về dict với các khóa theo đúng thứ tự."],
    "A dict.", "Một dict.",
    code("""
        def catalog_health(products):
            names = [p["name"] for p in products]
            return {
                "missing_price": [p["sku"] for p in products if p["price"] is None],
                "duplicate_names": sorted({n for n in names if names.count(n) > 1}),
                "top_rated": [p["name"] for p in sorted(products, key=lambda p: (-p["rating"], p["name"]))[:3]],
                "in_stock_pct": round(100 * sum(1 for p in products if p["stock"] > 0) / len(products), 1),
            }
    """),
    [Wrong("dups_repeated", "duplicate_names lists a name once per extra copy (no set)", "duplicate_names lặp tên theo số bản trùng (không dùng set)",
           code("""
               def catalog_health(products):
                   names = [p["name"] for p in products]
                   return {"missing_price": [p["sku"] for p in products if p["price"] is None],
                           "duplicate_names": sorted(n for n in names if names.count(n) > 1),
                           "top_rated": [p["name"] for p in sorted(products, key=lambda p: (-p["rating"], p["name"]))[:3]],
                           "in_stock_pct": round(100 * sum(1 for p in products if p["stock"] > 0) / len(products), 1)}
           """)),
     Wrong("ratio", "in_stock_pct as a ratio (0.62) instead of a percent", "in_stock_pct là tỷ lệ (0.62) thay vì phần trăm",
           code("""
               def catalog_health(products):
                   names = [p["name"] for p in products]
                   return {"missing_price": [p["sku"] for p in products if p["price"] is None],
                           "duplicate_names": sorted({n for n in names if names.count(n) > 1}),
                           "top_rated": [p["name"] for p in sorted(products, key=lambda p: (-p["rating"], p["name"]))[:3]],
                           "in_stock_pct": round(sum(1 for p in products if p["stock"] > 0) / len(products), 1)}
           """))],
    ["One comprehension per key.", "A set comprehension removes repeated duplicate names.", "`sum(1 for ... if ...)` counts."],
    ["Mỗi khóa một comprehension.", "Set comprehension loại các tên trùng lặp lại.", "`sum(1 for ... if ...)` để đếm."],
    tags=["comprehension", "case"],
)

# ============================================================ Topic 2: functions in depth (CineMax)


def _groups(rng, t):
    rows = []
    for _ in range(ri(rng, 5, 8)):
        n = ri(rng, 1, 4)
        vals = [int(pick(rng, [65000, 75000, 90000, 120000])) for _ in range(n)] + [None] * (4 - n)
        rows.append(tuple(vals))
    rows[0] = (90000, 90000, 75000, 65000)
    return {"groups": rows}


P821 = P(
    "821", "any-number-of-tickets", "Accept Any Number of Tickets (*args)", "Nhận số lượng vé tùy ý (*args)", "easy", "W", "group_price",
    [Arg("groups", "rows", [(f"ticket_{i}", "INTEGER", f"price of ticket {i} (empty if the group is smaller)", f"giá vé {i} (trống nếu nhóm ít người hơn)") for i in range(1, 5)])],
    _groups,
    "Write `group_price(*prices)`: it accepts any number of ticket prices. Groups of 4 or more get 10% off the total.",
    "Viết `group_price(*prices)`: nhận số lượng giá vé tùy ý. Nhóm từ 4 vé trở lên được giảm 10% trên tổng.",
    ["`group_price(90000, 75000)` → 165000; `group_price(90000, 90000, 75000, 65000)` → 288000.", "Round to whole đồng.",
     "The grader calls your function once per group, e.g. `group_price(*[90000, 75000])`."],
    ["`group_price(90000, 75000)` → 165000; `group_price(90000, 90000, 75000, 65000)` → 288000.", "Làm tròn đến đồng.",
     "Bài chấm gọi hàm của bạn cho từng nhóm, ví dụ `group_price(*[90000, 75000])`."],
    "Your function returns one int; the grader collects one result per group.", "Hàm trả về một số int; bài chấm gom kết quả của từng nhóm.",
    code("""
        def group_price(*prices):
            total = sum(prices)
            if len(prices) >= 4:
                total = total * 0.9
            return round(total)
    """),
    [Wrong("discount_3", "discount from 3 tickets", "giảm giá từ 3 vé",
           code("""
               def group_price(*prices):
                   return round(sum(prices) * (0.9 if len(prices) >= 3 else 1))
           """)),
     Wrong("per_ticket", "returns the average ticket price", "trả về giá vé trung bình",
           code("""
               def group_price(*prices):
                   return round(sum(prices) / len(prices) * (0.9 if len(prices) >= 4 else 1))
           """))],
    ["`*prices` collects every positional argument into a tuple.", "`len(prices)` is the group size."],
    ["`*prices` gom mọi đối số vị trí vào một tuple.", "`len(prices)` là số người trong nhóm."],
    tags=["args", "functions"],
    harness=code("""
        def run_groups(groups):
            return [group_price(*[p for p in g if p is not None]) for g in groups]
    """).replace("def run_groups", "def run_groups"),
)
P821.entry = "run_groups"
P821.starter = "def group_price(*prices):\n    # Write your code here\n    return None\n"


def _seats(rng, t):
    rows = [f"{pick(rng, list('ABCDEFG'))}{ri(rng, 1, 14)}" for _ in range(ri(rng, 3, 6))]
    return {"seats": [(s,) for s in rows]}


P822 = P(
    "822", "fix-the-shared-default", "Fix the Shared Default Argument", "Sửa lỗi tham số mặc định dùng chung", "medium", "B", "run_bookings",
    [lst("seats", "TEXT", "seat chosen by one customer", "ghế một khách chọn")],
    _seats,
    "`book(seat, booked=[])` should start a new booking list for each customer, but every customer sees "
    "the seats of the previous ones.",
    "`book(seat, booked=[])` lẽ ra tạo danh sách đặt chỗ mới cho mỗi khách, nhưng mỗi khách lại thấy cả ghế của khách trước.",
    ["`book(seat)` returns a new list with only that seat; `book(seat, existing)` adds the seat to `existing` and returns it.",
     "The grader calls `book(seat)` once per customer and collects the results.", "Fix the default argument."],
    ["`book(seat)` trả về list mới chỉ có ghế đó; `book(seat, existing)` thêm ghế vào `existing` rồi trả về.",
     "Bài chấm gọi `book(seat)` cho từng khách và gom kết quả.", "Sửa đối số mặc định."],
    "Each call returns a list of seats.", "Mỗi lần gọi trả về một list ghế.",
    code("""
        def book(seat, booked=None):
            if booked is None:
                booked = []
            booked.append(seat)
            return booked
    """),
    [Wrong("mutable_default", "`booked=[]` is created once and shared by every call", "`booked=[]` chỉ được tạo một lần và dùng chung cho mọi lần gọi",
           code("""
               def book(seat, booked=[]):
                   booked.append(seat)
                   return booked
           """))],
    ["Default values are evaluated once, when the function is defined.", "Use `booked=None` and create the list inside the function."],
    ["Giá trị mặc định được tính một lần, lúc định nghĩa hàm.", "Dùng `booked=None` và tạo list bên trong hàm."],
    tags=["default-arguments", "mutability", "debugging"],
    harness=code("""
        def run_bookings(seats):
            return [list(book(s)) for s in seats]
    """),
    starter=code("""
        def book(seat, booked=[]):
            booked.append(seat)
            return booked
    """),
)


def _rule_prices(rng, t):
    return {"prices": [(int(pick(rng, [65000, 75000, 90000, 120000, 150000])),) for _ in range(ri(rng, 4, 7))]}


P823 = P(
    "823", "apply-a-pricing-rule", "Apply a Pricing Rule", "Áp dụng quy tắc giá", "medium", "W", "run_rules",
    [lst("prices", "INTEGER", "ticket price (VND)", "giá vé (VND)")],
    _rule_prices,
    "Functions are values: you can pass one to another function. Write `apply_rule(prices, rule)`.",
    "Hàm cũng là giá trị: có thể truyền một hàm vào hàm khác. Hãy viết `apply_rule(prices, rule)`.",
    ["`rule` is a function that takes one price and returns the new price.", "Return the list of new prices, rounded to whole đồng.",
     "The grader calls it with three rules: 20% off, minus 10,000 đ, and a weekend surcharge of 15%."],
    ["`rule` là một hàm nhận một giá và trả về giá mới.", "Trả về list giá mới, làm tròn đến đồng.",
     "Bài chấm gọi hàm với ba quy tắc: giảm 20%, trừ 10.000 đ và phụ thu cuối tuần 15%."],
    "A list of ints for each rule.", "Một list số nguyên cho mỗi quy tắc.",
    code("""
        def apply_rule(prices, rule):
            return [round(rule(p)) for p in prices]
    """),
    [Wrong("calls_once", "applies the rule to the first price only", "chỉ áp quy tắc cho giá đầu tiên",
           code("""
               def apply_rule(prices, rule):
                   return [round(rule(prices[0]))] + prices[1:]
           """)),
     Wrong("ignores_rule", "ignores the rule and returns the prices", "bỏ qua quy tắc và trả về giá gốc",
           code("""
               def apply_rule(prices, rule):
                   return list(prices)
           """))],
    ["Call `rule(p)` for each price.", "Do not decide what the rule does: the caller gives it."],
    ["Gọi `rule(p)` cho từng giá.", "Không tự quyết quy tắc làm gì: nơi gọi truyền vào."],
    tags=["higher-order-functions"],
    harness=code("""
        def run_rules(prices):
            rules = [lambda p: p * 0.8, lambda p: max(p - 10000, 0), lambda p: p * 1.15]
            return [apply_rule(list(prices), r) for r in rules]
    """),
    starter="def apply_rule(prices, rule):\n    # Write your code here\n    return None\n",
)


def _pairs(rng, t):
    return {"offers": [(int(pick(rng, [5, 10, 15, 20, 30, 50])), int(pick(rng, [65000, 75000, 90000, 120000]))) for _ in range(ri(rng, 5, 8))]}


P824 = P(
    "824", "discount-factory", "Discount Function Factory (Closure)", "Hàm tạo hàm giảm giá (closure)", "medium", "W", "run_offers",
    [Arg("offers", "records", [("pct", "INTEGER", "discount percent", "phần trăm giảm"), ("price", "INTEGER", "ticket price", "giá vé")])],
    _pairs,
    "Write `make_discount(pct)` that **returns a function**: the returned function takes a price and applies that discount.",
    "Viết `make_discount(pct)` **trả về một hàm**: hàm được trả về nhận một giá và áp mức giảm đó.",
    ["`make_discount(20)(100000)` → 80000.", "Round to whole đồng.", "The grader calls `make_discount(pct)(price)` for every offer."],
    ["`make_discount(20)(100000)` → 80000.", "Làm tròn đến đồng.", "Bài chấm gọi `make_discount(pct)(price)` cho từng ưu đãi."],
    "Each call of the returned function gives an int.", "Mỗi lần gọi hàm được trả về cho ra một số int.",
    code("""
        def make_discount(pct):
            def apply(price):
                return round(price * (1 - pct / 100))
            return apply
    """),
    [Wrong("returns_value", "make_discount returns a number, not a function (calling it fails)", "make_discount trả về một số, không phải hàm",
           code("""
               def make_discount(pct):
                   def apply(price):
                       return round(price * pct / 100)
                   return apply
           """))],
    ["Define an inner function that uses `pct` from the outer one (a closure).", "Return the inner function itself, without calling it."],
    ["Định nghĩa hàm bên trong dùng `pct` của hàm bên ngoài (closure).", "Trả về chính hàm bên trong, không gọi nó."],
    tags=["closures"],
    harness=code("""
        def run_offers(offers):
            return [make_discount(o["pct"])(o["price"]) for o in offers]
    """),
    starter="def make_discount(pct):\n    # Write your code here\n    return None\n",
)
P824.wrongs[0] = Wrong("discount_amount", "the returned function gives the discount amount instead of the new price",
                       "hàm được trả về cho ra số tiền giảm thay vì giá mới", P824.wrongs[0].code)


def _bookings(rng, t):
    return {"bookings": [(f"B{i:03d}", int(pick(rng, [75000, 90000, 120000])), ri(rng, 1, 6)) for i in range(1, ri(rng, 5, 8))]}


P825 = P(
    "825", "dont-mutate-the-input", "Don't Mutate the Input", "Không sửa dữ liệu đầu vào", "medium", "B", "run_with_fee",
    [Arg("bookings", "records", [("booking_id", "TEXT", "booking id", "mã đặt vé"), ("price", "INTEGER", "ticket price", "giá vé"),
                                ("tickets", "INTEGER", "number of tickets", "số vé")])],
    _bookings,
    "`with_fee(bookings)` should return new records with a `total` that includes a 5,000 đ fee per ticket. "
    "It also changes the caller's data, which later breaks the finance report.",
    "`with_fee(bookings)` cần trả về các bản ghi mới có `total` gồm phí 5.000 đ mỗi vé. "
    "Nhưng hàm lại sửa luôn dữ liệu của nơi gọi, làm hỏng báo cáo tài chính phía sau.",
    ["`total` = (price + 5000) × tickets.", "Return new dicts with every original key plus `total`; leave `bookings` unchanged.",
     "The grader also checks that the input is unchanged after the call."],
    ["`total` = (price + 5000) × tickets.", "Trả về dict mới gồm mọi khóa cũ cộng `total`; giữ nguyên `bookings`.",
     "Bài chấm kiểm tra cả việc dữ liệu đầu vào không bị thay đổi sau khi gọi."],
    "A dict `{'rows': [...], 'input_unchanged': True}` (built by the grader).", "Một dict `{'rows': [...], 'input_unchanged': True}` (bài chấm tạo).",
    code("""
        def with_fee(bookings):
            return [{**b, "total": (b["price"] + 5000) * b["tickets"]} for b in bookings]
    """),
    [Wrong("mutates", "adds `total` and changes `price` inside the caller's dicts", "thêm `total` và sửa `price` ngay trong dict của nơi gọi",
           code("""
               def with_fee(bookings):
                   for b in bookings:
                       b["price"] = b["price"] + 5000
                       b["total"] = b["price"] * b["tickets"]
                   return bookings
           """))],
    ["`{**b, 'total': ...}` builds a new dict from `b`.", "A comprehension returns a new list; the original dicts stay as they were."],
    ["`{**b, 'total': ...}` tạo dict mới từ `b`.", "Comprehension trả về list mới; các dict gốc giữ nguyên."],
    tags=["pure-functions", "mutability", "debugging"],
    harness=code("""
        import copy


        def run_with_fee(bookings):
            before = copy.deepcopy(bookings)
            rows = with_fee(bookings)
            return {"rows": [(r["booking_id"], r["price"], r["total"]) for r in rows], "input_unchanged": bookings == before}
    """),
    starter=code("""
        def with_fee(bookings):
            for b in bookings:
                b["price"] = b["price"] + 5000
                b["total"] = b["price"] * b["tickets"]
            return bookings
    """),
)


def _kw(rng, t):
    return {"customers": [(int(pick(rng, [75000, 90000, 120000])), bool(rng.random() < 0.4), bool(rng.random() < 0.3)) for _ in range(ri(rng, 5, 8))]}


P826 = P(
    "826", "keyword-only-flags", "Keyword-Only Flags", "Tham số chỉ truyền theo tên (keyword-only)", "medium", "W", "run_prices",
    [Arg("customers", "records", [("base", "INTEGER", "base ticket price", "giá vé gốc"), ("member", "BOOLEAN", "loyalty member", "thành viên"),
                                 ("student", "BOOLEAN", "student", "sinh viên")])],
    _kw,
    "`ticket_price(90000, True, False)` is unreadable. Make the two flags keyword-only: `ticket_price(90000, member=True)`.",
    "`ticket_price(90000, True, False)` rất khó đọc. Hãy bắt hai cờ phải truyền theo tên: `ticket_price(90000, member=True)`.",
    ["Signature: `def ticket_price(base, *, member=False, student=False)`.", "Members get 10% off, students 20% off; both → only the bigger discount (20%).",
     "Round to whole đồng. The grader also checks that a positional call `ticket_price(90000, True)` raises `TypeError`."],
    ["Chữ ký hàm: `def ticket_price(base, *, member=False, student=False)`.", "Thành viên giảm 10%, sinh viên giảm 20%; cả hai → chỉ áp mức lớn hơn (20%).",
     "Làm tròn đến đồng. Bài chấm kiểm tra cả việc gọi theo vị trí `ticket_price(90000, True)` phải báo `TypeError`."],
    "The grader returns `{'prices': [...], 'keyword_only': True}`.", "Bài chấm trả về `{'prices': [...], 'keyword_only': True}`.",
    code("""
        def ticket_price(base, *, member=False, student=False):
            discount = 0.2 if student else 0.1 if member else 0
            return round(base * (1 - discount))
    """),
    [Wrong("positional", "flags are normal parameters: positional calls still work", "cờ là tham số thường: vẫn gọi theo vị trí được",
           code("""
               def ticket_price(base, member=False, student=False):
                   discount = 0.2 if student else 0.1 if member else 0
                   return round(base * (1 - discount))
           """)),
     Wrong("stacked", "adds both discounts (30%)", "cộng dồn hai mức giảm (30%)",
           code("""
               def ticket_price(base, *, member=False, student=False):
                   return round(base * (1 - 0.1 * member - 0.2 * student))
           """))],
    ["A bare `*` in the signature makes every parameter after it keyword-only.", "Pick the bigger discount with a conditional expression."],
    ["Dấu `*` đứng riêng trong chữ ký làm mọi tham số phía sau phải truyền theo tên.", "Chọn mức giảm lớn hơn bằng biểu thức điều kiện."],
    tags=["keyword-only", "functions"],
    harness=code("""
        def run_prices(customers):
            prices = [ticket_price(c["base"], member=c["member"], student=c["student"]) for c in customers]
            try:
                ticket_price(90000, True)
                keyword_only = False
            except TypeError:
                keyword_only = True
            return {"prices": prices, "keyword_only": keyword_only}
    """),
    starter="def ticket_price(base, member=False, student=False):\n    # Make member and student keyword-only\n    return None\n",
)


def _promo(rng, t):
    rules = [("WEEKDAY", 1, "pct", 15), ("MEMBER", 2, "pct", 10), ("COMBO", 3, "fixed", 20000), ("STUDENT", 4, "pct", 20)]
    chosen = [r for r in rules if rng.random() < 0.8] or rules[:2]
    rng.shuffle(chosen)
    return {"prices": [(int(pick(rng, [75000, 90000, 120000, 180000, 250000])),) for _ in range(ri(rng, 4, 6))], "rules": chosen}


P827 = P(
    "827", "promotion-engine", "Promotion Engine", "Bộ máy tính khuyến mãi", "hard", "C", "promotions",
    [lst("prices", "INTEGER", "ticket price before promotions", "giá vé trước khuyến mãi"),
     Arg("rules", "records", [("name", "TEXT", "promotion name", "tên khuyến mãi"), ("priority", "INTEGER", "1 = applied first", "1 = áp dụng trước"),
                             ("kind", "TEXT", "'pct' (percent off the current price) or 'fixed' (đồng off)", "'pct' (giảm % trên giá hiện tại) hoặc 'fixed' (giảm số tiền)"),
                             ("value", "INTEGER", "percent or amount", "phần trăm hoặc số tiền")])],
    _promo,
    "Promotions stack in priority order, but the total discount may never exceed 50% of the original price.",
    "Các khuyến mãi cộng dồn theo thứ tự ưu tiên, nhưng tổng mức giảm không bao giờ vượt quá 50% giá gốc.",
    ["Apply the rules from priority 1 upward to the current price ('pct' multiplies, 'fixed' subtracts).",
     "Floor: the final price is at least 50% of the original price.", "Round the final price to whole đồng.",
     "For each price return `(original, final, 'NAME1+NAME2+...')` listing the applied rules in order."],
    ["Áp các quy tắc từ ưu tiên 1 trở lên trên giá hiện tại ('pct' nhân, 'fixed' trừ).",
     "Sàn: giá cuối ít nhất bằng 50% giá gốc.", "Làm tròn giá cuối đến đồng.",
     "Với mỗi giá trả về `(giá_gốc, giá_cuối, 'TÊN1+TÊN2+...')` liệt kê các quy tắc đã áp theo thứ tự."],
    "A list of tuples.", "List các tuple.",
    code("""
        def apply_one(price, rule):
            if rule["kind"] == "pct":
                return price * (1 - rule["value"] / 100)
            return price - rule["value"]


        def promotions(prices, rules):
            ordered = sorted(rules, key=lambda r: r["priority"])
            names = "+".join(r["name"] for r in ordered)
            result = []
            for p in prices:
                current = p
                for r in ordered:
                    current = apply_one(current, r)
                result.append((p, round(max(current, p * 0.5)), names))
            return result
    """),
    [Wrong("no_floor", "no 50% floor", "không có sàn 50%",
           code("""
               def promotions(prices, rules):
                   ordered = sorted(rules, key=lambda r: r["priority"])
                   out = []
                   for p in prices:
                       c = p
                       for r in ordered:
                           c = c * (1 - r["value"] / 100) if r["kind"] == "pct" else c - r["value"]
                       out.append((p, round(c), "+".join(r["name"] for r in ordered)))
                   return out
           """)),
     Wrong("on_original", "percent rules use the original price, not the current one", "quy tắc phần trăm tính trên giá gốc, không phải giá hiện tại",
           code("""
               def promotions(prices, rules):
                   ordered = sorted(rules, key=lambda r: r["priority"])
                   out = []
                   for p in prices:
                       c = p
                       for r in ordered:
                           c = c - p * r["value"] / 100 if r["kind"] == "pct" else c - r["value"]
                       out.append((p, round(max(c, p * 0.5)), "+".join(r["name"] for r in ordered)))
                   return out
           """))],
    ["Sort the rules by priority once.", "A helper applies one rule; loop over the rules for each price.", "Apply the floor with `max(current, p * 0.5)`."],
    ["Sắp quy tắc theo ưu tiên một lần.", "Một hàm phụ áp một quy tắc; duyệt các quy tắc cho từng giá.", "Áp sàn bằng `max(current, p * 0.5)`."],
    tags=["functions", "composition", "case"],
)

# ============================================================ Topic 3: errors & validation (PayNow e-wallet)


def _ratios(rng, t):
    rows = [(ri(rng, 0, 900), ri(rng, 0, 1000)) for _ in range(ri(rng, 6, 9))]
    rows[ri(rng, 0, len(rows) - 1)] = (ri(rng, 1, 50), 0)
    return {"pairs": rows}


P831 = P(
    "831", "safe-divide", "Safe Division", "Phép chia an toàn", "easy", "W", "success_rates",
    [Arg("pairs", "records", [("success", "INTEGER", "successful payments", "giao dịch thành công"), ("total", "INTEGER", "all payment attempts", "tổng số lần thanh toán")])],
    _ratios,
    "Success rate per merchant. New merchants have no attempts yet.",
    "Tỷ lệ thành công theo từng merchant. Merchant mới chưa có lượt thanh toán nào.",
    ["Rate = success / total, rounded to 4 decimals.", "total = 0 → `None` (catch `ZeroDivisionError` or check first)."],
    ["Tỷ lệ = success / total, làm tròn 4 chữ số.", "total = 0 → `None` (bắt `ZeroDivisionError` hoặc kiểm tra trước)."],
    "A list of floats / None.", "List các số thực / None.",
    code("""
        def success_rates(pairs):
            rates = []
            for p in pairs:
                try:
                    rates.append(round(p["success"] / p["total"], 4))
                except ZeroDivisionError:
                    rates.append(None)
            return rates
    """),
    [Wrong("zero_rate", "uses 0 instead of None when there are no attempts", "dùng 0 thay vì None khi chưa có lượt nào",
           code("""
               def success_rates(pairs):
                   return [round(p["success"] / p["total"], 4) if p["total"] else 0 for p in pairs]
           """))],
    ["Put the division in `try`, return None in `except ZeroDivisionError`."],
    ["Đặt phép chia trong `try`, trả về None trong `except ZeroDivisionError`."],
    tags=["try-except"],
)


def _money_texts(rng, t):
    out = []
    for _ in range(ri(rng, 7, 10)):
        v = ri(rng, 10, 9999) * 1000
        style = int(pick(rng, [0, 1, 2, 3, 4]))
        if style == 0:
            s = f"{v:,}".replace(",", ".") + "đ"
        elif style == 1:
            s = f"{v:,} VND"
        elif style == 2:
            s = str(v)
        elif style == 3:
            s = f" {v:,}.00 "
        else:
            s = str(pick(rng, ["N/A", "-", "pending"]))
        out.append((s,))
    out[0] = ("1.250.000đ",)
    return {"texts": out}


P832 = P(
    "832", "parse-money-text", "Parse Money Text", "Chuyển số tiền dạng text sang số", "easy", "W", "parse_amounts",
    [lst("texts", "TEXT", "amount typed by users or partners", "số tiền do người dùng / đối tác nhập")],
    _money_texts,
    "Partners send amounts in many formats: `'1.250.000đ'`, `'250,000 VND'`, `' 99,000.00 '`, `'N/A'`.",
    "Đối tác gửi số tiền theo nhiều định dạng: `'1.250.000đ'`, `'250,000 VND'`, `' 99,000.00 '`, `'N/A'`.",
    ["Remove spaces, `đ`, `VND`, a trailing `.00`, and the thousands separators `.` / `,`.", "Return an int, or `None` when the text is not a number (catch `ValueError`)."],
    ["Bỏ khoảng trắng, `đ`, `VND`, phần `.00` ở cuối và dấu phân cách hàng nghìn `.` / `,`.", "Trả về int, hoặc `None` khi chuỗi không phải số (bắt `ValueError`)."],
    "A list of int / None.", "List int / None.",
    code("""
        def parse_amount(text):
            s = text.strip().replace("VND", "").replace("đ", "").strip()
            if s.endswith(".00"):
                s = s[:-3]
            s = s.replace(".", "").replace(",", "")
            try:
                return int(s)
            except ValueError:
                return None


        def parse_amounts(texts):
            return [parse_amount(t) for t in texts]
    """),
    [Wrong("keeps_decimals", "removes '.' before handling '.00': '99,000.00' becomes 9900000", "bỏ '.' trước khi xử lý '.00': '99,000.00' thành 9900000",
           code("""
               def parse_amounts(texts):
                   out = []
                   for t in texts:
                       s = t.strip().replace("VND", "").replace("đ", "").replace(".", "").replace(",", "").strip()
                       try:
                           out.append(int(s))
                       except ValueError:
                           out.append(None)
                   return out
           """)),
     Wrong("zero_for_bad", "returns 0 for text that is not a number", "trả về 0 cho chuỗi không phải số",
           code("""
               def parse_amounts(texts):
                   out = []
                   for t in texts:
                       s = t.strip().replace("VND", "").replace("đ", "").strip()
                       s = s[:-3] if s.endswith(".00") else s
                       try:
                           out.append(int(s.replace(".", "").replace(",", "")))
                       except ValueError:
                           out.append(0)
                   return out
           """))],
    ["Clean step by step: strip, remove units, drop `.00`, remove separators.", "`try: int(s)` / `except ValueError: None`."],
    ["Làm sạch từng bước: strip, bỏ đơn vị, bỏ `.00`, bỏ dấu phân cách.", "`try: int(s)` / `except ValueError: None`."],
    tags=["try-except", "cleaning"],
)


def _txns(rng, t):
    rows = []
    for i in range(1, ri(rng, 7, 10)):
        v = str(ri(rng, 10, 900) * 1000) if rng.random() > 0.25 else str(pick(rng, ["N/A", "?", "1O000"]))
        rows.append((f"T{i:04d}", v))
    return {"txns": rows}


P833 = P(
    "833", "catch-the-right-error", "Catch the Right Exception", "Bắt đúng loại exception", "medium", "B", "parse_txn_amounts",
    [Arg("txns", "records", [("txn_id", "TEXT", "transaction id", "mã giao dịch"), ("amount", "TEXT", "amount as text", "số tiền dạng chữ")])],
    _txns,
    "Every amount comes out as `None`, even the valid ones. A bare `except:` hides the real bug.",
    "Mọi số tiền đều ra `None`, kể cả số hợp lệ. Một câu `except:` trống đang che mất lỗi thật.",
    ["Return `int(amount)` for each transaction, `None` when the text is not a number.", "Catch only `ValueError`, then fix the bug it was hiding."],
    ["Trả về `int(amount)` cho từng giao dịch, `None` khi chuỗi không phải số.", "Chỉ bắt `ValueError`, rồi sửa lỗi mà nó đang che."],
    "A list of int / None.", "List int / None.",
    code("""
        def parse_txn_amounts(txns):
            out = []
            for t in txns:
                try:
                    out.append(int(t["amount"]))
                except ValueError:
                    out.append(None)
            return out
    """),
    [Wrong("bare_except", "`except:` catches the KeyError of the typo `t['amout']`, so every row becomes None",
           "`except:` bắt cả KeyError do gõ sai `t['amout']`, nên mọi dòng thành None",
           code("""
               def parse_txn_amounts(txns):
                   out = []
                   for t in txns:
                       try:
                           out.append(int(t["amout"]))
                       except:  # noqa: E722
                           out.append(None)
                   return out
           """))],
    ["Replace `except:` with `except ValueError:`: the code now crashes with `KeyError: 'amout'`.", "Fix the key name."],
    ["Thay `except:` bằng `except ValueError:`: code sẽ báo `KeyError: 'amout'`.", "Sửa lại tên khóa."],
    tags=["try-except", "debugging"],
    starter=code("""
        def parse_txn_amounts(txns):
            out = []
            for t in txns:
                try:
                    out.append(int(t["amout"]))
                except:
                    out.append(None)
            return out
    """),
)


def _forms(rng, t):
    rows = []
    for _ in range(ri(rng, 6, 9)):
        name = str(pick(rng, ["an", "binh", "chi", "dung", "ha"]))
        email = f"{name}@{pick(rng, ['gmail.com', 'paynow.vn'])}" if rng.random() > 0.3 else str(pick(rng, [name, f"{name}@", None]))
        phone = "09" + "".join(str(ri(rng, 0, 9)) for _ in range(8)) if rng.random() > 0.3 else str(pick(rng, ["0912", "abc", ""])) or None
        age = int(pick(rng, [15, 18, 22, 35, 64, 101])) if rng.random() > 0.15 else None
        rows.append((email, phone, age))
    return {"forms": rows}


P834 = P(
    "834", "validate-signups", "Validate Sign-Up Forms", "Kiểm tra form đăng ký", "medium", "W", "validate_forms",
    [Arg("forms", "records", [("email", "TEXT", "email (may be empty)", "email (có thể trống)"), ("phone", "TEXT", "phone (may be empty)", "số điện thoại (có thể trống)"),
                             ("age", "INTEGER", "age (may be empty)", "tuổi (có thể trống)")])],
    _forms,
    "Each sign-up form gets a list of problems so the app can show them to the user.",
    "Mỗi form đăng ký nhận một danh sách lỗi để app hiển thị cho người dùng.",
    ["`email`: missing, or no `@`, or nothing after `@` → problem `'email'`.", "`phone`: missing, or not exactly 10 digits → `'phone'`.",
     "`age`: missing, or outside 16-100 → `'age'`.", "Return one string per form: the problems joined by `','` in the order email, phone, age, or `'ok'`."],
    ["`email`: trống, hoặc không có `@`, hoặc không có gì sau `@` → lỗi `'email'`.", "`phone`: trống, hoặc không đúng 10 chữ số → `'phone'`.",
     "`age`: trống, hoặc ngoài khoảng 16-100 → `'age'`.", "Trả về một chuỗi cho mỗi form: các lỗi nối bằng `','` theo thứ tự email, phone, age, hoặc `'ok'`."],
    "A list of strings.", "List các chuỗi.",
    code("""
        def problems(form):
            out = []
            email = form["email"]
            if email is None or "@" not in email or email.split("@")[1] == "":
                out.append("email")
            phone = form["phone"]
            if phone is None or len(phone) != 10 or not phone.isdigit():
                out.append("phone")
            age = form["age"]
            if age is None or not 16 <= age <= 100:
                out.append("age")
            return out


        def validate_forms(forms):
            return [",".join(problems(f)) or "ok" for f in forms]
    """),
    [Wrong("at_only", "only checks that '@' is present ('an@' passes)", "chỉ kiểm có '@' ('an@' vẫn qua)",
           code("""
               def validate_forms(forms):
                   out = []
                   for f in forms:
                       p = []
                       if f["email"] is None or "@" not in f["email"]:
                           p.append("email")
                       if f["phone"] is None or len(f["phone"]) != 10 or not f["phone"].isdigit():
                           p.append("phone")
                       if f["age"] is None or not 16 <= f["age"] <= 100:
                           p.append("age")
                       out.append(",".join(p) or "ok")
                   return out
           """)),
     Wrong("age_strict", "accepts ages 16-99 only (100 rejected) and 15 accepted", "chỉ chấp nhận tuổi trong 16-99 và nhận cả 15",
           code("""
               def validate_forms(forms):
                   out = []
                   for f in forms:
                       p = []
                       if f["email"] is None or "@" not in f["email"] or f["email"].split("@")[1] == "":
                           p.append("email")
                       if f["phone"] is None or len(f["phone"]) != 10 or not f["phone"].isdigit():
                           p.append("phone")
                       if f["age"] is None or not 15 <= f["age"] < 100:
                           p.append("age")
                       out.append(",".join(p) or "ok")
                   return out
           """))],
    ["Write one helper that returns the list of problems of a form.", "Check `None` first in every rule.", "`','.join(list) or 'ok'` gives 'ok' for an empty list."],
    ["Viết một hàm phụ trả về danh sách lỗi của một form.", "Kiểm `None` trước trong mọi quy tắc.", "`','.join(list) or 'ok'` cho 'ok' khi list rỗng."],
    tags=["validation"],
)
P834.wrongs[1] = Wrong("age_range", "age check uses 15 <= age < 100 (accepts 15, rejects 100)", "kiểm tuổi bằng 15 <= age < 100 (nhận 15, loại 100)", P834.wrongs[1].code)


def _withdrawals(rng, t):
    rows = []
    balance = ri(rng, 200, 900) * 1000
    for _ in range(ri(rng, 6, 9)):
        rows.append((balance, int(pick(rng, [-50000, 0, 50000, 120000, balance, balance + 10000, 300000]))))
    return {"requests": rows}


P835 = P(
    "835", "raise-for-bad-withdrawals", "Raise Errors for Invalid Withdrawals", "Báo lỗi khi rút tiền không hợp lệ", "medium", "W", "run_withdrawals",
    [Arg("requests", "records", [("balance", "INTEGER", "wallet balance (VND)", "số dư ví (VND)"), ("amount", "INTEGER", "amount to withdraw", "số tiền muốn rút")])],
    _withdrawals,
    "`withdraw(balance, amount)` must refuse bad requests by **raising** exceptions, so the caller decides what to show.",
    "`withdraw(balance, amount)` phải từ chối yêu cầu không hợp lệ bằng cách **raise** exception, để nơi gọi tự quyết hiển thị gì.",
    ["amount ≤ 0 → `raise ValueError(...)`.", "amount > balance → raise your own exception class `InsufficientBalance` (a subclass of `Exception`).",
     "Otherwise return the new balance.", "The grader records the new balance or the exception class name for each request."],
    ["amount ≤ 0 → `raise ValueError(...)`.", "amount > balance → raise class exception tự định nghĩa `InsufficientBalance` (kế thừa `Exception`).",
     "Ngược lại trả về số dư mới.", "Bài chấm ghi lại số dư mới hoặc tên class exception cho từng yêu cầu."],
    "Grader result: a list of new balances or exception names.", "Kết quả bài chấm: list số dư mới hoặc tên exception.",
    code("""
        class InsufficientBalance(Exception):
            pass


        def withdraw(balance, amount):
            if amount <= 0:
                raise ValueError("amount must be positive")
            if amount > balance:
                raise InsufficientBalance(f"balance {balance} < {amount}")
            return balance - amount
    """),
    [Wrong("valueerror_for_all", "raises ValueError for an insufficient balance too", "raise ValueError cho cả trường hợp không đủ số dư",
           code("""
               def withdraw(balance, amount):
                   if amount <= 0 or amount > balance:
                       raise ValueError("bad amount")
                   return balance - amount
           """)),
     Wrong("zero_allowed", "allows amount = 0 (uses < 0)", "cho phép amount = 0 (dùng < 0)",
           code("""
               class InsufficientBalance(Exception):
                   pass


               def withdraw(balance, amount):
                   if amount < 0:
                       raise ValueError("amount must be positive")
                   if amount > balance:
                       raise InsufficientBalance("no money")
                   return balance - amount
           """))],
    ["Define `class InsufficientBalance(Exception): pass`.", "Check the rules in order and `raise` the right exception.", "Return the new balance only when everything is fine."],
    ["Định nghĩa `class InsufficientBalance(Exception): pass`.", "Kiểm các quy tắc theo thứ tự và `raise` đúng exception.", "Chỉ trả về số dư mới khi mọi thứ hợp lệ."],
    tags=["raise", "custom-exceptions"],
    harness=code("""
        def run_withdrawals(requests):
            out = []
            for r in requests:
                try:
                    out.append(str(withdraw(r["balance"], r["amount"])))
                except Exception as e:  # noqa: BLE001
                    out.append(type(e).__name__)
            return out
    """),
    starter="class InsufficientBalance(Exception):\n    pass\n\n\ndef withdraw(balance, amount):\n    # Write your code here\n    return balance\n",
)


def _rows(rng, t):
    rows = []
    for i in range(1, ri(rng, 8, 11)):
        cur = str(pick(rng, ["VND", "VND", "vnd", "USD", ""])) or None
        amt = str(pick(rng, [str(ri(rng, 10, 900) * 1000), str(ri(rng, 10, 900) * 1000), "-5000", "abc", ""])) or None
        rows.append((f"R{i:03d}", amt, cur))
    return {"rows": rows}


P836 = P(
    "836", "split-good-and-bad-rows", "Split Valid and Invalid Rows", "Tách dòng hợp lệ và dòng lỗi", "medium", "W", "check_rows",
    [Arg("rows", "records", [("row_id", "TEXT", "row id", "mã dòng"), ("amount", "TEXT", "amount as text (may be empty)", "số tiền dạng chữ (có thể trống)"),
                            ("currency", "TEXT", "currency (may be empty)", "loại tiền (có thể trống)")])],
    _rows,
    "Import rows are checked before loading; each bad row needs a reason.",
    "Các dòng nhập vào được kiểm tra trước khi nạp; mỗi dòng lỗi cần ghi lý do.",
    ["Reason `'missing_amount'` (empty), `'not_a_number'` (`int()` fails), `'negative'` (< 0), `'currency'` (not VND, any case, or empty), checked in this order.",
     "A good row: status `'ok'`, amount as int, reason `None`.", "Return a list of dicts `{'row_id', 'status', 'amount', 'reason'}`; bad rows have amount `None`."],
    ["Lý do `'missing_amount'` (trống), `'not_a_number'` (`int()` lỗi), `'negative'` (< 0), `'currency'` (không phải VND, không phân biệt hoa thường, hoặc trống), kiểm theo thứ tự này.",
     "Dòng hợp lệ: status `'ok'`, amount là int, reason `None`.", "Trả về list các dict `{'row_id', 'status', 'amount', 'reason'}`; dòng lỗi có amount `None`."],
    "A list of dicts.", "List các dict.",
    code("""
        def check_row(r):
            if r["amount"] is None:
                return None, "missing_amount"
            try:
                amount = int(r["amount"])
            except ValueError:
                return None, "not_a_number"
            if amount < 0:
                return None, "negative"
            if r["currency"] is None or r["currency"].upper() != "VND":
                return None, "currency"
            return amount, None


        def check_rows(rows):
            out = []
            for r in rows:
                amount, reason = check_row(r)
                out.append({"row_id": r["row_id"], "status": "ok" if reason is None else "bad", "amount": amount, "reason": reason})
            return out
    """),
    [Wrong("case_sensitive", "only accepts 'VND' in upper case", "chỉ nhận 'VND' viết hoa",
           code("""
               def check_rows(rows):
                   out = []
                   for r in rows:
                       reason, amount = None, None
                       if r["amount"] is None:
                           reason = "missing_amount"
                       else:
                           try:
                               amount = int(r["amount"])
                               if amount < 0:
                                   reason = "negative"
                               elif r["currency"] != "VND":
                                   reason = "currency"
                           except ValueError:
                               reason = "not_a_number"
                       if reason:
                           amount = None
                       out.append({"row_id": r["row_id"], "status": "ok" if reason is None else "bad", "amount": amount, "reason": reason})
                   return out
           """)),
     Wrong("currency_first", "checks the currency before the amount", "kiểm loại tiền trước số tiền",
           code("""
               def check_rows(rows):
                   out = []
                   for r in rows:
                       reason, amount = None, None
                       if r["currency"] is None or r["currency"].upper() != "VND":
                           reason = "currency"
                       elif r["amount"] is None:
                           reason = "missing_amount"
                       else:
                           try:
                               amount = int(r["amount"])
                               reason = "negative" if amount < 0 else None
                           except ValueError:
                               reason = "not_a_number"
                       if reason:
                           amount = None
                       out.append({"row_id": r["row_id"], "status": "ok" if reason is None else "bad", "amount": amount, "reason": reason})
                   return out
           """))],
    ["A helper returns `(amount, reason)` and stops at the first problem.", "Keep the `try` around `int()` only."],
    ["Một hàm phụ trả về `(amount, reason)` và dừng ở lỗi đầu tiên.", "Chỉ đặt `try` quanh `int()`."],
    tags=["validation", "try-except"],
)


def _wallet(rng, t):
    rows = []
    for i in range(1, ri(rng, 25, 40)):
        typ = str(pick(rng, ["topup", "TopUp ", "pay", "PAY", "refund", "Refund", "transfer?"]))
        amt = str(ri(rng, 10, 500) * 1000) if rng.random() > 0.12 else str(pick(rng, ["N/A", "", "12k"])) or None
        rows.append((f"W{i:04d}", f"U{ri(rng, 1, 9):02d}", typ, amt))
    return {"txns": rows}


P837 = P(
    "837", "wallet-transaction-cleaner", "Wallet Transaction Cleaner", "Làm sạch giao dịch ví điện tử", "hard", "C", "clean_summary",
    [Arg("txns", "records", [("txn_id", "TEXT", "transaction id", "mã giao dịch"), ("user", "TEXT", "user id", "mã người dùng"),
                            ("type", "TEXT", "topup / pay / refund, typed inconsistently", "topup / pay / refund, nhập không thống nhất"),
                            ("amount", "TEXT", "amount as text (may be empty or invalid)", "số tiền dạng chữ (có thể trống hoặc sai)")])],
    _wallet,
    "Monthly reconciliation of PayNow wallets: clean the transactions and summarise them.",
    "Đối soát ví PayNow hằng tháng: làm sạch giao dịch và tổng hợp.",
    ["Type: strip + lower; anything other than topup / pay / refund is a bad type.", "Amount: int, else a bad amount (check the type first).",
     "Return `{'clean': n, 'bad_type': n, 'bad_amount': n, 'topup': total, 'pay': total, 'refund': total, 'net': topup - pay + refund}`."],
    ["Loại: strip + lower; khác topup / pay / refund là loại lỗi.", "Số tiền: int, nếu không là số tiền lỗi (kiểm loại trước).",
     "Trả về `{'clean': n, 'bad_type': n, 'bad_amount': n, 'topup': tổng, 'pay': tổng, 'refund': tổng, 'net': topup - pay + refund}`."],
    "A dict.", "Một dict.",
    code("""
        def clean_summary(txns):
            out = {"clean": 0, "bad_type": 0, "bad_amount": 0, "topup": 0, "pay": 0, "refund": 0}
            for t in txns:
                kind = t["type"].strip().lower()
                if kind not in ("topup", "pay", "refund"):
                    out["bad_type"] += 1
                    continue
                try:
                    amount = int(t["amount"])
                except (ValueError, TypeError):
                    out["bad_amount"] += 1
                    continue
                out["clean"] += 1
                out[kind] += amount
            out["net"] = out["topup"] - out["pay"] + out["refund"]
            return out
    """),
    [Wrong("net_sign", "net = topup + pay + refund", "net = topup + pay + refund",
           code("""
               def clean_summary(txns):
                   out = {"clean": 0, "bad_type": 0, "bad_amount": 0, "topup": 0, "pay": 0, "refund": 0}
                   for t in txns:
                       kind = t["type"].strip().lower()
                       if kind not in ("topup", "pay", "refund"):
                           out["bad_type"] += 1
                           continue
                       try:
                           amount = int(t["amount"])
                       except (ValueError, TypeError):
                           out["bad_amount"] += 1
                           continue
                       out["clean"] += 1
                       out[kind] += amount
                   out["net"] = out["topup"] + out["pay"] + out["refund"]
                   return out
           """)),
     Wrong("raw_type", "compares the raw type: 'TopUp ' and 'PAY' become bad types", "so sánh loại gốc: 'TopUp ' và 'PAY' bị coi là loại lỗi",
           code("""
               def clean_summary(txns):
                   out = {"clean": 0, "bad_type": 0, "bad_amount": 0, "topup": 0, "pay": 0, "refund": 0}
                   for t in txns:
                       kind = t["type"]
                       if kind not in ("topup", "pay", "refund"):
                           out["bad_type"] += 1
                           continue
                       try:
                           amount = int(t["amount"])
                       except (ValueError, TypeError):
                           out["bad_amount"] += 1
                           continue
                       out["clean"] += 1
                       out[kind] += amount
                   out["net"] = out["topup"] - out["pay"] + out["refund"]
                   return out
           """))],
    ["Normalise the type, then validate it.", "Convert the amount in a small try block.", "Accumulate into a dict keyed by type; compute net at the end."],
    ["Chuẩn hóa loại, rồi kiểm tra.", "Chuyển số tiền trong một khối try nhỏ.", "Cộng dồn vào dict theo loại; tính net ở cuối."],
    tags=["validation", "case"],
)

# ============================================================ Topic 4: dates & regex (SwiftShip)


def _ddmm(rng, t):
    out = []
    for _ in range(ri(rng, 5, 8)):
        out.append((f"{ri(rng, 1, 28):02d}/{ri(rng, 1, 12):02d}/2026",))
    out[0] = ("15/03/2026",)
    return {"dates": out}


P841 = P(
    "841", "parse-delivery-dates", "Parse Delivery Dates", "Chuyển ngày giao hàng sang datetime", "easy", "W", "to_iso",
    [lst("dates", "TEXT", "date as DD/MM/YYYY", "ngày dạng DD/MM/YYYY")],
    _ddmm,
    "Couriers type dates as DD/MM/YYYY. The warehouse system needs ISO dates.",
    "Shipper nhập ngày dạng DD/MM/YYYY. Hệ thống kho cần ngày dạng ISO.",
    ["`'15/03/2026'` → `'2026-03-15'`.", "Use `datetime.strptime` and `strftime` (or `.date().isoformat()`)."],
    ["`'15/03/2026'` → `'2026-03-15'`.", "Dùng `datetime.strptime` và `strftime` (hoặc `.date().isoformat()`)."],
    "A list of ISO date strings.", "List các chuỗi ngày ISO.",
    code("""
        from datetime import datetime


        def to_iso(dates):
            return [datetime.strptime(d, "%d/%m/%Y").strftime("%Y-%m-%d") for d in dates]
    """),
    [Wrong("month_day", "parses with %m/%d/%Y: day and month swapped", "đọc bằng %m/%d/%Y: đảo ngày và tháng",
           code("""
               def to_iso(dates):
                   out = []
                   for d in dates:
                       a, b, y = d.split("/")
                       out.append(f"{y}-{a}-{b}")
                   return out
           """))],
    ["`strptime(text, '%d/%m/%Y')` reads the text; `%d` day, `%m` month, `%Y` 4-digit year.", "`strftime('%Y-%m-%d')` writes it back."],
    ["`strptime(chuỗi, '%d/%m/%Y')` đọc chuỗi; `%d` ngày, `%m` tháng, `%Y` năm 4 chữ số.", "`strftime('%Y-%m-%d')` ghi lại."],
    tags=["datetime"],
)


def _msgs(rng, t):
    out = []
    for _ in range(ri(rng, 5, 8)):
        codes = [f"SS-{ri(rng, 100000, 999999)}" for _ in range(ri(rng, 0, 2))]
        noise = str(pick(rng, ["SS-12345", "ss-123456", "SS 654321", "order"]))
        words = ["Hi", "my", "parcel", noise, "is", "late"] + codes
        rng.shuffle(words)
        out.append((" ".join(words),))
    return {"messages": out}


P842 = P(
    "842", "extract-order-codes", "Extract Order Codes With Regex", "Trích xuất mã đơn bằng regex", "easy", "W", "order_codes",
    [lst("messages", "TEXT", "customer chat message", "tin nhắn của khách")],
    _msgs,
    "Customer messages mention tracking codes like `SS-482913`. Pull them out for the support tool.",
    "Tin nhắn khách có mã vận đơn dạng `SS-482913`. Hãy lấy chúng ra cho công cụ CSKH.",
    ["A code is `SS-` (upper case) followed by exactly 6 digits.", "Return every code of every message, in order (`re.findall`).",
     "`SS-12345` (5 digits), `ss-123456` and `SS 654321` are not codes."],
    ["Mã là `SS-` (viết hoa) theo sau bởi đúng 6 chữ số.", "Trả về mọi mã của mọi tin nhắn, theo thứ tự (`re.findall`).",
     "`SS-12345` (5 chữ số), `ss-123456` và `SS 654321` không phải mã."],
    "A list of codes.", "List các mã.",
    code("""
        import re


        def order_codes(messages):
            codes = []
            for m in messages:
                codes.extend(re.findall(r"\\bSS-\\d{6}\\b", m))
            return codes
    """),
    [Wrong("any_digits", "accepts any number of digits (\\d+)", "chấp nhận số chữ số bất kỳ (\\d+)",
           code("""
               import re


               def order_codes(messages):
                   return [c for m in messages for c in re.findall(r"SS-\\d+", m)]
           """)),
     Wrong("ignorecase", "uses re.IGNORECASE: 'ss-123456' is accepted", "dùng re.IGNORECASE: chấp nhận cả 'ss-123456'",
           code("""
               import re


               def order_codes(messages):
                   return [c for m in messages for c in re.findall(r"\\bSS-\\d{6}\\b", m, re.IGNORECASE)]
           """))],
    ["`\\d{6}` = exactly six digits; `\\b` = word boundary so 7 digits do not match.", "`re.findall(pattern, text)` returns every match."],
    ["`\\d{6}` = đúng sáu chữ số; `\\b` = ranh giới từ để 7 chữ số không khớp.", "`re.findall(mẫu, chuỗi)` trả về mọi kết quả khớp."],
    tags=["regex"],
)


def _sla(rng, t):
    rows = []
    for i in range(1, ri(rng, 6, 9)):
        pd_, pm = ri(rng, 1, 28), ri(rng, 1, 12)
        dd, dm = min(28, pd_ + int(pick(rng, [-3, -1, 0, 2, 5]))) or 1, pm
        if pd_ > 20 and rng.random() < 0.5:
            dd, dm = ri(rng, 1, 5), pm % 12 + 1
        rows.append((f"P{i:03d}", f"{pd_:02d}/{pm:02d}/2026", f"{max(dd, 1):02d}/{dm:02d}/2026"))
    rows[0] = ("P000", "28/02/2026", "03/03/2026")
    return {"shipments": rows}


P843 = P(
    "843", "fix-the-sla-check", "Fix the SLA Check", "Sửa lỗi kiểm tra SLA", "medium", "B", "late_shipments",
    [Arg("shipments", "records", [("parcel", "TEXT", "parcel id", "mã kiện"), ("promised", "TEXT", "promised date DD/MM/YYYY", "ngày hẹn DD/MM/YYYY"),
                                 ("delivered", "TEXT", "delivery date DD/MM/YYYY", "ngày giao DD/MM/YYYY")])],
    _sla,
    "The SLA report says a parcel delivered on 03/03 is on time for a promise of 28/02. The dates are compared as text.",
    "Báo cáo SLA nói kiện giao ngày 03/03 vẫn đúng hẹn so với ngày hẹn 28/02. Ngày đang bị so sánh như chuỗi.",
    ["Return the ids of parcels delivered **after** the promised date.", "Parse the dates before comparing."],
    ["Trả về mã các kiện giao **sau** ngày hẹn.", "Chuyển chuỗi thành ngày trước khi so sánh."],
    "A list of parcel ids.", "List mã kiện.",
    code("""
        from datetime import datetime


        def late_shipments(shipments):
            fmt = "%d/%m/%Y"
            return [s["parcel"] for s in shipments
                    if datetime.strptime(s["delivered"], fmt) > datetime.strptime(s["promised"], fmt)]
    """),
    [Wrong("text_compare", "compares 'DD/MM/YYYY' strings: '03/03/2026' < '28/02/2026' as text", "so sánh chuỗi 'DD/MM/YYYY': '03/03/2026' < '28/02/2026' theo thứ tự chữ",
           code("""
               def late_shipments(shipments):
                   return [s["parcel"] for s in shipments if s["delivered"] > s["promised"]]
           """))],
    ["Text comparison goes character by character: day first, so it is wrong across months.", "Convert with `strptime` and compare the datetimes."],
    ["So sánh chuỗi đi từng ký tự: ngày đứng trước nên sai khi khác tháng.", "Chuyển bằng `strptime` rồi so sánh datetime."],
    tags=["datetime", "debugging"],
    starter=code("""
        def late_shipments(shipments):
            return [s["parcel"] for s in shipments if s["delivered"] > s["promised"]]
    """),
)


def _iso_dates(rng, t):
    out = [(f"2026-{ri(rng, 1, 12):02d}-{ri(rng, 1, 28):02d}",) for _ in range(ri(rng, 5, 8))]
    out[0] = ("2026-01-01",)  # ISO week 1 of 2026 starts on Monday 29 Dec 2025
    return {"dates": out}


P844 = P(
    "844", "week-and-month-keys", "Week and Month Keys", "Tạo khóa tuần và tháng", "medium", "W", "period_keys",
    [lst("dates", "TEXT", "ISO date YYYY-MM-DD", "ngày ISO YYYY-MM-DD")],
    _iso_dates,
    "Weekly and monthly reports need a period key for every delivery.",
    "Báo cáo tuần và tháng cần một khóa kỳ cho mỗi lần giao.",
    ["Week key: ISO year and week, e.g. `'2026-W11'` (two-digit week) from `date.isocalendar()`.", "Month key: `'2026-03'`.",
     "Return `(week_key, month_key)` per date. Careful: 2026-01-01 belongs to ISO week 2026-W01."],
    ["Khóa tuần: năm ISO và tuần, ví dụ `'2026-W11'` (tuần hai chữ số) từ `date.isocalendar()`.", "Khóa tháng: `'2026-03'`.",
     "Trả về `(khóa_tuần, khóa_tháng)` cho mỗi ngày. Cẩn thận: 2026-01-01 thuộc tuần ISO 2026-W01."],
    "A list of tuples.", "List các tuple.",
    code("""
        from datetime import date


        def period_keys(dates):
            out = []
            for d in dates:
                day = date.fromisoformat(d)
                year, week, _ = day.isocalendar()
                out.append((f"{year}-W{week:02d}", d[:7]))
            return out
    """),
    [Wrong("strftime_u", "uses %U (weeks starting on Sunday, week 0 at New Year) instead of ISO weeks", "dùng %U (tuần bắt đầu Chủ nhật, có tuần 0) thay vì tuần ISO",
           code("""
               from datetime import date


               def period_keys(dates):
                   return [(date.fromisoformat(d).strftime("%Y-W%U"), d[:7]) for d in dates]
           """)),
     Wrong("no_pad", "week without leading zero ('2026-W3')", "tuần không có số 0 đứng đầu ('2026-W3')",
           code("""
               from datetime import date


               def period_keys(dates):
                   out = []
                   for d in dates:
                       y, w, _ = date.fromisoformat(d).isocalendar()
                       out.append((f"{y}-W{w}", d[:7]))
                   return out
           """))],
    ["`date.fromisoformat(d).isocalendar()` gives (ISO year, week, weekday).", "Format the week with `:02d`."],
    ["`date.fromisoformat(d).isocalendar()` cho (năm ISO, tuần, thứ).", "Định dạng tuần bằng `:02d`."],
    tags=["datetime", "isocalendar"],
)


def _bdays(rng, t):
    start_m = ri(rng, 1, 11)
    start = f"2026-{start_m:02d}-{ri(rng, 1, 20):02d}"
    end = f"2026-{start_m + 1:02d}-{ri(rng, 1, 25):02d}"
    hol = [(f"2026-{start_m:02d}-{ri(rng, 21, 28):02d}",), (f"2026-{start_m + 1:02d}-01",), ("2026-12-25",)]
    return {"start": [(start,)], "end": [(end,)], "holidays": hol}


P845 = P(
    "845", "business-days", "Count Business Days", "Đếm số ngày làm việc", "hard", "W", "business_days",
    [scalar("start", "TEXT", "first day (ISO)", "ngày đầu (ISO)"), scalar("end", "TEXT", "last day (ISO)", "ngày cuối (ISO)"),
     lst("holidays", "TEXT", "public holiday (ISO)", "ngày nghỉ lễ (ISO)")],
    _bdays,
    "Delivery SLAs count business days only.",
    "SLA giao hàng chỉ tính ngày làm việc.",
    ["Count the days from `start` to `end`, **both included**, that are Monday-Friday and not holidays.", "Use `timedelta(days=1)` to step through the days."],
    ["Đếm số ngày từ `start` đến `end`, **tính cả hai đầu**, là thứ Hai-thứ Sáu và không phải ngày lễ.", "Dùng `timedelta(days=1)` để đi qua từng ngày."],
    "An `int`.", "Một số `int`.",
    code("""
        from datetime import date, timedelta


        def business_days(start, end, holidays):
            day = date.fromisoformat(start)
            last = date.fromisoformat(end)
            off = {date.fromisoformat(h) for h in holidays}
            count = 0
            while day <= last:
                if day.weekday() < 5 and day not in off:
                    count += 1
                day += timedelta(days=1)
            return count
    """),
    [Wrong("end_excluded", "stops before the end date (day < last)", "dừng trước ngày cuối (day < last)",
           code("""
               from datetime import date, timedelta


               def business_days(start, end, holidays):
                   day, last = date.fromisoformat(start), date.fromisoformat(end)
                   off = {date.fromisoformat(h) for h in holidays}
                   n = 0
                   while day < last:
                       n += day.weekday() < 5 and day not in off
                       day += timedelta(days=1)
                   return n
           """)),
     Wrong("no_holidays", "ignores holidays", "bỏ qua ngày lễ",
           code("""
               from datetime import date, timedelta


               def business_days(start, end, holidays):
                   day, last = date.fromisoformat(start), date.fromisoformat(end)
                   n = 0
                   while day <= last:
                       n += day.weekday() < 5
                       day += timedelta(days=1)
                   return n
           """))],
    ["`weekday()` is 0 for Monday ... 6 for Sunday.", "Put the holidays in a set of dates for fast lookup.", "Loop while `day <= last`."],
    ["`weekday()` là 0 cho thứ Hai ... 6 cho Chủ nhật.", "Đưa ngày lễ vào set các ngày để tra cứu nhanh.", "Lặp khi `day <= last`."],
    tags=["datetime", "timedelta"],
)


def _phones(rng, t):
    out = []
    for _ in range(ri(rng, 7, 10)):
        digits = str(pick(rng, ["3", "5", "7", "8", "9"])) + "".join(str(ri(rng, 0, 9)) for _ in range(8))
        style = int(pick(rng, [0, 1, 2, 3, 4, 5]))
        if style == 0:
            s = "0" + digits
        elif style == 1:
            s = f"+84 {digits[:3]} {digits[3:6]} {digits[6:]}"
        elif style == 2:
            s = f"0{digits[:3]}-{digits[3:6]}-{digits[6:]}"
        elif style == 3:
            s = f"(84) {digits}"
        elif style == 4:
            s = "0" + digits[:7]
        else:
            s = "02" + digits[1:]
        out.append((s,))
    return {"phones": out}


P846 = P(
    "846", "normalise-phone-numbers", "Normalize Phone Numbers", "Chuẩn hóa số điện thoại", "medium", "W", "normalise_phones",
    [lst("phones", "TEXT", "phone number as typed", "số điện thoại như được nhập")],
    _phones,
    "Customers type phone numbers in many ways. SMS notifications need one standard format.",
    "Khách nhập số điện thoại theo nhiều kiểu. Thông báo SMS cần một định dạng chuẩn.",
    ["Keep only digits (`re.sub(r'\\D', '', s)`).", "A leading `84` country code becomes `0`.",
     "Valid = 10 digits starting with 03, 05, 07, 08 or 09 → return them; otherwise `None`."],
    ["Chỉ giữ chữ số (`re.sub(r'\\D', '', s)`).", "Mã quốc gia `84` ở đầu chuyển thành `0`.",
     "Hợp lệ = 10 chữ số bắt đầu bằng 03, 05, 07, 08 hoặc 09 → trả về; ngược lại `None`."],
    "A list of str / None.", "List str / None.",
    code("""
        import re


        def normalise(phone):
            digits = re.sub(r"\\D", "", phone)
            if digits.startswith("84"):
                digits = "0" + digits[2:]
            if re.fullmatch(r"0[35789]\\d{8}", digits):
                return digits
            return None


        def normalise_phones(phones):
            return [normalise(p) for p in phones]
    """),
    [Wrong("no_prefix_rule", "does not check the 03/05/07/08/09 prefix", "không kiểm đầu số 03/05/07/08/09",
           code("""
               import re


               def normalise_phones(phones):
                   out = []
                   for p in phones:
                       d = re.sub(r"\\D", "", p)
                       d = "0" + d[2:] if d.startswith("84") else d
                       out.append(d if len(d) == 10 else None)
                   return out
           """)),
     Wrong("keeps_84", "keeps the 84 country code (11 digits are rejected)", "giữ mã quốc gia 84 (11 chữ số bị loại)",
           code("""
               import re


               def normalise_phones(phones):
                   out = []
                   for p in phones:
                       d = re.sub(r"\\D", "", p)
                       out.append(d if re.fullmatch(r"0[35789]\\d{8}", d) else None)
                   return out
           """))],
    ["`\\D` matches any non-digit.", "`re.fullmatch` checks that the whole string matches the pattern."],
    ["`\\D` khớp mọi ký tự không phải chữ số.", "`re.fullmatch` kiểm toàn bộ chuỗi khớp mẫu."],
    tags=["regex", "cleaning"],
)


def _tickets(rng, t):
    rows = []
    for i in range(1, ri(rng, 6, 9)):
        h, m = ri(rng, 7, 20), ri(rng, 0, 59)
        rows.append((f"K{i:03d}", "customer", f"2026-03-{ri(rng, 10, 12):02d} {h:02d}:{m:02d}"))
        if rng.random() < 0.85:
            delay = int(pick(rng, [5, 30, 90, 119, 120, 121, 200, 400]))
            total = h * 60 + m + delay
            day = int(rows[-1][2][8:10]) + total // (24 * 60)
            total %= 24 * 60
            rows.append((f"K{i:03d}", "agent", f"2026-03-{day:02d} {total // 60:02d}:{total % 60:02d}"))
            if rng.random() < 0.4:
                rows.append((f"K{i:03d}", "agent", f"2026-03-{day:02d} {min(23, total // 60 + 1):02d}:{total % 60:02d}"))
    rng.shuffle(rows)
    return {"messages": rows}


P847 = P(
    "847", "first-response-sla", "First-Response SLA Report", "Báo cáo SLA phản hồi đầu tiên", "hard", "C", "sla_report",
    [Arg("messages", "records", [("ticket", "TEXT", "ticket id", "mã ticket"), ("sender", "TEXT", "'customer' or 'agent'", "'customer' hoặc 'agent'"),
                                ("sent_at", "TEXT", "time 'YYYY-MM-DD HH:MM'", "thời điểm 'YYYY-MM-DD HH:MM'")])],
    _tickets,
    "Support promises a first answer within 2 hours. Messages arrive unsorted.",
    "CSKH cam kết phản hồi đầu tiên trong vòng 2 giờ. Tin nhắn đến không theo thứ tự.",
    ["Each ticket starts with its customer message.", "First response = the earliest agent message; minutes between the two.",
     "Return `{'tickets': n, 'answered': n, 'avg_first_response_min': x (1 decimal), 'within_2h_pct': y (1 decimal, % of all tickets answered in ≤ 120 min)}`."],
    ["Mỗi ticket bắt đầu bằng tin nhắn của khách.", "Phản hồi đầu tiên = tin nhắn agent sớm nhất; số phút giữa hai tin.",
     "Trả về `{'tickets': n, 'answered': n, 'avg_first_response_min': x (1 chữ số), 'within_2h_pct': y (1 chữ số, % trên tổng ticket được trả lời trong ≤ 120 phút)}`."],
    "A dict.", "Một dict.",
    code("""
        from datetime import datetime


        def sla_report(messages):
            opened, first = {}, {}
            for m in messages:
                ts = datetime.strptime(m["sent_at"], "%Y-%m-%d %H:%M")
                if m["sender"] == "customer":
                    opened[m["ticket"]] = ts
                elif m["ticket"] not in first or ts < first[m["ticket"]]:
                    first[m["ticket"]] = ts
            minutes = [(first[t] - opened[t]).total_seconds() / 60 for t in opened if t in first]
            return {
                "tickets": len(opened),
                "answered": len(minutes),
                "avg_first_response_min": round(sum(minutes) / len(minutes), 1),
                "within_2h_pct": round(100 * sum(1 for x in minutes if x <= 120) / len(opened), 1),
            }
    """),
    [Wrong("last_reply", "uses the last agent message instead of the first", "dùng tin nhắn agent cuối cùng thay vì đầu tiên",
           code("""
               from datetime import datetime


               def sla_report(messages):
                   opened, reply = {}, {}
                   for m in messages:
                       ts = datetime.strptime(m["sent_at"], "%Y-%m-%d %H:%M")
                       if m["sender"] == "customer":
                           opened[m["ticket"]] = ts
                       elif m["ticket"] not in reply or ts > reply[m["ticket"]]:
                           reply[m["ticket"]] = ts
                   mins = [(reply[t] - opened[t]).total_seconds() / 60 for t in opened if t in reply]
                   return {"tickets": len(opened), "answered": len(mins), "avg_first_response_min": round(sum(mins) / len(mins), 1),
                           "within_2h_pct": round(100 * sum(1 for x in mins if x <= 120) / len(opened), 1)}
           """)),
     Wrong("pct_of_answered", "within_2h_pct divides by answered tickets instead of all tickets", "within_2h_pct chia cho số ticket đã trả lời thay vì tổng ticket",
           code("""
               from datetime import datetime


               def sla_report(messages):
                   opened, first = {}, {}
                   for m in messages:
                       ts = datetime.strptime(m["sent_at"], "%Y-%m-%d %H:%M")
                       if m["sender"] == "customer":
                           opened[m["ticket"]] = ts
                       elif m["ticket"] not in first or ts < first[m["ticket"]]:
                           first[m["ticket"]] = ts
                   mins = [(first[t] - opened[t]).total_seconds() / 60 for t in opened if t in first]
                   return {"tickets": len(opened), "answered": len(mins), "avg_first_response_min": round(sum(mins) / len(mins), 1),
                           "within_2h_pct": round(100 * sum(1 for x in mins if x <= 120) / len(mins), 1)}
           """))],
    ["Parse every timestamp once.", "Keep the opening time and the earliest agent time per ticket in two dicts.",
     "Subtracting datetimes gives a timedelta: `.total_seconds() / 60`."],
    ["Đọc mỗi thời điểm một lần.", "Giữ thời điểm mở và thời điểm agent sớm nhất của mỗi ticket trong hai dict.",
     "Trừ hai datetime cho ra timedelta: `.total_seconds() / 60`."],
    tags=["datetime", "case"],
)

P821.signature = "def group_price(*prices):\n    ..."
P822.signature = "def book(seat, booked=...):\n    ..."
P823.signature = "def apply_rule(prices, rule):\n    ..."
P824.signature = "def make_discount(pct):\n    def apply(price):\n        ...\n    return apply"
P825.signature = "def with_fee(bookings):\n    ..."
P826.signature = "def ticket_price(base, *, member=False, student=False):\n    ..."
P835.signature = "class InsufficientBalance(Exception):\n    pass\n\n\ndef withdraw(balance, amount):\n    ..."

TOPIC_PROBLEMS = {
    T1: [P811, P812, P813, P814, P815, P816, P817],
    T2: [P821, P822, P823, P824, P825, P826, P827],
    T3: [P831, P832, P833, P834, P835, P836, P837],
    T4: [P841, P842, P843, P844, P845, P846, P847],
}
