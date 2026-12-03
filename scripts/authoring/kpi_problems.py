# scripts/authoring/kpi_problems.py
"""KPI Metrics course, SQL problems sql-8TN (T = topic 4-8, N = exercise number of the course plan kpi-TNN).

Fictional companies (all data invented): ShopNest (e-commerce), FitBee (fitness subscription),
AdSpark (performance marketing agency), ZipPay (e-wallet), Mochi Learn (language-learning app),
Bếp Nhà (grocery chain).
"""

from __future__ import annotations

from datetime import date, timedelta

from sql_authoring import S, W, sql

TOPIC_T4, TOPIC_T5, TOPIC_T6, TOPIC_T7, TOPIC_T8 = ("kpi-business-models", "kpi-metric-definitions", "kpi-product-growth",
                                                    "kpi-variance-analysis", "kpi-targets-monitoring")


def ri(rng, a, b):
    return int(rng.integers(a, b + 1))


def pick(rng, xs):
    return xs[int(rng.integers(0, len(xs)))]


def d(s: str) -> date:
    return date.fromisoformat(s)


def iso(x: date) -> str:
    return x.isoformat()


# ============================================================ T4: KPI by business model

SHOPNEST_EN = ("You are a Data Analyst at ShopNest, a fictional online marketplace. Every morning the commercial team "
               "reviews yesterday's headline e-commerce KPIs.")
SHOPNEST_VI = ("Bạn là Data Analyst tại ShopNest, một sàn thương mại điện tử giả lập. Mỗi sáng đội kinh doanh xem lại "
               "các KPI e-commerce chính của những ngày trước.")


def _shop(rng, t):
    start = d("2026-03-02") + timedelta(days=ri(rng, 0, 20))
    days = [start + timedelta(days=i) for i in range(ri(rng, 5, 7))]
    traffic = [(iso(x), ri(rng, 300, 900)) for x in days]
    orders, k = [], 1
    empty_day = days[ri(rng, 1, len(days) - 1)]
    for x in days:
        if x == empty_day:
            continue  # site outage: no orders at all that day
        for _ in range(ri(rng, 4, 12)):
            status = pick(rng, ["completed"] * 5 + ["cancelled", "returned"])
            orders.append((k, iso(x), status, ri(rng, 8, 120) * 10000))
            k += 1
    return {"daily_traffic": traffic, "orders": orders}


P842 = S(
    "842", "daily-ecommerce-kpis", "Daily E-commerce KPIs", "KPI e-commerce theo ngày", "easy", SHOPNEST_EN, SHOPNEST_VI,
    {"daily_traffic": [("day", "DATE", "calendar day (one row per day)", "ngày (mỗi ngày một dòng)"),
                       ("sessions", "INTEGER", "website / app sessions that day", "số phiên truy cập web / app trong ngày")],
     "orders": [("order_id", "INTEGER", "order id", "mã đơn"), ("order_date", "DATE", "day the order was placed", "ngày đặt đơn"),
                ("status", "TEXT", "'completed', 'cancelled' or 'returned'", "'completed', 'cancelled' hoặc 'returned'"),
                ("amount", "INTEGER", "order value (VND)", "giá trị đơn (VND)")]},
    _shop,
    ["Only **completed** orders count towards orders and GMV.",
     "One row for **every** day of `daily_traffic`, including days without completed orders (orders 0, GMV 0).",
     "`aov` = GMV / orders, rounded to 0 decimals; NULL when there are no orders.",
     "`conversion_rate` = orders / sessions × 100, rounded to 2 decimals."],
    ["Chỉ đơn **completed** được tính vào số đơn và GMV.",
     "Một dòng cho **mọi** ngày trong `daily_traffic`, kể cả ngày không có đơn hoàn thành (orders 0, GMV 0).",
     "`aov` = GMV / số đơn, làm tròn 0 chữ số; NULL khi không có đơn.",
     "`conversion_rate` = số đơn / số phiên × 100, làm tròn 2 chữ số."],
    [("day", "day", "ngày"), ("sessions", "sessions", "số phiên"), ("orders", "completed orders", "số đơn hoàn thành"),
     ("gmv", "sum of completed order amounts", "tổng giá trị đơn hoàn thành"), ("aov", "average order value", "giá trị đơn trung bình"),
     ("conversion_rate", "orders per 100 sessions", "số đơn trên 100 phiên")],
    sql("""
        WITH done AS (
            SELECT order_date, COUNT(*) AS orders, SUM(amount) AS gmv
            FROM orders
            WHERE status = 'completed'
            GROUP BY order_date
        )
        SELECT
            t.day,
            t.sessions,
            COALESCE(d.orders, 0) AS orders,
            COALESCE(d.gmv, 0) AS gmv,
            ROUND(d.gmv::numeric / d.orders, 0) AS aov,
            ROUND(COALESCE(d.orders, 0) * 100.0 / t.sessions, 2) AS conversion_rate
        FROM daily_traffic t
        LEFT JOIN done d ON d.order_date = t.day
        ORDER BY t.day;
    """),
    [W("all_statuses", "counts cancelled and returned orders too", "tính cả đơn bị hủy và bị trả",
       sql("""
           WITH done AS (SELECT order_date, COUNT(*) AS orders, SUM(amount) AS gmv FROM orders GROUP BY order_date)
           SELECT t.day, t.sessions, COALESCE(d.orders, 0) AS orders, COALESCE(d.gmv, 0) AS gmv,
                  ROUND(d.gmv::numeric / d.orders, 0) AS aov, ROUND(COALESCE(d.orders, 0) * 100.0 / t.sessions, 2) AS conversion_rate
           FROM daily_traffic t LEFT JOIN done d ON d.order_date = t.day ORDER BY t.day;
       """)),
     W("inner_join", "INNER JOIN drops the day without orders", "INNER JOIN làm mất ngày không có đơn",
       sql("""
           SELECT t.day, t.sessions, COUNT(*) AS orders, SUM(o.amount) AS gmv, ROUND(AVG(o.amount), 0) AS aov,
                  ROUND(COUNT(*) * 100.0 / t.sessions, 2) AS conversion_rate
           FROM daily_traffic t JOIN orders o ON o.order_date = t.day AND o.status = 'completed'
           GROUP BY t.day, t.sessions ORDER BY t.day;
       """)),
     W("aov_per_session", "AOV divides GMV by sessions", "AOV chia GMV cho số phiên",
       sql("""
           WITH done AS (SELECT order_date, COUNT(*) AS orders, SUM(amount) AS gmv FROM orders WHERE status = 'completed' GROUP BY order_date)
           SELECT t.day, t.sessions, COALESCE(d.orders, 0) AS orders, COALESCE(d.gmv, 0) AS gmv,
                  ROUND(d.gmv::numeric / t.sessions, 0) AS aov, ROUND(COALESCE(d.orders, 0) * 100.0 / t.sessions, 2) AS conversion_rate
           FROM daily_traffic t LEFT JOIN done d ON d.order_date = t.day ORDER BY t.day;
       """))],
    ["Aggregate completed orders per day in a CTE.", "LEFT JOIN the traffic table to it so every day stays.",
     "COALESCE missing counts to 0; leave AOV NULL when there are no orders (dividing by NULL gives NULL).",
     "Multiply by 100.0 (not 100) so the division is not an integer division."],
    ["Gom đơn hoàn thành theo ngày trong một CTE.", "LEFT JOIN bảng traffic với CTE để giữ mọi ngày.",
     "COALESCE số đếm thiếu thành 0; để AOV là NULL khi không có đơn (chia cho NULL ra NULL).",
     "Nhân với 100.0 (không phải 100) để phép chia không thành chia số nguyên."],
    "Which days had the best conversion, and is a high GMV day driven by more orders or by a bigger basket?",
    "Ngày nào có conversion tốt nhất, và ngày GMV cao là nhờ nhiều đơn hơn hay giỏ hàng lớn hơn?",
    tags=["kpi", "gmv", "aov", "conversion-rate", "left-join"],
    sort_en="By `day` ascending.", sort_vi="Theo `day` tăng dần.",
)

FITBEE_EN = ("You are a Data Analyst at FitBee, a fictional fitness app sold as a monthly subscription. Finance tracks "
             "recurring revenue and churn every month.")
FITBEE_VI = ("Bạn là Data Analyst tại FitBee, một app thể dục giả lập bán theo gói thuê bao tháng. Phòng tài chính theo dõi "
             "doanh thu định kỳ và churn mỗi tháng.")


def _subs(rng, t):
    rows = []
    for i in range(1, ri(rng, 18, 26)):
        start = d("2025-11-01") + timedelta(days=ri(rng, 0, 150))
        price = pick(rng, [99000, 99000, 149000, 249000])
        end = None
        if rng.random() < 0.45:
            end = start + timedelta(days=ri(rng, 20, 120))
        rows.append((i, f"U{i:03d}", price, iso(start), iso(end) if end else None))
    rows.append((99, "U099", 149000, "2026-02-01", "2026-03-01"))  # cancels exactly on a month start
    months = [("2026-01-01",), ("2026-02-01",), ("2026-03-01",), ("2026-04-01",)]
    return {"subscriptions": rows, "months": months}


P843 = S(
    "843", "mrr-churn-arpu", "MRR, Churn Rate and ARPU", "MRR, churn rate và ARPU", "medium", FITBEE_EN, FITBEE_VI,
    {"subscriptions": [("sub_id", "INTEGER", "subscription id", "mã thuê bao"), ("user_id", "TEXT", "subscriber", "người thuê bao"),
                       ("monthly_price", "INTEGER", "price per month (VND)", "giá mỗi tháng (VND)"),
                       ("start_date", "DATE", "first active day", "ngày đầu tiên còn hiệu lực"),
                       ("end_date", "DATE", "cancellation date: the first day it is no longer active; NULL = still active",
                        "ngày hủy: ngày đầu tiên không còn hiệu lực; NULL = vẫn đang dùng")],
     "months": [("month_start", "DATE", "first day of a reporting month", "ngày đầu của tháng báo cáo")]},
    _subs,
    ["A subscription is **active on day x** when `start_date <= x` and (`end_date` is NULL or `end_date > x`).",
     "For every month in `months`: `active_subs` = subscriptions active on `month_start`; `mrr` = sum of their `monthly_price`.",
     "`churned` = subscriptions active on `month_start` whose `end_date` falls inside that month (before the next month start).",
     "`churn_rate` = churned / active_subs × 100 (2 decimals); `arpu` = mrr / active_subs (0 decimals)."],
    ["Một thuê bao **còn hiệu lực vào ngày x** khi `start_date <= x` và (`end_date` là NULL hoặc `end_date > x`).",
     "Với mỗi tháng trong `months`: `active_subs` = số thuê bao còn hiệu lực vào `month_start`; `mrr` = tổng `monthly_price` của chúng.",
     "`churned` = số thuê bao còn hiệu lực vào `month_start` có `end_date` nằm trong tháng đó (trước ngày đầu tháng sau).",
     "`churn_rate` = churned / active_subs × 100 (2 chữ số); `arpu` = mrr / active_subs (0 chữ số)."],
    [("month_start", "month", "tháng"), ("active_subs", "subscriptions active at the start", "thuê bao còn hiệu lực đầu tháng"),
     ("mrr", "monthly recurring revenue", "doanh thu định kỳ tháng"), ("churned", "subscriptions cancelled during the month", "thuê bao hủy trong tháng"),
     ("churn_rate", "% of starting subscriptions that churned", "% thuê bao đầu tháng bị hủy"), ("arpu", "average revenue per active subscription", "doanh thu trung bình mỗi thuê bao")],
    sql("""
        SELECT
            m.month_start,
            COUNT(s.sub_id) AS active_subs,
            COALESCE(SUM(s.monthly_price), 0) AS mrr,
            COUNT(*) FILTER (WHERE s.end_date < m.month_start + INTERVAL '1 month') AS churned,
            ROUND(COUNT(*) FILTER (WHERE s.end_date < m.month_start + INTERVAL '1 month') * 100.0 / NULLIF(COUNT(s.sub_id), 0), 2) AS churn_rate,
            ROUND(SUM(s.monthly_price)::numeric / NULLIF(COUNT(s.sub_id), 0), 0) AS arpu
        FROM months m
        LEFT JOIN subscriptions s
               ON s.start_date <= m.month_start
              AND (s.end_date IS NULL OR s.end_date > m.month_start)
        GROUP BY m.month_start
        ORDER BY m.month_start;
    """),
    [W("drops_null_end", "`end_date > month_start` without `IS NULL`: still-active subscriptions disappear",
       "`end_date > month_start` thiếu `IS NULL`: thuê bao còn đang dùng bị mất",
       sql("""
           SELECT m.month_start, COUNT(s.sub_id) AS active_subs, COALESCE(SUM(s.monthly_price), 0) AS mrr,
                  COUNT(*) FILTER (WHERE s.end_date < m.month_start + INTERVAL '1 month') AS churned,
                  ROUND(COUNT(*) FILTER (WHERE s.end_date < m.month_start + INTERVAL '1 month') * 100.0 / NULLIF(COUNT(s.sub_id), 0), 2) AS churn_rate,
                  ROUND(SUM(s.monthly_price)::numeric / NULLIF(COUNT(s.sub_id), 0), 0) AS arpu
           FROM months m LEFT JOIN subscriptions s ON s.start_date <= m.month_start AND s.end_date > m.month_start
           GROUP BY m.month_start ORDER BY m.month_start;
       """)),
     W("end_inclusive", "treats the end date as still active (`end_date >= month_start`)", "coi ngày hủy vẫn còn hiệu lực (`end_date >= month_start`)",
       sql("""
           SELECT m.month_start, COUNT(s.sub_id) AS active_subs, COALESCE(SUM(s.monthly_price), 0) AS mrr,
                  COUNT(*) FILTER (WHERE s.end_date < m.month_start + INTERVAL '1 month') AS churned,
                  ROUND(COUNT(*) FILTER (WHERE s.end_date < m.month_start + INTERVAL '1 month') * 100.0 / NULLIF(COUNT(s.sub_id), 0), 2) AS churn_rate,
                  ROUND(SUM(s.monthly_price)::numeric / NULLIF(COUNT(s.sub_id), 0), 0) AS arpu
           FROM months m LEFT JOIN subscriptions s ON s.start_date <= m.month_start AND (s.end_date IS NULL OR s.end_date >= m.month_start)
           GROUP BY m.month_start ORDER BY m.month_start;
       """)),
     W("new_in_denominator", "churn denominator also counts subscriptions that start during the month",
       "mẫu số churn tính cả thuê bao bắt đầu trong tháng",
       sql("""
           WITH base AS (
               SELECT m.month_start, COUNT(s.sub_id) AS active_subs, COALESCE(SUM(s.monthly_price), 0) AS mrr,
                      COUNT(*) FILTER (WHERE s.end_date < m.month_start + INTERVAL '1 month') AS churned
               FROM months m LEFT JOIN subscriptions s ON s.start_date <= m.month_start AND (s.end_date IS NULL OR s.end_date > m.month_start)
               GROUP BY m.month_start),
           newbies AS (
               SELECT m.month_start, COUNT(s.sub_id) AS n FROM months m LEFT JOIN subscriptions s
                 ON s.start_date > m.month_start AND s.start_date < m.month_start + INTERVAL '1 month' GROUP BY m.month_start)
           SELECT b.month_start, b.active_subs, b.mrr, b.churned, ROUND(b.churned * 100.0 / NULLIF(b.active_subs + n.n, 0), 2) AS churn_rate,
                  ROUND(b.mrr::numeric / NULLIF(b.active_subs, 0), 0) AS arpu
           FROM base b JOIN newbies n USING (month_start) ORDER BY b.month_start;
       """))],
    ["Join every month to the subscriptions active on its first day (LEFT JOIN with a date-range condition).",
     "`end_date IS NULL OR end_date > month_start` keeps still-active subscriptions.",
     "Count churn with `COUNT(*) FILTER (WHERE end_date < month_start + INTERVAL '1 month')`.",
     "Divide with NULLIF(…, 0) to avoid division by zero."],
    ["Ghép mỗi tháng với các thuê bao còn hiệu lực vào ngày đầu tháng (LEFT JOIN với điều kiện khoảng ngày).",
     "`end_date IS NULL OR end_date > month_start` giữ lại thuê bao vẫn đang dùng.",
     "Đếm churn bằng `COUNT(*) FILTER (WHERE end_date < month_start + INTERVAL '1 month')`.",
     "Chia với NULLIF(…, 0) để tránh chia cho 0."],
    "Is MRR growing because of more subscribers or higher prices? Is churn rising month after month?",
    "MRR tăng là nhờ thêm thuê bao hay giá cao hơn? Churn có tăng dần qua các tháng không?",
    tags=["kpi", "mrr", "churn", "subscription"],
    sort_en="By `month_start` ascending.", sort_vi="Theo `month_start` tăng dần.",
)

ADSPARK_EN = ("You are a Data Analyst at AdSpark, a fictional performance-marketing agency. The client wants to know which "
              "channel delivers the cheapest conversions and the best return on ad spend.")
ADSPARK_VI = ("Bạn là Data Analyst tại AdSpark, một agency performance marketing giả lập. Khách hàng muốn biết kênh nào mang lại "
              "conversion rẻ nhất và lợi nhuận trên chi phí quảng cáo tốt nhất.")


def _ads(rng, t):
    rows = []
    for ch in ["Facebook", "Google", "TikTok", "Zalo"][: ri(rng, 3, 4)]:
        for i in range(ri(rng, 3, 5)):
            imp = ri(rng, 2, 60) * 1000 if i else ri(rng, 200, 400) * 1000
            clicks = max(1, int(imp * rng.uniform(0.005, 0.04)))
            conv = int(clicks * rng.uniform(0, 0.08))
            if ch == "Zalo":
                conv = 0
            spend = ri(rng, 5, 60) * 100000
            rows.append((iso(d("2026-04-01") + timedelta(days=i)), ch, imp, clicks, spend, conv, conv * ri(rng, 15, 60) * 10000))
    return {"ad_daily": rows}


P844 = S(
    "844", "ctr-cpa-roas-by-channel", "CTR, CPA and ROAS by Channel", "CTR, CPA và ROAS theo kênh", "medium", ADSPARK_EN, ADSPARK_VI,
    {"ad_daily": [("day", "DATE", "day", "ngày"), ("channel", "TEXT", "ad channel", "kênh quảng cáo"),
                  ("impressions", "INTEGER", "ad impressions", "lượt hiển thị"), ("clicks", "INTEGER", "clicks", "lượt click"),
                  ("spend", "INTEGER", "ad spend (VND)", "chi phí quảng cáo (VND)"), ("conversions", "INTEGER", "purchases attributed", "số đơn được ghi nhận"),
                  ("revenue", "INTEGER", "revenue of those purchases (VND)", "doanh thu từ các đơn đó (VND)")]},
    _ads,
    ["One row per channel over the whole period.", "`ctr` = clicks / impressions × 100, 2 decimals, computed on the **totals** (not an average of daily CTRs).",
     "`cpa` = spend / conversions, 0 decimals; NULL for a channel without conversions.", "`roas` = revenue / spend, 2 decimals."],
    ["Mỗi kênh một dòng trên toàn bộ giai đoạn.", "`ctr` = clicks / impressions × 100, 2 chữ số, tính trên **tổng** (không lấy trung bình CTR từng ngày).",
     "`cpa` = spend / conversions, 0 chữ số; NULL nếu kênh không có conversion.", "`roas` = revenue / spend, 2 chữ số."],
    [("channel", "channel", "kênh"), ("spend", "total spend", "tổng chi phí"), ("ctr", "click-through rate (%)", "tỷ lệ click (%)"),
     ("cpa", "cost per acquisition", "chi phí mỗi conversion"), ("roas", "revenue per đồng spent", "doanh thu trên mỗi đồng chi phí")],
    sql("""
        SELECT
            channel,
            SUM(spend) AS spend,
            ROUND(SUM(clicks) * 100.0 / SUM(impressions), 2) AS ctr,
            ROUND(SUM(spend)::numeric / NULLIF(SUM(conversions), 0), 0) AS cpa,
            ROUND(SUM(revenue)::numeric / SUM(spend), 2) AS roas
        FROM ad_daily
        GROUP BY channel
        ORDER BY roas DESC, channel;
    """),
    [W("avg_of_ratios", "averages the daily CTRs instead of dividing the totals", "lấy trung bình CTR từng ngày thay vì chia trên tổng",
       sql("""
           SELECT channel, SUM(spend) AS spend, ROUND(AVG(clicks * 100.0 / impressions), 2) AS ctr,
                  ROUND(SUM(spend)::numeric / NULLIF(SUM(conversions), 0), 0) AS cpa, ROUND(SUM(revenue)::numeric / SUM(spend), 2) AS roas
           FROM ad_daily GROUP BY channel ORDER BY roas DESC, channel;
       """)),
     W("cost_per_click", "CPA divides spend by clicks (that is CPC)", "CPA chia chi phí cho số click (đó là CPC)",
       sql("""
           SELECT channel, SUM(spend) AS spend, ROUND(SUM(clicks) * 100.0 / SUM(impressions), 2) AS ctr,
                  ROUND(SUM(spend)::numeric / NULLIF(SUM(clicks), 0), 0) AS cpa, ROUND(SUM(revenue)::numeric / SUM(spend), 2) AS roas
           FROM ad_daily GROUP BY channel ORDER BY roas DESC, channel;
       """))],
    ["GROUP BY channel.", "Build every ratio from SUMs: ratio of totals, not average of ratios.", "NULLIF(SUM(conversions), 0) turns a zero denominator into NULL."],
    ["GROUP BY channel.", "Mọi tỷ lệ đều tính từ SUM: tỷ lệ của tổng, không phải trung bình các tỷ lệ.", "NULLIF(SUM(conversions), 0) biến mẫu số 0 thành NULL."],
    "Which channel would you move budget to, and is a high CTR a guarantee of a good ROAS?",
    "Bạn sẽ chuyển ngân sách sang kênh nào, và CTR cao có đảm bảo ROAS tốt không?",
    tags=["kpi", "marketing", "ctr", "cpa", "roas"],
    sort_en="By `roas` descending, then `channel` A→Z.", sort_vi="Theo `roas` giảm dần, rồi `channel` A→Z.",
)


def _ltv(rng, t):
    chans = ["Facebook", "Google", "Referral", "TikTok"]
    customers, orders, k = [], [], 1
    for i in range(1, ri(rng, 20, 30)):
        ch = pick(rng, chans)
        customers.append((i, ch, iso(d("2025-10-01") + timedelta(days=ri(rng, 0, 60)))))
        for _ in range(pick(rng, [0, 0, 1, 1, 2, 3, 5])):
            orders.append((k, i, ri(rng, 10, 90) * 10000, pick(rng, ["paid", "paid", "paid", "refunded"])))
            k += 1
    spend = [(ch, ri(rng, 2, 30) * 100000) for ch in chans]
    return {"customers": customers, "orders": orders, "acquisition_spend": spend}


P845 = S(
    "845", "ltv-to-cac-by-channel", "LTV / CAC by Channel", "LTV / CAC theo kênh", "hard", ADSPARK_EN, ADSPARK_VI,
    {"customers": [("customer_id", "INTEGER", "customer", "khách hàng"), ("channel", "TEXT", "acquisition channel", "kênh thu hút"),
                   ("signup_date", "DATE", "sign-up day", "ngày đăng ký")],
     "orders": [("order_id", "INTEGER", "order", "đơn"), ("customer_id", "INTEGER", "customer", "khách hàng"), ("amount", "INTEGER", "order value (VND)", "giá trị đơn (VND)"),
                ("status", "TEXT", "'paid' or 'refunded'", "'paid' hoặc 'refunded'")],
     "acquisition_spend": [("channel", "TEXT", "channel", "kênh"), ("spend", "INTEGER", "total acquisition spend (VND)", "tổng chi phí thu hút (VND)")]},
    _ltv,
    ["`customers` = customers acquired by the channel; `cac` = spend / customers (0 decimals).",
     "`ltv` = paid revenue of the channel's customers / customers (0 decimals): customers without any paid order count with 0.",
     "`ltv_cac` = ltv / cac (2 decimals, computed from the unrounded values); `decision` = 'invest' when ltv_cac >= 3, else 'review'.",
     "Only channels that acquired at least one customer."],
    ["`customers` = số khách kênh thu hút được; `cac` = spend / customers (0 chữ số).",
     "`ltv` = doanh thu paid của khách thuộc kênh / customers (0 chữ số): khách không có đơn paid nào vẫn được tính với giá trị 0.",
     "`ltv_cac` = ltv / cac (2 chữ số, tính từ giá trị chưa làm tròn); `decision` = 'invest' khi ltv_cac >= 3, ngược lại 'review'.",
     "Chỉ các kênh có ít nhất một khách."],
    [("channel", "channel", "kênh"), ("customers", "customers acquired", "số khách thu hút"), ("cac", "acquisition cost per customer", "chi phí thu hút mỗi khách"),
     ("ltv", "paid revenue per customer", "doanh thu paid mỗi khách"), ("ltv_cac", "LTV / CAC", "LTV / CAC"), ("decision", "'invest' or 'review'", "'invest' hoặc 'review'")],
    sql("""
        WITH rev AS (
            SELECT c.channel, c.customer_id, COALESCE(SUM(o.amount) FILTER (WHERE o.status = 'paid'), 0) AS revenue
            FROM customers c
            LEFT JOIN orders o ON o.customer_id = c.customer_id
            GROUP BY c.channel, c.customer_id
        ),
        per_channel AS (
            SELECT r.channel, COUNT(*) AS customers, SUM(r.revenue)::numeric / COUNT(*) AS ltv, s.spend::numeric / COUNT(*) AS cac
            FROM rev r
            JOIN acquisition_spend s ON s.channel = r.channel
            GROUP BY r.channel, s.spend
        )
        SELECT channel, customers, ROUND(cac, 0) AS cac, ROUND(ltv, 0) AS ltv, ROUND(ltv / cac, 2) AS ltv_cac,
               CASE WHEN ltv / cac >= 3 THEN 'invest' ELSE 'review' END AS decision
        FROM per_channel
        ORDER BY ltv_cac DESC, channel;
    """),
    [W("buyers_only", "LTV averaged over buyers only (customers without paid orders dropped)", "LTV chỉ tính trung bình trên khách có mua (bỏ khách không có đơn paid)",
       sql("""
           WITH rev AS (SELECT c.channel, c.customer_id, SUM(o.amount) AS revenue FROM customers c JOIN orders o ON o.customer_id = c.customer_id AND o.status = 'paid'
                        GROUP BY c.channel, c.customer_id),
                n AS (SELECT channel, COUNT(*) AS customers FROM customers GROUP BY channel),
                pc AS (SELECT n.channel, n.customers, s.spend::numeric / n.customers AS cac, (SELECT AVG(revenue) FROM rev WHERE rev.channel = n.channel) AS ltv
                       FROM n JOIN acquisition_spend s ON s.channel = n.channel)
           SELECT channel, customers, ROUND(cac, 0) AS cac, ROUND(ltv, 0) AS ltv, ROUND(ltv / cac, 2) AS ltv_cac,
                  CASE WHEN ltv / cac >= 3 THEN 'invest' ELSE 'review' END AS decision
           FROM pc ORDER BY ltv_cac DESC NULLS LAST, channel;
       """)),
     W("includes_refunds", "counts refunded orders as revenue", "tính cả đơn bị hoàn tiền vào doanh thu",
       sql("""
           WITH rev AS (SELECT c.channel, c.customer_id, COALESCE(SUM(o.amount), 0) AS revenue FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id
                        GROUP BY c.channel, c.customer_id),
                pc AS (SELECT r.channel, COUNT(*) AS customers, SUM(r.revenue)::numeric / COUNT(*) AS ltv, s.spend::numeric / COUNT(*) AS cac
                       FROM rev r JOIN acquisition_spend s ON s.channel = r.channel GROUP BY r.channel, s.spend)
           SELECT channel, customers, ROUND(cac, 0) AS cac, ROUND(ltv, 0) AS ltv, ROUND(ltv / cac, 2) AS ltv_cac,
                  CASE WHEN ltv / cac >= 3 THEN 'invest' ELSE 'review' END AS decision
           FROM pc ORDER BY ltv_cac DESC, channel;
       """))],
    ["Revenue per customer first (LEFT JOIN so non-buyers get 0, FILTER keeps only paid orders).",
     "Then per channel: number of customers, LTV and CAC, joining the spend table.",
     "Compare the unrounded LTV / CAC with 3 in a CASE."],
    ["Tính doanh thu từng khách trước (LEFT JOIN để khách chưa mua có 0, FILTER chỉ giữ đơn paid).",
     "Rồi theo kênh: số khách, LTV và CAC, ghép với bảng chi phí.",
     "So sánh LTV / CAC chưa làm tròn với 3 trong CASE."],
    "A channel with a cheap CAC is not automatically the best: what does LTV / CAC add to the decision?",
    "Kênh có CAC rẻ chưa chắc là tốt nhất: LTV / CAC bổ sung gì cho quyết định?",
    tags=["kpi", "ltv", "cac", "unit-economics"],
    sort_en="By `ltv_cac` descending, then `channel` A→Z.", sort_vi="Theo `ltv_cac` giảm dần, rồi `channel` A→Z.",
)

# ============================================================ T5: metric definitions

MOCHI_EN = ("You are a Data Analyst at Mochi Learn, a fictional language-learning app. Two teams report different numbers for "
            "\"the same\" metric; your job is to compute both definitions side by side.")
MOCHI_VI = ("Bạn là Data Analyst tại Mochi Learn, một app học ngoại ngữ giả lập. Hai team báo cáo hai con số khác nhau cho "
            "\"cùng một\" chỉ số; nhiệm vụ của bạn là tính cả hai định nghĩa cạnh nhau.")


def _sessions(rng, t):
    rows, k = [], 1
    for day in range(ri(rng, 3, 4)):
        for u in range(1, ri(rng, 8, 12)):
            for _ in range(pick(rng, [1, 1, 2, 3, 4])):
                rows.append((k, f"U{u:02d}", iso(d("2026-05-04") + timedelta(days=day)), bool(rng.random() < 0.25)))
                k += 1
    return {"app_sessions": rows}


P852 = S(
    "852", "conversion-two-definitions", "Conversion Rate: per Session vs per User", "Conversion rate: theo phiên và theo người dùng", "medium", MOCHI_EN, MOCHI_VI,
    {"app_sessions": [("session_id", "INTEGER", "session", "phiên"), ("user_id", "TEXT", "user", "người dùng"), ("session_date", "DATE", "day", "ngày"),
                      ("purchased", "BOOLEAN", "a premium purchase happened in this session", "có mua gói premium trong phiên này")]},
    _sessions,
    ["Per day: `sessions`, `users` (distinct), `session_cr` = sessions with a purchase / sessions × 100.",
     "`user_cr` = users with at least one purchasing session that day / users that day × 100.", "Both rates rounded to 2 decimals."],
    ["Theo ngày: `sessions`, `users` (không trùng), `session_cr` = số phiên có mua / số phiên × 100.",
     "`user_cr` = số người dùng có ít nhất một phiên mua trong ngày / số người dùng trong ngày × 100.", "Cả hai tỷ lệ làm tròn 2 chữ số."],
    [("session_date", "day", "ngày"), ("sessions", "sessions", "số phiên"), ("users", "distinct users", "số người dùng"),
     ("session_cr", "conversion per session (%)", "conversion theo phiên (%)"), ("user_cr", "conversion per user (%)", "conversion theo người dùng (%)")],
    sql("""
        SELECT
            session_date,
            COUNT(*) AS sessions,
            COUNT(DISTINCT user_id) AS users,
            ROUND(COUNT(*) FILTER (WHERE purchased) * 100.0 / COUNT(*), 2) AS session_cr,
            ROUND(COUNT(DISTINCT user_id) FILTER (WHERE purchased) * 100.0 / COUNT(DISTINCT user_id), 2) AS user_cr
        FROM app_sessions
        GROUP BY session_date
        ORDER BY session_date;
    """),
    [W("not_distinct", "user_cr counts purchasing sessions, not distinct buyers", "user_cr đếm số phiên mua, không phải số người mua",
       sql("""
           SELECT session_date, COUNT(*) AS sessions, COUNT(DISTINCT user_id) AS users,
                  ROUND(COUNT(*) FILTER (WHERE purchased) * 100.0 / COUNT(*), 2) AS session_cr,
                  ROUND(COUNT(*) FILTER (WHERE purchased) * 100.0 / COUNT(DISTINCT user_id), 2) AS user_cr
           FROM app_sessions GROUP BY session_date ORDER BY session_date;
       """)),
     W("user_denominator_sessions", "user_cr divides buyers by sessions", "user_cr chia số người mua cho số phiên",
       sql("""
           SELECT session_date, COUNT(*) AS sessions, COUNT(DISTINCT user_id) AS users,
                  ROUND(COUNT(*) FILTER (WHERE purchased) * 100.0 / COUNT(*), 2) AS session_cr,
                  ROUND(COUNT(DISTINCT user_id) FILTER (WHERE purchased) * 100.0 / COUNT(*), 2) AS user_cr
           FROM app_sessions GROUP BY session_date ORDER BY session_date;
       """))],
    ["GROUP BY day.", "Numerator and denominator must use the same unit: sessions / sessions, distinct users / distinct users.",
     "`COUNT(DISTINCT user_id) FILTER (WHERE purchased)` counts distinct buyers."],
    ["GROUP BY theo ngày.", "Tử số và mẫu số phải cùng đơn vị: phiên / phiên, người dùng / người dùng.",
     "`COUNT(DISTINCT user_id) FILTER (WHERE purchased)` đếm số người mua không trùng."],
    "Why is user conversion always higher than session conversion here, and which one belongs in the growth dashboard?",
    "Vì sao conversion theo người dùng luôn cao hơn theo phiên ở đây, và chỉ số nào nên đặt trên dashboard tăng trưởng?",
    tags=["kpi", "metric-definition", "conversion-rate"],
    sort_en="By `session_date` ascending.", sort_vi="Theo `session_date` tăng dần.",
)


def _ret(rng, t):
    users, act = [], []
    for u in range(1, ri(rng, 14, 22)):
        inst = d("2026-02-02") + timedelta(days=ri(rng, 0, 2))
        users.append((f"U{u:02d}", iso(inst)))
        act.append((f"U{u:02d}", iso(inst)))  # active on install day
        for _ in range(ri(rng, 0, 4)):
            act.append((f"U{u:02d}", iso(inst + timedelta(days=pick(rng, [1, 2, 3, 5, 6, 7, 7, 8, 10, 14])))))
    return {"installs": users, "activity": sorted(set(act))}


P853 = S(
    "853", "d7-retention-two-definitions", "D7 Retention: Exact Day vs Within 7 Days", "Retention D7: đúng ngày và trong vòng 7 ngày", "medium", MOCHI_EN, MOCHI_VI,
    {"installs": [("user_id", "TEXT", "user", "người dùng"), ("install_date", "DATE", "install day (day 0)", "ngày cài đặt (ngày 0)")],
     "activity": [("user_id", "TEXT", "user", "người dùng"), ("active_date", "DATE", "a day the user opened the app (one row per user and day)", "ngày người dùng mở app (mỗi người mỗi ngày một dòng)")]},
    _ret,
    ["Per install day: `installs` = users who installed that day.",
     "`d7_exact` = % of them active exactly on day 7 (`active_date = install_date + 7`).",
     "`d7_within` = % of them active on at least one day from day 1 to day 7 (day 0 does not count).", "Rates rounded to 2 decimals."],
    ["Theo ngày cài: `installs` = số người cài trong ngày đó.",
     "`d7_exact` = % trong số đó hoạt động đúng ngày thứ 7 (`active_date = install_date + 7`).",
     "`d7_within` = % hoạt động ít nhất một ngày từ ngày 1 đến ngày 7 (không tính ngày 0).", "Tỷ lệ làm tròn 2 chữ số."],
    [("install_date", "install day", "ngày cài"), ("installs", "users installed", "số người cài"),
     ("d7_exact", "% active on day 7", "% hoạt động đúng ngày 7"), ("d7_within", "% active on days 1-7", "% hoạt động trong ngày 1-7")],
    sql("""
        WITH flags AS (
            SELECT
                i.user_id,
                i.install_date,
                BOOL_OR(a.active_date = i.install_date + 7) AS exact7,
                BOOL_OR(a.active_date BETWEEN i.install_date + 1 AND i.install_date + 7) AS within7
            FROM installs i
            LEFT JOIN activity a ON a.user_id = i.user_id
            GROUP BY i.user_id, i.install_date
        )
        SELECT
            install_date,
            COUNT(*) AS installs,
            ROUND(COUNT(*) FILTER (WHERE exact7) * 100.0 / COUNT(*), 2) AS d7_exact,
            ROUND(COUNT(*) FILTER (WHERE within7) * 100.0 / COUNT(*), 2) AS d7_within
        FROM flags
        GROUP BY install_date
        ORDER BY install_date;
    """),
    [W("day0_counts", "`within` starts at day 0, so everyone is retained", "`within` tính từ ngày 0 nên ai cũng được tính là quay lại",
       sql("""
           WITH f AS (SELECT i.user_id, i.install_date, BOOL_OR(a.active_date = i.install_date + 7) AS exact7,
                             BOOL_OR(a.active_date BETWEEN i.install_date AND i.install_date + 7) AS within7
                      FROM installs i LEFT JOIN activity a ON a.user_id = i.user_id GROUP BY i.user_id, i.install_date)
           SELECT install_date, COUNT(*) AS installs, ROUND(COUNT(*) FILTER (WHERE exact7) * 100.0 / COUNT(*), 2) AS d7_exact,
                  ROUND(COUNT(*) FILTER (WHERE within7) * 100.0 / COUNT(*), 2) AS d7_within
           FROM f GROUP BY install_date ORDER BY install_date;
       """)),
     W("exact_on_or_after", "`exact` uses day 7 or later", "`exact` dùng ngày 7 trở về sau",
       sql("""
           WITH f AS (SELECT i.user_id, i.install_date, BOOL_OR(a.active_date >= i.install_date + 7) AS exact7,
                             BOOL_OR(a.active_date BETWEEN i.install_date + 1 AND i.install_date + 7) AS within7
                      FROM installs i LEFT JOIN activity a ON a.user_id = i.user_id GROUP BY i.user_id, i.install_date)
           SELECT install_date, COUNT(*) AS installs, ROUND(COUNT(*) FILTER (WHERE exact7) * 100.0 / COUNT(*), 2) AS d7_exact,
                  ROUND(COUNT(*) FILTER (WHERE within7) * 100.0 / COUNT(*), 2) AS d7_within
           FROM f GROUP BY install_date ORDER BY install_date;
       """))],
    ["One row per user with two boolean flags (BOOL_OR over the user's activity).", "`date + 7` adds days to a DATE in PostgreSQL.",
     "Then aggregate the flags per install day."],
    ["Mỗi người dùng một dòng với hai cờ boolean (BOOL_OR trên hoạt động của người đó).", "`date + 7` cộng ngày vào DATE trong PostgreSQL.",
     "Rồi tổng hợp các cờ theo ngày cài."],
    "The two definitions can differ by a factor of 2 or more: which one would you put in an OKR, and how would you label it?",
    "Hai định nghĩa có thể chênh nhau gấp đôi trở lên: bạn sẽ đưa định nghĩa nào vào OKR, và ghi chú nó thế nào?",
    tags=["kpi", "metric-definition", "retention"],
    sort_en="By `install_date` ascending.", sort_vi="Theo `install_date` tăng dần.",
)

ZIPPAY_EN = ("You are a Data Analyst at ZipPay, a fictional e-wallet. The payments team reports the success rate of each merchant "
             "integration every day.")
ZIPPAY_VI = ("Bạn là Data Analyst tại ZipPay, một ví điện tử giả lập. Đội thanh toán báo cáo tỷ lệ thành công của từng merchant "
             "tích hợp mỗi ngày.")


def _payments(rng, t):
    rows, k = [], 1
    for r in range(1, ri(rng, 22, 32)):
        merchant = pick(rng, ["CoffeeKing", "BookHub", "GoRide"])
        test = rng.random() < 0.12
        attempts = pick(rng, [1, 1, 1, 2, 3])
        for a in range(attempts):
            last = a == attempts - 1
            status = ("success" if rng.random() < 0.7 else "failed") if last else "failed"
            rows.append((k, f"REQ{r:03d}", merchant, status, test))
            k += 1
    return {"payment_attempts": rows}


P854 = S(
    "854", "clean-success-rate", "Success Rate without Test and Retry Noise", "Success rate loại bỏ giao dịch test và thử lại", "medium", ZIPPAY_EN, ZIPPAY_VI,
    {"payment_attempts": [("attempt_id", "INTEGER", "attempt id", "mã lần thử"), ("request_id", "TEXT", "payment request; a retry reuses the same id", "yêu cầu thanh toán; lần thử lại dùng cùng mã"),
                          ("merchant", "TEXT", "merchant", "merchant"), ("status", "TEXT", "'success' or 'failed'", "'success' hoặc 'failed'"),
                          ("is_test", "BOOLEAN", "internal test transaction", "giao dịch test nội bộ")]},
    _payments,
    ["Exclude test transactions.", "Count **payment requests**, not attempts: a request is successful if any of its attempts succeeded.",
     "Per merchant: `requests`, `successful`, `success_rate` = successful / requests × 100 (2 decimals)."],
    ["Loại giao dịch test.", "Đếm **yêu cầu thanh toán**, không phải lần thử: một yêu cầu thành công nếu có ít nhất một lần thử thành công.",
     "Theo merchant: `requests`, `successful`, `success_rate` = successful / requests × 100 (2 chữ số)."],
    [("merchant", "merchant", "merchant"), ("requests", "payment requests", "số yêu cầu thanh toán"), ("successful", "successful requests", "số yêu cầu thành công"),
     ("success_rate", "% successful", "% thành công")],
    sql("""
        WITH req AS (
            SELECT merchant, request_id, BOOL_OR(status = 'success') AS ok
            FROM payment_attempts
            WHERE NOT is_test
            GROUP BY merchant, request_id
        )
        SELECT merchant, COUNT(*) AS requests, COUNT(*) FILTER (WHERE ok) AS successful,
               ROUND(COUNT(*) FILTER (WHERE ok) * 100.0 / COUNT(*), 2) AS success_rate
        FROM req
        GROUP BY merchant
        ORDER BY merchant;
    """),
    [W("attempts", "counts attempts: every retry adds a failure", "đếm lần thử: mỗi lần thử lại cộng thêm một lần thất bại",
       sql("""
           SELECT merchant, COUNT(*) AS requests, COUNT(*) FILTER (WHERE status = 'success') AS successful,
                  ROUND(COUNT(*) FILTER (WHERE status = 'success') * 100.0 / COUNT(*), 2) AS success_rate
           FROM payment_attempts WHERE NOT is_test GROUP BY merchant ORDER BY merchant;
       """)),
     W("keeps_tests", "keeps test transactions", "giữ lại giao dịch test",
       sql("""
           WITH req AS (SELECT merchant, request_id, BOOL_OR(status = 'success') AS ok FROM payment_attempts GROUP BY merchant, request_id)
           SELECT merchant, COUNT(*) AS requests, COUNT(*) FILTER (WHERE ok) AS successful,
                  ROUND(COUNT(*) FILTER (WHERE ok) * 100.0 / COUNT(*), 2) AS success_rate
           FROM req GROUP BY merchant ORDER BY merchant;
       """))],
    ["Filter tests out first.", "Collapse attempts to one row per request with BOOL_OR(status = 'success').", "Then compute the rate per merchant."],
    ["Lọc bỏ giao dịch test trước.", "Gộp các lần thử thành một dòng mỗi yêu cầu bằng BOOL_OR(status = 'success').", "Rồi tính tỷ lệ theo merchant."],
    "How much lower is the naive per-attempt rate, and which merchant looks worse than it really is?",
    "Tỷ lệ tính theo lần thử thấp hơn bao nhiêu, và merchant nào trông tệ hơn thực tế?",
    tags=["kpi", "metric-definition", "deduplication"],
    sort_en="By `merchant` A→Z.", sort_vi="Theo `merchant` A→Z.",
)

# ============================================================ T6: product & growth metrics


def _events(rng, t):
    rows = []
    for m in ["2026-03", "2026-04"]:
        days = 31 if m == "2026-03" else 30
        for u in range(1, ri(rng, 10, 16)):
            for _ in range(pick(rng, [0, 1, 2, 4, 8, 15])):
                day = ri(rng, 1, days)
                for _ in range(pick(rng, [1, 1, 2, 3])):  # several events on the same day
                    rows.append((f"U{u:02d}", f"{m}-{day:02d}", pick(rng, ["open", "lesson", "quiz"])))
    return {"events": rows}


P862 = S(
    "862", "dau-mau-stickiness", "DAU, MAU and Stickiness", "DAU, MAU và stickiness", "easy", MOCHI_EN, MOCHI_VI,
    {"events": [("user_id", "TEXT", "user", "người dùng"), ("event_date", "DATE", "day of the event", "ngày phát sinh sự kiện"),
                ("event_name", "TEXT", "event type (several events per user and day are possible)", "loại sự kiện (một người có thể có nhiều sự kiện trong ngày)")]},
    _events,
    ["Per calendar month (`DATE_TRUNC('month', event_date)::date`).", "`avg_dau` = average over the days **that have events** of the distinct users of each day (2 decimals).",
     "`mau` = distinct users in the month.", "`stickiness` = avg_dau / mau × 100 (2 decimals, from the unrounded avg_dau)."],
    ["Theo tháng (`DATE_TRUNC('month', event_date)::date`).", "`avg_dau` = trung bình trên các ngày **có sự kiện** của số người dùng không trùng mỗi ngày (2 chữ số).",
     "`mau` = số người dùng không trùng trong tháng.", "`stickiness` = avg_dau / mau × 100 (2 chữ số, từ avg_dau chưa làm tròn)."],
    [("month", "first day of the month", "ngày đầu tháng"), ("avg_dau", "average daily active users", "số người dùng hoạt động trung bình mỗi ngày"),
     ("mau", "monthly active users", "người dùng hoạt động trong tháng"), ("stickiness", "DAU / MAU (%)", "DAU / MAU (%)")],
    sql("""
        WITH daily AS (
            SELECT DATE_TRUNC('month', event_date)::date AS month, event_date, COUNT(DISTINCT user_id) AS dau
            FROM events
            GROUP BY 1, 2
        ),
        monthly AS (
            SELECT DATE_TRUNC('month', event_date)::date AS month, COUNT(DISTINCT user_id) AS mau
            FROM events
            GROUP BY 1
        )
        SELECT d.month, ROUND(AVG(d.dau), 2) AS avg_dau, m.mau, ROUND(AVG(d.dau) * 100 / m.mau, 2) AS stickiness
        FROM daily d
        JOIN monthly m USING (month)
        GROUP BY d.month, m.mau
        ORDER BY d.month;
    """),
    [W("counts_events", "DAU counts events, not distinct users", "DAU đếm sự kiện, không phải người dùng không trùng",
       sql("""
           WITH daily AS (SELECT DATE_TRUNC('month', event_date)::date AS month, event_date, COUNT(*) AS dau FROM events GROUP BY 1, 2),
                monthly AS (SELECT DATE_TRUNC('month', event_date)::date AS month, COUNT(DISTINCT user_id) AS mau FROM events GROUP BY 1)
           SELECT d.month, ROUND(AVG(d.dau), 2) AS avg_dau, m.mau, ROUND(AVG(d.dau) * 100 / m.mau, 2) AS stickiness
           FROM daily d JOIN monthly m USING (month) GROUP BY d.month, m.mau ORDER BY d.month;
       """)),
     W("mau_sum_of_dau", "MAU sums the daily users (a user active on 5 days counts 5 times)", "MAU cộng dồn người dùng từng ngày (người hoạt động 5 ngày bị tính 5 lần)",
       sql("""
           WITH daily AS (SELECT DATE_TRUNC('month', event_date)::date AS month, event_date, COUNT(DISTINCT user_id) AS dau FROM events GROUP BY 1, 2)
           SELECT month, ROUND(AVG(dau), 2) AS avg_dau, SUM(dau) AS mau, ROUND(AVG(dau) * 100 / SUM(dau), 2) AS stickiness
           FROM daily GROUP BY month ORDER BY month;
       """))],
    ["Daily distinct users in one CTE, monthly distinct users in another.", "Average the daily values per month and join the MAU."],
    ["Người dùng không trùng theo ngày ở một CTE, theo tháng ở CTE khác.", "Lấy trung bình giá trị ngày theo tháng và ghép với MAU."],
    "What does a stickiness of 20% mean in plain words? Did users come back more often in April?",
    "Stickiness 20% nghĩa là gì bằng lời thường? Người dùng có quay lại thường xuyên hơn trong tháng 4 không?",
    tags=["kpi", "dau", "mau", "stickiness"],
    sort_en="By `month` ascending.", sort_vi="Theo `month` tăng dần.",
)


def _cohorts(rng, t):
    users, act = [], set()
    for u in range(1, ri(rng, 18, 26)):
        signup = d("2026-01-05") + timedelta(days=ri(rng, 0, 55))
        users.append((f"U{u:02d}", iso(signup)))
        for off in [1, 7, 30]:
            if rng.random() < {1: 0.6, 7: 0.4, 30: 0.25}[off]:
                act.add((f"U{u:02d}", iso(signup + timedelta(days=off))))
        for _ in range(ri(rng, 0, 3)):
            act.add((f"U{u:02d}", iso(signup + timedelta(days=pick(rng, [2, 3, 8, 12, 25, 29, 31])))))
    return {"signups": users, "activity": sorted(act)}


P863 = S(
    "863", "cohort-retention-d1-d7-d30", "Retention D1 / D7 / D30 by Cohort", "Retention D1 / D7 / D30 theo cohort", "medium", MOCHI_EN, MOCHI_VI,
    {"signups": [("user_id", "TEXT", "user", "người dùng"), ("signup_date", "DATE", "sign-up day (day 0)", "ngày đăng ký (ngày 0)")],
     "activity": [("user_id", "TEXT", "user", "người dùng"), ("active_date", "DATE", "day the user was active (one row per user and day)", "ngày người dùng hoạt động (mỗi người mỗi ngày một dòng)")]},
    _cohorts,
    ["Cohort = sign-up month (`DATE_TRUNC('month', signup_date)::date`).", "`dN` = % of the cohort active **exactly** on day N after sign-up (N = 1, 7, 30), 2 decimals.",
     "Every cohort appears, even when nobody came back."],
    ["Cohort = tháng đăng ký (`DATE_TRUNC('month', signup_date)::date`).", "`dN` = % người trong cohort hoạt động **đúng** ngày thứ N sau đăng ký (N = 1, 7, 30), 2 chữ số.",
     "Mọi cohort đều xuất hiện, kể cả khi không ai quay lại."],
    [("cohort_month", "sign-up month", "tháng đăng ký"), ("users", "users in the cohort", "số người trong cohort"),
     ("d1", "% active on day 1", "% hoạt động ngày 1"), ("d7", "% active on day 7", "% hoạt động ngày 7"), ("d30", "% active on day 30", "% hoạt động ngày 30")],
    sql("""
        WITH f AS (
            SELECT s.user_id, DATE_TRUNC('month', s.signup_date)::date AS cohort_month,
                   BOOL_OR(a.active_date = s.signup_date + 1) AS r1,
                   BOOL_OR(a.active_date = s.signup_date + 7) AS r7,
                   BOOL_OR(a.active_date = s.signup_date + 30) AS r30
            FROM signups s
            LEFT JOIN activity a ON a.user_id = s.user_id
            GROUP BY s.user_id, s.signup_date
        )
        SELECT cohort_month, COUNT(*) AS users,
               ROUND(COUNT(*) FILTER (WHERE r1) * 100.0 / COUNT(*), 2) AS d1,
               ROUND(COUNT(*) FILTER (WHERE r7) * 100.0 / COUNT(*), 2) AS d7,
               ROUND(COUNT(*) FILTER (WHERE r30) * 100.0 / COUNT(*), 2) AS d30
        FROM f
        GROUP BY cohort_month
        ORDER BY cohort_month;
    """),
    [W("within_30", "d30 counts any activity within 30 days", "d30 tính mọi hoạt động trong vòng 30 ngày",
       sql("""
           WITH f AS (SELECT s.user_id, DATE_TRUNC('month', s.signup_date)::date AS cohort_month, BOOL_OR(a.active_date = s.signup_date + 1) AS r1,
                             BOOL_OR(a.active_date = s.signup_date + 7) AS r7, BOOL_OR(a.active_date BETWEEN s.signup_date + 1 AND s.signup_date + 30) AS r30
                      FROM signups s LEFT JOIN activity a ON a.user_id = s.user_id GROUP BY s.user_id, s.signup_date)
           SELECT cohort_month, COUNT(*) AS users, ROUND(COUNT(*) FILTER (WHERE r1) * 100.0 / COUNT(*), 2) AS d1,
                  ROUND(COUNT(*) FILTER (WHERE r7) * 100.0 / COUNT(*), 2) AS d7, ROUND(COUNT(*) FILTER (WHERE r30) * 100.0 / COUNT(*), 2) AS d30
           FROM f GROUP BY cohort_month ORDER BY cohort_month;
       """)),
     W("activity_month", "cohort by activity month instead of sign-up month", "cohort theo tháng hoạt động thay vì tháng đăng ký",
       sql("""
           WITH f AS (SELECT s.user_id, DATE_TRUNC('month', COALESCE(MIN(a.active_date), s.signup_date))::date AS cohort_month,
                             BOOL_OR(a.active_date = s.signup_date + 1) AS r1, BOOL_OR(a.active_date = s.signup_date + 7) AS r7,
                             BOOL_OR(a.active_date = s.signup_date + 30) AS r30
                      FROM signups s LEFT JOIN activity a ON a.user_id = s.user_id AND a.active_date > s.signup_date + 2 GROUP BY s.user_id, s.signup_date)
           SELECT cohort_month, COUNT(*) AS users, ROUND(COUNT(*) FILTER (WHERE r1) * 100.0 / COUNT(*), 2) AS d1,
                  ROUND(COUNT(*) FILTER (WHERE r7) * 100.0 / COUNT(*), 2) AS d7, ROUND(COUNT(*) FILTER (WHERE r30) * 100.0 / COUNT(*), 2) AS d30
           FROM f GROUP BY cohort_month ORDER BY cohort_month;
       """))],
    ["Flag each user for day 1, 7 and 30 with BOOL_OR.", "LEFT JOIN keeps users who never came back (their flags are NULL, not counted).",
     "Group by the sign-up month."],
    ["Gắn cờ day 1, 7 và 30 cho từng người bằng BOOL_OR.", "LEFT JOIN giữ người không bao giờ quay lại (cờ là NULL, không được đếm).",
     "Gom theo tháng đăng ký."],
    "Which cohort retained best, and does the latest cohort have enough days of data for D30?",
    "Cohort nào giữ chân tốt nhất, và cohort mới nhất đã đủ ngày dữ liệu để tính D30 chưa?",
    tags=["kpi", "retention", "cohort"],
    sort_en="By `cohort_month` ascending.", sort_vi="Theo `cohort_month` tăng dần.",
)


def _activation(rng, t):
    installs, ev = [], []
    for u in range(1, ri(rng, 20, 30)):
        ch = pick(rng, ["Organic", "Facebook Ads", "TikTok Ads", "Referral"])
        inst = d("2026-06-01") + timedelta(days=ri(rng, 0, 10))
        installs.append((f"U{u:02d}", ch, iso(inst)))
        if rng.random() < 0.6:
            for _ in range(pick(rng, [1, 1, 2])):
                ev.append((f"U{u:02d}", "first_lesson_completed", iso(inst + timedelta(days=pick(rng, [0, 1, 2, 3, 4, 6])))))
        if rng.random() < 0.5:
            ev.append((f"U{u:02d}", "profile_created", iso(inst)))
    return {"installs": installs, "events": ev}


P864 = S(
    "864", "activation-rate-by-channel", "Activation Rate by Install Channel", "Activation rate theo kênh cài đặt", "medium", MOCHI_EN, MOCHI_VI,
    {"installs": [("user_id", "TEXT", "user", "người dùng"), ("channel", "TEXT", "install channel", "kênh cài đặt"), ("install_date", "DATE", "install day", "ngày cài")],
     "events": [("user_id", "TEXT", "user", "người dùng"), ("event_name", "TEXT", "event", "sự kiện"), ("event_date", "DATE", "day", "ngày")]},
    _activation,
    ["A user is **activated** when they have a `first_lesson_completed` event within 3 days of installing (day 0 to day 3 included).",
     "Per channel: `installs`, `activated` (distinct users), `activation_rate` = activated / installs × 100 (2 decimals)."],
    ["Người dùng được coi là **activated** khi có sự kiện `first_lesson_completed` trong vòng 3 ngày sau khi cài (từ ngày 0 đến ngày 3, tính cả hai đầu).",
     "Theo kênh: `installs`, `activated` (người dùng không trùng), `activation_rate` = activated / installs × 100 (2 chữ số)."],
    [("channel", "install channel", "kênh cài đặt"), ("installs", "users installed", "số người cài"), ("activated", "users activated", "số người activated"),
     ("activation_rate", "% activated", "% activated")],
    sql("""
        SELECT
            i.channel,
            COUNT(DISTINCT i.user_id) AS installs,
            COUNT(DISTINCT e.user_id) AS activated,
            ROUND(COUNT(DISTINCT e.user_id) * 100.0 / COUNT(DISTINCT i.user_id), 2) AS activation_rate
        FROM installs i
        LEFT JOIN events e
               ON e.user_id = i.user_id
              AND e.event_name = 'first_lesson_completed'
              AND e.event_date BETWEEN i.install_date AND i.install_date + 3
        GROUP BY i.channel
        ORDER BY activation_rate DESC, i.channel;
    """),
    [W("no_window", "ignores the 3-day window", "bỏ qua cửa sổ 3 ngày",
       sql("""
           SELECT i.channel, COUNT(DISTINCT i.user_id) AS installs, COUNT(DISTINCT e.user_id) AS activated,
                  ROUND(COUNT(DISTINCT e.user_id) * 100.0 / COUNT(DISTINCT i.user_id), 2) AS activation_rate
           FROM installs i LEFT JOIN events e ON e.user_id = i.user_id AND e.event_name = 'first_lesson_completed'
           GROUP BY i.channel ORDER BY activation_rate DESC, i.channel;
       """)),
     W("counts_events", "counts events instead of users (a user with 2 lessons counts twice)", "đếm sự kiện thay vì người dùng (người có 2 bài học bị tính 2 lần)",
       sql("""
           SELECT i.channel, COUNT(DISTINCT i.user_id) AS installs, COUNT(e.user_id) AS activated,
                  ROUND(COUNT(e.user_id) * 100.0 / COUNT(DISTINCT i.user_id), 2) AS activation_rate
           FROM installs i LEFT JOIN events e ON e.user_id = i.user_id AND e.event_name = 'first_lesson_completed'
                AND e.event_date BETWEEN i.install_date AND i.install_date + 3
           GROUP BY i.channel ORDER BY activation_rate DESC, i.channel;
       """)),
     W("filter_in_where", "puts the event filter in WHERE: users without the event disappear from installs", "đặt điều kiện sự kiện ở WHERE: người không có sự kiện biến mất khỏi installs",
       sql("""
           SELECT i.channel, COUNT(DISTINCT i.user_id) AS installs, COUNT(DISTINCT e.user_id) AS activated,
                  ROUND(COUNT(DISTINCT e.user_id) * 100.0 / COUNT(DISTINCT i.user_id), 2) AS activation_rate
           FROM installs i LEFT JOIN events e ON e.user_id = i.user_id
           WHERE e.event_name = 'first_lesson_completed' AND e.event_date BETWEEN i.install_date AND i.install_date + 3
           GROUP BY i.channel ORDER BY activation_rate DESC, i.channel;
       """))],
    ["LEFT JOIN installs to the qualifying events, with every condition **in the ON clause**.", "COUNT(DISTINCT e.user_id) ignores the NULLs of non-activated users."],
    ["LEFT JOIN installs với các sự kiện hợp lệ, đặt mọi điều kiện **trong mệnh đề ON**.", "COUNT(DISTINCT e.user_id) bỏ qua NULL của người chưa activated."],
    "Paid channels bring many installs: do they also bring users who actually start learning?",
    "Kênh trả phí mang về nhiều lượt cài: chúng có mang về người dùng thực sự bắt đầu học không?",
    tags=["kpi", "activation", "left-join"],
    sort_en="By `activation_rate` descending, then `channel` A→Z.", sort_vi="Theo `activation_rate` giảm dần, rồi `channel` A→Z.",
)


def _mau_mix(rng, t):
    months = ["2026-01-01", "2026-02-01", "2026-03-01", "2026-04-01", "2026-05-01"]
    rows = set()
    for u in range(1, ri(rng, 20, 28)):
        first = ri(rng, 0, 3)
        for i in range(first, 5):
            if i == first or rng.random() < 0.55:
                rows.add((f"U{u:02d}", months[i]))
    return {"monthly_active": sorted(rows)}


P865 = S(
    "865", "mau-growth-accounting", "MAU = New + Retained + Resurrected", "MAU = mới + giữ chân + quay lại", "hard", MOCHI_EN, MOCHI_VI,
    {"monthly_active": [("user_id", "TEXT", "user", "người dùng"), ("month", "DATE", "first day of a month in which the user was active", "ngày đầu của tháng người dùng có hoạt động")]},
    _mau_mix,
    ["For every month except the first month of the data: `mau` = active users.",
     "`new_users` = active for the first time ever; `retained` = also active in the previous month; `resurrected` = active before, but not in the previous month.",
     "`churned` = active in the previous month but not this month.", "Check: mau = new_users + retained + resurrected."],
    ["Với mọi tháng trừ tháng đầu tiên của dữ liệu: `mau` = số người hoạt động.",
     "`new_users` = hoạt động lần đầu tiên; `retained` = cũng hoạt động ở tháng trước; `resurrected` = từng hoạt động, nhưng không hoạt động ở tháng trước.",
     "`churned` = hoạt động ở tháng trước nhưng không hoạt động tháng này.", "Kiểm tra: mau = new_users + retained + resurrected."],
    [("month", "month", "tháng"), ("mau", "monthly active users", "người dùng hoạt động"), ("new_users", "first-time users", "người dùng mới"),
     ("retained", "active last month too", "giữ chân từ tháng trước"), ("resurrected", "came back after a gap", "quay lại sau thời gian vắng"),
     ("churned", "active last month, not this month", "hoạt động tháng trước, tháng này thì không")],
    sql("""
        WITH a AS (
            SELECT user_id, month,
                   LAG(month) OVER (PARTITION BY user_id ORDER BY month) AS prev_active,
                   MIN(month) OVER (PARTITION BY user_id) AS first_month
            FROM monthly_active
        ),
        months AS (SELECT DISTINCT month FROM monthly_active),
        status AS (
            SELECT month,
                   COUNT(*) AS mau,
                   COUNT(*) FILTER (WHERE month = first_month) AS new_users,
                   COUNT(*) FILTER (WHERE prev_active = (month - INTERVAL '1 month')::date) AS retained,
                   COUNT(*) FILTER (WHERE month > first_month AND prev_active < (month - INTERVAL '1 month')::date) AS resurrected
            FROM a
            GROUP BY month
        ),
        churn AS (
            SELECT m.month, COUNT(p.user_id) AS churned
            FROM months m
            LEFT JOIN monthly_active p ON p.month = (m.month - INTERVAL '1 month')::date
            LEFT JOIN monthly_active c ON c.user_id = p.user_id AND c.month = m.month
            WHERE c.user_id IS NULL
            GROUP BY m.month
        )
        SELECT s.month, s.mau, s.new_users, s.retained, s.resurrected, COALESCE(c.churned, 0) AS churned
        FROM status s
        LEFT JOIN churn c USING (month)
        WHERE s.month > (SELECT MIN(month) FROM monthly_active)
        ORDER BY s.month;
    """),
    [W("resurrected_as_new", "users coming back after a gap are counted as new", "người quay lại sau thời gian vắng bị tính là người mới",
       sql("""
           WITH a AS (SELECT user_id, month, LAG(month) OVER (PARTITION BY user_id ORDER BY month) AS prev_active FROM monthly_active),
                months AS (SELECT DISTINCT month FROM monthly_active),
                s AS (SELECT month, COUNT(*) AS mau, COUNT(*) FILTER (WHERE prev_active IS NULL OR prev_active < (month - INTERVAL '1 month')::date) AS new_users,
                             COUNT(*) FILTER (WHERE prev_active = (month - INTERVAL '1 month')::date) AS retained, 0::bigint AS resurrected
                      FROM a GROUP BY month),
                ch AS (SELECT m.month, COUNT(p.user_id) AS churned FROM months m LEFT JOIN monthly_active p ON p.month = (m.month - INTERVAL '1 month')::date
                       LEFT JOIN monthly_active c ON c.user_id = p.user_id AND c.month = m.month WHERE c.user_id IS NULL GROUP BY m.month)
           SELECT s.month, s.mau, s.new_users, s.retained, s.resurrected, COALESCE(ch.churned, 0) AS churned
           FROM s LEFT JOIN ch USING (month) WHERE s.month > (SELECT MIN(month) FROM monthly_active) ORDER BY s.month;
       """)),
     W("retained_any_earlier", "retained = active in any earlier month (no resurrected users)", "retained = từng hoạt động ở bất kỳ tháng nào trước đó (không có resurrected)",
       sql("""
           WITH a AS (SELECT user_id, month, MIN(month) OVER (PARTITION BY user_id) AS first_month FROM monthly_active),
                months AS (SELECT DISTINCT month FROM monthly_active),
                s AS (SELECT month, COUNT(*) AS mau, COUNT(*) FILTER (WHERE month = first_month) AS new_users,
                             COUNT(*) FILTER (WHERE month > first_month) AS retained, 0::bigint AS resurrected FROM a GROUP BY month),
                ch AS (SELECT m.month, COUNT(p.user_id) AS churned FROM months m LEFT JOIN monthly_active p ON p.month = (m.month - INTERVAL '1 month')::date
                       LEFT JOIN monthly_active c ON c.user_id = p.user_id AND c.month = m.month WHERE c.user_id IS NULL GROUP BY m.month)
           SELECT s.month, s.mau, s.new_users, s.retained, s.resurrected, COALESCE(ch.churned, 0) AS churned
           FROM s LEFT JOIN ch USING (month) WHERE s.month > (SELECT MIN(month) FROM monthly_active) ORDER BY s.month;
       """))],
    ["For each user-month, LAG gives the previous active month and MIN(...) OVER the first month.",
     "Classify with FILTER: first month → new; previous active month = last calendar month → retained; otherwise → resurrected.",
     "Churned: last month's users with no row this month (anti-join with LEFT JOIN … IS NULL)."],
    ["Với mỗi cặp người dùng-tháng, LAG cho tháng hoạt động trước đó và MIN(...) OVER cho tháng đầu tiên.",
     "Phân loại bằng FILTER: tháng đầu → new; tháng hoạt động trước = tháng liền trước → retained; còn lại → resurrected.",
     "Churned: người dùng tháng trước không có dòng tháng này (anti-join bằng LEFT JOIN … IS NULL)."],
    "Is MAU growth coming from new users or from keeping existing ones? What happens to MAU if acquisition stops?",
    "MAU tăng nhờ người dùng mới hay nhờ giữ chân người cũ? MAU sẽ ra sao nếu ngừng thu hút người dùng mới?",
    tags=["kpi", "growth-accounting", "mau", "window-function"],
    sort_en="By `month` ascending.", sort_vi="Theo `month` tăng dần.",
)

# ============================================================ T7: KPI variance analysis

BEPNHA_EN = ("You are a Data Analyst at Bếp Nhà, a fictional grocery chain with stores in several regions. Management wants to "
             "understand why this month's numbers moved.")
BEPNHA_VI = ("Bạn là Data Analyst tại Bếp Nhà, một chuỗi siêu thị thực phẩm giả lập có cửa hàng ở nhiều vùng. Ban giám đốc muốn "
             "hiểu vì sao số liệu tháng này biến động.")


def _target(rng, t):
    regions = ["North", "Central", "South", "Mekong"][: ri(rng, 3, 4)]
    months = ["2026-04-01", "2026-05-01", "2026-06-01"]
    rev, tgt = [], []
    for r in regions:
        base = ri(rng, 30, 90) * 100_000_000
        for m in months:
            v = int(base * rng.uniform(0.8, 1.25))
            rev.append((m, r, v))
            tgt.append((m, r, int(base * rng.uniform(0.95, 1.15) // 1_000_000 * 1_000_000)))
    rng.shuffle(rev)
    return {"monthly_revenue": rev, "targets": tgt}


P871 = S(
    "871", "actual-vs-target-vs-last-month", "Actual vs Target vs Last Month", "Thực tế so với target và tháng trước", "easy", BEPNHA_EN, BEPNHA_VI,
    {"monthly_revenue": [("month", "DATE", "first day of the month", "ngày đầu tháng"), ("region", "TEXT", "region", "vùng"), ("revenue", "BIGINT", "revenue (VND)", "doanh thu (VND)")],
     "targets": [("month", "DATE", "first day of the month", "ngày đầu tháng"), ("region", "TEXT", "region", "vùng"), ("target", "BIGINT", "revenue target (VND)", "target doanh thu (VND)")]},
    _target,
    ["Report only the **latest month** in `monthly_revenue`, one row per region.",
     "`vs_target_pct` = (revenue - target) / target × 100; `vs_last_month_pct` = (revenue - last month's revenue of the same region) / that revenue × 100.",
     "Both 2 decimals."],
    ["Chỉ báo cáo **tháng gần nhất** trong `monthly_revenue`, mỗi vùng một dòng.",
     "`vs_target_pct` = (revenue - target) / target × 100; `vs_last_month_pct` = (revenue - doanh thu tháng trước của cùng vùng) / doanh thu đó × 100.",
     "Cả hai làm tròn 2 chữ số."],
    [("region", "region", "vùng"), ("revenue", "revenue of the latest month", "doanh thu tháng gần nhất"), ("target", "target", "target"),
     ("vs_target_pct", "% above (+) or below (-) target", "% vượt (+) hoặc hụt (-) target"), ("vs_last_month_pct", "% change vs last month", "% thay đổi so với tháng trước")],
    sql("""
        WITH r AS (
            SELECT month, region, revenue,
                   LAG(revenue) OVER (PARTITION BY region ORDER BY month) AS last_month
            FROM monthly_revenue
        )
        SELECT r.region, r.revenue, t.target,
               ROUND((r.revenue - t.target) * 100.0 / t.target, 2) AS vs_target_pct,
               ROUND((r.revenue - r.last_month) * 100.0 / r.last_month, 2) AS vs_last_month_pct
        FROM r
        JOIN targets t ON t.month = r.month AND t.region = r.region
        WHERE r.month = (SELECT MAX(month) FROM monthly_revenue)
        ORDER BY vs_target_pct DESC, r.region;
    """),
    [W("lag_no_partition", "LAG without PARTITION BY region compares with another region", "LAG thiếu PARTITION BY region nên so với vùng khác",
       sql("""
           WITH r AS (SELECT month, region, revenue, LAG(revenue) OVER (ORDER BY month, region) AS last_month FROM monthly_revenue)
           SELECT r.region, r.revenue, t.target, ROUND((r.revenue - t.target) * 100.0 / t.target, 2) AS vs_target_pct,
                  ROUND((r.revenue - r.last_month) * 100.0 / r.last_month, 2) AS vs_last_month_pct
           FROM r JOIN targets t ON t.month = r.month AND t.region = r.region WHERE r.month = (SELECT MAX(month) FROM monthly_revenue)
           ORDER BY vs_target_pct DESC, r.region;
       """)),
     W("divide_by_actual", "divides the gap by the revenue instead of the target", "chia chênh lệch cho doanh thu thay vì target",
       sql("""
           WITH r AS (SELECT month, region, revenue, LAG(revenue) OVER (PARTITION BY region ORDER BY month) AS last_month FROM monthly_revenue)
           SELECT r.region, r.revenue, t.target, ROUND((r.revenue - t.target) * 100.0 / r.revenue, 2) AS vs_target_pct,
                  ROUND((r.revenue - r.last_month) * 100.0 / r.last_month, 2) AS vs_last_month_pct
           FROM r JOIN targets t ON t.month = r.month AND t.region = r.region WHERE r.month = (SELECT MAX(month) FROM monthly_revenue)
           ORDER BY vs_target_pct DESC, r.region;
       """))],
    ["Compute last month's revenue with LAG partitioned by region **before** filtering to the latest month (WHERE runs before window functions).",
     "Join the targets on month and region.", "A variance in % always divides by the reference value (target, last month)."],
    ["Tính doanh thu tháng trước bằng LAG phân vùng theo region **trước khi** lọc tháng gần nhất (WHERE chạy trước window function).",
     "Ghép target theo tháng và vùng.", "Chênh lệch % luôn chia cho giá trị tham chiếu (target, tháng trước)."],
    "A region can beat its target and still shrink versus last month: which signal matters more for the regional manager?",
    "Một vùng có thể vượt target nhưng vẫn giảm so với tháng trước: tín hiệu nào quan trọng hơn với giám đốc vùng?",
    tags=["kpi", "variance", "lag"],
    sort_en="By `vs_target_pct` descending, then `region` A→Z.", sort_vi="Theo `vs_target_pct` giảm dần, rồi `region` A→Z.",
)


def _vol_rate(rng, t):
    rows, k = [], 1
    for m, n, mean in [("2026-04", ri(rng, 15, 25), ri(rng, 30, 50)), ("2026-05", ri(rng, 15, 25), ri(rng, 30, 50)), ("2026-06", ri(rng, 10, 30), ri(rng, 25, 55))]:
        for _ in range(n):
            rows.append((k, f"{m}-{ri(rng, 1, 28):02d}", int(max(5, rng.normal(mean, 10))) * 10000, pick(rng, ["completed"] * 6 + ["cancelled"])))
            k += 1
    return {"orders": rows}


P872 = S(
    "872", "volume-vs-aov-effect", "Revenue Change: Volume Effect vs AOV Effect", "Biến động doanh thu: do số đơn hay do AOV", "medium", BEPNHA_EN, BEPNHA_VI,
    {"orders": [("order_id", "INTEGER", "order", "đơn"), ("order_date", "DATE", "day", "ngày"), ("amount", "INTEGER", "order value (VND)", "giá trị đơn (VND)"),
                ("status", "TEXT", "'completed' or 'cancelled'", "'completed' hoặc 'cancelled'")]},
    _vol_rate,
    ["Completed orders only, per month: orders, revenue, AOV = revenue / orders.",
     "For every month except the first: `revenue_change` = revenue - previous revenue;",
     "`volume_effect` = (orders - previous orders) × previous AOV; `aov_effect` = (AOV - previous AOV) × orders.",
     "The two effects add up to the change. Round the effects to 0 decimals."],
    ["Chỉ đơn hoàn thành, theo tháng: số đơn, doanh thu, AOV = doanh thu / số đơn.",
     "Với mọi tháng trừ tháng đầu: `revenue_change` = doanh thu - doanh thu tháng trước;",
     "`volume_effect` = (số đơn - số đơn tháng trước) × AOV tháng trước; `aov_effect` = (AOV - AOV tháng trước) × số đơn.",
     "Hai hiệu ứng cộng lại bằng mức thay đổi. Làm tròn các hiệu ứng 0 chữ số."],
    [("month", "first day of the month", "ngày đầu tháng"), ("orders", "completed orders", "số đơn hoàn thành"), ("revenue", "revenue", "doanh thu"),
     ("revenue_change", "change vs previous month", "thay đổi so với tháng trước"), ("volume_effect", "part explained by the number of orders", "phần do số đơn"),
     ("aov_effect", "part explained by the order value", "phần do giá trị đơn")],
    sql("""
        WITH m AS (
            SELECT DATE_TRUNC('month', order_date)::date AS month, COUNT(*) AS orders, SUM(amount) AS revenue,
                   SUM(amount)::numeric / COUNT(*) AS aov
            FROM orders
            WHERE status = 'completed'
            GROUP BY 1
        ),
        w AS (
            SELECT *, LAG(orders) OVER (ORDER BY month) AS p_orders, LAG(revenue) OVER (ORDER BY month) AS p_revenue,
                   LAG(aov) OVER (ORDER BY month) AS p_aov
            FROM m
        )
        SELECT month, orders, revenue, revenue - p_revenue AS revenue_change,
               ROUND((orders - p_orders) * p_aov, 0) AS volume_effect,
               ROUND((aov - p_aov) * orders, 0) AS aov_effect
        FROM w
        WHERE p_orders IS NOT NULL
        ORDER BY month;
    """),
    [W("rate_on_old_volume", "AOV effect multiplied by the previous orders (the effects no longer add up)", "hiệu ứng AOV nhân với số đơn tháng trước (hai hiệu ứng không còn cộng đúng)",
       sql("""
           WITH m AS (SELECT DATE_TRUNC('month', order_date)::date AS month, COUNT(*) AS orders, SUM(amount) AS revenue, SUM(amount)::numeric / COUNT(*) AS aov
                      FROM orders WHERE status = 'completed' GROUP BY 1),
                w AS (SELECT *, LAG(orders) OVER (ORDER BY month) AS p_orders, LAG(revenue) OVER (ORDER BY month) AS p_revenue, LAG(aov) OVER (ORDER BY month) AS p_aov FROM m)
           SELECT month, orders, revenue, revenue - p_revenue AS revenue_change, ROUND((orders - p_orders) * p_aov, 0) AS volume_effect,
                  ROUND((aov - p_aov) * p_orders, 0) AS aov_effect
           FROM w WHERE p_orders IS NOT NULL ORDER BY month;
       """)),
     W("includes_cancelled", "includes cancelled orders", "tính cả đơn bị hủy",
       sql("""
           WITH m AS (SELECT DATE_TRUNC('month', order_date)::date AS month, COUNT(*) AS orders, SUM(amount) AS revenue, SUM(amount)::numeric / COUNT(*) AS aov
                      FROM orders GROUP BY 1),
                w AS (SELECT *, LAG(orders) OVER (ORDER BY month) AS p_orders, LAG(revenue) OVER (ORDER BY month) AS p_revenue, LAG(aov) OVER (ORDER BY month) AS p_aov FROM m)
           SELECT month, orders, revenue, revenue - p_revenue AS revenue_change, ROUND((orders - p_orders) * p_aov, 0) AS volume_effect,
                  ROUND((aov - p_aov) * orders, 0) AS aov_effect
           FROM w WHERE p_orders IS NOT NULL ORDER BY month;
       """))],
    ["Monthly orders, revenue and AOV in one CTE.", "LAG brings the previous month onto the same row.",
     "Revenue = orders × AOV, so ΔRevenue = ΔOrders × AOV_prev + ΔAOV × Orders_now exactly."],
    ["Số đơn, doanh thu và AOV theo tháng trong một CTE.", "LAG đưa tháng trước lên cùng dòng.",
     "Doanh thu = số đơn × AOV, nên ΔDoanh thu = ΔSố đơn × AOV_trước + ΔAOV × Số đơn_nay, cộng vừa khít."],
    "In the month revenue fell, was it fewer customers or smaller baskets? Who in the company owns each lever?",
    "Trong tháng doanh thu giảm, nguyên nhân là ít khách hơn hay giỏ hàng nhỏ hơn? Ai trong công ty phụ trách từng đòn bẩy?",
    tags=["kpi", "variance", "decomposition", "lag"],
    sort_en="By `month` ascending.", sort_vi="Theo `month` tăng dần.",
)


def _mix(rng, t):
    rows = []
    mob_s, desk_s = ri(rng, 300, 500), ri(rng, 400, 600)
    mob_cr, desk_cr = rng.uniform(0.01, 0.02), rng.uniform(0.045, 0.06)
    for w, mob_k in [("2026-06-01", 1.0), ("2026-06-08", rng.uniform(2.2, 3.0))]:
        up = 1.0 if w == "2026-06-01" else rng.uniform(1.08, 1.2)
        ms, ds = int(mob_s * mob_k), int(desk_s * rng.uniform(0.9, 1.05))
        rows.append((w, "mobile", ms, int(ms * mob_cr * up)))
        rows.append((w, "desktop", ds, int(ds * desk_cr * up)))
    return {"weekly_traffic": rows}


P873 = S(
    "873", "mix-effect", "Mix Effect: Overall Rate Falls while Every Segment Rises", "Mix effect: tỷ lệ chung giảm dù từng nhóm đều tăng", "medium", SHOPNEST_EN, SHOPNEST_VI,
    {"weekly_traffic": [("week", "DATE", "Monday of the week", "thứ Hai của tuần"), ("device", "TEXT", "'mobile' or 'desktop'", "'mobile' hoặc 'desktop'"),
                        ("sessions", "INTEGER", "sessions", "số phiên"), ("orders", "INTEGER", "orders", "số đơn")]},
    _mix,
    ["One row per week and device, **plus** one row per week with device = `'ALL'` for the total.",
     "`conversion_rate` = orders / sessions × 100 (2 decimals); for `'ALL'` use total orders / total sessions.",
     "`session_share` = sessions of the row / sessions of the week × 100 (2 decimals; 100 for `'ALL'`)."],
    ["Mỗi tuần và thiết bị một dòng, **cộng thêm** mỗi tuần một dòng device = `'ALL'` cho tổng.",
     "`conversion_rate` = orders / sessions × 100 (2 chữ số); với `'ALL'` dùng tổng đơn / tổng phiên.",
     "`session_share` = số phiên của dòng / số phiên của tuần × 100 (2 chữ số; 100 với `'ALL'`)."],
    [("week", "week", "tuần"), ("device", "device or 'ALL'", "thiết bị hoặc 'ALL'"), ("sessions", "sessions", "số phiên"), ("orders", "orders", "số đơn"),
     ("conversion_rate", "orders per 100 sessions", "số đơn trên 100 phiên"), ("session_share", "% of the week's sessions", "% số phiên của tuần")],
    sql("""
        WITH combined AS (
            SELECT week, device, sessions, orders FROM weekly_traffic
            UNION ALL
            SELECT week, 'ALL', SUM(sessions), SUM(orders) FROM weekly_traffic GROUP BY week
        )
        SELECT week, device, sessions, orders,
               ROUND(orders * 100.0 / sessions, 2) AS conversion_rate,
               ROUND(sessions * 100.0 / SUM(sessions) FILTER (WHERE device <> 'ALL') OVER (PARTITION BY week), 2) AS session_share
        FROM combined
        ORDER BY week, device;
    """),
    [W("avg_of_rates", "'ALL' rate = average of the device rates (hides the mix effect)", "tỷ lệ 'ALL' = trung bình tỷ lệ các thiết bị (che mất mix effect)",
       sql("""
           WITH d AS (SELECT week, device, sessions, orders, orders * 100.0 / sessions AS cr FROM weekly_traffic),
                combined AS (SELECT week, device, sessions, orders, cr FROM d UNION ALL SELECT week, 'ALL', SUM(sessions), SUM(orders), AVG(cr) FROM d GROUP BY week)
           SELECT week, device, sessions, orders, ROUND(cr, 2) AS conversion_rate,
                  ROUND(sessions * 100.0 / SUM(sessions) FILTER (WHERE device <> 'ALL') OVER (PARTITION BY week), 2) AS session_share
           FROM combined ORDER BY week, device;
       """))],
    ["UNION ALL the device rows with a weekly total row.", "Compute every rate from its own sessions and orders.",
     "A window SUM … FILTER (WHERE device <> 'ALL') OVER (PARTITION BY week) gives the week's sessions for the share."],
    ["UNION ALL các dòng thiết bị với một dòng tổng mỗi tuần.", "Tính mọi tỷ lệ từ số phiên và số đơn của chính nó.",
     "Window SUM … FILTER (WHERE device <> 'ALL') OVER (PARTITION BY week) cho tổng phiên của tuần để tính tỷ trọng."],
    "Both devices improved, yet the total fell: what changed in the traffic mix, and how would you explain it in one sentence to the CEO?",
    "Cả hai thiết bị đều cải thiện nhưng tổng lại giảm: cơ cấu traffic đã thay đổi thế nào, và bạn giải thích với CEO bằng một câu ra sao?",
    tags=["kpi", "mix-effect", "simpson-paradox", "union"],
    sort_en="By `week`, then `device` A→Z ('ALL' sorts first).", sort_vi="Theo `week`, rồi `device` A→Z ('ALL' đứng đầu).",
)


def _drill(rng, t):
    rows = []
    culprit = (pick(rng, ["region", "channel", "category"]),)
    regions, channels, cats = ["North", "South", "Central"], ["App", "Web", "Store"], ["Fresh", "Dairy", "Snacks", "Drinks"]
    bad = {"region": pick(rng, regions), "channel": pick(rng, channels), "category": pick(rng, cats)}[culprit[0]]
    for wk in ["2026-06-01", "2026-06-08"]:
        for r in regions:
            for c in channels:
                for cat in cats:
                    v = ri(rng, 40, 80) * 1_000_000
                    if wk == "2026-06-08" and bad in (r, c, cat):
                        v = int(v * rng.uniform(0.4, 0.6))
                    elif wk == "2026-06-08":
                        v = int(v * rng.uniform(0.95, 1.08))
                    rows.append((wk, r, c, cat, v))
    return {"weekly_sales": rows}


P874 = S(
    "874", "drill-down-the-drop", "Drill Down to the Dimension behind the Drop", "Drill-down tìm chiều gây sụt giảm", "medium", BEPNHA_EN, BEPNHA_VI,
    {"weekly_sales": [("week", "DATE", "Monday of the week (two weeks)", "thứ Hai của tuần (hai tuần)"), ("region", "TEXT", "region", "vùng"),
                      ("channel", "TEXT", "sales channel", "kênh bán"), ("category", "TEXT", "product category", "ngành hàng"), ("revenue", "BIGINT", "revenue (VND)", "doanh thu (VND)")]},
    _drill,
    ["Compare the later week with the earlier week for **every value of every dimension** (region, channel, category).",
     "`change` = later revenue - earlier revenue; `change_pct` = change / earlier × 100 (2 decimals).",
     "Return the 3 rows with the most negative `change` (absolute đồng, not %)."],
    ["So sánh tuần sau với tuần trước cho **mọi giá trị của mọi chiều** (region, channel, category).",
     "`change` = doanh thu tuần sau - tuần trước; `change_pct` = change / tuần trước × 100 (2 chữ số).",
     "Trả về 3 dòng có `change` âm nhất (tính bằng đồng, không phải %)."],
    [("dimension", "'region', 'channel' or 'category'", "'region', 'channel' hoặc 'category'"), ("value", "value of the dimension", "giá trị của chiều"),
     ("prev_week", "earlier week revenue", "doanh thu tuần trước"), ("curr_week", "later week revenue", "doanh thu tuần sau"), ("change", "difference", "chênh lệch"),
     ("change_pct", "% change", "% thay đổi")],
    sql("""
        WITH unpivoted AS (
            SELECT week, 'region' AS dimension, region AS value, revenue FROM weekly_sales
            UNION ALL SELECT week, 'channel', channel, revenue FROM weekly_sales
            UNION ALL SELECT week, 'category', category, revenue FROM weekly_sales
        ),
        agg AS (
            SELECT dimension, value,
                   SUM(revenue) FILTER (WHERE week = (SELECT MIN(week) FROM weekly_sales)) AS prev_week,
                   SUM(revenue) FILTER (WHERE week = (SELECT MAX(week) FROM weekly_sales)) AS curr_week
            FROM unpivoted
            GROUP BY dimension, value
        )
        SELECT dimension, value, prev_week, curr_week, curr_week - prev_week AS change,
               ROUND((curr_week - prev_week) * 100.0 / prev_week, 2) AS change_pct
        FROM agg
        ORDER BY change, dimension, value
        LIMIT 3;
    """),
    [W("by_pct", "ranks by % change instead of the đồng change", "xếp hạng theo % thay đổi thay vì số tiền thay đổi",
       sql("""
           WITH unpivoted AS (SELECT week, 'region' AS dimension, region AS value, revenue FROM weekly_sales UNION ALL SELECT week, 'channel', channel, revenue FROM weekly_sales
                         UNION ALL SELECT week, 'category', category, revenue FROM weekly_sales),
                agg AS (SELECT dimension, value, SUM(revenue) FILTER (WHERE week = (SELECT MIN(week) FROM weekly_sales)) AS prev_week,
                               SUM(revenue) FILTER (WHERE week = (SELECT MAX(week) FROM weekly_sales)) AS curr_week FROM unpivoted GROUP BY dimension, value)
           SELECT dimension, value, prev_week, curr_week, curr_week - prev_week AS change, ROUND((curr_week - prev_week) * 100.0 / prev_week, 2) AS change_pct
           FROM agg ORDER BY change_pct, dimension, value LIMIT 3;
       """)),
     W("region_only", "only looks at the region dimension", "chỉ xem chiều region",
       sql("""
           WITH agg AS (SELECT 'region' AS dimension, region AS value, SUM(revenue) FILTER (WHERE week = (SELECT MIN(week) FROM weekly_sales)) AS prev_week,
                               SUM(revenue) FILTER (WHERE week = (SELECT MAX(week) FROM weekly_sales)) AS curr_week FROM weekly_sales GROUP BY region)
           SELECT dimension, value, prev_week, curr_week, curr_week - prev_week AS change, ROUND((curr_week - prev_week) * 100.0 / prev_week, 2) AS change_pct
           FROM agg ORDER BY change, dimension, value LIMIT 3;
       """))],
    ["Unpivot the three dimensions into (dimension, value) rows with UNION ALL.", "Sum each week with FILTER, then subtract.",
     "Sort by the absolute change: a big % drop on a tiny segment matters less than a moderate drop on a big one."],
    ["Chuyển ba chiều thành các dòng (dimension, value) bằng UNION ALL.", "Cộng từng tuần bằng FILTER, rồi trừ cho nhau.",
     "Sắp theo mức thay đổi tuyệt đối: giảm % lớn ở nhóm nhỏ ít quan trọng hơn giảm vừa phải ở nhóm lớn."],
    "The top row points to one segment, but rows 2-3 also look bad: are they real problems or just the same segment seen through another dimension?",
    "Dòng đầu chỉ ra một nhóm, nhưng dòng 2-3 cũng giảm: đó là vấn đề thật hay chỉ là cùng nhóm đó nhìn qua chiều khác?",
    tags=["kpi", "drill-down", "variance", "unpivot"],
    sort_en="By `change` ascending (most negative first), then `dimension`, `value` A→Z; 3 rows.",
    sort_vi="Theo `change` tăng dần (âm nhất trước), rồi `dimension`, `value` A→Z; 3 dòng.",
)

# ============================================================ T8: targets & monitoring


def _season(rng, t):
    peak = ri(rng, 1, 12)
    rows = []
    for m in range(1, 13):
        k = 1.6 if m == peak else (1.25 if m in (12, 1) else 1.0)
        rows.append((f"2025-{m:02d}-01", int(ri(rng, 80, 120) * k) * 10_000_000))
    return {"sales_2025": rows, "annual_target": [(2026, ri(rng, 150, 200) * 100_000_000)]}


P882 = S(
    "882", "seasonal-monthly-targets", "Monthly Targets from Last Year's Seasonality", "Target tháng theo mùa vụ năm trước", "medium", BEPNHA_EN, BEPNHA_VI,
    {"sales_2025": [("month", "DATE", "first day of a 2025 month", "ngày đầu tháng năm 2025"), ("revenue", "BIGINT", "revenue (VND)", "doanh thu (VND)")],
     "annual_target": [("year", "INTEGER", "2026", "2026"), ("target", "BIGINT", "revenue target for the whole year (VND)", "target doanh thu cả năm (VND)")]},
    _season,
    ["Split the 2026 annual target over the 12 months in proportion to each month's share of 2025 revenue.",
     "`share_pct` = month revenue / 2025 total × 100 (2 decimals); `target` = annual target × share (0 decimals, from the unrounded share).",
     "`month_2026` = the same month in 2026."],
    ["Chia target năm 2026 cho 12 tháng theo tỷ trọng doanh thu của từng tháng trong năm 2025.",
     "`share_pct` = doanh thu tháng / tổng năm 2025 × 100 (2 chữ số); `target` = target năm × tỷ trọng (0 chữ số, từ tỷ trọng chưa làm tròn).",
     "`month_2026` = cùng tháng đó của năm 2026."],
    [("month_2026", "first day of the 2026 month", "ngày đầu tháng năm 2026"), ("share_pct", "share of the year (%)", "tỷ trọng trong năm (%)"),
     ("target", "monthly target (VND)", "target tháng (VND)")],
    sql("""
        SELECT
            (s.month + INTERVAL '1 year')::date AS month_2026,
            ROUND(s.revenue * 100.0 / SUM(s.revenue) OVER (), 2) AS share_pct,
            ROUND(a.target * s.revenue::numeric / SUM(s.revenue) OVER (), 0) AS target
        FROM sales_2025 s
        CROSS JOIN annual_target a
        ORDER BY month_2026;
    """),
    [W("equal_split", "splits the target equally (÷ 12)", "chia đều target (÷ 12)",
       sql("""
           SELECT (s.month + INTERVAL '1 year')::date AS month_2026, ROUND(s.revenue * 100.0 / SUM(s.revenue) OVER (), 2) AS share_pct,
                  ROUND(a.target / 12.0, 0) AS target
           FROM sales_2025 s CROSS JOIN annual_target a ORDER BY month_2026;
       """)),
     W("rounded_share", "multiplies by the rounded share (target no longer sums to the annual figure)", "nhân với tỷ trọng đã làm tròn (tổng target không còn khớp cả năm)",
       sql("""
           SELECT (s.month + INTERVAL '1 year')::date AS month_2026, ROUND(s.revenue * 100.0 / SUM(s.revenue) OVER (), 2) AS share_pct,
                  ROUND(a.target * ROUND(s.revenue * 100.0 / SUM(s.revenue) OVER (), 0) / 100, 0) AS target
           FROM sales_2025 s CROSS JOIN annual_target a ORDER BY month_2026;
       """))],
    ["`SUM(revenue) OVER ()` puts the 2025 total on every row.", "CROSS JOIN the one-row target table.", "Round only at the end."],
    ["`SUM(revenue) OVER ()` đưa tổng năm 2025 lên mọi dòng.", "CROSS JOIN với bảng target một dòng.", "Chỉ làm tròn ở bước cuối."],
    "Which months carry the heaviest targets, and what would happen to motivation in the peak month with an equal split?",
    "Tháng nào gánh target nặng nhất, và động lực của đội sẽ ra sao ở tháng cao điểm nếu chia đều?",
    tags=["kpi", "target-setting", "seasonality", "window-function"],
    sort_en="By `month_2026` ascending.", sort_vi="Theo `month_2026` tăng dần.",
)


def _alerts(rng, t):
    rows = []
    for metric, base in [("orders", 1200), ("success_rate", 97)]:
        for i in range(ri(rng, 12, 16)):
            v = base * rng.uniform(0.92, 1.08)
            if rng.random() < 0.15 and i >= 7:
                v = base * pick(rng, [0.6, 0.7, 1.35])
            rows.append((iso(d("2026-06-01") + timedelta(days=i)), metric, round(v, 1)))
    return {"daily_kpi": rows}


P883 = S(
    "883", "kpi-alert-flags", "Alert Flags when a KPI Deviates", "Gắn cờ cảnh báo khi KPI lệch ngưỡng", "medium", ZIPPAY_EN, ZIPPAY_VI,
    {"daily_kpi": [("day", "DATE", "day", "ngày"), ("metric", "TEXT", "KPI name", "tên KPI"), ("value", "NUMERIC", "value of the KPI that day", "giá trị KPI trong ngày")]},
    _alerts,
    ["For each metric and day, `baseline` = average of the **previous 7 days** of the same metric (the current day excluded), 2 decimals.",
     "Only days with 7 previous days of data.", "`deviation_pct` = (value - baseline) / baseline × 100, 2 decimals (from the unrounded baseline).",
     "`status` = 'ALERT' when |deviation_pct| > 20, else 'OK'."],
    ["Với mỗi KPI và ngày, `baseline` = trung bình **7 ngày trước đó** của cùng KPI (không tính ngày hiện tại), 2 chữ số.",
     "Chỉ các ngày có đủ 7 ngày dữ liệu trước đó.", "`deviation_pct` = (value - baseline) / baseline × 100, 2 chữ số (từ baseline chưa làm tròn).",
     "`status` = 'ALERT' khi |deviation_pct| > 20, ngược lại 'OK'."],
    [("metric", "KPI", "KPI"), ("day", "day", "ngày"), ("value", "value", "giá trị"), ("baseline", "7-day average before the day", "trung bình 7 ngày trước"),
     ("deviation_pct", "% deviation from the baseline", "% lệch so với baseline"), ("status", "'ALERT' or 'OK'", "'ALERT' hoặc 'OK'")],
    sql("""
        WITH w AS (
            SELECT metric, day, value,
                   AVG(value) OVER (PARTITION BY metric ORDER BY day ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING) AS baseline,
                   COUNT(*) OVER (PARTITION BY metric ORDER BY day ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING) AS n
            FROM daily_kpi
        )
        SELECT metric, day, value, ROUND(baseline, 2) AS baseline,
               ROUND((value - baseline) * 100 / baseline, 2) AS deviation_pct,
               CASE WHEN ABS((value - baseline) * 100 / baseline) > 20 THEN 'ALERT' ELSE 'OK' END AS status
        FROM w
        WHERE n = 7
        ORDER BY metric, day;
    """),
    [W("includes_today", "the window includes the current day (a spike dampens its own baseline)", "cửa sổ tính cả ngày hiện tại (ngày bất thường làm loãng chính baseline của nó)",
       sql("""
           WITH w AS (SELECT metric, day, value, AVG(value) OVER (PARTITION BY metric ORDER BY day ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS baseline,
                             COUNT(*) OVER (PARTITION BY metric ORDER BY day ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING) AS n FROM daily_kpi)
           SELECT metric, day, value, ROUND(baseline, 2) AS baseline, ROUND((value - baseline) * 100 / baseline, 2) AS deviation_pct,
                  CASE WHEN ABS((value - baseline) * 100 / baseline) > 20 THEN 'ALERT' ELSE 'OK' END AS status
           FROM w WHERE n = 7 ORDER BY metric, day;
       """)),
     W("drops_only", "only flags drops (deviation < -20)", "chỉ gắn cờ khi giảm (deviation < -20)",
       sql("""
           WITH w AS (SELECT metric, day, value, AVG(value) OVER (PARTITION BY metric ORDER BY day ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING) AS baseline,
                             COUNT(*) OVER (PARTITION BY metric ORDER BY day ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING) AS n FROM daily_kpi)
           SELECT metric, day, value, ROUND(baseline, 2) AS baseline, ROUND((value - baseline) * 100 / baseline, 2) AS deviation_pct,
                  CASE WHEN (value - baseline) * 100 / baseline < -20 THEN 'ALERT' ELSE 'OK' END AS status
           FROM w WHERE n = 7 ORDER BY metric, day;
       """))],
    ["A frame `ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING` covers exactly the 7 previous rows.",
     "Count the rows of the same frame to keep only days with a full baseline.", "Compare the absolute deviation with the threshold in a CASE."],
    ["Khung `ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING` bao đúng 7 dòng trước đó.",
     "Đếm số dòng của cùng khung để chỉ giữ ngày có baseline đầy đủ.", "So sánh độ lệch tuyệt đối với ngưỡng trong CASE."],
    "A spike up can be as alarming as a drop (fraud, double counting): which alerts here deserve a call to the on-call engineer?",
    "Tăng đột biến có thể đáng lo như giảm (gian lận, đếm trùng): cảnh báo nào ở đây đáng gọi kỹ sư trực?",
    tags=["kpi", "monitoring", "alerting", "window-frame"],
    sort_en="By `metric` A→Z, then `day`.", sort_vi="Theo `metric` A→Z, rồi `day`.",
)

TOPIC_PROBLEMS = {
    TOPIC_T4: [P842, P843, P844, P845],
    TOPIC_T5: [P852, P853, P854],
    TOPIC_T6: [P862, P863, P864, P865],
    TOPIC_T7: [P871, P872, P873, P874],
    TOPIC_T8: [P882, P883],
}
