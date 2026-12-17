# scripts/authoring/sqlx_sales_case.py
"""SQL Fundamentals, topic "Case Study: Sales Report": sql-311 … sql-316.
Fictional company: GreenMart, a grocery chain with an online shop (all data invented). Every problem uses the same four tables."""

from __future__ import annotations

from datetime import timedelta

from sql_authoring import S, W, sql
from sqlx_common import d, iso, pick, ri, size

TOPIC = "sql-sales-case-study"

CTX_EN = ("You are a Data Analyst at GreenMart, a fictional grocery chain. The quarterly sales report is built from four tables: "
          "customers, products, orders and the lines of each order.")
CTX_VI = ("Bạn là Data Analyst tại GreenMart, một chuỗi siêu thị giả lập. Báo cáo bán hàng hằng quý được dựng từ bốn bảng: "
          "khách hàng, sản phẩm, đơn hàng và các dòng hàng của từng đơn.")

TABLES = {
    "customers": [("customer_id", "INTEGER", "customer id", "mã khách hàng"),
                  ("full_name", "TEXT", "customer name (two customers can share a name)", "tên khách hàng (hai khách có thể trùng tên)"),
                  ("city", "TEXT", "city", "thành phố"),
                  ("segment", "TEXT", "'Consumer' or 'Business'", "'Consumer' hoặc 'Business'")],
    "products": [("product_id", "INTEGER", "product id", "mã sản phẩm"),
                 ("product_name", "TEXT", "product name", "tên sản phẩm"),
                 ("category", "TEXT", "product category", "danh mục"),
                 ("unit_price", "INTEGER", "list price per unit (VND)", "giá niêm yết mỗi đơn vị (VND)")],
    "orders": [("order_id", "INTEGER", "order id", "mã đơn"),
               ("customer_id", "INTEGER", "customer who placed the order", "khách đặt đơn"),
               ("order_date", "DATE", "order date", "ngày đặt"),
               ("channel", "TEXT", "'store' or 'online'", "'store' hoặc 'online'"),
               ("status", "TEXT", "'completed' or 'cancelled'", "'completed' hoặc 'cancelled'")],
    "order_items": [("order_id", "INTEGER", "order", "đơn hàng"),
                    ("product_id", "INTEGER", "product", "sản phẩm"),
                    ("quantity", "INTEGER", "units bought", "số lượng mua"),
                    ("discount_pct", "INTEGER", "discount on this line in % (0-30)", "giảm giá trên dòng này, tính bằng % (0-30)")]}

CATALOG = [("Fresh milk 1L", "Dairy", 32000), ("Yogurt 4-pack", "Dairy", 28000), ("Cheddar 200g", "Dairy", 89000),
           ("Jasmine rice 5kg", "Pantry", 135000), ("Fish sauce", "Pantry", 45000), ("Instant noodles x10", "Pantry", 52000),
           ("Bananas 1kg", "Produce", 25000), ("Mango 1kg", "Produce", 60000), ("Lettuce", "Produce", 15000),
           ("Pork belly 500g", "Meat", 95000), ("Chicken breast 500g", "Meat", 70000),
           ("Green tea 12-pack", "Drinks", 96000), ("Orange juice 1L", "Drinks", 41000), ("Detergent 3kg", "Household", 165000)]
NAMES = ["Nguyen An", "Tran Binh", "Le Chi", "Pham Dung", "Hoang Giang", "Vo Ha", "Dang Khanh", "Bui Lan", "Do Minh", "Ngo Nam"]
CITIES = ["Ha Noi", "Ho Chi Minh City", "Da Nang", "Can Tho", "Hue"]


def _data(rng, t, n_cust=(10, 12), n_cust_big=(60, 100), n_ord=(16, 20), n_ord_big=(160, 260), quiet_city=False):
    nc = size(t, n_cust, n_cust_big, rng)
    cities = CITIES if t != "visible" else CITIES[:4]
    customers = [(k, pick(rng, NAMES), pick(rng, cities), pick(rng, ["Consumer", "Consumer", "Business"])) for k in range(1, nc + 1)]
    if quiet_city:  # a city whose customers never complete an order
        customers.append((nc + 1, pick(rng, NAMES), "Quy Nhon", "Consumer"))
        customers.append((nc + 2, pick(rng, NAMES), "Quy Nhon", "Business"))
    n_prod = len(CATALOG) if t != "visible" else 9
    products = [(i + 1, n, c, p) for i, (n, c, p) in enumerate(CATALOG[:n_prod])]
    orders, items = [], []
    buyers = [c[0] for c in customers if c[2] != "Quy Nhon"]
    quiet = [c[0] for c in customers if c[2] == "Quy Nhon"]
    for k in range(1, size(t, n_ord, n_ord_big, rng) + 1):
        if quiet and rng.random() < 0.08:
            cust, status = pick(rng, quiet), "cancelled"
        else:
            cust, status = pick(rng, buyers), ("cancelled" if rng.random() < 0.15 else "completed")
        orders.append((k, cust, iso(d("2026-01-01") + timedelta(days=ri(rng, 0, 89))), pick(rng, ["store", "store", "online"]), status))
        for pid in rng.choice(n_prod, size=ri(rng, 1, 4), replace=False):
            items.append((k, int(pid) + 1, ri(rng, 1, 5), pick(rng, [0, 0, 0, 5, 10, 20])))
    return {"customers": customers, "products": products, "orders": orders, "order_items": items}


def _m(rng, t):
    return _data(rng, t)


LINE_REV = "oi.quantity * p.unit_price * (100 - oi.discount_pct) / 100.0"

# ---------------------------------------------------------------- 311 revenue by category

P311 = S(
    "311", "revenue-by-category", "Revenue by Category", "Doanh thu theo danh mục", "easy",
    CTX_EN, CTX_VI, TABLES, _m,
    ["Only lines of **completed** orders count.",
     "Line revenue = quantity × unit_price × (100 − discount_pct) / 100.",
     "Per category: `units` (sum of quantity), `revenue` (sum of line revenue, rounded to 0 decimals).",
     "Categories without completed sales do not appear."],
    ["Chỉ tính các dòng hàng của đơn **completed**.",
     "Doanh thu một dòng = quantity × unit_price × (100 − discount_pct) / 100.",
     "Theo danh mục: `units` (tổng quantity), `revenue` (tổng doanh thu dòng, làm tròn 0 chữ số).",
     "Danh mục không có doanh số hoàn thành thì không hiện."],
    [("category", "product category", "danh mục"), ("units", "units sold", "số đơn vị bán"), ("revenue", "net revenue, 0 decimals", "doanh thu sau giảm giá, 0 chữ số")],
    sql(f"""
        SELECT
            p.category,
            SUM(oi.quantity)                    AS units,
            ROUND(SUM({LINE_REV}), 0) AS revenue
        FROM order_items oi
        JOIN orders o   ON o.order_id = oi.order_id
        JOIN products p ON p.product_id = oi.product_id
        WHERE o.status = 'completed'
        GROUP BY p.category
        ORDER BY revenue DESC, p.category;
    """),
    [W("no_discount", "ignores the line discount", "bỏ qua giảm giá của dòng hàng",
       sql("""
           SELECT p.category, SUM(oi.quantity) AS units, ROUND(SUM(oi.quantity * p.unit_price), 0) AS revenue
           FROM order_items oi JOIN orders o ON o.order_id = oi.order_id JOIN products p ON p.product_id = oi.product_id
           WHERE o.status = 'completed' GROUP BY p.category ORDER BY revenue DESC, p.category;
       """)),
     W("all_orders", "keeps lines of cancelled orders", "giữ dòng hàng của đơn bị hủy",
       sql(f"""
           SELECT p.category, SUM(oi.quantity) AS units, ROUND(SUM({LINE_REV}), 0) AS revenue
           FROM order_items oi JOIN orders o ON o.order_id = oi.order_id JOIN products p ON p.product_id = oi.product_id
           GROUP BY p.category ORDER BY revenue DESC, p.category;
       """)),
     W("discount_integer", "(100 - discount_pct) / 100 is an integer division (gives 0)", "(100 - discount_pct) / 100 là chia số nguyên (ra 0)",
       sql("""
           SELECT p.category, SUM(oi.quantity) AS units, ROUND(SUM(oi.quantity * p.unit_price * ((100 - oi.discount_pct) / 100)), 0) AS revenue
           FROM order_items oi JOIN orders o ON o.order_id = oi.order_id JOIN products p ON p.product_id = oi.product_id
           WHERE o.status = 'completed' GROUP BY p.category ORDER BY revenue DESC, p.category;
       """))],
    ["Start from `order_items` (one row per line), join `orders` for the status and `products` for price and category.",
     "Compute the line revenue with `100.0` to keep decimals, then SUM per category."],
    ["Bắt đầu từ `order_items` (mỗi dòng hàng một dòng), JOIN `orders` để lấy status và `products` để lấy giá và danh mục.",
     "Tính doanh thu dòng với `100.0` để giữ phần thập phân, rồi SUM theo danh mục."],
    "Which category carries the quarter, and how much revenue did discounts cost?",
    "Danh mục nào gánh doanh thu quý, và giảm giá đã làm mất bao nhiêu doanh thu?",
    tags=["join", "group-by", "case-study"], sort_en="By `revenue` descending, then `category` ascending.",
    sort_vi="Theo `revenue` giảm dần, rồi `category` tăng dần.",
)

# ---------------------------------------------------------------- 312 top customers

P312 = S(
    "312", "top-five-customers", "Top Five Customers", "Năm khách hàng chi tiêu nhiều nhất", "medium",
    CTX_EN, CTX_VI, TABLES, _m,
    ["Revenue as in the category report: lines of **completed** orders, quantity × unit_price × (100 − discount_pct) / 100.",
     "Per **customer** (two customers can have the same name: group by `customer_id`): `orders` = number of completed orders, "
     "`revenue` rounded to 0 decimals.",
     "Return the 5 customers with the highest revenue; if revenues are equal, the smaller `customer_id` comes first."],
    ["Doanh thu như báo cáo danh mục: dòng hàng của đơn **completed**, quantity × unit_price × (100 − discount_pct) / 100.",
     "Theo **khách hàng** (hai khách có thể trùng tên: GROUP BY `customer_id`): `orders` = số đơn hoàn thành, "
     "`revenue` làm tròn 0 chữ số.",
     "Trả về 5 khách có doanh thu cao nhất; nếu bằng doanh thu thì `customer_id` nhỏ hơn đứng trước."],
    [("customer_id", "customer id", "mã khách"), ("full_name", "customer name", "tên khách"),
     ("orders", "completed orders (distinct)", "số đơn hoàn thành (không trùng)"), ("revenue", "net revenue, 0 decimals", "doanh thu, 0 chữ số")],
    sql(f"""
        SELECT
            c.customer_id,
            c.full_name,
            COUNT(DISTINCT o.order_id)          AS orders,
            ROUND(SUM({LINE_REV}), 0) AS revenue
        FROM customers c
        JOIN orders o       ON o.customer_id = c.customer_id AND o.status = 'completed'
        JOIN order_items oi ON oi.order_id = o.order_id
        JOIN products p     ON p.product_id = oi.product_id
        GROUP BY c.customer_id, c.full_name
        ORDER BY revenue DESC, c.customer_id
        LIMIT 5;
    """),
    [W("group_by_name", "groups by name, merging two customers called the same", "GROUP BY theo tên nên gộp hai khách trùng tên",
       sql(f"""
           SELECT MIN(c.customer_id) AS customer_id, c.full_name, COUNT(DISTINCT o.order_id) AS orders, ROUND(SUM({LINE_REV}), 0) AS revenue
           FROM customers c JOIN orders o ON o.customer_id = c.customer_id AND o.status = 'completed'
           JOIN order_items oi ON oi.order_id = o.order_id JOIN products p ON p.product_id = oi.product_id
           GROUP BY c.full_name ORDER BY revenue DESC, customer_id LIMIT 5;
       """)),
     W("count_lines", "COUNT(*) counts order lines, not orders", "COUNT(*) đếm dòng hàng chứ không phải đơn",
       sql(f"""
           SELECT c.customer_id, c.full_name, COUNT(*) AS orders, ROUND(SUM({LINE_REV}), 0) AS revenue
           FROM customers c JOIN orders o ON o.customer_id = c.customer_id AND o.status = 'completed'
           JOIN order_items oi ON oi.order_id = o.order_id JOIN products p ON p.product_id = oi.product_id
           GROUP BY c.customer_id, c.full_name ORDER BY revenue DESC, c.customer_id LIMIT 5;
       """)),
     W("ascending", "sorts ascending and returns the 5 smallest customers", "sắp xếp tăng dần nên trả về 5 khách nhỏ nhất",
       sql(f"""
           SELECT c.customer_id, c.full_name, COUNT(DISTINCT o.order_id) AS orders, ROUND(SUM({LINE_REV}), 0) AS revenue
           FROM customers c JOIN orders o ON o.customer_id = c.customer_id AND o.status = 'completed'
           JOIN order_items oi ON oi.order_id = o.order_id JOIN products p ON p.product_id = oi.product_id
           GROUP BY c.customer_id, c.full_name ORDER BY revenue, c.customer_id LIMIT 5;
       """))],
    ["Join the four tables; filter completed orders in the JOIN or in WHERE.",
     "After joining order lines an order appears once per line: count orders with `COUNT(DISTINCT o.order_id)`.",
     "Group by the id (and the name to display it), sort, then `LIMIT 5`."],
    ["JOIN bốn bảng; lọc đơn completed trong JOIN hoặc WHERE.",
     "Sau khi JOIN dòng hàng, mỗi đơn lặp lại theo số dòng: đếm đơn bằng `COUNT(DISTINCT o.order_id)`.",
     "GROUP BY theo id (thêm tên để hiển thị), sắp xếp, rồi `LIMIT 5`."],
    "How much of the quarter's revenue comes from the top five, and are they Business customers?",
    "Năm khách top chiếm bao nhiêu doanh thu quý, và họ có phải khách Business không?",
    tags=["join", "group-by", "limit", "count-distinct", "case-study"],
    sort_en="By `revenue` descending, then `customer_id` ascending.", sort_vi="Theo `revenue` giảm dần, rồi `customer_id` tăng dần.",
)

# ---------------------------------------------------------------- 313 customers without a completed order


def _m313(rng, t):
    return _data(rng, t, quiet_city=True)


P313 = S(
    "313", "customers-without-purchase", "Customers Without a Purchase", "Khách hàng chưa mua", "medium",
    CTX_EN + " Marketing wants to win back the customers who have not completed any order this quarter.",
    CTX_VI + " Marketing muốn kéo lại các khách chưa có đơn hoàn thành nào trong quý.",
    TABLES, _m313,
    ["List the customers with **no completed order** (no order at all, or only cancelled orders).",
     "`cancelled_orders`: number of cancelled orders of that customer (0 when none)."],
    ["Liệt kê khách **không có đơn hoàn thành nào** (chưa đặt đơn, hoặc chỉ có đơn bị hủy).",
     "`cancelled_orders`: số đơn bị hủy của khách đó (0 nếu không có)."],
    [("customer_id", "customer id", "mã khách"), ("full_name", "customer name", "tên khách"), ("city", "city", "thành phố"),
     ("cancelled_orders", "number of cancelled orders", "số đơn bị hủy")],
    sql("""
        SELECT
            c.customer_id,
            c.full_name,
            c.city,
            COUNT(o.order_id) AS cancelled_orders
        FROM customers c
        LEFT JOIN orders o ON o.customer_id = c.customer_id AND o.status = 'cancelled'
        WHERE NOT EXISTS (
            SELECT 1 FROM orders x WHERE x.customer_id = c.customer_id AND x.status = 'completed'
        )
        GROUP BY c.customer_id, c.full_name, c.city
        ORDER BY c.customer_id;
    """),
    [W("never_ordered_only", "keeps only customers with no order at all (forgets the cancelled-only ones)",
       "chỉ giữ khách chưa từng đặt đơn (bỏ sót khách chỉ có đơn hủy)",
       sql("""
           SELECT c.customer_id, c.full_name, c.city, 0 AS cancelled_orders FROM customers c
           LEFT JOIN orders o ON o.customer_id = c.customer_id WHERE o.order_id IS NULL ORDER BY c.customer_id;
       """)),
     W("has_cancelled", "lists everyone who has a cancelled order, even if they also completed one",
       "liệt kê mọi khách có đơn hủy, kể cả khi họ cũng có đơn hoàn thành",
       sql("""
           SELECT c.customer_id, c.full_name, c.city, COUNT(o.order_id) AS cancelled_orders FROM customers c
           JOIN orders o ON o.customer_id = c.customer_id AND o.status = 'cancelled'
           GROUP BY c.customer_id, c.full_name, c.city ORDER BY c.customer_id;
       """)),
     W("count_star", "COUNT(*) gives 1 for customers without any order", "COUNT(*) ra 1 cho khách không có đơn nào",
       sql("""
           SELECT c.customer_id, c.full_name, c.city, COUNT(*) AS cancelled_orders FROM customers c
           LEFT JOIN orders o ON o.customer_id = c.customer_id AND o.status = 'cancelled'
           WHERE NOT EXISTS (SELECT 1 FROM orders x WHERE x.customer_id = c.customer_id AND x.status = 'completed')
           GROUP BY c.customer_id, c.full_name, c.city ORDER BY c.customer_id;
       """))],
    ["The test is about completed orders: `NOT EXISTS (completed order of this customer)` (or an anti-join).",
     "To count cancelled orders, LEFT JOIN with the status condition **in the ON clause** so customers without orders stay.",
     "`COUNT(o.order_id)` gives 0 for them; `COUNT(*)` would give 1."],
    ["Điều kiện là về đơn hoàn thành: `NOT EXISTS (đơn completed của khách này)` (hoặc anti-join).",
     "Để đếm đơn hủy, LEFT JOIN với điều kiện status **trong mệnh đề ON** để giữ khách chưa có đơn.",
     "`COUNT(o.order_id)` cho 0 với họ; `COUNT(*)` sẽ cho 1."],
    "Are the non-buyers concentrated in one city, and did most of them try to order and cancel?",
    "Khách chưa mua có tập trung ở một thành phố không, và phần lớn có từng đặt rồi hủy không?",
    tags=["left-join", "not-exists", "anti-join", "case-study"], sort_en="By `customer_id` ascending.", sort_vi="Theo `customer_id` tăng dần.",
)

# ---------------------------------------------------------------- 314 monthly channel report

P314 = S(
    "314", "monthly-channel-report", "Monthly Channel Report", "Báo cáo kênh theo tháng", "medium",
    CTX_EN, CTX_VI, TABLES, _m,
    ["Only **completed** orders.",
     "Per month (`month_start` = first day of the month of `order_date`, DATE) and `channel`: "
     "`orders` (completed orders), `revenue` (net line revenue, rounded to 0), "
     "`aov` = revenue / orders (average **order** value, not average line), rounded to 0."],
    ["Chỉ đơn **completed**.",
     "Theo tháng (`month_start` = ngày đầu tháng của `order_date`, DATE) và `channel`: "
     "`orders` (số đơn hoàn thành), `revenue` (doanh thu dòng hàng, làm tròn 0), "
     "`aov` = revenue / orders (giá trị trung bình **mỗi đơn**, không phải mỗi dòng), làm tròn 0."],
    [("month_start", "first day of the month", "ngày đầu tháng"), ("channel", "store / online", "store / online"),
     ("orders", "completed orders", "số đơn hoàn thành"), ("revenue", "net revenue, 0 decimals", "doanh thu, 0 chữ số"),
     ("aov", "revenue per order, 0 decimals", "doanh thu mỗi đơn, 0 chữ số")],
    sql(f"""
        SELECT
            DATE_TRUNC('month', o.order_date)::date                         AS month_start,
            o.channel,
            COUNT(DISTINCT o.order_id)                                      AS orders,
            ROUND(SUM({LINE_REV}), 0)                             AS revenue,
            ROUND(SUM({LINE_REV}) / COUNT(DISTINCT o.order_id), 0) AS aov
        FROM orders o
        JOIN order_items oi ON oi.order_id = o.order_id
        JOIN products p     ON p.product_id = oi.product_id
        WHERE o.status = 'completed'
        GROUP BY 1, 2
        ORDER BY month_start, o.channel;
    """),
    [W("avg_line", "AVG over the joined rows averages lines, not orders", "AVG trên các dòng đã JOIN là trung bình dòng hàng, không phải đơn",
       sql(f"""
           SELECT DATE_TRUNC('month', o.order_date)::date AS month_start, o.channel, COUNT(DISTINCT o.order_id) AS orders,
                  ROUND(SUM({LINE_REV}), 0) AS revenue, ROUND(AVG({LINE_REV}), 0) AS aov
           FROM orders o JOIN order_items oi ON oi.order_id = o.order_id JOIN products p ON p.product_id = oi.product_id
           WHERE o.status = 'completed' GROUP BY 1, 2 ORDER BY 1, 2;
       """)),
     W("orders_count_lines", "COUNT(o.order_id) counts lines after the join", "COUNT(o.order_id) đếm dòng hàng sau khi JOIN",
       sql(f"""
           SELECT DATE_TRUNC('month', o.order_date)::date AS month_start, o.channel, COUNT(o.order_id) AS orders,
                  ROUND(SUM({LINE_REV}), 0) AS revenue, ROUND(SUM({LINE_REV}) / COUNT(o.order_id), 0) AS aov
           FROM orders o JOIN order_items oi ON oi.order_id = o.order_id JOIN products p ON p.product_id = oi.product_id
           WHERE o.status = 'completed' GROUP BY 1, 2 ORDER BY 1, 2;
       """)),
     W("no_channel", "forgets to split by channel", "quên tách theo kênh",
       sql(f"""
           SELECT DATE_TRUNC('month', o.order_date)::date AS month_start, 'all' AS channel, COUNT(DISTINCT o.order_id) AS orders,
                  ROUND(SUM({LINE_REV}), 0) AS revenue, ROUND(SUM({LINE_REV}) / COUNT(DISTINCT o.order_id), 0) AS aov
           FROM orders o JOIN order_items oi ON oi.order_id = o.order_id JOIN products p ON p.product_id = oi.product_id
           WHERE o.status = 'completed' GROUP BY 1 ORDER BY 1;
       """))],
    ["After the join there is one row per order **line** (fan-out).", "Count orders with `COUNT(DISTINCT order_id)`.",
     "AOV = total revenue / distinct orders; `AVG` of lines would answer a different question."],
    ["Sau khi JOIN, mỗi **dòng hàng** là một dòng (fan-out).", "Đếm đơn bằng `COUNT(DISTINCT order_id)`.",
     "AOV = tổng doanh thu / số đơn không trùng; `AVG` theo dòng sẽ trả lời câu hỏi khác."],
    "Do online shoppers buy bigger baskets than store shoppers, and is the gap growing?",
    "Khách online có mua giỏ hàng lớn hơn khách tại cửa hàng không, và khoảng cách có tăng dần?",
    tags=["join", "fan-out", "date-trunc", "aov", "case-study"],
    sort_en="By `month_start`, then `channel` ascending.", sort_vi="Theo `month_start`, rồi `channel` tăng dần.",
)

# ---------------------------------------------------------------- 315 basket size by city

P315 = S(
    "315", "basket-size-by-city", "Basket Size by City", "Kích thước giỏ hàng theo thành phố", "medium",
    CTX_EN, CTX_VI, TABLES, _m,
    ["Only **completed** orders. The city is the customer's city.",
     "Per city: `orders` (completed orders), `avg_units` = total units / orders, `avg_lines` = number of order lines / orders, "
     "both rounded to 2 decimals."],
    ["Chỉ đơn **completed**. Thành phố là thành phố của khách.",
     "Theo thành phố: `orders` (số đơn hoàn thành), `avg_units` = tổng số đơn vị / số đơn, `avg_lines` = số dòng hàng / số đơn, "
     "cả hai làm tròn 2 chữ số."],
    [("city", "customer city", "thành phố của khách"), ("orders", "completed orders", "số đơn hoàn thành"),
     ("avg_units", "units per order, 2 decimals", "số đơn vị mỗi đơn, 2 chữ số"), ("avg_lines", "lines per order, 2 decimals", "số dòng hàng mỗi đơn, 2 chữ số")],
    sql("""
        SELECT
            c.city,
            COUNT(DISTINCT o.order_id)                                       AS orders,
            ROUND(SUM(oi.quantity)::numeric / COUNT(DISTINCT o.order_id), 2) AS avg_units,
            ROUND(COUNT(*)::numeric / COUNT(DISTINCT o.order_id), 2)         AS avg_lines
        FROM orders o
        JOIN customers c    ON c.customer_id = o.customer_id
        JOIN order_items oi ON oi.order_id = o.order_id
        WHERE o.status = 'completed'
        GROUP BY c.city
        ORDER BY c.city;
    """),
    [W("avg_quantity", "AVG(quantity) is units per line, not per order", "AVG(quantity) là số đơn vị mỗi dòng, không phải mỗi đơn",
       sql("""
           SELECT c.city, COUNT(DISTINCT o.order_id) AS orders, ROUND(AVG(oi.quantity), 2) AS avg_units,
                  ROUND(COUNT(*)::numeric / COUNT(DISTINCT o.order_id), 2) AS avg_lines
           FROM orders o JOIN customers c ON c.customer_id = o.customer_id JOIN order_items oi ON oi.order_id = o.order_id
           WHERE o.status = 'completed' GROUP BY c.city ORDER BY c.city;
       """)),
     W("integer_division", "integer division drops the decimals", "chia số nguyên làm mất phần thập phân",
       sql("""
           SELECT c.city, COUNT(DISTINCT o.order_id) AS orders, ROUND(SUM(oi.quantity) / COUNT(DISTINCT o.order_id), 2) AS avg_units,
                  ROUND(COUNT(*) / COUNT(DISTINCT o.order_id), 2) AS avg_lines
           FROM orders o JOIN customers c ON c.customer_id = o.customer_id JOIN order_items oi ON oi.order_id = o.order_id
           WHERE o.status = 'completed' GROUP BY c.city ORDER BY c.city;
       """)),
     W("cancelled_kept", "keeps cancelled orders", "giữ cả đơn bị hủy",
       sql("""
           SELECT c.city, COUNT(DISTINCT o.order_id) AS orders, ROUND(SUM(oi.quantity)::numeric / COUNT(DISTINCT o.order_id), 2) AS avg_units,
                  ROUND(COUNT(*)::numeric / COUNT(DISTINCT o.order_id), 2) AS avg_lines
           FROM orders o JOIN customers c ON c.customer_id = o.customer_id JOIN order_items oi ON oi.order_id = o.order_id
           GROUP BY c.city ORDER BY c.city;
       """))],
    ["Join orders → customers (city) and orders → order_items (lines).", "Units per order = SUM(quantity) / COUNT(DISTINCT order_id); "
     "lines per order = COUNT(*) / COUNT(DISTINCT order_id).", "Cast to numeric before dividing."],
    ["JOIN orders → customers (thành phố) và orders → order_items (dòng hàng).", "Số đơn vị mỗi đơn = SUM(quantity) / COUNT(DISTINCT order_id); "
     "số dòng mỗi đơn = COUNT(*) / COUNT(DISTINCT order_id).", "Ép về numeric trước khi chia."],
    "Which city buys the biggest baskets, and is it more units of the same product or more different products?",
    "Thành phố nào mua giỏ hàng lớn nhất, và đó là mua nhiều đơn vị một sản phẩm hay nhiều sản phẩm khác nhau?",
    tags=["join", "group-by", "count-distinct", "case-study"], sort_en="By `city` ascending.", sort_vi="Theo `city` tăng dần.",
)

# ---------------------------------------------------------------- 316 city summary


def _m316(rng, t):
    return _data(rng, t, quiet_city=True)


P316 = S(
    "316", "city-sales-summary", "City Sales Summary", "Tổng hợp bán hàng theo thành phố", "hard",
    CTX_EN + " The report ends with one summary row per city.", CTX_VI + " Báo cáo kết thúc bằng một dòng tổng hợp cho mỗi thành phố.",
    TABLES, _m316,
    ["One row for **every** city that has customers, including cities where nobody completed an order.",
     "`customers`: customers living in the city; `buyers`: those with at least one completed order.",
     "`buyer_rate` = buyers / customers × 100, rounded to 1 decimal.",
     "`revenue`: net revenue of the completed orders of the city's customers, rounded to 0; **0** for a city without buyers."],
    ["Một dòng cho **mọi** thành phố có khách hàng, kể cả thành phố chưa ai có đơn hoàn thành.",
     "`customers`: số khách sống ở thành phố; `buyers`: số khách có ít nhất một đơn hoàn thành.",
     "`buyer_rate` = buyers / customers × 100, làm tròn 1 chữ số.",
     "`revenue`: doanh thu các đơn hoàn thành của khách thuộc thành phố, làm tròn 0; bằng **0** với thành phố không có người mua."],
    [("city", "city", "thành phố"), ("customers", "customers in the city", "số khách"), ("buyers", "customers with a completed order", "số khách có đơn hoàn thành"),
     ("buyer_rate", "buyers per 100 customers, 1 decimal", "tỉ lệ khách có mua, 1 chữ số"), ("revenue", "net revenue, 0 decimals", "doanh thu, 0 chữ số")],
    sql(f"""
        WITH sales AS (
            SELECT o.customer_id, SUM({LINE_REV}) AS revenue
            FROM orders o
            JOIN order_items oi ON oi.order_id = o.order_id
            JOIN products p     ON p.product_id = oi.product_id
            WHERE o.status = 'completed'
            GROUP BY o.customer_id
        )
        SELECT
            c.city,
            COUNT(*)                                          AS customers,
            COUNT(s.customer_id)                              AS buyers,
            ROUND(COUNT(s.customer_id) * 100.0 / COUNT(*), 1) AS buyer_rate,
            ROUND(COALESCE(SUM(s.revenue), 0), 0)             AS revenue
        FROM customers c
        LEFT JOIN sales s ON s.customer_id = c.customer_id
        GROUP BY c.city
        ORDER BY revenue DESC, c.city;
    """),
    [W("inner_join", "an INNER JOIN drops the city without buyers", "INNER JOIN làm mất thành phố không có người mua",
       sql(f"""
           WITH sales AS (SELECT o.customer_id, SUM({LINE_REV}) AS revenue FROM orders o
                          JOIN order_items oi ON oi.order_id = o.order_id JOIN products p ON p.product_id = oi.product_id
                          WHERE o.status = 'completed' GROUP BY o.customer_id)
           SELECT c.city, COUNT(*) AS customers, COUNT(s.customer_id) AS buyers, ROUND(COUNT(s.customer_id) * 100.0 / COUNT(*), 1) AS buyer_rate,
                  ROUND(SUM(s.revenue), 0) AS revenue
           FROM customers c JOIN sales s ON s.customer_id = c.customer_id GROUP BY c.city ORDER BY revenue DESC, c.city;
       """)),
     W("fan_out_customers", "joins order lines first, so `customers` counts lines", "JOIN dòng hàng trước nên `customers` đếm dòng hàng",
       sql(f"""
           SELECT c.city, COUNT(*) AS customers, COUNT(DISTINCT o.customer_id) AS buyers,
                  ROUND(COUNT(DISTINCT o.customer_id) * 100.0 / COUNT(*), 1) AS buyer_rate,
                  ROUND(COALESCE(SUM({LINE_REV}), 0), 0) AS revenue
           FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id AND o.status = 'completed'
           LEFT JOIN order_items oi ON oi.order_id = o.order_id LEFT JOIN products p ON p.product_id = oi.product_id
           GROUP BY c.city ORDER BY revenue DESC, c.city;
       """)),
     W("null_revenue", "leaves revenue NULL for the city without buyers", "để revenue là NULL với thành phố không có người mua",
       sql(f"""
           WITH sales AS (SELECT o.customer_id, SUM({LINE_REV}) AS revenue FROM orders o
                          JOIN order_items oi ON oi.order_id = o.order_id JOIN products p ON p.product_id = oi.product_id
                          WHERE o.status = 'completed' GROUP BY o.customer_id)
           SELECT c.city, COUNT(*) AS customers, COUNT(s.customer_id) AS buyers, ROUND(COUNT(s.customer_id) * 100.0 / COUNT(*), 1) AS buyer_rate,
                  ROUND(SUM(s.revenue), 0) AS revenue
           FROM customers c LEFT JOIN sales s ON s.customer_id = c.customer_id GROUP BY c.city ORDER BY revenue DESC NULLS LAST, c.city;
       """))],
    ["Aggregate revenue per customer first (CTE): one row per buyer, so the next join cannot fan out.",
     "LEFT JOIN customers to it: `COUNT(*)` = customers, `COUNT(s.customer_id)` = buyers.",
     "COALESCE the revenue of a city without buyers to 0."],
    ["Tổng hợp doanh thu theo khách trước (CTE): mỗi người mua một dòng, nên JOIN sau không bị fan-out.",
     "LEFT JOIN customers với CTE: `COUNT(*)` = số khách, `COUNT(s.customer_id)` = số người mua.",
     "COALESCE doanh thu của thành phố không có người mua về 0."],
    "Which city has many registered customers but few buyers, and is it worth a local campaign?",
    "Thành phố nào có nhiều khách đăng ký nhưng ít người mua, và có đáng chạy chiến dịch địa phương?",
    tags=["left-join", "cte", "fan-out", "coalesce", "case-study"],
    sort_en="By `revenue` descending, then `city` ascending.", sort_vi="Theo `revenue` giảm dần, rồi `city` tăng dần.",
)

PROBLEMS = [P311, P312, P313, P314, P315, P316]
