# scripts/authoring/sqlx_datetime.py
"""SQL Fundamentals, topic "Date & Time Functions": sql-221 … sql-228.
Fictional company: BrewHub, a coffee chain with stores in three cities (all data invented)."""

from __future__ import annotations

from datetime import date, datetime, timedelta

from sql_authoring import S, W, sql
from sqlx_common import d, iso, pick, ri, size

TOPIC = "sql-date-time-functions"

CTX_EN = ("You are a Data Analyst at BrewHub, a fictional coffee chain. Every order placed in a store or for delivery is a "
          "row of `orders`; cancelled orders stay in the table with status `'cancelled'`.")
CTX_VI = ("Bạn là Data Analyst tại BrewHub, một chuỗi cà phê giả lập. Mỗi đơn đặt tại quầy hoặc giao tận nơi là một dòng "
          "trong bảng `orders`; đơn bị hủy vẫn nằm trong bảng với status `'cancelled'`.")

STORES = ["Lumora Central", "Lumora Riverside", "Brightwater Mall", "Harbor Point"]

ORDERS = [("order_id", "INTEGER", "order id", "mã đơn"),
          ("store", "TEXT", "store name", "tên cửa hàng"),
          ("channel", "TEXT", "'in_store' or 'delivery'", "'in_store' hoặc 'delivery'"),
          ("ordered_at", "TIMESTAMP", "date and time the order was placed", "ngày giờ đặt đơn"),
          ("delivered_at", "TIMESTAMP", "delivery time; NULL for in-store and cancelled orders",
           "thời điểm giao xong; NULL với đơn tại quầy và đơn bị hủy"),
          ("status", "TEXT", "'completed' or 'cancelled'", "'completed' hoặc 'cancelled'"),
          ("amount", "INTEGER", "order value (VND)", "giá trị đơn (VND)")]


def _orders(rng, t, start: date, days: int, n: int, stores=STORES, hours=(6, 22), cancel=0.15):
    rows = []
    for k in range(1, n + 1):
        day = start + timedelta(days=ri(rng, 0, days - 1))
        at = datetime(day.year, day.month, day.day, ri(rng, hours[0], hours[1]), ri(rng, 0, 59), ri(rng, 0, 59))
        channel = pick(rng, ["in_store", "in_store", "delivery"])
        status = "cancelled" if rng.random() < cancel else "completed"
        delivered = None
        if channel == "delivery" and status == "completed":
            delivered = at + timedelta(minutes=ri(rng, 18, 105), seconds=ri(rng, 0, 59))
        rows.append((k, pick(rng, stores), channel, iso(at), iso(delivered) if delivered else None, status,
                     ri(rng, 3, 30) * 5000))
    rows.sort(key=lambda r: r[3])
    return [(i,) + r[1:] for i, r in enumerate(rows, 1)]


def _span(t):
    return {"visible": ("2025-11-20", 75), "sample_2": ("2025-10-05", 140), "sample_3": ("2025-12-01", 100),
            "hidden_1": ("2025-09-15", 190)}[t]


# ---------------------------------------------------------------- 221 monthly revenue

def _m221(rng, t):
    s, days = _span(t)
    return {"orders": _orders(rng, t, d(s), days, size(t, (18, 24), (120, 220), rng))}


P221 = S(
    "221", "monthly-revenue-date-trunc", "Monthly Revenue with DATE_TRUNC", "Doanh thu theo tháng với DATE_TRUNC", "easy",
    CTX_EN, CTX_VI, {"orders": ORDERS}, _m221,
    ["Only **completed** orders count.",
     "`month_start`: first day of the month of `ordered_at`, type **DATE** (e.g. `2026-01-01`).",
     "`orders`: number of completed orders; `revenue`: sum of `amount`.",
     "The data spans a year boundary: December 2025 and January 2026 are different months."],
    ["Chỉ tính đơn **completed**.",
     "`month_start`: ngày đầu tháng của `ordered_at`, kiểu **DATE** (ví dụ `2026-01-01`).",
     "`orders`: số đơn hoàn thành; `revenue`: tổng `amount`.",
     "Dữ liệu vắt qua năm mới: tháng 12/2025 và tháng 1/2026 là hai tháng khác nhau."],
    [("month_start", "first day of the month (DATE)", "ngày đầu tháng (DATE)"),
     ("orders", "completed orders", "số đơn hoàn thành"), ("revenue", "sum of amount", "tổng amount")],
    sql("""
        SELECT
            DATE_TRUNC('month', ordered_at)::date AS month_start,
            COUNT(*)                              AS orders,
            SUM(amount)                           AS revenue
        FROM orders
        WHERE status = 'completed'
        GROUP BY DATE_TRUNC('month', ordered_at)::date
        ORDER BY month_start;
    """),
    [W("all_statuses", "counts cancelled orders too", "tính cả đơn bị hủy",
       sql("""
           SELECT DATE_TRUNC('month', ordered_at)::date AS month_start, COUNT(*) AS orders, SUM(amount) AS revenue
           FROM orders GROUP BY 1 ORDER BY 1;
       """)),
     W("month_number", "groups by EXTRACT(MONTH): the output is a month number, and the same month of two years would merge",
       "gom theo EXTRACT(MONTH): kết quả chỉ là số tháng, và cùng tháng của hai năm sẽ bị gộp",
       sql("""
           SELECT EXTRACT(MONTH FROM ordered_at)::int AS month_start, COUNT(*) AS orders, SUM(amount) AS revenue
           FROM orders WHERE status = 'completed' GROUP BY 1 ORDER BY 1;
       """)),
     W("daily_grain", "groups by day instead of by month", "gom theo ngày thay vì theo tháng",
       sql("""
           SELECT ordered_at::date AS month_start, COUNT(*) AS orders, SUM(amount) AS revenue
           FROM orders WHERE status = 'completed' GROUP BY 1 ORDER BY 1;
       """))],
    ["Filter completed orders in WHERE.", "`DATE_TRUNC('month', ordered_at)` keeps year and month and resets day and time.",
     "Cast with `::date`, group by the same expression and sort by it."],
    ["Lọc đơn completed trong WHERE.", "`DATE_TRUNC('month', ordered_at)` giữ năm và tháng, đưa ngày giờ về đầu tháng.",
     "Ép về `::date`, GROUP BY đúng biểu thức đó rồi sắp xếp theo nó."],
    "Is revenue growing month after month, or does it dip after the year-end holidays?",
    "Doanh thu có tăng đều qua các tháng không, hay giảm sau mùa lễ cuối năm?",
    tags=["date-trunc", "group-by", "date-functions"], sort_en="By `month_start` ascending.", sort_vi="Theo `month_start` tăng dần.",
)

# ---------------------------------------------------------------- 222 revenue by ISO weekday


def _m222(rng, t):
    s, days = _span(t)
    return {"orders": _orders(rng, t, d(s), days, size(t, (20, 26), (150, 260), rng))}


P222 = S(
    "222", "sales-by-weekday", "Sales by Day of the Week", "Doanh số theo thứ trong tuần", "easy",
    CTX_EN, CTX_VI, {"orders": ORDERS}, _m222,
    ["Only **completed** orders count.",
     "`iso_weekday`: ISO day of the week of `ordered_at` (Monday = 1 … Sunday = 7), integer.",
     "`weekday_name`: English day name without padding, e.g. `Monday`, `Sunday` (`TO_CHAR(..., 'FMDay')`).",
     "`orders`: completed orders; `avg_amount`: average `amount`, rounded to 0 decimals.",
     "Only weekdays that have at least one completed order appear."],
    ["Chỉ tính đơn **completed**.",
     "`iso_weekday`: thứ trong tuần theo ISO của `ordered_at` (Thứ Hai = 1 … Chủ Nhật = 7), số nguyên.",
     "`weekday_name`: tên thứ bằng tiếng Anh, không có khoảng trắng thừa, ví dụ `Monday`, `Sunday` (`TO_CHAR(..., 'FMDay')`).",
     "`orders`: số đơn hoàn thành; `avg_amount`: `amount` trung bình, làm tròn 0 chữ số.",
     "Chỉ hiện các thứ có ít nhất một đơn hoàn thành."],
    [("iso_weekday", "1 = Monday … 7 = Sunday", "1 = Thứ Hai … 7 = Chủ Nhật"),
     ("weekday_name", "English day name", "tên thứ tiếng Anh"),
     ("orders", "completed orders", "số đơn hoàn thành"), ("avg_amount", "average amount, 0 decimals", "amount trung bình, 0 chữ số")],
    sql("""
        SELECT
            EXTRACT(ISODOW FROM ordered_at)::int AS iso_weekday,
            TO_CHAR(ordered_at, 'FMDay')         AS weekday_name,
            COUNT(*)                             AS orders,
            ROUND(AVG(amount), 0)                AS avg_amount
        FROM orders
        WHERE status = 'completed'
        GROUP BY 1, 2
        ORDER BY iso_weekday;
    """),
    [W("dow_sunday_zero", "EXTRACT(DOW) numbers Sunday 0 instead of 7", "EXTRACT(DOW) đánh số Chủ Nhật là 0 thay vì 7",
       sql("""
           SELECT EXTRACT(DOW FROM ordered_at)::int AS iso_weekday, TO_CHAR(ordered_at, 'FMDay') AS weekday_name,
                  COUNT(*) AS orders, ROUND(AVG(amount), 0) AS avg_amount
           FROM orders WHERE status = 'completed' GROUP BY 1, 2 ORDER BY 1;
       """)),
     W("sort_by_name", "sorts by the day name alphabetically (Friday, Monday, …)", "sắp xếp theo tên thứ theo bảng chữ cái (Friday, Monday, …)",
       sql("""
           SELECT EXTRACT(ISODOW FROM ordered_at)::int AS iso_weekday, TO_CHAR(ordered_at, 'FMDay') AS weekday_name,
                  COUNT(*) AS orders, ROUND(AVG(amount), 0) AS avg_amount
           FROM orders WHERE status = 'completed' GROUP BY 1, 2 ORDER BY weekday_name;
       """)),
     W("cancelled_in_avg", "keeps cancelled orders", "giữ cả đơn bị hủy",
       sql("""
           SELECT EXTRACT(ISODOW FROM ordered_at)::int AS iso_weekday, TO_CHAR(ordered_at, 'FMDay') AS weekday_name,
                  COUNT(*) AS orders, ROUND(AVG(amount), 0) AS avg_amount
           FROM orders GROUP BY 1, 2 ORDER BY 1;
       """))],
    ["`EXTRACT(ISODOW FROM ordered_at)` gives 1 (Monday) … 7 (Sunday).",
     "`TO_CHAR(ordered_at, 'FMDay')` gives the day name; the `FM` prefix removes the padding spaces.",
     "Group by both columns (the name depends only on the weekday) and sort by the number."],
    ["`EXTRACT(ISODOW FROM ordered_at)` cho 1 (Thứ Hai) … 7 (Chủ Nhật).",
     "`TO_CHAR(ordered_at, 'FMDay')` cho tên thứ; tiền tố `FM` bỏ khoảng trắng đệm.",
     "GROUP BY cả hai cột (tên thứ chỉ phụ thuộc vào thứ) rồi sắp xếp theo số thứ."],
    "Which days deserve an extra barista, and do weekend customers spend more per order?",
    "Ngày nào cần thêm barista, và khách cuối tuần có chi nhiều hơn trên mỗi đơn không?",
    tags=["extract", "isodow", "to-char", "date-functions"], sort_en="By `iso_weekday` ascending.", sort_vi="Theo `iso_weekday` tăng dần.",
)

# ---------------------------------------------------------------- 223 day parts


def _m223(rng, t):
    s, days = _span(t)
    rows = _orders(rng, t, d(s), days, size(t, (20, 26), (150, 240), rng), hours=(6, 23))
    # put some orders exactly on the boundaries 11:00:00, 13:59:59, 14:00:00, 17:59:59
    out = []
    for r in rows:
        if rng.random() < 0.25:
            at = datetime.fromisoformat(r[3])
            h, m, s2 = pick(rng, [(11, 0, 0), (13, 59, 59), (14, 0, 0), (17, 59, 59), (10, 59, 59), (21, 59, 59)])
            new = at.replace(hour=h, minute=m, second=s2)
            delivered = (new + timedelta(minutes=30)) if r[4] else None
            r = (r[0], r[1], r[2], iso(new), iso(delivered) if delivered else None, r[5], r[6])
        out.append(r)
    return {"orders": out}


P223 = S(
    "223", "orders-by-day-part", "Orders by Day Part", "Đơn hàng theo khung giờ", "easy",
    CTX_EN, CTX_VI, {"orders": ORDERS}, _m223,
    ["Only **completed** orders count.",
     "`day_part` from the hour of `ordered_at`: hours 6-10 → `'Morning'`, 11-13 → `'Lunch'`, 14-17 → `'Afternoon'`, "
     "18-21 → `'Evening'`, any other hour → `'Late'`. Example: 13:59:59 is hour 13 → `'Lunch'`; 14:00:00 → `'Afternoon'`.",
     "`orders`: completed orders; `revenue`: sum of `amount`.",
     "Only day parts with at least one completed order appear."],
    ["Chỉ tính đơn **completed**.",
     "`day_part` theo giờ của `ordered_at`: giờ 6-10 → `'Morning'`, 11-13 → `'Lunch'`, 14-17 → `'Afternoon'`, "
     "18-21 → `'Evening'`, giờ khác → `'Late'`. Ví dụ: 13:59:59 là giờ 13 → `'Lunch'`; 14:00:00 → `'Afternoon'`.",
     "`orders`: số đơn hoàn thành; `revenue`: tổng `amount`.",
     "Chỉ hiện các khung giờ có ít nhất một đơn hoàn thành."],
    [("day_part", "Morning / Lunch / Afternoon / Evening / Late", "Morning / Lunch / Afternoon / Evening / Late"),
     ("orders", "completed orders", "số đơn hoàn thành"), ("revenue", "sum of amount", "tổng amount")],
    sql("""
        SELECT
            CASE
                WHEN EXTRACT(HOUR FROM ordered_at) BETWEEN 6 AND 10  THEN 'Morning'
                WHEN EXTRACT(HOUR FROM ordered_at) BETWEEN 11 AND 13 THEN 'Lunch'
                WHEN EXTRACT(HOUR FROM ordered_at) BETWEEN 14 AND 17 THEN 'Afternoon'
                WHEN EXTRACT(HOUR FROM ordered_at) BETWEEN 18 AND 21 THEN 'Evening'
                ELSE 'Late'
            END          AS day_part,
            COUNT(*)     AS orders,
            SUM(amount)  AS revenue
        FROM orders
        WHERE status = 'completed'
        GROUP BY 1;
    """),
    [W("time_compare_exclusive", "compares times with `< '13:59'`: 13:59:59 falls into Afternoon",
       "so sánh giờ với `< '13:59'`: 13:59:59 rơi vào Afternoon",
       sql("""
           SELECT CASE WHEN ordered_at::time >= '06:00' AND ordered_at::time < '11:00' THEN 'Morning'
                       WHEN ordered_at::time >= '11:00' AND ordered_at::time < '13:59' THEN 'Lunch'
                       WHEN ordered_at::time >= '13:59' AND ordered_at::time < '18:00' THEN 'Afternoon'
                       WHEN ordered_at::time >= '18:00' AND ordered_at::time < '22:00' THEN 'Evening'
                       ELSE 'Late' END AS day_part, COUNT(*) AS orders, SUM(amount) AS revenue
           FROM orders WHERE status = 'completed' GROUP BY 1;
       """)),
     W("lunch_until_14", "Lunch is 11-14, so 14:00:00 is counted as Lunch", "Lunch là 11-14 nên 14:00:00 bị tính vào Lunch",
       sql("""
           SELECT CASE WHEN EXTRACT(HOUR FROM ordered_at) BETWEEN 6 AND 10 THEN 'Morning'
                       WHEN ordered_at::time BETWEEN '11:00' AND '14:00' THEN 'Lunch'
                       WHEN EXTRACT(HOUR FROM ordered_at) BETWEEN 14 AND 17 THEN 'Afternoon'
                       WHEN EXTRACT(HOUR FROM ordered_at) BETWEEN 18 AND 21 THEN 'Evening'
                       ELSE 'Late' END AS day_part, COUNT(*) AS orders, SUM(amount) AS revenue
           FROM orders WHERE status = 'completed' GROUP BY 1;
       """)),
     W("minute_not_hour", "extracts MINUTE instead of HOUR", "lấy MINUTE thay vì HOUR",
       sql("""
           SELECT CASE WHEN EXTRACT(MINUTE FROM ordered_at) BETWEEN 6 AND 10 THEN 'Morning'
                       WHEN EXTRACT(MINUTE FROM ordered_at) BETWEEN 11 AND 13 THEN 'Lunch'
                       WHEN EXTRACT(MINUTE FROM ordered_at) BETWEEN 14 AND 17 THEN 'Afternoon'
                       WHEN EXTRACT(MINUTE FROM ordered_at) BETWEEN 18 AND 21 THEN 'Evening'
                       ELSE 'Late' END AS day_part, COUNT(*) AS orders, SUM(amount) AS revenue
           FROM orders WHERE status = 'completed' GROUP BY 1;
       """))],
    ["`EXTRACT(HOUR FROM ordered_at)` returns the hour 0-23, so 13:59:59 is simply hour 13.",
     "Map hour ranges to labels with `CASE ... BETWEEN`; the ELSE branch catches the remaining hours.",
     "Group by the CASE expression (position 1)."],
    ["`EXTRACT(HOUR FROM ordered_at)` trả về giờ 0-23, nên 13:59:59 đơn giản là giờ 13.",
     "Đổi khoảng giờ thành nhãn bằng `CASE ... BETWEEN`; nhánh ELSE nhận các giờ còn lại.",
     "GROUP BY biểu thức CASE (vị trí 1)."],
    "Which day part brings the most revenue, and is the late shift worth keeping open?",
    "Khung giờ nào mang lại nhiều doanh thu nhất, và có nên giữ ca khuya không?",
    tags=["extract", "case-when", "date-functions"],
)

# ---------------------------------------------------------------- 224 last 7 days with timestamps


def _m224(rng, t):
    rows = _orders(rng, t, d("2026-03-01"), 20, size(t, (20, 26), (140, 220), rng))
    out = []
    for r in rows:  # force orders late on 2026-03-14 and at midnight of 03-15 / 03-08
        if rng.random() < 0.3:
            at = pick(rng, ["2026-03-14 21:15:00", "2026-03-14 23:59:30", "2026-03-15 00:00:00", "2026-03-08 00:00:00",
                            "2026-03-07 23:59:59", "2026-03-14 08:10:00"])
            r = (r[0], r[1], r[2], at, None if not r[4] else iso(datetime.fromisoformat(at) + timedelta(minutes=40)), r[5], r[6])
        out.append(r)
    return {"orders": out}


P224 = S(
    "224", "last-week-revenue-by-store", "Last Week's Revenue by Store", "Doanh thu tuần qua theo cửa hàng", "medium",
    CTX_EN + " The weekly report is run on **2026-03-15** and covers the **7 full days before it**: from 2026-03-08 00:00:00 "
    "up to (not including) 2026-03-15 00:00:00.",
    CTX_VI + " Báo cáo tuần chạy ngày **2026-03-15** và gồm **7 ngày trọn vẹn trước đó**: từ 2026-03-08 00:00:00 đến trước "
    "2026-03-15 00:00:00 (không gồm mốc này).",
    {"orders": ORDERS}, _m224,
    ["Only **completed** orders placed in the window `[2026-03-08 00:00:00, 2026-03-15 00:00:00)` count. Mind the orders late "
     "in the evening of 2026-03-14: they are inside the window; an order at exactly 2026-03-15 00:00:00 is not.",
     "`orders`, `revenue` per store; stores without orders in the window do not appear."],
    ["Chỉ tính đơn **completed** đặt trong khoảng `[2026-03-08 00:00:00, 2026-03-15 00:00:00)`. Chú ý các đơn tối muộn ngày "
     "2026-03-14: chúng nằm trong khoảng; đơn đúng 2026-03-15 00:00:00 thì không.",
     "`orders`, `revenue` theo cửa hàng; cửa hàng không có đơn trong khoảng thì không hiện."],
    [("store", "store name", "tên cửa hàng"), ("orders", "completed orders in the window", "số đơn hoàn thành trong khoảng"),
     ("revenue", "sum of amount", "tổng amount")],
    sql("""
        SELECT store, COUNT(*) AS orders, SUM(amount) AS revenue
        FROM orders
        WHERE status = 'completed'
          AND ordered_at >= DATE '2026-03-15' - INTERVAL '7 days'
          AND ordered_at <  DATE '2026-03-15'
        GROUP BY store
        ORDER BY revenue DESC, store;
    """),
    [W("between_dates", "`BETWEEN '2026-03-08' AND '2026-03-14'` stops at 2026-03-14 00:00:00 and drops that day's orders",
       "`BETWEEN '2026-03-08' AND '2026-03-14'` dừng ở 2026-03-14 00:00:00 nên mất đơn của ngày đó",
       sql("""
           SELECT store, COUNT(*) AS orders, SUM(amount) AS revenue FROM orders
           WHERE status = 'completed' AND ordered_at BETWEEN '2026-03-08' AND '2026-03-14'
           GROUP BY store ORDER BY revenue DESC, store;
       """)),
     W("inclusive_end", "`<= '2026-03-15'` also keeps the order at exactly midnight of the report day",
       "`<= '2026-03-15'` giữ cả đơn đúng 0 giờ ngày chạy báo cáo",
       sql("""
           SELECT store, COUNT(*) AS orders, SUM(amount) AS revenue FROM orders
           WHERE status = 'completed' AND ordered_at >= '2026-03-08' AND ordered_at <= '2026-03-15'
           GROUP BY store ORDER BY revenue DESC, store;
       """)),
     W("eight_days", "starts the window on 2026-03-07", "bắt đầu khoảng từ 2026-03-07",
       sql("""
           SELECT store, COUNT(*) AS orders, SUM(amount) AS revenue FROM orders
           WHERE status = 'completed' AND ordered_at >= DATE '2026-03-15' - INTERVAL '8 days' AND ordered_at < DATE '2026-03-15'
           GROUP BY store ORDER BY revenue DESC, store;
       """))],
    ["A TIMESTAMP compared with a DATE uses midnight of that date: `'2026-03-14'` means 2026-03-14 00:00:00.",
     "Use a half-open window: `>=` the start, `<` the day after the end. This works whatever the time part is.",
     "`DATE '2026-03-15' - INTERVAL '7 days'` = 2026-03-08 00:00:00."],
    ["TIMESTAMP so với DATE sẽ dùng 0 giờ của ngày đó: `'2026-03-14'` nghĩa là 2026-03-14 00:00:00.",
     "Dùng khoảng nửa mở: `>=` mốc đầu, `<` ngày ngay sau mốc cuối. Cách này đúng với mọi phần giờ.",
     "`DATE '2026-03-15' - INTERVAL '7 days'` = 2026-03-08 00:00:00."],
    "Which store led last week, and would the ranking change if the late orders of Saturday were lost?",
    "Cửa hàng nào dẫn đầu tuần qua, và thứ hạng có đổi nếu mất các đơn tối muộn không?",
    tags=["interval", "timestamp", "date-range", "date-functions"],
    sort_en="By `revenue` descending, then `store` ascending.", sort_vi="Theo `revenue` giảm dần, rồi `store` tăng dần.",
)

# ---------------------------------------------------------------- 225 delivery minutes


def _m225(rng, t):
    s, days = _span(t)
    return {"orders": _orders(rng, t, d(s), days, size(t, (20, 26), (150, 240), rng), cancel=0.1)}


P225 = S(
    "225", "average-delivery-minutes", "Average Delivery Time", "Thời gian giao hàng trung bình", "medium",
    CTX_EN, CTX_VI, {"orders": ORDERS}, _m225,
    ["Only **completed delivery** orders (`channel = 'delivery'`, `delivered_at` not NULL) count.",
     "Delivery time of an order = `delivered_at - ordered_at` in **minutes**, including the hours and the seconds "
     "(1 h 05 min 30 s = 65.5 minutes).",
     "Per store: `deliveries` (count), `avg_minutes` (average, rounded to 1 decimal), `max_minutes` (longest, rounded to 1 decimal)."],
    ["Chỉ tính đơn **giao hàng hoàn thành** (`channel = 'delivery'`, `delivered_at` khác NULL).",
     "Thời gian giao của một đơn = `delivered_at - ordered_at` tính bằng **phút**, gồm cả phần giờ và giây "
     "(1 giờ 05 phút 30 giây = 65.5 phút).",
     "Theo cửa hàng: `deliveries` (số đơn), `avg_minutes` (trung bình, làm tròn 1 chữ số), `max_minutes` (lâu nhất, làm tròn 1 chữ số)."],
    [("store", "store name", "tên cửa hàng"), ("deliveries", "completed deliveries", "số đơn giao xong"),
     ("avg_minutes", "average minutes, 1 decimal", "số phút trung bình, 1 chữ số"),
     ("max_minutes", "longest delivery in minutes, 1 decimal", "lần giao lâu nhất (phút), 1 chữ số")],
    sql("""
        SELECT
            store,
            COUNT(*) AS deliveries,
            ROUND(AVG(EXTRACT(EPOCH FROM delivered_at - ordered_at) / 60), 1) AS avg_minutes,
            ROUND(MAX(EXTRACT(EPOCH FROM delivered_at - ordered_at) / 60), 1) AS max_minutes
        FROM orders
        WHERE channel = 'delivery' AND delivered_at IS NOT NULL
        GROUP BY store
        ORDER BY store;
    """),
    [W("minute_field", "EXTRACT(MINUTE FROM interval) only reads the minutes field: 1 h 05 min gives 5",
       "EXTRACT(MINUTE FROM interval) chỉ đọc phần phút: 1 giờ 05 phút ra 5",
       sql("""
           SELECT store, COUNT(*) AS deliveries, ROUND(AVG(EXTRACT(MINUTE FROM delivered_at - ordered_at)), 1) AS avg_minutes,
                  ROUND(MAX(EXTRACT(MINUTE FROM delivered_at - ordered_at)), 1) AS max_minutes
           FROM orders WHERE channel = 'delivery' AND delivered_at IS NOT NULL GROUP BY store ORDER BY store;
       """)),
     W("seconds", "forgets to divide the epoch seconds by 60", "quên chia số giây epoch cho 60",
       sql("""
           SELECT store, COUNT(*) AS deliveries, ROUND(AVG(EXTRACT(EPOCH FROM delivered_at - ordered_at)), 1) AS avg_minutes,
                  ROUND(MAX(EXTRACT(EPOCH FROM delivered_at - ordered_at)), 1) AS max_minutes
           FROM orders WHERE channel = 'delivery' AND delivered_at IS NOT NULL GROUP BY store ORDER BY store;
       """)),
     W("whole_minutes", "truncates each delivery to whole minutes before averaging", "cắt mỗi lần giao về số phút nguyên trước khi tính trung bình",
       sql("""
           SELECT store, COUNT(*) AS deliveries,
                  ROUND(AVG(FLOOR(EXTRACT(EPOCH FROM delivered_at - ordered_at) / 60)), 1) AS avg_minutes,
                  ROUND(MAX(FLOOR(EXTRACT(EPOCH FROM delivered_at - ordered_at) / 60)), 1) AS max_minutes
           FROM orders WHERE channel = 'delivery' AND delivered_at IS NOT NULL GROUP BY store ORDER BY store;
       """))],
    ["`delivered_at - ordered_at` is an INTERVAL.", "`EXTRACT(EPOCH FROM interval)` turns the whole interval into seconds; divide by 60.",
     "Average and maximum per store, rounding at the end."],
    ["`delivered_at - ordered_at` là một INTERVAL.", "`EXTRACT(EPOCH FROM interval)` đổi cả khoảng thời gian ra giây; chia 60.",
     "Tính trung bình và giá trị lớn nhất theo cửa hàng, làm tròn ở bước cuối."],
    "Which store misses the 45-minute delivery promise most often, and is it slow on average or only on a few orders?",
    "Cửa hàng nào hay trễ cam kết giao 45 phút nhất, và trễ đều hay chỉ vài đơn?",
    tags=["interval", "epoch", "date-functions"], sort_en="By `store` ascending.", sort_vi="Theo `store` tăng dần.",
)

# ---------------------------------------------------------------- 226 member age with AGE

MEMBERS = [("member_id", "INTEGER", "loyalty member id", "mã thành viên"),
           ("full_name", "TEXT", "member name", "tên thành viên"),
           ("birth_date", "DATE", "date of birth", "ngày sinh"),
           ("joined_on", "DATE", "date the member joined the loyalty program", "ngày tham gia chương trình thành viên")]

FIRST = ["An", "Binh", "Chi", "Dung", "Giang", "Ha", "Khanh", "Lan", "Minh", "Nam", "Phuong", "Quan", "Thao", "Vy"]
LAST = ["Nguyen", "Tran", "Le", "Pham", "Hoang", "Vo", "Dang", "Bui"]


def _m226(rng, t):
    rows = []
    for k in range(1, size(t, (12, 15), (60, 110), rng) + 1):
        y = ri(rng, 1975, 2006)
        if rng.random() < 0.4:  # birthdays right around the reference date 2026-01-01
            bd = pick(rng, [date(y, 12, 31), date(y, 1, 1), date(y, 1, 2), date(y, 12, 30)])
        else:
            bd = date(y, ri(rng, 1, 12), ri(rng, 1, 28))
        joined = d("2022-01-01") + timedelta(days=ri(rng, 0, 1460))
        rows.append((k, f"{pick(rng, LAST)} {pick(rng, FIRST)}", iso(bd), iso(joined)))
    return {"members": rows}


P226 = S(
    "226", "member-age-and-tenure", "Member Age and Tenure", "Tuổi và thâm niên thành viên", "medium",
    "You are a Data Analyst at BrewHub, a fictional coffee chain. The loyalty team segments members by age and by how long "
    "they have been members. The reference date is fixed: **2026-01-01** (do not use `CURRENT_DATE`).",
    "Bạn là Data Analyst tại BrewHub, một chuỗi cà phê giả lập. Đội loyalty phân nhóm thành viên theo tuổi và thời gian "
    "tham gia. Ngày tham chiếu cố định: **2026-01-01** (không dùng `CURRENT_DATE`).",
    {"members": MEMBERS}, _m226,
    ["`age`: age in **completed years** on 2026-01-01 (a member born on 2000-12-31 is 25; born on 2001-01-02 is 24), integer.",
     "`age_group`: `'Under 25'` if age < 25, `'25-34'` if 25 ≤ age ≤ 34, otherwise `'35+'`.",
     "`days_member`: days from `joined_on` to 2026-01-01 (`DATE - DATE`), integer.",
     "`member_months`: completed months of membership on 2026-01-01, integer (e.g. joined 2025-10-15 → 2 months)."],
    ["`age`: tuổi **tròn năm** tính đến 2026-01-01 (sinh ngày 2000-12-31 thì 25 tuổi; sinh 2001-01-02 thì 24 tuổi), số nguyên.",
     "`age_group`: `'Under 25'` nếu tuổi < 25, `'25-34'` nếu 25 ≤ tuổi ≤ 34, còn lại `'35+'`.",
     "`days_member`: số ngày từ `joined_on` đến 2026-01-01 (`DATE - DATE`), số nguyên.",
     "`member_months`: số tháng tham gia tròn tính đến 2026-01-01, số nguyên (ví dụ tham gia 2025-10-15 → 2 tháng)."],
    [("member_id", "member id", "mã thành viên"), ("age", "completed years", "tuổi tròn năm"),
     ("age_group", "Under 25 / 25-34 / 35+", "Under 25 / 25-34 / 35+"), ("days_member", "days since joining", "số ngày từ khi tham gia"),
     ("member_months", "completed months of membership", "số tháng tham gia tròn")],
    sql("""
        WITH a AS (
            SELECT
                member_id,
                joined_on,
                EXTRACT(YEAR FROM AGE(DATE '2026-01-01', birth_date))::int AS age,
                AGE(DATE '2026-01-01', joined_on)                         AS tenure
            FROM members
        )
        SELECT
            member_id,
            age,
            CASE WHEN age < 25 THEN 'Under 25' WHEN age <= 34 THEN '25-34' ELSE '35+' END AS age_group,
            DATE '2026-01-01' - joined_on                                                   AS days_member,
            (EXTRACT(YEAR FROM tenure) * 12 + EXTRACT(MONTH FROM tenure))::int             AS member_months
        FROM a
        ORDER BY member_id;
    """),
    [W("year_difference", "subtracts birth years: someone born on 2000-12-31 gets 26 instead of 25",
       "trừ năm sinh: người sinh 2000-12-31 thành 26 tuổi thay vì 25",
       sql("""
           SELECT member_id, (2026 - EXTRACT(YEAR FROM birth_date))::int AS age,
                  CASE WHEN 2026 - EXTRACT(YEAR FROM birth_date) < 25 THEN 'Under 25'
                       WHEN 2026 - EXTRACT(YEAR FROM birth_date) <= 34 THEN '25-34' ELSE '35+' END AS age_group,
                  DATE '2026-01-01' - joined_on AS days_member,
                  (EXTRACT(YEAR FROM AGE(DATE '2026-01-01', joined_on)) * 12 + EXTRACT(MONTH FROM AGE(DATE '2026-01-01', joined_on)))::int AS member_months
           FROM members ORDER BY member_id;
       """)),
     W("days_over_365", "divides days by 365 and truncates: leap years shift birthdays", "chia số ngày cho 365 rồi cắt: năm nhuận làm lệch ngày sinh",
       sql("""
           SELECT member_id, ((DATE '2026-01-01' - birth_date) / 365)::int AS age,
                  CASE WHEN (DATE '2026-01-01' - birth_date) / 365 < 25 THEN 'Under 25'
                       WHEN (DATE '2026-01-01' - birth_date) / 365 <= 34 THEN '25-34' ELSE '35+' END AS age_group,
                  DATE '2026-01-01' - joined_on AS days_member,
                  (EXTRACT(YEAR FROM AGE(DATE '2026-01-01', joined_on)) * 12 + EXTRACT(MONTH FROM AGE(DATE '2026-01-01', joined_on)))::int AS member_months
           FROM members ORDER BY member_id;
       """)),
     W("month_field_only", "member_months reads only the MONTH field of AGE and forgets the years",
       "member_months chỉ đọc phần MONTH của AGE, quên phần năm",
       sql("""
           SELECT member_id, EXTRACT(YEAR FROM AGE(DATE '2026-01-01', birth_date))::int AS age,
                  CASE WHEN EXTRACT(YEAR FROM AGE(DATE '2026-01-01', birth_date)) < 25 THEN 'Under 25'
                       WHEN EXTRACT(YEAR FROM AGE(DATE '2026-01-01', birth_date)) <= 34 THEN '25-34' ELSE '35+' END AS age_group,
                  DATE '2026-01-01' - joined_on AS days_member,
                  EXTRACT(MONTH FROM AGE(DATE '2026-01-01', joined_on))::int AS member_months
           FROM members ORDER BY member_id;
       """))],
    ["`AGE(later, earlier)` returns an interval in years, months and days that respects calendar months and leap years.",
     "`EXTRACT(YEAR FROM AGE(...))` = completed years; total months = years × 12 + months.",
     "`DATE - DATE` returns whole days as an integer."],
    ["`AGE(sau, trước)` trả về khoảng thời gian theo năm, tháng, ngày, tính đúng tháng lịch và năm nhuận.",
     "`EXTRACT(YEAR FROM AGE(...))` = số năm tròn; tổng số tháng = năm × 12 + tháng.",
     "`DATE - DATE` trả về số ngày nguyên."],
    "Which age group is the core of the loyalty program, and are young members newer to it?",
    "Nhóm tuổi nào là nòng cốt của chương trình, và thành viên trẻ có phải là người mới tham gia không?",
    tags=["age", "interval", "date-functions", "case-when"], sort_en="By `member_id` ascending.", sort_vi="Theo `member_id` tăng dần.",
)

# ---------------------------------------------------------------- 227 quarter labels with TO_CHAR


def _m227(rng, t):
    start, days = {"visible": ("2025-08-10", 260), "sample_2": ("2025-05-01", 330), "sample_3": ("2025-10-01", 200),
                   "hidden_1": ("2025-01-15", 420)}[t]
    return {"orders": _orders(rng, t, d(start), days, size(t, (20, 26), (150, 240), rng))}


P227 = S(
    "227", "quarterly-report-labels", "Quarterly Report Labels", "Nhãn báo cáo theo quý", "medium",
    CTX_EN + " The finance deck labels periods like `2025-Q4`.",
    CTX_VI + " Bộ slide tài chính ghi kỳ dạng `2025-Q4`.",
    {"orders": ORDERS}, _m227,
    ["Only **completed** orders count.",
     "`quarter_label`: year and quarter of `ordered_at` in the form `YYYY-Qn`, e.g. `2025-Q4`, `2026-Q1` "
     "(`TO_CHAR(ordered_at, 'YYYY-\"Q\"Q')`).",
     "`first_day`: first day of the quarter, type DATE.",
     "`orders`, `revenue` per quarter."],
    ["Chỉ tính đơn **completed**.",
     "`quarter_label`: năm và quý của `ordered_at` dạng `YYYY-Qn`, ví dụ `2025-Q4`, `2026-Q1` "
     "(`TO_CHAR(ordered_at, 'YYYY-\"Q\"Q')`).",
     "`first_day`: ngày đầu quý, kiểu DATE.",
     "`orders`, `revenue` theo quý."],
    [("quarter_label", "YYYY-Qn", "YYYY-Qn"), ("first_day", "first day of the quarter", "ngày đầu quý"),
     ("orders", "completed orders", "số đơn hoàn thành"), ("revenue", "sum of amount", "tổng amount")],
    sql("""
        SELECT
            TO_CHAR(ordered_at, 'YYYY-"Q"Q')         AS quarter_label,
            DATE_TRUNC('quarter', ordered_at)::date  AS first_day,
            COUNT(*)                                 AS orders,
            SUM(amount)                              AS revenue
        FROM orders
        WHERE status = 'completed'
        GROUP BY 1, 2
        ORDER BY first_day;
    """),
    [W("quarter_only", "labels with the quarter number only, so Q1 of two years merges",
       "nhãn chỉ có số quý nên Q1 của hai năm bị gộp",
       sql("""
           SELECT 'Q' || EXTRACT(QUARTER FROM ordered_at) AS quarter_label, MIN(DATE_TRUNC('quarter', ordered_at)::date) AS first_day,
                  COUNT(*) AS orders, SUM(amount) AS revenue
           FROM orders WHERE status = 'completed' GROUP BY 1 ORDER BY 2;
       """)),
     W("q_unquoted", "writes `'YYYY-QQ'`: the second Q is also a quarter pattern (`2025-44`)",
       "viết `'YYYY-QQ'`: chữ Q thứ hai cũng là mẫu quý (`2025-44`)",
       sql("""
           SELECT TO_CHAR(ordered_at, 'YYYY-QQ') AS quarter_label, DATE_TRUNC('quarter', ordered_at)::date AS first_day,
                  COUNT(*) AS orders, SUM(amount) AS revenue
           FROM orders WHERE status = 'completed' GROUP BY 1, 2 ORDER BY 2;
       """)),
     W("month_trunc", "first_day truncates to the month, splitting each quarter into months",
       "first_day cắt theo tháng nên mỗi quý bị tách thành từng tháng",
       sql("""
           SELECT TO_CHAR(ordered_at, 'YYYY-"Q"Q') AS quarter_label, DATE_TRUNC('month', ordered_at)::date AS first_day,
                  COUNT(*) AS orders, SUM(amount) AS revenue
           FROM orders WHERE status = 'completed' GROUP BY 1, 2 ORDER BY 2, 1;
       """))],
    ["In a TO_CHAR pattern, text in double quotes is copied as is: `\"Q\"` prints the letter Q, a bare `Q` prints the quarter number.",
     "`DATE_TRUNC('quarter', ...)` gives the first day of the quarter.", "Group by both and sort by the date, not by the label."],
    ["Trong mẫu TO_CHAR, chữ trong dấu ngoặc kép được in nguyên văn: `\"Q\"` in ra chữ Q, `Q` đứng riêng in ra số quý.",
     "`DATE_TRUNC('quarter', ...)` cho ngày đầu quý.", "GROUP BY cả hai, sắp xếp theo ngày chứ không theo nhãn."],
    "Is the fourth quarter the strongest every year, or did one year break the pattern?",
    "Quý 4 có luôn là quý mạnh nhất không, hay có năm nào khác thường?",
    tags=["to-char", "date-trunc", "date-functions"], sort_en="By `first_day` ascending.", sort_vi="Theo `first_day` tăng dần.",
)

# ---------------------------------------------------------------- 228 store activity span


def _m228(rng, t):
    s, days = _span(t)
    return {"orders": _orders(rng, t, d(s), days, size(t, (20, 26), (150, 240), rng))}


P228 = S(
    "228", "store-activity-span", "Store Activity Span", "Khoảng hoạt động của cửa hàng", "medium",
    CTX_EN, CTX_VI, {"orders": ORDERS}, _m228,
    ["Only **completed** orders count.",
     "Per store: `first_day` and `last_day` = first and last calendar day (DATE) with a completed order.",
     "`span_days`: number of calendar days from `first_day` to `last_day` **counting both ends** (same day → 1).",
     "`active_days`: number of different days with at least one completed order.",
     "`orders_per_active_day`: completed orders / active_days, rounded to 2 decimals."],
    ["Chỉ tính đơn **completed**.",
     "Theo cửa hàng: `first_day` và `last_day` = ngày (DATE) đầu tiên và cuối cùng có đơn hoàn thành.",
     "`span_days`: số ngày lịch từ `first_day` đến `last_day` **tính cả hai đầu** (cùng một ngày → 1).",
     "`active_days`: số ngày khác nhau có ít nhất một đơn hoàn thành.",
     "`orders_per_active_day`: số đơn hoàn thành / active_days, làm tròn 2 chữ số."],
    [("store", "store name", "tên cửa hàng"), ("first_day", "first day with an order", "ngày đầu có đơn"),
     ("last_day", "last day with an order", "ngày cuối có đơn"), ("span_days", "days from first to last, both included", "số ngày từ đầu đến cuối, tính cả hai đầu"),
     ("active_days", "distinct days with orders", "số ngày có đơn"), ("orders_per_active_day", "orders / active_days, 2 decimals", "số đơn / active_days, 2 chữ số")],
    sql("""
        SELECT
            store,
            MIN(ordered_at::date)                                       AS first_day,
            MAX(ordered_at::date)                                       AS last_day,
            MAX(ordered_at::date) - MIN(ordered_at::date) + 1           AS span_days,
            COUNT(DISTINCT ordered_at::date)                            AS active_days,
            ROUND(COUNT(*)::numeric / COUNT(DISTINCT ordered_at::date), 2) AS orders_per_active_day
        FROM orders
        WHERE status = 'completed'
        GROUP BY store
        ORDER BY store;
    """),
    [W("no_plus_one", "span_days forgets to count the first day (+1)", "span_days quên tính ngày đầu (+1)",
       sql("""
           SELECT store, MIN(ordered_at::date) AS first_day, MAX(ordered_at::date) AS last_day,
                  MAX(ordered_at::date) - MIN(ordered_at::date) AS span_days, COUNT(DISTINCT ordered_at::date) AS active_days,
                  ROUND(COUNT(*)::numeric / COUNT(DISTINCT ordered_at::date), 2) AS orders_per_active_day
           FROM orders WHERE status = 'completed' GROUP BY store ORDER BY store;
       """)),
     W("distinct_timestamps", "counts distinct timestamps instead of distinct days", "đếm timestamp khác nhau thay vì ngày khác nhau",
       sql("""
           SELECT store, MIN(ordered_at::date) AS first_day, MAX(ordered_at::date) AS last_day,
                  MAX(ordered_at::date) - MIN(ordered_at::date) + 1 AS span_days, COUNT(DISTINCT ordered_at) AS active_days,
                  ROUND(COUNT(*)::numeric / COUNT(DISTINCT ordered_at), 2) AS orders_per_active_day
           FROM orders WHERE status = 'completed' GROUP BY store ORDER BY store;
       """)),
     W("integer_ratio", "integer division truncates orders_per_active_day", "chia số nguyên làm mất phần thập phân của orders_per_active_day",
       sql("""
           SELECT store, MIN(ordered_at::date) AS first_day, MAX(ordered_at::date) AS last_day,
                  MAX(ordered_at::date) - MIN(ordered_at::date) + 1 AS span_days, COUNT(DISTINCT ordered_at::date) AS active_days,
                  ROUND(COUNT(*) / COUNT(DISTINCT ordered_at::date), 2) AS orders_per_active_day
           FROM orders WHERE status = 'completed' GROUP BY store ORDER BY store;
       """))],
    ["Cast `ordered_at::date` so that times on the same day collapse to one value.",
     "`last - first + 1` counts both ends; `COUNT(DISTINCT day)` counts active days.",
     "Cast one side to numeric before dividing to keep decimals."],
    ["Ép `ordered_at::date` để các giờ trong cùng một ngày thành một giá trị.",
     "`cuối - đầu + 1` tính cả hai đầu; `COUNT(DISTINCT ngày)` đếm số ngày hoạt động.",
     "Ép một vế về numeric trước khi chia để giữ phần thập phân."],
    "Which store is open long but sells on few days, and which is busy on every day it trades?",
    "Cửa hàng nào hoạt động lâu nhưng ít ngày có đơn, cửa hàng nào ngày nào cũng bận?",
    tags=["date-functions", "count-distinct", "min-max"], sort_en="By `store` ascending.", sort_vi="Theo `store` tăng dần.",
)

PROBLEMS = [P221, P222, P223, P224, P225, P226, P227, P228]
