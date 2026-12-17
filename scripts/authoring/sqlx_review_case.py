# scripts/authoring/sqlx_review_case.py
"""Intermediate SQL, topic "Case Study: E-commerce Business Review": sql-561 … sql-566.
Fictional company: NovaMart, an online marketplace (all data invented). Every problem uses the same two tables."""

from __future__ import annotations

from datetime import timedelta

from sql_authoring import S, W, sql
from sqlx_common import d, iso, pick, ri, size

TOPIC = "sql-business-review-case-study"

CTX_EN = ("You are a Data Analyst at NovaMart, a fictional online marketplace. Every month you prepare the business review "
          "for the leadership team from `customers` and `orders`.")
CTX_VI = ("Bạn là Data Analyst tại NovaMart, một sàn thương mại điện tử giả lập. Mỗi tháng bạn chuẩn bị bản business review "
          "cho ban lãnh đạo từ hai bảng `customers` và `orders`.")

TABLES = {
    "customers": [("customer_id", "INTEGER", "customer id", "mã khách hàng"),
                  ("city", "TEXT", "city", "thành phố"),
                  ("signup_date", "DATE", "day the account was created", "ngày tạo tài khoản")],
    "orders": [("order_id", "INTEGER", "order id", "mã đơn"),
               ("customer_id", "INTEGER", "customer", "khách hàng"),
               ("order_date", "DATE", "order date", "ngày đặt"),
               ("status", "TEXT", "'delivered', 'cancelled' or 'returned'", "'delivered', 'cancelled' hoặc 'returned'"),
               ("amount", "INTEGER", "order value (VND)", "giá trị đơn (VND)")]}

CITIES = ["Ha Noi", "Ho Chi Minh City", "Da Nang", "Hai Phong", "Can Tho", "Nha Trang"]


def _data(rng, t, start="2025-10-01", days=180, skip_month=None):
    nc = size(t, (10, 12), (60, 110), rng)
    customers = [(k, pick(rng, CITIES if t != "visible" else CITIES[:4]), iso(d("2025-06-01") + timedelta(days=ri(rng, 0, 270))))
                 for k in range(1, nc + 1)]
    orders = []
    for k in range(1, size(t, (22, 28), (220, 380), rng) + 1):
        c = customers[ri(rng, 0, nc - 1)]
        first = max(d(c[2]), d(start))
        od = first + timedelta(days=ri(rng, 0, 120))
        if od > d(start) + timedelta(days=days - 1):
            od = d(start) + timedelta(days=ri(rng, 0, days - 1))
        if od < d(c[2]):
            od = d(c[2])
        if skip_month and iso(od)[:7] == skip_month:
            continue
        status = pick(rng, ["delivered"] * 6 + ["cancelled", "returned"])
        orders.append((c[0], iso(od), status, ri(rng, 4, 120) * 25000))
    orders.sort(key=lambda r: (r[1], r[0]))
    return {"customers": customers, "orders": [(i,) + r for i, r in enumerate(orders, 1)]}


def _m(rng, t):
    return _data(rng, t)


# ---------------------------------------------------------------- 561 monthly trend with MoM and YTD

P561 = S(
    "561", "monthly-revenue-trend", "Monthly Revenue Trend", "Xu hướng doanh thu theo tháng", "medium",
    CTX_EN, CTX_VI, TABLES, _m,
    ["Revenue = sum of `amount` of **delivered** orders.",
     "Per month (`month_start`, DATE): `revenue`; `mom_pct` = (revenue − previous month's revenue) / previous month's revenue × 100, "
     "rounded to 1 decimal (NULL for the first month); `ytd_revenue` = running total **within the calendar year** (restarts in January)."],
    ["Doanh thu = tổng `amount` của đơn **delivered**.",
     "Theo tháng (`month_start`, DATE): `revenue`; `mom_pct` = (revenue − doanh thu tháng trước) / doanh thu tháng trước × 100, "
     "làm tròn 1 chữ số (NULL ở tháng đầu tiên); `ytd_revenue` = lũy kế **trong năm dương lịch** (bắt đầu lại từ tháng 1)."],
    [("month_start", "first day of the month", "ngày đầu tháng"), ("revenue", "delivered revenue", "doanh thu đơn delivered"),
     ("mom_pct", "% change vs previous month, 1 decimal", "% thay đổi so với tháng trước, 1 chữ số"), ("ytd_revenue", "year-to-date revenue", "doanh thu lũy kế từ đầu năm")],
    sql("""
        WITH m AS (
            SELECT DATE_TRUNC('month', order_date)::date AS month_start, SUM(amount) AS revenue
            FROM orders
            WHERE status = 'delivered'
            GROUP BY 1
        )
        SELECT
            month_start,
            revenue,
            ROUND((revenue - LAG(revenue) OVER (ORDER BY month_start)) * 100.0
                  / LAG(revenue) OVER (ORDER BY month_start), 1)                           AS mom_pct,
            SUM(revenue) OVER (PARTITION BY EXTRACT(YEAR FROM month_start) ORDER BY month_start) AS ytd_revenue
        FROM m
        ORDER BY month_start;
    """),
    [W("ytd_not_reset", "the running total does not restart in January", "lũy kế không bắt đầu lại vào tháng 1",
       sql("""
           WITH m AS (SELECT DATE_TRUNC('month', order_date)::date AS month_start, SUM(amount) AS revenue FROM orders WHERE status = 'delivered' GROUP BY 1)
           SELECT month_start, revenue, ROUND((revenue - LAG(revenue) OVER (ORDER BY month_start)) * 100.0 / LAG(revenue) OVER (ORDER BY month_start), 1) AS mom_pct,
                  SUM(revenue) OVER (ORDER BY month_start) AS ytd_revenue FROM m ORDER BY month_start;
       """)),
     W("mom_vs_current", "divides the change by the current month", "chia mức thay đổi cho tháng hiện tại",
       sql("""
           WITH m AS (SELECT DATE_TRUNC('month', order_date)::date AS month_start, SUM(amount) AS revenue FROM orders WHERE status = 'delivered' GROUP BY 1)
           SELECT month_start, revenue, ROUND((revenue - LAG(revenue) OVER (ORDER BY month_start)) * 100.0 / revenue, 1) AS mom_pct,
                  SUM(revenue) OVER (PARTITION BY EXTRACT(YEAR FROM month_start) ORDER BY month_start) AS ytd_revenue FROM m ORDER BY month_start;
       """)),
     W("all_statuses", "counts cancelled and returned orders as revenue", "tính cả đơn hủy và đơn trả vào doanh thu",
       sql("""
           WITH m AS (SELECT DATE_TRUNC('month', order_date)::date AS month_start, SUM(amount) AS revenue FROM orders GROUP BY 1)
           SELECT month_start, revenue, ROUND((revenue - LAG(revenue) OVER (ORDER BY month_start)) * 100.0 / LAG(revenue) OVER (ORDER BY month_start), 1) AS mom_pct,
                  SUM(revenue) OVER (PARTITION BY EXTRACT(YEAR FROM month_start) ORDER BY month_start) AS ytd_revenue FROM m ORDER BY month_start;
       """))],
    ["Aggregate to one row per month in a CTE.", "`LAG(revenue)` gives the previous month for MoM.",
     "Running total with `SUM() OVER (PARTITION BY year ORDER BY month)` restarts every year."],
    ["Gom về mỗi tháng một dòng trong CTE.", "`LAG(revenue)` cho tháng trước để tính MoM.",
     "Lũy kế bằng `SUM() OVER (PARTITION BY năm ORDER BY tháng)` bắt đầu lại mỗi năm."],
    "Is the growth steady, or did one promotion month create a spike that the next month gave back?",
    "Tăng trưởng có đều không, hay một tháng khuyến mãi tạo đỉnh rồi tháng sau giảm lại?",
    tags=["lag", "running-total", "mom", "case-study"], sort_en="By `month_start` ascending.", sort_vi="Theo `month_start` tăng dần.",
)

# ---------------------------------------------------------------- 562 new vs returning

P562 = S(
    "562", "new-vs-returning-revenue", "New vs Returning Revenue", "Doanh thu khách mới và khách quay lại", "hard",
    CTX_EN, CTX_VI, TABLES, _m,
    ["Only **delivered** orders.",
     "A customer is **new** in the month of their **first delivered order**, and **returning** in every later month.",
     "Per month (`month_start`): `new_customers`, `returning_customers` (distinct customers), `new_revenue`, `returning_revenue`."],
    ["Chỉ đơn **delivered**.",
     "Một khách là **khách mới** trong tháng có **đơn delivered đầu tiên** của họ, và là **khách quay lại** ở mọi tháng sau đó.",
     "Theo tháng (`month_start`): `new_customers`, `returning_customers` (số khách khác nhau), `new_revenue`, `returning_revenue`."],
    [("month_start", "first day of the month", "ngày đầu tháng"), ("new_customers", "first-month customers", "số khách mới"),
     ("returning_customers", "customers who bought in an earlier month", "số khách quay lại"),
     ("new_revenue", "revenue of new customers", "doanh thu khách mới"), ("returning_revenue", "revenue of returning customers", "doanh thu khách quay lại")],
    sql("""
        WITH d AS (
            SELECT customer_id, amount,
                   DATE_TRUNC('month', order_date)::date AS month_start,
                   MIN(DATE_TRUNC('month', order_date)::date) OVER (PARTITION BY customer_id) AS first_month
            FROM orders
            WHERE status = 'delivered'
        )
        SELECT
            month_start,
            COUNT(DISTINCT customer_id) FILTER (WHERE month_start = first_month) AS new_customers,
            COUNT(DISTINCT customer_id) FILTER (WHERE month_start > first_month) AS returning_customers,
            COALESCE(SUM(amount) FILTER (WHERE month_start = first_month), 0)   AS new_revenue,
            COALESCE(SUM(amount) FILTER (WHERE month_start > first_month), 0)   AS returning_revenue
        FROM d
        GROUP BY month_start
        ORDER BY month_start;
    """),
    [W("first_any_status", "the first month counts cancelled orders too", "tháng đầu tiên tính cả đơn bị hủy",
       sql("""
           WITH f AS (SELECT customer_id, MIN(DATE_TRUNC('month', order_date)::date) AS first_month FROM orders GROUP BY customer_id),
                d AS (SELECT o.customer_id, o.amount, DATE_TRUNC('month', o.order_date)::date AS month_start, f.first_month FROM orders o JOIN f ON f.customer_id = o.customer_id WHERE o.status = 'delivered')
           SELECT month_start, COUNT(DISTINCT customer_id) FILTER (WHERE month_start = first_month) AS new_customers,
                  COUNT(DISTINCT customer_id) FILTER (WHERE month_start > first_month) AS returning_customers,
                  COALESCE(SUM(amount) FILTER (WHERE month_start = first_month), 0) AS new_revenue,
                  COALESCE(SUM(amount) FILTER (WHERE month_start > first_month), 0) AS returning_revenue
           FROM d GROUP BY month_start ORDER BY month_start;
       """)),
     W("first_order_only", "only the first order itself is 'new': a second order in the first month becomes returning",
       "chỉ đơn đầu tiên là 'mới': đơn thứ hai trong tháng đầu bị tính là quay lại",
       sql("""
           WITH d AS (SELECT customer_id, amount, DATE_TRUNC('month', order_date)::date AS month_start,
                             ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date, order_id) AS rn FROM orders WHERE status = 'delivered')
           SELECT month_start, COUNT(DISTINCT customer_id) FILTER (WHERE rn = 1) AS new_customers,
                  COUNT(DISTINCT customer_id) FILTER (WHERE rn > 1) AS returning_customers,
                  COALESCE(SUM(amount) FILTER (WHERE rn = 1), 0) AS new_revenue, COALESCE(SUM(amount) FILTER (WHERE rn > 1), 0) AS returning_revenue
           FROM d GROUP BY month_start ORDER BY month_start;
       """)),
     W("signup_month", "uses the sign-up month instead of the first order month", "dùng tháng đăng ký thay vì tháng có đơn đầu tiên",
       sql("""
           WITH d AS (SELECT o.customer_id, o.amount, DATE_TRUNC('month', o.order_date)::date AS month_start, DATE_TRUNC('month', c.signup_date)::date AS first_month
                      FROM orders o JOIN customers c ON c.customer_id = o.customer_id WHERE o.status = 'delivered')
           SELECT month_start, COUNT(DISTINCT customer_id) FILTER (WHERE month_start = first_month) AS new_customers,
                  COUNT(DISTINCT customer_id) FILTER (WHERE month_start > first_month) AS returning_customers,
                  COALESCE(SUM(amount) FILTER (WHERE month_start = first_month), 0) AS new_revenue,
                  COALESCE(SUM(amount) FILTER (WHERE month_start > first_month), 0) AS returning_revenue
           FROM d GROUP BY month_start ORDER BY month_start;
       """))],
    ["Keep delivered orders; attach each customer's first month with `MIN(...) OVER (PARTITION BY customer_id)`.",
     "A row is new when its month equals the first month, returning when it is later.",
     "Split counts and revenue with FILTER; COALESCE empty sums to 0."],
    ["Giữ đơn delivered; gắn tháng đầu tiên của mỗi khách bằng `MIN(...) OVER (PARTITION BY customer_id)`.",
     "Một dòng là khách mới khi tháng của nó bằng tháng đầu tiên, là quay lại khi muộn hơn.",
     "Tách số khách và doanh thu bằng FILTER; COALESCE tổng rỗng về 0."],
    "Is growth coming from new customers or from loyal ones, and what happens if acquisition slows down?",
    "Tăng trưởng đến từ khách mới hay khách trung thành, và chuyện gì xảy ra nếu thu hút khách mới chậm lại?",
    tags=["window-function", "filter", "cohort", "case-study"], sort_en="By `month_start` ascending.", sort_vi="Theo `month_start` tăng dần.",
)

# ---------------------------------------------------------------- 563 top cities per quarter

P563 = S(
    "563", "top-cities-per-quarter", "Top Two Cities per Quarter", "Hai thành phố dẫn đầu mỗi quý", "medium",
    CTX_EN, CTX_VI, TABLES, _m,
    ["Revenue = delivered orders; the city is the customer's city.",
     "Per quarter (`quarter_start` = `DATE_TRUNC('quarter', order_date)::date`), rank the cities by revenue with **DENSE_RANK** "
     "(highest = 1) and keep ranks 1 and 2 (ties can return more than two cities)."],
    ["Doanh thu = đơn delivered; thành phố là thành phố của khách.",
     "Theo quý (`quarter_start` = `DATE_TRUNC('quarter', order_date)::date`), xếp hạng các thành phố theo doanh thu bằng **DENSE_RANK** "
     "(cao nhất = 1) và giữ hạng 1 và 2 (đồng hạng có thể trả về nhiều hơn hai thành phố)."],
    [("quarter_start", "first day of the quarter", "ngày đầu quý"), ("city", "city", "thành phố"), ("revenue", "delivered revenue", "doanh thu"),
     ("city_rank", "DENSE_RANK within the quarter", "DENSE_RANK trong quý")],
    sql("""
        WITH q AS (
            SELECT DATE_TRUNC('quarter', o.order_date)::date AS quarter_start, c.city, SUM(o.amount) AS revenue
            FROM orders o
            JOIN customers c ON c.customer_id = o.customer_id
            WHERE o.status = 'delivered'
            GROUP BY 1, 2
        ), r AS (
            SELECT *, DENSE_RANK() OVER (PARTITION BY quarter_start ORDER BY revenue DESC) AS city_rank
            FROM q
        )
        SELECT quarter_start, city, revenue, city_rank
        FROM r
        WHERE city_rank <= 2
        ORDER BY quarter_start, city_rank, city;
    """),
    [W("global_rank", "ranks across all quarters instead of within each quarter", "xếp hạng trên mọi quý thay vì trong từng quý",
       sql("""
           WITH q AS (SELECT DATE_TRUNC('quarter', o.order_date)::date AS quarter_start, c.city, SUM(o.amount) AS revenue FROM orders o
                      JOIN customers c ON c.customer_id = o.customer_id WHERE o.status = 'delivered' GROUP BY 1, 2),
                r AS (SELECT *, DENSE_RANK() OVER (ORDER BY revenue DESC) AS city_rank FROM q)
           SELECT quarter_start, city, revenue, city_rank FROM r WHERE city_rank <= 2 ORDER BY quarter_start, city_rank, city;
       """)),
     W("ascending", "ranks the smallest revenue first", "xếp doanh thu nhỏ nhất lên đầu",
       sql("""
           WITH q AS (SELECT DATE_TRUNC('quarter', o.order_date)::date AS quarter_start, c.city, SUM(o.amount) AS revenue FROM orders o
                      JOIN customers c ON c.customer_id = o.customer_id WHERE o.status = 'delivered' GROUP BY 1, 2),
                r AS (SELECT *, DENSE_RANK() OVER (PARTITION BY quarter_start ORDER BY revenue) AS city_rank FROM q)
           SELECT quarter_start, city, revenue, city_rank FROM r WHERE city_rank <= 2 ORDER BY quarter_start, city_rank, city;
       """)),
     W("limit_two", "a single LIMIT 2 keeps two rows overall, not per quarter", "một LIMIT 2 chỉ giữ hai dòng cho cả kết quả, không phải mỗi quý",
       sql("""
           SELECT DATE_TRUNC('quarter', o.order_date)::date AS quarter_start, c.city, SUM(o.amount) AS revenue, 1 AS city_rank FROM orders o
           JOIN customers c ON c.customer_id = o.customer_id WHERE o.status = 'delivered' GROUP BY 1, 2 ORDER BY revenue DESC LIMIT 2;
       """))],
    ["Aggregate revenue per quarter and city first.", "`DENSE_RANK() OVER (PARTITION BY quarter ORDER BY revenue DESC)` restarts the ranking every quarter.",
     "Filter the rank in an outer query: window functions cannot be used in WHERE of the same SELECT."],
    ["Tổng hợp doanh thu theo quý và thành phố trước.", "`DENSE_RANK() OVER (PARTITION BY quý ORDER BY revenue DESC)` xếp hạng lại từ đầu mỗi quý.",
     "Lọc theo hạng ở query ngoài: không dùng được window function trong WHERE của cùng SELECT."],
    "Is the leading city the same every quarter, or is a second city catching up?",
    "Thành phố dẫn đầu có giữ nguyên mỗi quý không, hay một thành phố khác đang bám đuổi?",
    tags=["dense-rank", "top-n-per-group", "case-study"], sort_en="By `quarter_start`, `city_rank`, then `city`.",
    sort_vi="Theo `quarter_start`, `city_rank`, rồi `city`.",
)

# ---------------------------------------------------------------- 564 repeat within 30 days

P564 = S(
    "564", "repeat-purchase-30-days", "Repeat Purchase Within 30 Days", "Mua lại trong 30 ngày", "hard",
    CTX_EN, CTX_VI, TABLES, _m,
    ["Only **delivered** orders.",
     "For each customer with at least one delivered order: their first order date, and whether they placed **another delivered order "
     "within 30 days after it** (order_date − first_date between 1 and 30; a second order on the same day does not count).",
     "Per city: `first_buyers` (customers), `repeaters` (those who repeated), `repeat_rate` = repeaters / first_buyers × 100, rounded to 1 decimal."],
    ["Chỉ đơn **delivered**.",
     "Với mỗi khách có ít nhất một đơn delivered: ngày đơn đầu tiên, và họ có **đơn delivered khác trong 30 ngày sau đó** không "
     "(order_date − ngày đầu từ 1 đến 30; đơn thứ hai cùng ngày không tính).",
     "Theo thành phố: `first_buyers` (số khách), `repeaters` (số khách mua lại), `repeat_rate` = repeaters / first_buyers × 100, làm tròn 1 chữ số."],
    [("city", "city", "thành phố"), ("first_buyers", "customers with a delivered order", "số khách có đơn delivered"),
     ("repeaters", "bought again within 30 days", "mua lại trong 30 ngày"), ("repeat_rate", "% repeaters, 1 decimal", "% mua lại, 1 chữ số")],
    sql("""
        WITH d AS (
            SELECT customer_id, order_date,
                   MIN(order_date) OVER (PARTITION BY customer_id) AS first_date
            FROM orders
            WHERE status = 'delivered'
        ), per_customer AS (
            SELECT customer_id,
                   BOOL_OR(order_date - first_date BETWEEN 1 AND 30) AS repeated
            FROM d
            GROUP BY customer_id
        )
        SELECT c.city,
               COUNT(*)                                              AS first_buyers,
               COUNT(*) FILTER (WHERE p.repeated)                    AS repeaters,
               ROUND(COUNT(*) FILTER (WHERE p.repeated) * 100.0 / COUNT(*), 1) AS repeat_rate
        FROM per_customer p
        JOIN customers c ON c.customer_id = p.customer_id
        GROUP BY c.city
        ORDER BY c.city;
    """),
    [W("same_day_counts", "a second order on the first day counts as a repeat", "đơn thứ hai trong ngày đầu tiên được tính là mua lại",
       sql("""
           WITH d AS (SELECT customer_id, order_id, order_date, MIN(order_date) OVER (PARTITION BY customer_id) AS first_date,
                             ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date, order_id) AS rn FROM orders WHERE status = 'delivered'),
                per_customer AS (SELECT customer_id, BOOL_OR(rn > 1 AND order_date - first_date <= 30) AS repeated FROM d GROUP BY customer_id)
           SELECT c.city, COUNT(*) AS first_buyers, COUNT(*) FILTER (WHERE p.repeated) AS repeaters,
                  ROUND(COUNT(*) FILTER (WHERE p.repeated) * 100.0 / COUNT(*), 1) AS repeat_rate
           FROM per_customer p JOIN customers c ON c.customer_id = p.customer_id GROUP BY c.city ORDER BY c.city;
       """)),
     W("any_time", "counts any later order, not only within 30 days", "tính mọi đơn sau đó, không chỉ trong 30 ngày",
       sql("""
           WITH d AS (SELECT customer_id, order_date, MIN(order_date) OVER (PARTITION BY customer_id) AS first_date FROM orders WHERE status = 'delivered'),
                per_customer AS (SELECT customer_id, BOOL_OR(order_date - first_date >= 1) AS repeated FROM d GROUP BY customer_id)
           SELECT c.city, COUNT(*) AS first_buyers, COUNT(*) FILTER (WHERE p.repeated) AS repeaters,
                  ROUND(COUNT(*) FILTER (WHERE p.repeated) * 100.0 / COUNT(*), 1) AS repeat_rate
           FROM per_customer p JOIN customers c ON c.customer_id = p.customer_id GROUP BY c.city ORDER BY c.city;
       """)),
     W("all_statuses", "a cancelled order counts as the repeat", "đơn bị hủy cũng được tính là lần mua lại",
       sql("""
           WITH d AS (SELECT customer_id, order_date, status, MIN(order_date) FILTER (WHERE status = 'delivered') OVER (PARTITION BY customer_id) AS first_date FROM orders),
                per_customer AS (SELECT customer_id, BOOL_OR(order_date - first_date BETWEEN 1 AND 30) AS repeated FROM d WHERE first_date IS NOT NULL GROUP BY customer_id)
           SELECT c.city, COUNT(*) AS first_buyers, COUNT(*) FILTER (WHERE p.repeated) AS repeaters,
                  ROUND(COUNT(*) FILTER (WHERE p.repeated) * 100.0 / COUNT(*), 1) AS repeat_rate
           FROM per_customer p JOIN customers c ON c.customer_id = p.customer_id GROUP BY c.city ORDER BY c.city;
       """))],
    ["Attach each delivered order to its customer's first date with a window MIN.",
     "Per customer, `BOOL_OR(day difference BETWEEN 1 AND 30)` is true if at least one order repeats in the window.",
     "Join the city and count with FILTER."],
    ["Gắn mỗi đơn delivered với ngày đầu tiên của khách bằng MIN dạng window.",
     "Theo khách, `BOOL_OR(chênh lệch ngày BETWEEN 1 AND 30)` đúng nếu có ít nhất một đơn mua lại trong khoảng.",
     "JOIN thành phố và đếm bằng FILTER."],
    "Which city has the most loyal first-time buyers, and what do they buy the second time?",
    "Thành phố nào có người mua lần đầu trung thành nhất, và lần thứ hai họ mua gì?",
    tags=["repeat-purchase", "bool-or", "window-function", "case-study"], sort_en="By `city` ascending.", sort_vi="Theo `city` tăng dần.",
)

# ---------------------------------------------------------------- 565 status mix with ROLLUP


def _m565(rng, t):
    return _data(rng, t)


P565 = S(
    "565", "order-status-mix", "Order Status Mix by City", "Cơ cấu trạng thái đơn theo thành phố", "medium",
    CTX_EN, CTX_VI, TABLES, _m565,
    ["All orders. Per city plus one `'All cities'` total row (`ROLLUP`):",
     "`orders`; `delivered_pct`, `cancelled_pct`, `returned_pct` = orders of that status / orders × 100, rounded to 1 decimal;",
     "`lost_revenue` = amount of cancelled + returned orders (0 when none)."],
    ["Mọi đơn. Theo thành phố, cộng thêm một dòng tổng `'All cities'` (`ROLLUP`):",
     "`orders`; `delivered_pct`, `cancelled_pct`, `returned_pct` = số đơn của trạng thái đó / số đơn × 100, làm tròn 1 chữ số;",
     "`lost_revenue` = amount của đơn cancelled + returned (0 nếu không có)."],
    [("city", "city or 'All cities'", "thành phố hoặc 'All cities'"), ("orders", "orders", "số đơn"),
     ("delivered_pct", "% delivered", "% delivered"), ("cancelled_pct", "% cancelled", "% cancelled"), ("returned_pct", "% returned", "% returned"),
     ("lost_revenue", "amount of cancelled and returned orders", "amount của đơn hủy và trả")],
    sql("""
        SELECT
            CASE WHEN GROUPING(c.city) = 1 THEN 'All cities' ELSE c.city END                          AS city,
            COUNT(*)                                                                                  AS orders,
            ROUND(COUNT(*) FILTER (WHERE o.status = 'delivered') * 100.0 / COUNT(*), 1)               AS delivered_pct,
            ROUND(COUNT(*) FILTER (WHERE o.status = 'cancelled') * 100.0 / COUNT(*), 1)               AS cancelled_pct,
            ROUND(COUNT(*) FILTER (WHERE o.status = 'returned')  * 100.0 / COUNT(*), 1)               AS returned_pct,
            COALESCE(SUM(o.amount) FILTER (WHERE o.status IN ('cancelled', 'returned')), 0)           AS lost_revenue
        FROM orders o
        JOIN customers c ON c.customer_id = o.customer_id
        GROUP BY ROLLUP (c.city)
        ORDER BY GROUPING(c.city), c.city;
    """),
    [W("no_total", "no ROLLUP: the total row is missing", "không có ROLLUP: thiếu dòng tổng",
       sql("""
           SELECT c.city, COUNT(*) AS orders, ROUND(COUNT(*) FILTER (WHERE o.status = 'delivered') * 100.0 / COUNT(*), 1) AS delivered_pct,
                  ROUND(COUNT(*) FILTER (WHERE o.status = 'cancelled') * 100.0 / COUNT(*), 1) AS cancelled_pct,
                  ROUND(COUNT(*) FILTER (WHERE o.status = 'returned') * 100.0 / COUNT(*), 1) AS returned_pct,
                  COALESCE(SUM(o.amount) FILTER (WHERE o.status IN ('cancelled', 'returned')), 0) AS lost_revenue
           FROM orders o JOIN customers c ON c.customer_id = o.customer_id GROUP BY c.city ORDER BY c.city;
       """)),
     W("avg_of_cities", "the total row averages the city percentages", "dòng tổng lấy trung bình tỉ lệ của các thành phố",
       sql("""
           WITH x AS (SELECT c.city, COUNT(*) AS orders, ROUND(COUNT(*) FILTER (WHERE o.status = 'delivered') * 100.0 / COUNT(*), 1) AS delivered_pct,
                             ROUND(COUNT(*) FILTER (WHERE o.status = 'cancelled') * 100.0 / COUNT(*), 1) AS cancelled_pct,
                             ROUND(COUNT(*) FILTER (WHERE o.status = 'returned') * 100.0 / COUNT(*), 1) AS returned_pct,
                             COALESCE(SUM(o.amount) FILTER (WHERE o.status IN ('cancelled', 'returned')), 0) AS lost_revenue
                      FROM orders o JOIN customers c ON c.customer_id = o.customer_id GROUP BY c.city)
           SELECT * FROM (SELECT * FROM x UNION ALL SELECT 'All cities', SUM(orders), ROUND(AVG(delivered_pct), 1), ROUND(AVG(cancelled_pct), 1),
                                                          ROUND(AVG(returned_pct), 1), SUM(lost_revenue) FROM x) y
           ORDER BY (city = 'All cities'), city;
       """)),
     W("lost_cancelled_only", "lost revenue counts cancelled orders only", "doanh thu mất chỉ tính đơn bị hủy",
       sql("""
           SELECT CASE WHEN GROUPING(c.city) = 1 THEN 'All cities' ELSE c.city END AS city, COUNT(*) AS orders,
                  ROUND(COUNT(*) FILTER (WHERE o.status = 'delivered') * 100.0 / COUNT(*), 1) AS delivered_pct,
                  ROUND(COUNT(*) FILTER (WHERE o.status = 'cancelled') * 100.0 / COUNT(*), 1) AS cancelled_pct,
                  ROUND(COUNT(*) FILTER (WHERE o.status = 'returned') * 100.0 / COUNT(*), 1) AS returned_pct,
                  COALESCE(SUM(o.amount) FILTER (WHERE o.status = 'cancelled'), 0) AS lost_revenue
           FROM orders o JOIN customers c ON c.customer_id = o.customer_id GROUP BY ROLLUP (c.city) ORDER BY GROUPING(c.city), c.city;
       """))],
    ["`GROUP BY ROLLUP (city)` adds one total row computed on **all orders**, not on the city results.",
     "Percentages per status with `COUNT(*) FILTER (WHERE status = …)`.", "Label the total row with GROUPING() and sort it last."],
    ["`GROUP BY ROLLUP (city)` thêm một dòng tổng tính trên **mọi đơn**, không phải trên kết quả của các thành phố.",
     "Tỉ lệ theo trạng thái bằng `COUNT(*) FILTER (WHERE status = …)`.", "Ghi nhãn dòng tổng bằng GROUPING() và đặt nó ở cuối."],
    "Which city loses the most revenue to returns, and is it a delivery or a product problem?",
    "Thành phố nào mất nhiều doanh thu nhất vì trả hàng, và đó là vấn đề giao hàng hay sản phẩm?",
    tags=["rollup", "filter", "case-study"], sort_en="Cities A→Z, then the `'All cities'` row last.", sort_vi="Các thành phố A→Z, dòng `'All cities'` ở cuối.",
)

# ---------------------------------------------------------------- 566 monthly KPI table


def _m566(rng, t):
    return _data(rng, t)


P566 = S(
    "566", "monthly-kpi-table", "Monthly KPI Table", "Bảng KPI hằng tháng", "hard",
    CTX_EN + " The first page of the review is a KPI table with one row per month.",
    CTX_VI + " Trang đầu của bản review là bảng KPI mỗi tháng một dòng.",
    TABLES, _m566,
    ["`orders`: all orders placed in the month (any status); `delivered`: delivered orders; `revenue`: amount of delivered orders.",
     "`aov` = revenue / delivered, rounded to 0. `buyers`: distinct customers with a delivered order in the month.",
     "`new_signups`: customers whose `signup_date` falls in the month (0 when none).",
     "`revenue_mom_pct`: revenue change vs the previous month in %, rounded to 1 decimal (NULL for the first month).",
     "Months = the months that have at least one order."],
    ["`orders`: mọi đơn đặt trong tháng (mọi trạng thái); `delivered`: số đơn delivered; `revenue`: amount của đơn delivered.",
     "`aov` = revenue / delivered, làm tròn 0. `buyers`: số khách khác nhau có đơn delivered trong tháng.",
     "`new_signups`: số khách có `signup_date` thuộc tháng đó (0 nếu không có).",
     "`revenue_mom_pct`: % thay đổi doanh thu so với tháng trước, làm tròn 1 chữ số (NULL ở tháng đầu).",
     "Các tháng = những tháng có ít nhất một đơn."],
    [("month_start", "first day of the month", "ngày đầu tháng"), ("orders", "all orders", "mọi đơn"), ("delivered", "delivered orders", "đơn delivered"),
     ("revenue", "delivered revenue", "doanh thu"), ("aov", "revenue / delivered, 0 decimals", "revenue / delivered, 0 chữ số"),
     ("buyers", "distinct buyers", "số người mua"), ("new_signups", "sign-ups in the month", "số đăng ký mới trong tháng"),
     ("revenue_mom_pct", "% vs previous month, 1 decimal", "% so với tháng trước, 1 chữ số")],
    sql("""
        WITH m AS (
            SELECT DATE_TRUNC('month', order_date)::date                          AS month_start,
                   COUNT(*)                                                       AS orders,
                   COUNT(*) FILTER (WHERE status = 'delivered')                   AS delivered,
                   SUM(amount) FILTER (WHERE status = 'delivered')                AS revenue,
                   COUNT(DISTINCT customer_id) FILTER (WHERE status = 'delivered') AS buyers
            FROM orders
            GROUP BY 1
        ), s AS (
            SELECT DATE_TRUNC('month', signup_date)::date AS month_start, COUNT(*) AS new_signups
            FROM customers
            GROUP BY 1
        )
        SELECT m.month_start, m.orders, m.delivered, m.revenue,
               ROUND(m.revenue::numeric / NULLIF(m.delivered, 0), 0)                            AS aov,
               m.buyers,
               COALESCE(s.new_signups, 0)                                                        AS new_signups,
               ROUND((m.revenue - LAG(m.revenue) OVER (ORDER BY m.month_start)) * 100.0
                     / LAG(m.revenue) OVER (ORDER BY m.month_start), 1)                          AS revenue_mom_pct
        FROM m
        LEFT JOIN s ON s.month_start = m.month_start
        ORDER BY m.month_start;
    """),
    [W("join_customers_fanout", "joins customers per sign-up month into the orders, multiplying the order counts",
       "JOIN khách theo tháng đăng ký vào bảng đơn, nhân số đơn lên",
       sql("""
           SELECT DATE_TRUNC('month', o.order_date)::date AS month_start, COUNT(*) AS orders, COUNT(*) FILTER (WHERE o.status = 'delivered') AS delivered,
                  SUM(o.amount) FILTER (WHERE o.status = 'delivered') AS revenue,
                  ROUND(SUM(o.amount) FILTER (WHERE o.status = 'delivered')::numeric / NULLIF(COUNT(*) FILTER (WHERE o.status = 'delivered'), 0), 0) AS aov,
                  COUNT(DISTINCT o.customer_id) FILTER (WHERE o.status = 'delivered') AS buyers, COUNT(c.customer_id) AS new_signups,
                  NULL::numeric AS revenue_mom_pct
           FROM orders o LEFT JOIN customers c ON DATE_TRUNC('month', c.signup_date) = DATE_TRUNC('month', o.order_date)
           GROUP BY 1 ORDER BY 1;
       """)),
     W("aov_all_orders", "AOV divides by all orders, cancelled included", "AOV chia cho mọi đơn, kể cả đơn hủy",
       sql("""
           WITH m AS (SELECT DATE_TRUNC('month', order_date)::date AS month_start, COUNT(*) AS orders, COUNT(*) FILTER (WHERE status = 'delivered') AS delivered,
                             SUM(amount) FILTER (WHERE status = 'delivered') AS revenue, COUNT(DISTINCT customer_id) FILTER (WHERE status = 'delivered') AS buyers
                      FROM orders GROUP BY 1),
                s AS (SELECT DATE_TRUNC('month', signup_date)::date AS month_start, COUNT(*) AS new_signups FROM customers GROUP BY 1)
           SELECT m.month_start, m.orders, m.delivered, m.revenue, ROUND(m.revenue::numeric / m.orders, 0) AS aov, m.buyers,
                  COALESCE(s.new_signups, 0) AS new_signups,
                  ROUND((m.revenue - LAG(m.revenue) OVER (ORDER BY m.month_start)) * 100.0 / LAG(m.revenue) OVER (ORDER BY m.month_start), 1) AS revenue_mom_pct
           FROM m LEFT JOIN s ON s.month_start = m.month_start ORDER BY m.month_start;
       """)),
     W("buyers_all_status", "buyers counts customers of any order", "buyers đếm khách của mọi đơn",
       sql("""
           WITH m AS (SELECT DATE_TRUNC('month', order_date)::date AS month_start, COUNT(*) AS orders, COUNT(*) FILTER (WHERE status = 'delivered') AS delivered,
                             SUM(amount) FILTER (WHERE status = 'delivered') AS revenue, COUNT(DISTINCT customer_id) AS buyers
                      FROM orders GROUP BY 1),
                s AS (SELECT DATE_TRUNC('month', signup_date)::date AS month_start, COUNT(*) AS new_signups FROM customers GROUP BY 1)
           SELECT m.month_start, m.orders, m.delivered, m.revenue, ROUND(m.revenue::numeric / NULLIF(m.delivered, 0), 0) AS aov, m.buyers,
                  COALESCE(s.new_signups, 0) AS new_signups,
                  ROUND((m.revenue - LAG(m.revenue) OVER (ORDER BY m.month_start)) * 100.0 / LAG(m.revenue) OVER (ORDER BY m.month_start), 1) AS revenue_mom_pct
           FROM m LEFT JOIN s ON s.month_start = m.month_start ORDER BY m.month_start;
       """))],
    ["Aggregate each source **separately** to the month grain (orders in one CTE, sign-ups in another), then join the two summaries.",
     "Joining raw tables first would fan out and multiply the counts.",
     "FILTER splits the order metrics; LAG on the summary gives the MoM change."],
    ["Tổng hợp **riêng** từng nguồn về mức tháng (đơn hàng một CTE, đăng ký một CTE), rồi mới JOIN hai bảng tổng hợp.",
     "JOIN bảng thô trước sẽ bị fan-out và nhân số đếm lên.",
     "FILTER tách các chỉ số đơn hàng; LAG trên bảng tổng hợp cho mức thay đổi MoM."],
    "Do months with many sign-ups turn into revenue the same month, or one month later?",
    "Tháng có nhiều đăng ký mới có chuyển thành doanh thu ngay trong tháng, hay chậm một tháng?",
    tags=["kpi", "cte", "filter", "lag", "case-study"], sort_en="By `month_start` ascending.", sort_vi="Theo `month_start` tăng dần.",
)

PROBLEMS = [P561, P562, P563, P564, P565, P566]
