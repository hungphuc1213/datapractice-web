# scripts/authoring/pyb_problems_b.py
"""Python for Beginner, topics 5-8 (python-75n .. python-78n): lists, dicts & sets, functions, order case."""

from __future__ import annotations

from pyb_problems_a import lst, pick, ri, scalar
from pyfunc_authoring import Arg, P, Wrong, code

T5, T6, T7, T8 = "pyb-lists", "pyb-dicts", "pyb-functions", "pyb-case-orders"

TITLES = ["Atomic Habits", "Sapiens", "Dune", "Educated", "The Alchemist", "Becoming", "Thinking Fast", "Deep Work",
          "Range", "Grit", "Outliers", "Mindset", "Quiet", "Factfulness", "Zero to One", "The Lean Startup"]

# ============================================================ Topic 5: lists & tuples (PageTurn bookshop)


def _prices(rng, test, n=(6, 10)):
    return [ri(rng, 59, 499) * 1000 for _ in range(ri(rng, *n))]


P751 = P(
    "751", "top-3-prices", "Top 3 Prices", "3 mức giá cao nhất", "easy", "F", "top3",
    [lst("prices", "INTEGER", "price of one book (VND)", "giá một cuốn sách (VND)")],
    lambda rng, t: {"prices": [(v,) for v in _prices(rng, t)]},
    "PageTurn shows its three most expensive books on the homepage.",
    "PageTurn hiển thị ba cuốn sách đắt nhất trên trang chủ.",
    ["Return the 3 highest prices, highest first.", "Do not change the original list: use `sorted()`, not `.sort()`."],
    ["Trả về 3 giá cao nhất, giá cao nhất đứng đầu.", "Không thay đổi list gốc: dùng `sorted()`, không dùng `.sort()`."],
    "A list of 3 ints.", "List 3 số nguyên.",
    code("""
        def top3(prices):
            ordered = sorted(prices, reverse=True)
            return ordered[:3]
    """),
    [Wrong("ascending", "forgets reverse=True: returns the 3 cheapest books", "quên reverse=True: trả về 3 cuốn rẻ nhất",
           code("""
               def top3(prices):
                   return sorted(prices)[:3]
           """)),
     Wrong("last_three", "takes [-3:] of the ascending list: right books, wrong order", "lấy [-3:] của list tăng dần: đúng sách nhưng sai thứ tự",
           code("""
               def top3(prices):
                   return sorted(prices)[-3:]
           """))],
    ["`sorted(prices, reverse=True)` returns a new list from high to low.", "`[:3]` keeps the first three."],
    ["`sorted(prices, reverse=True)` trả về list mới từ cao đến thấp.", "`[:3]` lấy ba phần tử đầu."],
    tags=["lists", "sorting", "slicing"],
    check_mutation=True,
    starter=code("""
        def top3(prices):
            ordered = sorted(prices, ___=True)
            return ordered[___]
    """),
)


def _titles(rng, test):
    chosen = list(rng.choice(TITLES, size=ri(rng, 5, 9), replace=False))
    return {"titles": [(t,) for t in chosen]}


P752 = P(
    "752", "fix-the-sort", "Fix the Sort", "Sửa lỗi sắp xếp", "easy", "B", "sorted_titles",
    [lst("titles", "TEXT", "book title", "tên sách")],
    _titles,
    "The catalog page should list titles A→Z, but the function returns nothing.",
    "Trang danh mục cần liệt kê tên sách từ A→Z, nhưng hàm không trả về gì.",
    ["Return the titles sorted alphabetically.", "Find why the starter code returns `None`."],
    ["Trả về tên sách đã sắp theo bảng chữ cái.", "Tìm lý do code mẫu trả về `None`."],
    "A list of titles.", "List các tên sách.",
    code("""
        def sorted_titles(titles):
            return sorted(titles)
    """),
    [Wrong("sort_returns_none", "`titles = titles.sort()`: .sort() sorts in place and returns None",
           "`titles = titles.sort()`: .sort() sắp xếp tại chỗ và trả về None",
           code("""
               def sorted_titles(titles):
                   titles = titles.sort()
                   return titles
           """)),
     Wrong("reversed", "sorts Z→A", "sắp xếp Z→A",
           code("""
               def sorted_titles(titles):
                   return sorted(titles, reverse=True)
           """))],
    ["`list.sort()` changes the list and returns `None`.", "`sorted(list)` returns a new sorted list: return that."],
    ["`list.sort()` thay đổi list và trả về `None`.", "`sorted(list)` trả về list mới đã sắp: hãy return nó."],
    tags=["lists", "sorting", "debugging"],
    starter=code("""
        def sorted_titles(titles):
            titles = titles.sort()
            return titles
    """),
)


def _stock(rng, test):
    chosen = list(rng.choice(TITLES, size=ri(rng, 6, 10), replace=False))
    return {"books": [(t, pick(rng, [0, 0, 1, 2, 5, 8, 12])) for t in chosen]}


P753 = P(
    "753", "remove-out-of-stock", "Remove Out-of-Stock Books", "Loại sách hết hàng", "easy", "W", "in_stock_titles",
    [Arg("books", "records", [("title", "TEXT", "book title", "tên sách"), ("stock", "INTEGER", "copies in stock", "số cuốn còn trong kho")])],
    _stock,
    "The website must not show books that are out of stock.",
    "Website không được hiển thị sách đã hết hàng.",
    ["Keep the titles with `stock > 0`, in the original order.", "Build a **new** list; do not remove items from `books` while looping."],
    ["Giữ tên sách có `stock > 0`, đúng thứ tự ban đầu.", "Tạo list **mới**; không xóa phần tử khỏi `books` khi đang duyệt."],
    "A list of titles.", "List các tên sách.",
    code("""
        def in_stock_titles(books):
            result = []
            for b in books:
                if b["stock"] > 0:
                    result.append(b["title"])
            return result
    """),
    [Wrong("remove_while_looping", "removes items while looping over the same list: books right after a removed one are skipped",
           "xóa phần tử khi đang duyệt chính list đó: cuốn đứng ngay sau cuốn bị xóa bị bỏ qua",
           code("""
               def in_stock_titles(books):
                   books = list(books)
                   for b in books:
                       if b["stock"] == 0:
                           books.remove(b)
                   return [b["title"] for b in books]
           """)),
     Wrong("ge_zero", "keeps stock >= 0, i.e. every book", "giữ stock >= 0, tức là mọi cuốn",
           code("""
               def in_stock_titles(books):
                   return [b["title"] for b in books if b["stock"] >= 0]
           """))],
    ["Create an empty list.", "Loop over the books and append the title when stock is positive."],
    ["Tạo list rỗng.", "Duyệt sách và thêm tên vào list khi số tồn kho dương."],
    tags=["lists", "filter"],
)


P754 = P(
    "754", "price-range", "Price Range", "Khoảng giá (min-max)", "easy", "W", "price_range",
    [lst("prices", "INTEGER", "price of one book (VND)", "giá một cuốn sách (VND)")],
    lambda rng, t: {"prices": [(v,) for v in _prices(rng, t)]},
    "Summarise the price range of a book category.",
    "Tóm tắt khoảng giá của một nhóm sách.",
    ["Return the cheapest price, the most expensive price and the difference between them."],
    ["Trả về giá thấp nhất, giá cao nhất và chênh lệch giữa hai giá đó."],
    "A tuple `(min, max, max - min)`.", "Một tuple `(min, max, max - min)`.",
    code("""
        def price_range(prices):
            low = min(prices)
            high = max(prices)
            return (low, high, high - low)
    """),
    [Wrong("first_last", "uses the first and last item instead of min and max", "dùng phần tử đầu và cuối thay vì min và max",
           code("""
               def price_range(prices):
                   return (prices[0], prices[-1], prices[-1] - prices[0])
           """)),
     Wrong("negative_spread", "computes low - high (negative)", "tính low - high (số âm)",
           code("""
               def price_range(prices):
                   return (min(prices), max(prices), min(prices) - max(prices))
           """))],
    ["`min()` and `max()` work on a list.", "Return the three values in a tuple, in the asked order."],
    ["`min()` và `max()` dùng được trên list.", "Trả ba giá trị trong một tuple, đúng thứ tự yêu cầu."],
    tags=["lists", "built-ins", "tuple"],
)


def _two_catalogs(rng, test):
    a = list(rng.choice(TITLES, size=ri(rng, 4, 7), replace=False))
    b = list(rng.choice(TITLES, size=ri(rng, 4, 7), replace=False))
    return {"store_a": [(t,) for t in a], "store_b": [(t,) for t in b]}


P755 = P(
    "755", "merge-two-catalogs", "Merge Two Catalogs", "Gộp hai danh mục sản phẩm", "medium", "W", "merge_catalogs",
    [Arg("store_a", "list", [("title", "TEXT", "title sold in store A", "sách bán ở cửa hàng A")]),
     Arg("store_b", "list", [("title", "TEXT", "title sold in store B", "sách bán ở cửa hàng B")])],
    _two_catalogs,
    "Two stores merge their catalogs for the new website.",
    "Hai cửa hàng gộp danh mục cho website mới.",
    ["Store A's titles first, then store B's.", "Each title once, at its first position (no duplicates)."],
    ["Sách của cửa hàng A trước, rồi đến cửa hàng B.", "Mỗi tên sách một lần, ở vị trí xuất hiện đầu tiên (không trùng)."],
    "A list of titles.", "List các tên sách.",
    code("""
        def merge_catalogs(store_a, store_b):
            merged = []
            for t in store_a + store_b:
                if t not in merged:
                    merged.append(t)
            return merged
    """),
    [Wrong("keeps_duplicates", "concatenates the lists and keeps duplicates", "nối hai list và giữ phần trùng",
           code("""
               def merge_catalogs(store_a, store_b):
                   return store_a + store_b
           """)),
     Wrong("set_order", "uses sorted(set(...)): no duplicates but the order changes", "dùng sorted(set(...)): hết trùng nhưng sai thứ tự",
           code("""
               def merge_catalogs(store_a, store_b):
                   return sorted(set(store_a + store_b))
           """))],
    ["Loop over `store_a + store_b`.", "Append a title only `if t not in merged`."],
    ["Duyệt `store_a + store_b`.", "Chỉ thêm tên sách `if t not in merged`."],
    tags=["lists", "dedupe"],
)


def _median(rng, test):
    n = 6 if test in ("visible", "sample_3") else 7
    return {"prices": [(v,) for v in _prices(rng, test, (n, n))]}


P756 = P(
    "756", "median-price", "Median Price", "Giá median", "medium", "W", "median_price",
    [lst("prices", "INTEGER", "price of one book (VND)", "giá một cuốn sách (VND)")],
    _median,
    "The median price is not pulled up by a few very expensive books, unlike the average.",
    "Giá trung vị không bị vài cuốn rất đắt kéo lên, khác với giá trung bình.",
    ["Sort the prices.", "Odd count: the middle value. Even count: the average of the two middle values.",
     "Tip: practise sorting and indexing a list yourself; `statistics.median` also gives the right answer."],
    ["Sắp xếp giá.", "Số lượng lẻ: giá trị ở giữa. Số lượng chẵn: trung bình của hai giá trị ở giữa.",
     "Gợi ý: hãy tự sắp xếp và lấy phần tử giữa của list để luyện tập; dùng `statistics.median` cũng cho kết quả đúng."],
    "A number (int or float).", "Một số (int hoặc float).",
    code("""
        def median_price(prices):
            s = sorted(prices)
            n = len(s)
            mid = n // 2
            if n % 2 == 1:
                return s[mid]
            return (s[mid - 1] + s[mid]) / 2
    """),
    [Wrong("unsorted", "takes the middle of the unsorted list", "lấy phần tử giữa của list chưa sắp xếp",
           code("""
               def median_price(prices):
                   n = len(prices)
                   if n % 2 == 1:
                       return prices[n // 2]
                   return (prices[n // 2 - 1] + prices[n // 2]) / 2
           """)),
     Wrong("even_case", "for an even count returns s[n // 2] only", "khi số lượng chẵn chỉ trả về s[n // 2]",
           code("""
               def median_price(prices):
                   s = sorted(prices)
                   return s[len(s) // 2]
           """))],
    ["Sort first.", "Use `n // 2` for the middle position; check `n % 2` for odd / even."],
    ["Sắp xếp trước.", "Dùng `n // 2` cho vị trí giữa; kiểm `n % 2` để biết chẵn / lẻ."],
    tags=["lists", "median", "indexing"],
)


def _board(rng, test):
    chosen = list(rng.choice(TITLES, size=ri(rng, 7, 10), replace=False))
    rows = [(t, ri(rng, 3, 60), ri(rng, 79, 299) * 1000) for t in chosen]
    a, b = rows[0], rows[1]
    rows[1] = (b[0], a[1], a[2])  # a tie on revenue
    return {"books": rows}


P757 = P(
    "757", "bestseller-board", "Bestseller Board", "Bảng sách bán chạy", "hard", "C", "bestseller_board",
    [Arg("books", "records", [("title", "TEXT", "book title", "tên sách"), ("sold", "INTEGER", "copies sold this month", "số cuốn bán tháng này"),
                             ("price", "INTEGER", "price (VND)", "giá (VND)")])],
    _board,
    "Build the top-5 board by revenue for the store window.",
    "Tạo bảng top 5 theo doanh thu để trưng bày ở cửa hàng.",
    ["Revenue = sold × price.", "Sort by revenue, highest first; equal revenue → title A→Z.",
     "Return the first 5 as tuples `(rank, title, revenue)` with rank 1-5."],
    ["Doanh thu = sold × price.", "Sắp theo doanh thu giảm dần; doanh thu bằng nhau → tên A→Z.",
     "Trả về 5 cuốn đầu dạng tuple `(hạng, tên, doanh_thu)` với hạng 1-5."],
    "A list of 5 tuples.", "List 5 tuple.",
    code("""
        def bestseller_board(books):
            rows = [(b["title"], b["sold"] * b["price"]) for b in books]
            rows = sorted(rows, key=lambda r: (-r[1], r[0]))
            return [(i + 1, title, revenue) for i, (title, revenue) in enumerate(rows[:5])]
    """),
    [Wrong("no_tiebreak", "sorts by revenue only: tied books keep the input order", "chỉ sắp theo doanh thu: sách bằng doanh thu giữ thứ tự đầu vào",
           code("""
               def bestseller_board(books):
                   rows = sorted(((b["title"], b["sold"] * b["price"]) for b in books), key=lambda r: r[1], reverse=True)
                   return [(i + 1, t, r) for i, (t, r) in enumerate(rows[:5])]
           """)),
     Wrong("by_sold", "ranks by copies sold instead of revenue", "xếp hạng theo số cuốn bán thay vì doanh thu",
           code("""
               def bestseller_board(books):
                   rows = sorted(books, key=lambda b: (-b["sold"], b["title"]))[:5]
                   return [(i + 1, b["title"], b["sold"] * b["price"]) for i, b in enumerate(rows)]
           """))],
    ["Compute (title, revenue) pairs.", "`sorted(..., key=lambda r: (-r[1], r[0]))` sorts by revenue desc, then title.",
     "`enumerate` gives the rank."],
    ["Tạo các cặp (tên, doanh thu).", "`sorted(..., key=lambda r: (-r[1], r[0]))` sắp doanh thu giảm dần, rồi theo tên.",
     "`enumerate` cho thứ hạng."],
    tags=["lists", "sorting", "tuples"],
)

# ============================================================ Topic 6: dicts & sets (HomeMart mini supermarket)

SKUS = ["RICE5", "OIL1", "SUGAR1", "MILK1", "EGG10", "NOODLE", "SOAP", "TEA", "COFFEE", "SALT", "FLOUR", "BREAD"]
CATEGORY = {"RICE5": "grocery", "OIL1": "grocery", "SUGAR1": "grocery", "MILK1": "dairy", "EGG10": "fresh",
            "NOODLE": "grocery", "SOAP": "household", "TEA": "drinks", "COFFEE": "drinks", "SALT": "grocery",
            "FLOUR": "grocery", "BREAD": "fresh"}


def _price_lookup(rng, test):
    known = list(rng.choice(SKUS, size=ri(rng, 5, 8), replace=False))
    asked = [str(pick(rng, SKUS)) for _ in range(ri(rng, 5, 8))]
    return {"price_list": [(s, ri(rng, 8, 180) * 1000) for s in known], "skus": [(s,) for s in asked]}


P761 = P(
    "761", "look-up-prices", "Look Up Prices", "Tra cứu giá", "easy", "F", "lookup_prices",
    [Arg("price_list", "mapping", [("sku", "TEXT", "product code", "mã sản phẩm"), ("price", "INTEGER", "price (VND)", "giá (VND)")]),
     lst("skus", "TEXT", "product code scanned at checkout", "mã sản phẩm quét ở quầy")],
    _price_lookup,
    "The cashier scans product codes; some codes are not in the price list yet.",
    "Thu ngân quét mã sản phẩm; một số mã chưa có trong bảng giá.",
    ["Return the price of every scanned code.", "A code missing from `price_list` costs 0 (no `KeyError`)."],
    ["Trả về giá của từng mã được quét.", "Mã không có trong `price_list` có giá 0 (không được lỗi `KeyError`)."],
    "A list of prices (int).", "List giá (int).",
    code("""
        def lookup_prices(price_list, skus):
            prices = []
            for s in skus:
                prices.append(price_list.get(s, 0))
            return prices
    """),
    [Wrong("drops_missing", "skips unknown codes instead of using 0", "bỏ qua mã không có thay vì dùng 0",
           code("""
               def lookup_prices(price_list, skus):
                   return [price_list[s] for s in skus if s in price_list]
           """))],
    ["`d.get(key, default)` returns the default when the key is missing."],
    ["`d.get(khóa, mặc_định)` trả về giá trị mặc định khi khóa không có."],
    tags=["dicts", "get"],
    starter=code("""
        def lookup_prices(price_list, skus):
            prices = []
            for s in skus:
                prices.append(price_list.___(s, ___))
            return prices
    """),
)


def _items(rng, test):
    return {"items": [(str(pick(rng, SKUS[:7])),) for _ in range(ri(rng, 8, 14))]}


P762 = P(
    "762", "fix-the-counter", "Fix the Item Counter", "Sửa lỗi đếm sản phẩm", "easy", "B", "count_items",
    [lst("items", "TEXT", "product code of one scanned item", "mã sản phẩm của một món được quét")],
    _items,
    "The receipt groups identical items: `RICE5 x3`. The counter always shows 1.",
    "Hóa đơn gộp các món giống nhau: `RICE5 x3`. Bộ đếm luôn hiện 1.",
    ["Return a dict `{code: count}`, codes in order of first appearance.", "Fix the line that updates the count."],
    ["Trả về dict `{mã: số_lượng}`, các mã theo thứ tự xuất hiện đầu tiên.", "Sửa dòng cập nhật số lượng."],
    "A dict of counts.", "Một dict số lượng.",
    code("""
        def count_items(items):
            counts = {}
            for it in items:
                if it in counts:
                    counts[it] += 1
                else:
                    counts[it] = 1
            return counts
    """),
    [Wrong("assigns_one", "`counts[it] = 1` overwrites the count instead of adding 1", "`counts[it] = 1` ghi đè số lượng thay vì cộng thêm 1",
           code("""
               def count_items(items):
                   counts = {}
                   for it in items:
                       if it in counts:
                           counts[it] = 1
                       else:
                           counts[it] = 1
                   return counts
           """))],
    ["When the key exists, add 1 to its value (`+= 1`).", "Otherwise create it with 1."],
    ["Khi khóa đã có, cộng 1 vào giá trị (`+= 1`).", "Nếu chưa có, tạo với giá trị 1."],
    tags=["dicts", "counting", "debugging"],
    starter=code("""
        def count_items(items):
            counts = {}
            for it in items:
                if it in counts:
                    counts[it] = 1
                else:
                    counts[it] = 1
            return counts
    """),
)


def _customers(rng, test):
    pool, n = (60, 30) if test == "hidden_1" else (25, ri(rng, 10, 18))
    ids = [f"C{ri(rng, 1, pool):03d}" for _ in range(n)]
    return {"customer_ids": [(i,) for i in ids]}


P763 = P(
    "763", "unique-customers", "Count Unique Customers", "Đếm số khách hàng duy nhất", "easy", "W", "unique_customers",
    [lst("customer_ids", "TEXT", "customer id of one receipt", "mã khách của một hóa đơn")],
    _customers,
    "Many receipts belong to the same loyal customers. How many different customers came today?",
    "Nhiều hóa đơn thuộc cùng các khách quen. Hôm nay có bao nhiêu khách khác nhau?",
    ["Count each customer id once.", "Hint: a `set` keeps only unique values."],
    ["Mỗi mã khách chỉ đếm một lần.", "Gợi ý: `set` chỉ giữ giá trị không trùng."],
    "An `int`.", "Một số `int`.",
    code("""
        def unique_customers(customer_ids):
            return len(set(customer_ids))
    """),
    [Wrong("counts_receipts", "returns the number of receipts (len of the list)", "trả về số hóa đơn (độ dài list)",
           code("""
               def unique_customers(customer_ids):
                   return len(customer_ids)
           """))],
    ["`set(list)` removes duplicates.", "`len()` counts what is left."],
    ["`set(list)` loại bỏ phần trùng.", "`len()` đếm phần còn lại."],
    tags=["sets"],
)


def _orders_cat(rng, test):
    return {"orders": [(c := str(pick(rng, SKUS)), CATEGORY[c], ri(rng, 1, 5), ri(rng, 8, 180) * 1000)[1:] for _ in range(ri(rng, 8, 14))]}


P764 = P(
    "764", "revenue-per-category", "Revenue per Category", "Doanh thu theo nhóm hàng", "medium", "W", "revenue_by_category",
    [Arg("orders", "records", [("category", "TEXT", "category of the item", "nhóm hàng"), ("qty", "INTEGER", "quantity", "số lượng"),
                              ("price", "INTEGER", "unit price (VND)", "đơn giá (VND)")])],
    _orders_cat,
    "The store manager reviews which categories bring in the money.",
    "Quản lý cửa hàng xem nhóm hàng nào mang lại doanh thu.",
    ["Revenue of a line = qty × price.", "Return `{category: total revenue}`, categories in order of first appearance."],
    ["Doanh thu một dòng = qty × price.", "Trả về `{nhóm hàng: tổng doanh thu}`, các nhóm theo thứ tự xuất hiện đầu tiên."],
    "A dict.", "Một dict.",
    code("""
        def revenue_by_category(orders):
            totals = {}
            for o in orders:
                amount = o["qty"] * o["price"]
                totals[o["category"]] = totals.get(o["category"], 0) + amount
            return totals
    """),
    [Wrong("overwrites", "assigns the line amount instead of adding to the total", "gán thành tiền của dòng thay vì cộng dồn",
           code("""
               def revenue_by_category(orders):
                   totals = {}
                   for o in orders:
                       totals[o["category"]] = o["qty"] * o["price"]
                   return totals
           """)),
     Wrong("forgets_qty", "adds the price only (forgets the quantity)", "chỉ cộng đơn giá (quên số lượng)",
           code("""
               def revenue_by_category(orders):
                   totals = {}
                   for o in orders:
                       totals[o["category"]] = totals.get(o["category"], 0) + o["price"]
                   return totals
           """))],
    ["`totals.get(cat, 0) + amount` adds to the current total (0 the first time)."],
    ["`totals.get(cat, 0) + amount` cộng vào tổng hiện tại (lần đầu là 0)."],
    tags=["dicts", "grouping"],
)


def _months(rng, test):
    pool = [f"C{i:03d}" for i in range(1, 30)]
    march = list(rng.choice(pool, size=ri(rng, 8, 14), replace=False))
    april = list(rng.choice(pool, size=ri(rng, 8, 14), replace=False))
    return {"march": [(c,) for c in march], "april": [(c,) for c in april]}


P765 = P(
    "765", "returning-customers", "Returning, New and Lost Customers", "Khách quay lại, khách mới và khách rời bỏ", "medium", "W", "customer_flow",
    [Arg("march", "list", [("customer_id", "TEXT", "customer who bought in March", "khách mua trong tháng 3")]),
     Arg("april", "list", [("customer_id", "TEXT", "customer who bought in April", "khách mua trong tháng 4")])],
    _months,
    "Compare the customers of March and April.",
    "So sánh khách hàng của tháng 3 và tháng 4.",
    ["`returning`: bought in both months.", "`new`: bought in April but not in March.", "`lost`: bought in March but not in April.",
     "Return the three counts in a dict, keys in this order."],
    ["`returning`: mua cả hai tháng.", "`new`: mua tháng 4 nhưng không mua tháng 3.", "`lost`: mua tháng 3 nhưng không mua tháng 4.",
     "Trả về ba số đếm trong một dict, các khóa theo đúng thứ tự."],
    "A dict `{'returning': int, 'new': int, 'lost': int}`.", "Một dict `{'returning': int, 'new': int, 'lost': int}`.",
    code("""
        def customer_flow(march, april):
            m, a = set(march), set(april)
            return {"returning": len(m & a), "new": len(a - m), "lost": len(m - a)}
    """),
    [Wrong("swapped", "swaps new and lost (march - april is lost, not new)", "đảo new và lost (march - april là khách rời đi, không phải khách mới)",
           code("""
               def customer_flow(march, april):
                   m, a = set(march), set(april)
                   return {"returning": len(m & a), "new": len(m - a), "lost": len(a - m)}
           """)),
     Wrong("union", "uses | (union) for returning customers", "dùng | (hợp) cho khách quay lại",
           code("""
               def customer_flow(march, april):
                   m, a = set(march), set(april)
                   return {"returning": len(m | a), "new": len(a - m), "lost": len(m - a)}
           """))],
    ["Turn both lists into sets.", "`&` intersection, `-` difference.", "Count with `len()`."],
    ["Đổi hai list thành set.", "`&` là giao, `-` là hiệu.", "Đếm bằng `len()`."],
    tags=["sets", "set-operations"],
)


def _catalog(rng, test):
    chosen = list(rng.choice(SKUS, size=ri(rng, 7, 11), replace=False))
    return {"catalog": [(s, CATEGORY[s]) for s in chosen]}


P766 = P(
    "766", "skus-by-category", "SKUs by Category", "Mã SKU theo nhóm hàng", "hard", "W", "skus_by_category",
    [Arg("catalog", "mapping", [("sku", "TEXT", "product code", "mã sản phẩm"), ("category", "TEXT", "category", "nhóm hàng")])],
    _catalog,
    "The catalog maps each product code to its category. The shelf plan needs the opposite.",
    "Danh mục cho biết mỗi mã thuộc nhóm nào. Sơ đồ kệ hàng cần chiều ngược lại.",
    ["Return `{category: [codes]}`.", "Categories sorted A→Z; the codes of each category sorted A→Z."],
    ["Trả về `{nhóm hàng: [các mã]}`.", "Các nhóm sắp A→Z; mã trong mỗi nhóm sắp A→Z."],
    "A dict of lists.", "Một dict gồm các list.",
    code("""
        def skus_by_category(catalog):
            groups = {}
            for sku, cat in catalog.items():
                if cat not in groups:
                    groups[cat] = []
                groups[cat].append(sku)
            return {cat: sorted(groups[cat]) for cat in sorted(groups)}
    """),
    [Wrong("last_only", "groups[cat] = sku keeps only the last code of each category", "groups[cat] = sku chỉ giữ mã cuối của mỗi nhóm",
           code("""
               def skus_by_category(catalog):
                   groups = {}
                   for sku, cat in catalog.items():
                       groups[cat] = [sku]
                   return {c: groups[c] for c in sorted(groups)}
           """)),
     Wrong("unsorted", "does not sort categories and codes", "không sắp xếp nhóm và mã",
           code("""
               def skus_by_category(catalog):
                   groups = {}
                   for sku, cat in catalog.items():
                       groups.setdefault(cat, []).append(sku)
                   return groups
           """))],
    ["Loop over `catalog.items()`.", "Create an empty list the first time a category is seen, then append.", "Sort when building the final dict."],
    ["Duyệt `catalog.items()`.", "Tạo list rỗng lần đầu gặp một nhóm, rồi append.", "Sắp xếp khi tạo dict kết quả."],
    tags=["dicts", "lists", "grouping"],
)


def _profile(rng, test):
    custs = [f"C{i:02d}" for i in range(1, ri(rng, 4, 6) + 1)]
    rows = []
    for _ in range(ri(rng, 10, 16)):
        rows.append((str(pick(rng, custs)), str(pick(rng, ["grocery", "drinks", "fresh", "household"])), ri(rng, 20, 600) * 1000))
    return {"orders": rows}


P767 = P(
    "767", "customer-profiles", "Build Customer Profiles", "Tạo hồ sơ khách hàng", "hard", "C", "customer_profiles",
    [Arg("orders", "records", [("customer", "TEXT", "customer id", "mã khách"), ("category", "TEXT", "category bought", "nhóm hàng đã mua"),
                              ("amount", "INTEGER", "amount of the order (VND)", "giá trị đơn (VND)")])],
    _profile,
    "CRM needs a small profile per customer.",
    "Bộ phận CRM cần hồ sơ ngắn cho từng khách.",
    ["For each customer: `orders` (number of orders), `total` (sum of amounts) and `top_category` "
     "(the category with the highest spend; on a tie, the one that reached it first in the data order).",
     "Customers sorted by id."],
    ["Mỗi khách: `orders` (số đơn), `total` (tổng giá trị) và `top_category` "
     "(nhóm hàng chi nhiều tiền nhất; nếu bằng nhau, nhóm xuất hiện trước theo thứ tự dữ liệu).",
     "Khách sắp theo mã."],
    "A dict `{customer: {'orders': int, 'total': int, 'top_category': str}}`.", "Một dict `{khách: {'orders': int, 'total': int, 'top_category': str}}`.",
    code("""
        def customer_profiles(orders):
            spend = {}
            counts = {}
            for o in orders:
                c = o["customer"]
                counts[c] = counts.get(c, 0) + 1
                cats = spend.setdefault(c, {})
                cats[o["category"]] = cats.get(o["category"], 0) + o["amount"]
            result = {}
            for c in sorted(spend):
                cats = spend[c]
                top = None
                for cat, value in cats.items():
                    if top is None or value > cats[top]:
                        top = cat
                result[c] = {"orders": counts[c], "total": sum(cats.values()), "top_category": top}
            return result
    """),
    [Wrong("top_by_count", "top_category = category bought most often, not with the highest spend",
           "top_category = nhóm mua nhiều lần nhất, không phải chi nhiều tiền nhất",
           code("""
               def customer_profiles(orders):
                   result = {}
                   for c in sorted({o["customer"] for o in orders}):
                       mine = [o for o in orders if o["customer"] == c]
                       freq = {}
                       for o in mine:
                           freq[o["category"]] = freq.get(o["category"], 0) + 1
                       top = max(freq, key=freq.get)
                       result[c] = {"orders": len(mine), "total": sum(o["amount"] for o in mine), "top_category": top}
                   return result
           """)),
     Wrong("biggest_order", "top_category = category of the single biggest order", "top_category = nhóm của đơn lớn nhất",
           code("""
               def customer_profiles(orders):
                   result = {}
                   for c in sorted({o["customer"] for o in orders}):
                       mine = [o for o in orders if o["customer"] == c]
                       top = max(mine, key=lambda o: o["amount"])["category"]
                       result[c] = {"orders": len(mine), "total": sum(o["amount"] for o in mine), "top_category": top}
                   return result
           """))],
    ["Keep two dicts: order counts per customer, and spend per customer per category (a dict inside a dict).",
     "For each customer, find the category with the largest spend.", "Build the result dict in sorted customer order."],
    ["Giữ hai dict: số đơn theo khách, và chi tiêu theo khách theo nhóm (dict lồng trong dict).",
     "Với mỗi khách, tìm nhóm có chi tiêu lớn nhất.", "Tạo dict kết quả theo thứ tự mã khách."],
    tags=["dicts", "nested-dicts"],
)

# ============================================================ Topic 7: functions (CloudDesk sales team)

REPS = ["An", "Bao", "Chau", "Duy", "Ha", "Khoa", "Lan", "My", "Nhi", "Phat", "Quynh", "Son", "Tam", "Uyen"]


def _rep_sales(rng, test):
    return {"sales": [(ri(rng, 20, 180) * 1_000_000 + ri(rng, 0, 9) * 100_000,) for _ in range(ri(rng, 5, 8))]}


P771 = P(
    "771", "commission", "Sales Commission", "Hoa hồng bán hàng", "easy", "F", "commissions",
    [lst("sales", "INTEGER", "monthly sales of one rep (VND)", "doanh số tháng của một nhân viên (VND)")],
    _rep_sales,
    "Every CloudDesk sales rep earns 5% of their monthly sales.",
    "Mỗi nhân viên kinh doanh của CloudDesk được 5% doanh số tháng.",
    ["Complete the helper `commission(amount)` so it **returns** 5% of the amount, rounded to 0 decimals.",
     "`commissions(sales)` already calls it for every rep."],
    ["Hoàn thành hàm phụ `commission(amount)` để **trả về** 5% số tiền, làm tròn 0 chữ số.",
     "`commissions(sales)` đã gọi hàm đó cho từng nhân viên."],
    "A list of ints.", "List các số nguyên.",
    code("""
        def commission(amount):
            return round(amount * 0.05)


        def commissions(sales):
            return [commission(s) for s in sales]
    """),
    [Wrong("prints", "commission() prints the value instead of returning it: every item becomes None",
           "commission() in ra giá trị thay vì return: mọi phần tử thành None",
           code("""
               def commission(amount):
                   print(round(amount * 0.05))


               def commissions(sales):
                   return [commission(s) for s in sales]
           """))],
    ["A function hands a value back with `return`.", "`print` only shows it; the caller receives `None`."],
    ["Hàm trả giá trị lại bằng `return`.", "`print` chỉ hiển thị; nơi gọi nhận về `None`."],
    tags=["functions", "return"],
    starter=code("""
        def commission(amount):
            ___ round(amount * ___)


        def commissions(sales):
            return [commission(s) for s in sales]
    """),
)


P772 = P(
    "772", "default-bonus-rate", "Default Bonus Rate", "Tỷ lệ thưởng mặc định", "easy", "F", "bonuses",
    [lst("sales", "INTEGER", "monthly sales of one rep (VND)", "doanh số tháng của một nhân viên (VND)")],
    _rep_sales,
    "Most months the bonus rate is 2%, so the function should not require the rate.",
    "Hầu hết các tháng tỷ lệ thưởng là 2%, nên hàm không nên bắt buộc truyền tỷ lệ.",
    ["Give the parameter `rate` a default value of 0.02.", "Return each bonus = sales × rate, rounded to 0 decimals.",
     "The grader calls `bonuses(sales)` without a rate."],
    ["Đặt giá trị mặc định 0.02 cho tham số `rate`.", "Trả về từng khoản thưởng = sales × rate, làm tròn 0 chữ số.",
     "Bài chấm gọi `bonuses(sales)` mà không truyền rate."],
    "A list of ints.", "List các số nguyên.",
    code("""
        def bonuses(sales, rate=0.02):
            return [round(s * rate) for s in sales]
    """),
    [Wrong("wrong_default", "default rate 0.2 (20%) instead of 0.02", "tỷ lệ mặc định 0.2 (20%) thay vì 0.02",
           code("""
               def bonuses(sales, rate=0.2):
                   return [round(s * rate) for s in sales]
           """))],
    ["`def f(x, rate=0.02):` makes `rate` optional.", "Use `rate` in the calculation."],
    ["`def f(x, rate=0.02):` làm `rate` thành tham số tùy chọn.", "Dùng `rate` trong phép tính."],
    tags=["functions", "default-arguments"],
    starter=code("""
        def bonuses(sales, rate=___):
            return [round(s * ___) for s in sales]
    """),
)


def _reps(rng, test, n=(5, 8), zero_target=False):
    names = list(rng.choice(REPS, size=ri(rng, *n), replace=False))
    rows = []
    for nm in names:
        target = ri(rng, 50, 150) * 1_000_000
        rows.append((nm, ri(rng, 30, 200) * 1_000_000, target))
    if zero_target:
        rows[ri(rng, 0, len(rows) - 1)] = (rows[0][0] + "h", ri(rng, 10, 50) * 1_000_000, 0)
    return rows


P773 = P(
    "773", "fix-the-early-return", "Fix the Early Return", "Sửa lỗi return quá sớm", "easy", "B", "team_sales",
    [Arg("reps", "records", [("name", "TEXT", "sales rep", "nhân viên"), ("actual", "INTEGER", "sales this month (VND)", "doanh số tháng (VND)"),
                            ("target", "INTEGER", "monthly target (VND)", "mục tiêu tháng (VND)")])],
    lambda rng, t: {"reps": _reps(rng, t)},
    "The team's total sales are far too low: the function seems to count only one person.",
    "Tổng doanh số của nhóm thấp bất thường: hàm có vẻ chỉ tính một người.",
    ["Return the sum of `actual` over all reps.", "Fix the indentation of the `return`."],
    ["Trả về tổng `actual` của mọi nhân viên.", "Sửa thụt lề của dòng `return`."],
    "An `int`.", "Một số `int`.",
    code("""
        def team_sales(reps):
            total = 0
            for r in reps:
                total += r["actual"]
            return total
    """),
    [Wrong("return_in_loop", "`return` is inside the loop: the function stops after the first rep",
           "`return` nằm trong vòng lặp: hàm dừng sau nhân viên đầu tiên",
           code("""
               def team_sales(reps):
                   total = 0
                   for r in reps:
                       total += r["actual"]
                       return total
           """))],
    ["`return` ends the function immediately.", "Move it after the loop (same indentation as `for`)."],
    ["`return` kết thúc hàm ngay lập tức.", "Đưa nó ra sau vòng lặp (cùng thụt lề với `for`)."],
    tags=["functions", "indentation", "debugging"],
    starter=code("""
        def team_sales(reps):
            total = 0
            for r in reps:
                total += r["actual"]
                return total
    """),
)


P774 = P(
    "774", "kpi-attainment", "KPI Attainment Rate", "Tỷ lệ đạt KPI", "easy", "W", "attainments",
    [Arg("reps", "records", [("name", "TEXT", "sales rep", "nhân viên"), ("actual", "INTEGER", "sales this month (VND)", "doanh số tháng (VND)"),
                            ("target", "INTEGER", "monthly target (VND); 0 for new joiners", "mục tiêu tháng (VND); 0 với người mới")])],
    lambda rng, t: {"reps": _reps(rng, t, zero_target=t != "sample_2")},
    "Write a helper that computes one rep's attainment, then use it for everyone.",
    "Viết một hàm phụ tính tỷ lệ đạt của một nhân viên, rồi dùng nó cho cả nhóm.",
    ["Attainment = actual / target, rounded to 3 decimals.", "Target 0 (new joiner) → `None` instead of dividing by zero.",
     "Return a dict `{name: attainment}` in the input order."],
    ["Tỷ lệ đạt = actual / target, làm tròn 3 chữ số.", "Target bằng 0 (người mới) → `None` thay vì chia cho 0.",
     "Trả về dict `{tên: tỷ_lệ}` theo thứ tự đầu vào."],
    "A dict.", "Một dict.",
    code("""
        def attainment(actual, target):
            if target == 0:
                return None
            return round(actual / target, 3)


        def attainments(reps):
            return {r["name"]: attainment(r["actual"], r["target"]) for r in reps}
    """),
    [Wrong("zero_as_zero", "returns 0 for a target of 0 instead of None", "trả về 0 khi target bằng 0 thay vì None",
           code("""
               def attainments(reps):
                   return {r["name"]: (round(r["actual"] / r["target"], 3) if r["target"] else 0) for r in reps}
           """)),
     Wrong("percent", "returns a percentage (× 100)", "trả về phần trăm (× 100)",
           code("""
               def attainments(reps):
                   return {r["name"]: (round(r["actual"] / r["target"] * 100, 3) if r["target"] else None) for r in reps}
           """))],
    ["Write `attainment(actual, target)` with the zero check first.", "Call it in a dict comprehension or a loop."],
    ["Viết `attainment(actual, target)` với phép kiểm bằng 0 trước.", "Gọi nó trong dict comprehension hoặc vòng lặp."],
    tags=["functions", "helpers", "none"],
)


def _tier_sales(rng, test):
    vals = [ri(rng, 10, 180) * 1_000_000 for _ in range(ri(rng, 5, 8))]
    vals[0] = 50_000_000
    vals[1] = ri(rng, 101, 180) * 1_000_000
    return {"sales": [(v,) for v in vals]}


TIER_HELPER = code("""
    def tiered_commission(amount):
        first = min(amount, 50_000_000) * 0.03
        second = min(max(amount - 50_000_000, 0), 50_000_000) * 0.05
        third = max(amount - 100_000_000, 0) * 0.07
        return round(first + second + third)
""")

P775 = P(
    "775", "tiered-commission", "Tiered Commission", "Hoa hồng lũy tiến", "medium", "W", "tiered_commissions",
    [lst("sales", "INTEGER", "monthly sales of one rep (VND)", "doanh số tháng của một nhân viên (VND)")],
    _tier_sales,
    "Commission is progressive, like income tax: each rate applies only to the part of sales inside its band.",
    "Hoa hồng tính lũy tiến như thuế thu nhập: mỗi mức chỉ áp cho phần doanh số nằm trong bậc đó.",
    ["3% on the first 50,000,000 đ.", "5% on the part from 50,000,000 to 100,000,000 đ.", "7% on the part above 100,000,000 đ.",
     "Round each rep's commission to 0 decimals."],
    ["3% cho 50.000.000 đ đầu tiên.", "5% cho phần từ 50.000.000 đến 100.000.000 đ.", "7% cho phần trên 100.000.000 đ.",
     "Làm tròn hoa hồng của từng người về 0 chữ số."],
    "A list of ints.", "List các số nguyên.",
    TIER_HELPER + "\n\n" + code("""
        def tiered_commissions(sales):
            return [tiered_commission(s) for s in sales]
    """),
    [Wrong("flat_rate", "applies one rate to the whole amount (7% on everything above 100M)", "áp một mức cho toàn bộ doanh số (7% cho tất cả nếu trên 100 triệu)",
           code("""
               def tiered_commissions(sales):
                   out = []
                   for s in sales:
                       rate = 0.07 if s > 100_000_000 else 0.05 if s > 50_000_000 else 0.03
                       out.append(round(s * rate))
                   return out
           """)),
     Wrong("no_cap_band2", "the 5% band is not capped at 50,000,000 đ", "bậc 5% không bị giới hạn ở 50.000.000 đ",
           code("""
               def tiered_commissions(sales):
                   out = []
                   for s in sales:
                       c = min(s, 50_000_000) * 0.03 + max(s - 50_000_000, 0) * 0.05 + max(s - 100_000_000, 0) * 0.07
                       out.append(round(c))
                   return out
           """))],
    ["Split the amount into the three bands with `min` / `max`.", "Multiply each part by its rate and add them up.",
     "Write it as a helper `tiered_commission(amount)`; you will reuse it."],
    ["Tách doanh số thành ba bậc bằng `min` / `max`.", "Nhân từng phần với mức của nó rồi cộng lại.",
     "Viết thành hàm phụ `tiered_commission(amount)`; bạn sẽ dùng lại nó."],
    tags=["functions", "helpers"],
)


def _rank(rng, test):
    rows = _reps(rng, test, (6, 9))
    a = rows[0]
    rows[1] = (rows[1][0], a[1], a[2])  # same attainment
    return {"reps": rows}


P776 = P(
    "776", "rank-sales-reps", "Rank Sales Reps", "Xếp hạng nhân viên kinh doanh", "hard", "W", "rank_reps",
    [Arg("reps", "records", [("name", "TEXT", "sales rep", "nhân viên"), ("actual", "INTEGER", "sales this month (VND)", "doanh số tháng (VND)"),
                            ("target", "INTEGER", "monthly target (VND)", "mục tiêu tháng (VND)")])],
    _rank,
    "The leaderboard ranks reps by attainment, not by raw sales.",
    "Bảng xếp hạng xếp theo tỷ lệ đạt KPI, không theo doanh số tuyệt đối.",
    ["Attainment = actual / target, rounded to 3 decimals.", "Sort by attainment, highest first; equal attainment → name A→Z.",
     "Return tuples `(name, attainment)`."],
    ["Tỷ lệ đạt = actual / target, làm tròn 3 chữ số.", "Sắp theo tỷ lệ giảm dần; bằng nhau → tên A→Z.",
     "Trả về các tuple `(tên, tỷ_lệ)`."],
    "A list of tuples.", "List các tuple.",
    code("""
        def rank_reps(reps):
            rows = [(r["name"], round(r["actual"] / r["target"], 3)) for r in reps]
            return sorted(rows, key=lambda x: (-x[1], x[0]))
    """),
    [Wrong("by_actual", "ranks by actual sales", "xếp theo doanh số tuyệt đối",
           code("""
               def rank_reps(reps):
                   ordered = sorted(reps, key=lambda r: (-r["actual"], r["name"]))
                   return [(r["name"], round(r["actual"] / r["target"], 3)) for r in ordered]
           """)),
     Wrong("ties_desc", "uses reverse=True on (attainment, name): ties come Z→A", "dùng reverse=True trên (tỷ lệ, tên): khi bằng nhau tên xếp Z→A",
           code("""
               def rank_reps(reps):
                   rows = [(r["name"], round(r["actual"] / r["target"], 3)) for r in reps]
                   return sorted(rows, key=lambda x: (x[1], x[0]), reverse=True)
           """))],
    ["Build (name, attainment) tuples.", "Sort with a key `(-attainment, name)`: minus sorts numbers high→low, names stay A→Z."],
    ["Tạo các tuple (tên, tỷ lệ).", "Sắp với khóa `(-tỷ_lệ, tên)`: dấu trừ làm số giảm dần, tên vẫn A→Z."],
    tags=["functions", "sorting", "lambda"],
)


def _payout(rng, test):
    names = list(rng.choice(REPS, size=ri(rng, 4, 7), replace=False))
    rows = []
    for nm in names:
        target = ri(rng, 60, 120) * 1_000_000
        rows.append((nm, ri(rng, 8, 20) * 1_000_000, ri(rng, 30, 180) * 1_000_000, target))
    nm, base, _, target = rows[0]
    rows[0] = (nm, base, target, target)  # exactly on target
    return {"reps": rows}


P777 = P(
    "777", "monthly-payout", "Monthly Payout", "Thu nhập tháng của nhân viên", "hard", "C", "monthly_payout",
    [Arg("reps", "records", [("name", "TEXT", "sales rep", "nhân viên"), ("base", "INTEGER", "base salary (VND)", "lương cứng (VND)"),
                            ("sales", "INTEGER", "sales this month (VND)", "doanh số tháng (VND)"), ("target", "INTEGER", "monthly target (VND)", "mục tiêu tháng (VND)")])],
    _payout,
    "Payroll needs every rep's total income for the month. Reuse small functions instead of one long block.",
    "Phòng lương cần tổng thu nhập tháng của từng nhân viên. Hãy dùng lại các hàm nhỏ thay vì một khối code dài.",
    ["Income = base + tiered commission (3% / 5% / 7% bands at 50M and 100M, as in exercise 775) + KPI bonus.",
     "KPI bonus = 2,000,000 đ when sales ≥ target, else 0.", "Return `{name: income}` sorted by income, highest first (ties: name A→Z)."],
    ["Thu nhập = lương cứng + hoa hồng lũy tiến (bậc 3% / 5% / 7% tại 50 triệu và 100 triệu, như bài 775) + thưởng KPI.",
     "Thưởng KPI = 2.000.000 đ khi sales ≥ target, ngược lại 0.", "Trả về `{tên: thu_nhập}` sắp theo thu nhập giảm dần (bằng nhau: tên A→Z)."],
    "A dict `{name: income}`.", "Một dict `{tên: thu_nhập}`.",
    TIER_HELPER + "\n\n" + code("""
        def kpi_bonus(sales, target):
            return 2_000_000 if sales >= target else 0


        def monthly_payout(reps):
            income = {}
            for r in reps:
                income[r["name"]] = r["base"] + tiered_commission(r["sales"]) + kpi_bonus(r["sales"], r["target"])
            ordered = sorted(income.items(), key=lambda kv: (-kv[1], kv[0]))
            return dict(ordered)
    """),
    [Wrong("bonus_strict", "gives the bonus only when sales > target (exactly on target gets nothing)", "chỉ thưởng khi sales > target (đạt đúng mục tiêu không được thưởng)",
           TIER_HELPER + "\n\n" + code("""
               def monthly_payout(reps):
                   income = {r["name"]: r["base"] + tiered_commission(r["sales"]) + (2_000_000 if r["sales"] > r["target"] else 0)
                             for r in reps}
                   return dict(sorted(income.items(), key=lambda kv: (-kv[1], kv[0])))
           """)),
     Wrong("unsorted", "returns the reps in input order", "trả về theo thứ tự đầu vào",
           TIER_HELPER + "\n\n" + code("""
               def monthly_payout(reps):
                   return {r["name"]: r["base"] + tiered_commission(r["sales"]) + (2_000_000 if r["sales"] >= r["target"] else 0)
                           for r in reps}
           """))],
    ["Write `tiered_commission(amount)` and `kpi_bonus(sales, target)`.", "Add base + commission + bonus for each rep.",
     "Sort the (name, income) pairs and turn them back into a dict."],
    ["Viết `tiered_commission(amount)` và `kpi_bonus(sales, target)`.", "Cộng lương cứng + hoa hồng + thưởng cho từng người.",
     "Sắp các cặp (tên, thu nhập) rồi đổi lại thành dict."],
    tags=["functions", "composition"],
)

# ============================================================ Topic 8: order data case (NestNow homeware shop)

PRODUCTS = {"Glass Jar": "kitchen", "Rice Cooker": "kitchen", "Knife Set": "kitchen", "Bath Towel": "bathroom",
            "Shower Rack": "bathroom", "Desk Lamp": "living", "Cushion": "living", "Wall Clock": "living", "Storage Box": "storage"}
CITY_SPELL = {"HCM": ["HCM", "hcm", "Hcm ", " HCM"], "HN": ["HN", "hn", " Hn"], "DN": ["DN", "dn "]}
CUSTOMERS = [f"K{i:03d}" for i in range(1, 41)]


def _orders(rng, test, n=(30, 45), bad_prices=False):
    rows = []
    for i in range(ri(rng, *n)):
        prod = str(pick(rng, list(PRODUCTS)))
        city = str(pick(rng, list(CITY_SPELL)))
        status = str(pick(rng, ["completed", "completed", "completed", "Completed ", "cancelled", "returned"]))
        month = ri(rng, 1, 4)
        day = ri(rng, 1, 28)
        price: object = ri(rng, 9, 120) * 10000
        if bad_prices and rng.random() < 0.12:
            price = str(pick(rng, ["n/a", "", "TBD"])) or None
        elif bad_prices:
            price = str(price)
        rows.append((f"O{i + 1:04d}", str(pick(rng, CUSTOMERS[:18])), str(pick(rng, CITY_SPELL[city])), PRODUCTS[prod], prod,
                     ri(rng, 1, 4), price, status, f"2026-{month:02d}-{day:02d}"))
    return rows


def order_cols(price_type: str = "INTEGER") -> list[tuple[str, str, str, str]]:
    return [
        ("order_id", "TEXT", "order id", "mã đơn"),
        ("customer", "TEXT", "customer id", "mã khách"),
        ("city", "TEXT", "city, typed by hand (case and spaces vary)", "thành phố, nhập tay (hoa thường, khoảng trắng không đều)"),
        ("category", "TEXT", "product category", "nhóm hàng"),
        ("product", "TEXT", "product name", "tên sản phẩm"),
        ("qty", "INTEGER", "quantity", "số lượng"),
        ("price", price_type, "unit price (VND)" + (" as text, may be 'n/a' or empty" if price_type == "TEXT" else ""),
         "đơn giá (VND)" + (" dạng chữ, có thể là 'n/a' hoặc trống" if price_type == "TEXT" else "")),
        ("status", "TEXT", "completed / cancelled / returned (case and spaces vary)", "completed / cancelled / returned (hoa thường, khoảng trắng không đều)"),
        ("order_date", "DATE", "order date", "ngày đặt"),
    ]


ORDERS = Arg("orders", "records", order_cols())
DONE = 'o["status"].strip().lower() == "completed"'

P781 = P(
    "781", "completed-revenue", "Revenue of Completed Orders", "Doanh thu đơn hoàn thành", "easy", "W", "completed_revenue",
    [ORDERS], lambda rng, t: {"orders": _orders(rng, t)},
    "NestNow's owner asks: how much did we really earn? Only completed orders count.",
    "Chủ shop NestNow hỏi: thực sự thu được bao nhiêu? Chỉ tính đơn hoàn thành.",
    ["Revenue = sum of qty × price over completed orders.", "The status is typed by hand: `'Completed '` is completed too (strip + lower)."],
    ["Doanh thu = tổng qty × price của các đơn hoàn thành.", "Trạng thái nhập tay: `'Completed '` cũng là hoàn thành (strip + lower)."],
    "An `int`.", "Một số `int`.",
    code(f"""
        def completed_revenue(orders):
            total = 0
            for o in orders:
                if {DONE}:
                    total += o["qty"] * o["price"]
            return total
    """),
    [Wrong("exact_match", "compares status == 'completed' without cleaning: 'Completed ' is missed",
           "so sánh status == 'completed' mà không làm sạch: bỏ sót 'Completed '",
           code("""
               def completed_revenue(orders):
                   return sum(o["qty"] * o["price"] for o in orders if o["status"] == "completed")
           """)),
     Wrong("all_orders", "counts cancelled and returned orders too", "tính cả đơn đã hủy và trả hàng",
           code("""
               def completed_revenue(orders):
                   return sum(o["qty"] * o["price"] for o in orders)
           """))],
    ["Loop over the orders.", "Clean the status with `.strip().lower()` before comparing.", "Add qty × price."],
    ["Duyệt các đơn.", "Làm sạch trạng thái bằng `.strip().lower()` trước khi so sánh.", "Cộng qty × price."],
    tags=["case", "dicts", "strings"],
)

P782 = P(
    "782", "fix-the-city-totals", "Fix the City Totals", "Sửa lỗi doanh thu theo thành phố", "medium", "B", "revenue_by_city",
    [ORDERS], lambda rng, t: {"orders": _orders(rng, t)},
    "The city report shows `HCM`, `hcm` and `Hcm ` as three different cities.",
    "Báo cáo theo thành phố đang hiện `HCM`, `hcm` và `Hcm ` như ba thành phố khác nhau.",
    ["Revenue of completed orders per city.", "Normalise the city: strip + upper case.", "Return `{city: revenue}` with cities sorted A→Z."],
    ["Doanh thu đơn hoàn thành theo thành phố.", "Chuẩn hóa thành phố: strip + chữ hoa.", "Trả về `{thành phố: doanh thu}`, thành phố sắp A→Z."],
    "A dict.", "Một dict.",
    code(f"""
        def revenue_by_city(orders):
            totals = {{}}
            for o in orders:
                if {DONE}:
                    city = o["city"].strip().upper()
                    totals[city] = totals.get(city, 0) + o["qty"] * o["price"]
            return {{c: totals[c] for c in sorted(totals)}}
    """),
    [Wrong("raw_city", "groups by the raw city text: 'HCM' and 'hcm ' are separate", "nhóm theo chuỗi thành phố gốc: 'HCM' và 'hcm ' bị tách riêng",
           code(f"""
               def revenue_by_city(orders):
                   totals = {{}}
                   for o in orders:
                       if {DONE}:
                           totals[o["city"]] = totals.get(o["city"], 0) + o["qty"] * o["price"]
                   return {{c: totals[c] for c in sorted(totals)}}
           """))],
    ["Clean the key before using it: `o['city'].strip().upper()`."],
    ["Làm sạch khóa trước khi dùng: `o['city'].strip().upper()`."],
    tags=["case", "cleaning", "debugging"],
    starter=code(f"""
        def revenue_by_city(orders):
            totals = {{}}
            for o in orders:
                if {DONE}:
                    totals[o["city"]] = totals.get(o["city"], 0) + o["qty"] * o["price"]
            return {{c: totals[c] for c in sorted(totals)}}
    """),
)

P783 = P(
    "783", "aov-by-category", "Average Order Value (AOV) by Category", "AOV theo nhóm hàng", "medium", "W", "aov_by_category",
    [ORDERS], lambda rng, t: {"orders": _orders(rng, t)},
    "Which categories have the biggest baskets?",
    "Nhóm hàng nào có giỏ hàng lớn nhất?",
    ["Completed orders only.", "Order value = qty × price; AOV = total value / number of orders, rounded to 0 decimals.",
     "Return `{category: aov}` sorted by AOV, highest first."],
    ["Chỉ đơn hoàn thành.", "Giá trị đơn = qty × price; AOV = tổng giá trị / số đơn, làm tròn 0 chữ số.",
     "Trả về `{nhóm hàng: aov}` sắp theo AOV giảm dần."],
    "A dict.", "Một dict.",
    code(f"""
        def aov_by_category(orders):
            value, count = {{}}, {{}}
            for o in orders:
                if {DONE}:
                    c = o["category"]
                    value[c] = value.get(c, 0) + o["qty"] * o["price"]
                    count[c] = count.get(c, 0) + 1
            aov = {{c: round(value[c] / count[c]) for c in value}}
            return dict(sorted(aov.items(), key=lambda kv: -kv[1]))
    """),
    [Wrong("avg_price", "averages the unit price, ignoring the quantity", "lấy trung bình đơn giá, bỏ qua số lượng",
           code(f"""
               def aov_by_category(orders):
                   value, count = {{}}, {{}}
                   for o in orders:
                       if {DONE}:
                           value[o["category"]] = value.get(o["category"], 0) + o["price"]
                           count[o["category"]] = count.get(o["category"], 0) + 1
                   aov = {{c: round(value[c] / count[c]) for c in value}}
                   return dict(sorted(aov.items(), key=lambda kv: -kv[1]))
           """)),
     Wrong("all_status", "includes cancelled and returned orders", "tính cả đơn hủy và trả hàng",
           code("""
               def aov_by_category(orders):
                   value, count = {}, {}
                   for o in orders:
                       value[o["category"]] = value.get(o["category"], 0) + o["qty"] * o["price"]
                       count[o["category"]] = count.get(o["category"], 0) + 1
                   aov = {c: round(value[c] / count[c]) for c in value}
                   return dict(sorted(aov.items(), key=lambda kv: -kv[1]))
           """))],
    ["Two dicts: total value and number of orders per category.", "Divide at the end, then sort by the value."],
    ["Hai dict: tổng giá trị và số đơn theo nhóm.", "Chia ở cuối, rồi sắp theo giá trị."],
    tags=["case", "dicts", "average"],
)

P784 = P(
    "784", "skip-bad-rows", "Skip Invalid Rows", "Bỏ qua dòng dữ liệu lỗi", "medium", "W", "safe_revenue",
    [Arg("orders", "records", order_cols("TEXT"))], lambda rng, t: {"orders": _orders(rng, t, bad_prices=True)},
    "This export stores prices as text, and some are `'n/a'`, `'TBD'` or empty.",
    "File xuất này lưu giá dạng chữ, và một số giá là `'n/a'`, `'TBD'` hoặc trống.",
    ["For completed orders, convert the price with `int()`.", "A price that cannot be converted (`ValueError`, or `None` → `TypeError`) "
     "skips that order and counts as a bad row.", "Return `(revenue, bad_rows)`."],
    ["Với đơn hoàn thành, chuyển giá bằng `int()`.", "Giá không chuyển được (`ValueError`, hoặc `None` → `TypeError`) "
     "thì bỏ qua đơn đó và tính là một dòng lỗi.", "Trả về `(doanh_thu, số_dòng_lỗi)`."],
    "A tuple `(int, int)`.", "Một tuple `(int, int)`.",
    code(f"""
        def safe_revenue(orders):
            total, bad = 0, 0
            for o in orders:
                if not {DONE}:
                    continue
                try:
                    price = int(o["price"])
                except (ValueError, TypeError):
                    bad += 1
                    continue
                total += o["qty"] * price
            return (total, bad)
    """),
    [Wrong("bad_all_status", "counts bad prices in cancelled / returned orders too", "đếm cả giá lỗi trong đơn hủy / trả hàng",
           code(f"""
               def safe_revenue(orders):
                   total, bad = 0, 0
                   for o in orders:
                       try:
                           price = int(o["price"])
                       except (ValueError, TypeError):
                           bad += 1
                           continue
                       if {DONE}:
                           total += o["qty"] * price
                   return (total, bad)
           """)),
     Wrong("zero_price", "uses price 0 for bad rows but does not count them", "dùng giá 0 cho dòng lỗi nhưng không đếm chúng",
           code(f"""
               def safe_revenue(orders):
                   total = 0
                   for o in orders:
                       if {DONE}:
                           try:
                               total += o["qty"] * int(o["price"])
                           except (ValueError, TypeError):
                               pass
                   return (total, 0)
           """))],
    ["Skip non-completed orders first (`continue`).", "Put only the conversion inside `try`; in `except` count the bad row and `continue`."],
    ["Bỏ qua đơn chưa hoàn thành trước (`continue`).", "Chỉ đặt phép chuyển kiểu trong `try`; trong `except` đếm dòng lỗi và `continue`."],
    tags=["case", "try-except"],
)

P785 = P(
    "785", "top-5-products", "Top 5 Products", "Top 5 sản phẩm", "medium", "W", "top_products",
    [ORDERS], lambda rng, t: {"orders": _orders(rng, t)},
    "The buyer restocks the five best-selling products by revenue.",
    "Bộ phận mua hàng nhập thêm năm sản phẩm có doanh thu cao nhất.",
    ["Completed orders only; revenue = qty × price per product.", "Top 5 by revenue, highest first; ties → product name A→Z.",
     "Return tuples `(product, revenue)`."],
    ["Chỉ đơn hoàn thành; doanh thu = qty × price theo sản phẩm.", "Top 5 theo doanh thu giảm dần; bằng nhau → tên sản phẩm A→Z.",
     "Trả về các tuple `(sản_phẩm, doanh_thu)`."],
    "A list of 5 tuples.", "List 5 tuple.",
    code(f"""
        def top_products(orders):
            revenue = {{}}
            for o in orders:
                if {DONE}:
                    revenue[o["product"]] = revenue.get(o["product"], 0) + o["qty"] * o["price"]
            ranked = sorted(revenue.items(), key=lambda kv: (-kv[1], kv[0]))
            return ranked[:5]
    """),
    [Wrong("by_qty", "ranks by quantity sold", "xếp theo số lượng bán",
           code(f"""
               def top_products(orders):
                   qty, revenue = {{}}, {{}}
                   for o in orders:
                       if {DONE}:
                           qty[o["product"]] = qty.get(o["product"], 0) + o["qty"]
                           revenue[o["product"]] = revenue.get(o["product"], 0) + o["qty"] * o["price"]
                   ranked = sorted(qty, key=lambda p: (-qty[p], p))[:5]
                   return [(p, revenue[p]) for p in ranked]
           """)),
     Wrong("bottom5", "sorts ascending: the 5 weakest products", "sắp tăng dần: 5 sản phẩm yếu nhất",
           code(f"""
               def top_products(orders):
                   revenue = {{}}
                   for o in orders:
                       if {DONE}:
                           revenue[o["product"]] = revenue.get(o["product"], 0) + o["qty"] * o["price"]
                   return sorted(revenue.items(), key=lambda kv: (kv[1], kv[0]))[:5]
           """))],
    ["Revenue per product in a dict.", "`sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))[:5]`."],
    ["Doanh thu theo sản phẩm trong một dict.", "`sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))[:5]`."],
    tags=["case", "dicts", "sorting"],
)

P786 = P(
    "786", "monthly-revenue", "Monthly Revenue", "Doanh thu theo tháng", "hard", "W", "monthly_revenue",
    [ORDERS], lambda rng, t: {"orders": _orders(rng, t)},
    "The owner wants a month-by-month view.",
    "Chủ shop muốn xem doanh thu theo từng tháng.",
    ["Completed orders only.", "The month key is the first 7 characters of the date: `'2026-03-15'` → `'2026-03'`.",
     "Return `{month: revenue}` with months in chronological order."],
    ["Chỉ đơn hoàn thành.", "Khóa tháng là 7 ký tự đầu của ngày: `'2026-03-15'` → `'2026-03'`.",
     "Trả về `{tháng: doanh thu}` theo thứ tự thời gian."],
    "A dict.", "Một dict.",
    code(f"""
        def monthly_revenue(orders):
            totals = {{}}
            for o in orders:
                if {DONE}:
                    month = o["order_date"][:7]
                    totals[month] = totals.get(month, 0) + o["qty"] * o["price"]
            return {{m: totals[m] for m in sorted(totals)}}
    """),
    [Wrong("month_only", "uses o['order_date'][5:7] ('03'): fine for one year, but loses the year", "dùng o['order_date'][5:7] ('03'): mất phần năm",
           code(f"""
               def monthly_revenue(orders):
                   totals = {{}}
                   for o in orders:
                       if {DONE}:
                           m = o["order_date"][5:7]
                           totals[m] = totals.get(m, 0) + o["qty"] * o["price"]
                   return {{m: totals[m] for m in sorted(totals)}}
           """)),
     Wrong("unsorted", "keeps months in order of first appearance", "giữ tháng theo thứ tự xuất hiện đầu tiên",
           code(f"""
               def monthly_revenue(orders):
                   totals = {{}}
                   for o in orders:
                       if {DONE}:
                           totals[o["order_date"][:7]] = totals.get(o["order_date"][:7], 0) + o["qty"] * o["price"]
                   return totals
           """))],
    ["Slice the date text with `[:7]`.", "Group like any dict total, then sort the keys (ISO text sorts by date)."],
    ["Cắt chuỗi ngày bằng `[:7]`.", "Cộng dồn theo khóa như mọi dict, rồi sắp các khóa (chuỗi ISO sắp đúng theo ngày)."],
    tags=["case", "dates-as-text", "dicts"],
)

P787 = P(
    "787", "owners-dashboard", "Shop Owner's Dashboard", "Dashboard cho chủ shop", "hard", "C", "dashboard",
    [ORDERS], lambda rng, t: {"orders": _orders(rng, t)},
    "One function that returns the six numbers the owner checks every Monday.",
    "Một hàm trả về sáu con số chủ shop xem mỗi sáng thứ Hai.",
    ["`revenue`: qty × price of completed orders.", "`orders`: number of completed orders.",
     "`aov`: revenue / orders, rounded to 0 decimals.", "`top_city`: city (strip + upper) with the highest completed revenue.",
     "`top_product`: product with the highest completed revenue.",
     "`return_rate`: returned orders / all orders, rounded to 3 decimals (status cleaned with strip + lower).",
     "Ties in top_city / top_product: the name that comes first A→Z."],
    ["`revenue`: qty × price của đơn hoàn thành.", "`orders`: số đơn hoàn thành.",
     "`aov`: revenue / orders, làm tròn 0 chữ số.", "`top_city`: thành phố (strip + upper) có doanh thu hoàn thành cao nhất.",
     "`top_product`: sản phẩm có doanh thu hoàn thành cao nhất.",
     "`return_rate`: số đơn trả hàng / tổng số đơn, làm tròn 3 chữ số (trạng thái làm sạch bằng strip + lower).",
     "Bằng nhau ở top_city / top_product: lấy tên đứng trước theo A→Z."],
    "A dict with the six keys in this order.", "Một dict với sáu khóa theo đúng thứ tự.",
    code(f"""
        def best_key(totals):
            return sorted(totals.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]


        def dashboard(orders):
            revenue, count, returned = 0, 0, 0
            by_city, by_product = {{}}, {{}}
            for o in orders:
                status = o["status"].strip().lower()
                if status == "returned":
                    returned += 1
                if status != "completed":
                    continue
                amount = o["qty"] * o["price"]
                revenue += amount
                count += 1
                city = o["city"].strip().upper()
                by_city[city] = by_city.get(city, 0) + amount
                by_product[o["product"]] = by_product.get(o["product"], 0) + amount
            return {{
                "revenue": revenue,
                "orders": count,
                "aov": round(revenue / count),
                "top_city": best_key(by_city),
                "top_product": best_key(by_product),
                "return_rate": round(returned / len(orders), 3),
            }}
    """),
    [Wrong("return_rate_completed", "return_rate divides by completed orders instead of all orders", "return_rate chia cho số đơn hoàn thành thay vì tổng số đơn",
           code(f"""
               def dashboard(orders):
                   done = [o for o in orders if {DONE}]
                   revenue = sum(o["qty"] * o["price"] for o in done)
                   city, product = {{}}, {{}}
                   for o in done:
                       c = o["city"].strip().upper()
                       city[c] = city.get(c, 0) + o["qty"] * o["price"]
                       product[o["product"]] = product.get(o["product"], 0) + o["qty"] * o["price"]
                   returned = sum(1 for o in orders if o["status"].strip().lower() == "returned")
                   best = lambda d: sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
                   return {{"revenue": revenue, "orders": len(done), "aov": round(revenue / len(done)), "top_city": best(city),
                           "top_product": best(product), "return_rate": round(returned / len(done), 3)}}
           """)),
     Wrong("raw_city", "top_city without cleaning the city text", "top_city mà không làm sạch tên thành phố",
           code(f"""
               def dashboard(orders):
                   done = [o for o in orders if {DONE}]
                   revenue = sum(o["qty"] * o["price"] for o in done)
                   city, product = {{}}, {{}}
                   for o in done:
                       city[o["city"]] = city.get(o["city"], 0) + o["qty"] * o["price"]
                       product[o["product"]] = product.get(o["product"], 0) + o["qty"] * o["price"]
                   returned = sum(1 for o in orders if o["status"].strip().lower() == "returned")
                   best = lambda d: sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
                   return {{"revenue": revenue, "orders": len(done), "aov": round(revenue / len(done)), "top_city": best(city),
                           "top_product": best(product), "return_rate": round(returned / len(orders), 3)}}
           """))],
    ["One loop: clean the status, count returned orders, skip what is not completed.", "Accumulate revenue, count and the two totals by city / product.",
     "A helper `best_key(totals)` picks the top name with the tie rule."],
    ["Một vòng lặp: làm sạch trạng thái, đếm đơn trả hàng, bỏ qua đơn chưa hoàn thành.", "Cộng dồn doanh thu, số đơn và hai tổng theo thành phố / sản phẩm.",
     "Hàm phụ `best_key(totals)` chọn tên đứng đầu theo quy tắc khi bằng nhau."],
    tags=["case", "dicts", "functions"],
)

TOPIC_PROBLEMS = {
    T5: [P751, P752, P753, P754, P755, P756, P757],
    T6: [P761, P762, P763, P764, P765, P766, P767],
    T7: [P771, P772, P773, P774, P775, P776, P777],
    T8: [P781, P782, P783, P784, P785, P786, P787],
}
