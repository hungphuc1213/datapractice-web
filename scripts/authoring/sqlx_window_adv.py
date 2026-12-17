# scripts/authoring/sqlx_window_adv.py
"""Intermediate SQL, topic "Advanced Window Functions": sql-621 … sql-628.
Fictional companies: PlayNow (mobile game studio) and FreshBox (meal-kit delivery). All data invented."""

from __future__ import annotations

from datetime import datetime, timedelta

from sql_authoring import S, W, sql
from sqlx_common import d, iso, pick, ri, size

TOPIC = "sql-window-advanced"

FRESH_EN = ("You are a Data Analyst at FreshBox, a fictional meal-kit delivery company with kitchens in several cities.")
FRESH_VI = ("Bạn là Data Analyst tại FreshBox, một công ty giao bộ nguyên liệu nấu ăn giả lập có bếp ở nhiều thành phố.")
PLAY_EN = ("You are a Data Analyst at PlayNow, a fictional mobile game studio. The app logs every time a player opens the game.")
PLAY_VI = ("Bạn là Data Analyst tại PlayNow, một studio game di động giả lập. App ghi lại mỗi lần người chơi mở game.")

# ---------------------------------------------------------------- 621 RANGE frame over calendar days

DAILY = [("kitchen", "TEXT", "kitchen name", "tên bếp"),
         ("day", "DATE", "day (days without orders have no row)", "ngày (ngày không có đơn thì không có dòng)"),
         ("boxes", "INTEGER", "meal boxes delivered that day", "số hộp giao trong ngày")]


def _m621(rng, t):
    rows = []
    for k in ["Lumora", "Brightwater"] + (["Harbor"] if t != "visible" else []):
        day = d("2026-02-01")
        for _ in range(size(t, (8, 9), (25, 40), rng)):
            day = day + timedelta(days=pick(rng, [1, 1, 1, 2, 3, 5]))  # gaps
            rows.append((k, iso(day), ri(rng, 5, 60)))
    return {"daily_boxes": rows}


P621 = S(
    "621", "rolling-seven-calendar-days", "Rolling 7 Calendar Days", "Cửa sổ trượt 7 ngày lịch", "medium",
    FRESH_EN + " `daily_boxes` has one row per kitchen and day **with deliveries**; a day without deliveries has no row.",
    FRESH_VI + " `daily_boxes` có một dòng cho mỗi bếp và mỗi ngày **có giao hàng**; ngày không giao thì không có dòng.",
    {"daily_boxes": DAILY}, _m621,
    ["For each row: `boxes_7d` = boxes of the same kitchen over the **7 calendar days** ending on `day` (day − 6 … day). "
     "Missing days count as 0, so with gaps the window can hold fewer than 7 rows.",
     "Use a `RANGE` frame on the date (`RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW`), not `ROWS`."],
    ["Với mỗi dòng: `boxes_7d` = số hộp của cùng bếp trong **7 ngày lịch** kết thúc ở `day` (day − 6 … day). "
     "Ngày thiếu tính là 0, nên khi có khoảng trống cửa sổ có thể ít hơn 7 dòng.",
     "Dùng frame `RANGE` trên ngày (`RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW`), không dùng `ROWS`."],
    [("kitchen", "kitchen", "bếp"), ("day", "day", "ngày"), ("boxes", "boxes that day", "số hộp trong ngày"),
     ("boxes_7d", "boxes in the 7 calendar days ending that day", "số hộp trong 7 ngày lịch kết thúc ở ngày đó")],
    sql("""
        SELECT
            kitchen, day, boxes,
            SUM(boxes) OVER (
                PARTITION BY kitchen
                ORDER BY day
                RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW
            ) AS boxes_7d
        FROM daily_boxes
        ORDER BY kitchen, day;
    """),
    [W("rows_frame", "ROWS 6 PRECEDING takes the last 7 rows, which can span more than 7 days", "ROWS 6 PRECEDING lấy 7 dòng gần nhất, có thể trải hơn 7 ngày",
       sql("""
           SELECT kitchen, day, boxes, SUM(boxes) OVER (PARTITION BY kitchen ORDER BY day ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS boxes_7d
           FROM daily_boxes ORDER BY kitchen, day;
       """)),
     W("seven_days_back", "INTERVAL '7 days' PRECEDING makes an 8-day window", "INTERVAL '7 days' PRECEDING tạo cửa sổ 8 ngày",
       sql("""
           SELECT kitchen, day, boxes, SUM(boxes) OVER (PARTITION BY kitchen ORDER BY day RANGE BETWEEN INTERVAL '7 days' PRECEDING AND CURRENT ROW) AS boxes_7d
           FROM daily_boxes ORDER BY kitchen, day;
       """)),
     W("no_partition", "no PARTITION BY: the window mixes kitchens", "thiếu PARTITION BY: cửa sổ trộn các bếp",
       sql("""
           SELECT kitchen, day, boxes, SUM(boxes) OVER (ORDER BY day RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW) AS boxes_7d
           FROM daily_boxes ORDER BY kitchen, day;
       """))],
    ["`ROWS` counts rows; `RANGE` with an INTERVAL offset compares the ORDER BY **values** (here dates).",
     "`RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW` = every row whose day is within the 6 days before, plus today.",
     "Partition by kitchen so each kitchen has its own window."],
    ["`ROWS` đếm theo dòng; `RANGE` với độ lệch INTERVAL so sánh **giá trị** của ORDER BY (ở đây là ngày).",
     "`RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW` = mọi dòng có ngày trong 6 ngày trước đó, cộng hôm nay.",
     "PARTITION BY kitchen để mỗi bếp có cửa sổ riêng."],
    "Which kitchen's weekly volume is trending up, and would a row-based window have exaggerated it?",
    "Sản lượng tuần của bếp nào đang tăng, và cửa sổ theo dòng có thổi phồng xu hướng đó không?",
    tags=["window-function", "range-frame", "moving-sum"], sort_en="By `kitchen`, then `day` ascending.", sort_vi="Theo `kitchen`, rồi `day` tăng dần.",
)

# ---------------------------------------------------------------- 622 PERCENT_RANK / CUME_DIST

KITS = [("kit_id", "INTEGER", "meal kit id", "mã bộ nguyên liệu"),
        ("cuisine", "TEXT", "cuisine", "ẩm thực"),
        ("orders", "INTEGER", "orders last month", "số đơn tháng trước")]


def _m622(rng, t):
    rows = []
    for k in range(1, size(t, (12, 14), (50, 80), rng) + 1):
        rows.append((k, pick(rng, ["Vietnamese", "Korean", "Italian"]), pick(rng, [40, 55, 55, 70, 90, 90, 120, 150, 200])))
    return {"kits": rows}


P622 = S(
    "622", "kit-percentiles", "Kit Popularity Percentiles", "Phân vị độ phổ biến của bộ nguyên liệu", "medium",
    FRESH_EN + " Menu managers compare each kit with the other kits of the same cuisine.",
    FRESH_VI + " Quản lý thực đơn so sánh từng bộ với các bộ cùng ẩm thực.",
    {"kits": KITS}, _m622,
    ["Within each cuisine, ordered by `orders` ascending:",
     "`pct_rank` = `PERCENT_RANK()` (0 for the lowest, 1 for the highest; ties share a value), rounded to 3 decimals;",
     "`cume_dist` = `CUME_DIST()` (share of kits with orders ≤ this kit's), rounded to 3 decimals;",
     "`top_quartile`: `'yes'` when cume_dist > 0.75, otherwise `'no'`."],
    ["Trong mỗi ẩm thực, sắp theo `orders` tăng dần:",
     "`pct_rank` = `PERCENT_RANK()` (0 cho bộ thấp nhất, 1 cho bộ cao nhất; bằng nhau thì cùng giá trị), làm tròn 3 chữ số;",
     "`cume_dist` = `CUME_DIST()` (tỉ lệ bộ có orders ≤ orders của bộ này), làm tròn 3 chữ số;",
     "`top_quartile`: `'yes'` khi cume_dist > 0.75, ngược lại `'no'`."],
    [("kit_id", "kit id", "mã bộ"), ("cuisine", "cuisine", "ẩm thực"), ("orders", "orders", "số đơn"),
     ("pct_rank", "PERCENT_RANK, 3 decimals", "PERCENT_RANK, 3 chữ số"), ("cume_dist", "CUME_DIST, 3 decimals", "CUME_DIST, 3 chữ số"),
     ("top_quartile", "'yes' / 'no'", "'yes' / 'no'")],
    sql("""
        WITH r AS (
            SELECT kit_id, cuisine, orders,
                   PERCENT_RANK() OVER (PARTITION BY cuisine ORDER BY orders) AS pr,
                   CUME_DIST()    OVER (PARTITION BY cuisine ORDER BY orders) AS cd
            FROM kits
        )
        SELECT kit_id, cuisine, orders,
               ROUND(pr::numeric, 3) AS pct_rank,
               ROUND(cd::numeric, 3) AS cume_dist,
               CASE WHEN cd > 0.75 THEN 'yes' ELSE 'no' END AS top_quartile
        FROM r
        ORDER BY cuisine, orders, kit_id;
    """),
    [W("rank_over_count", "RANK / COUNT is not PERCENT_RANK (it never reaches 0)", "RANK / COUNT không phải PERCENT_RANK (không bao giờ bằng 0)",
       sql("""
           WITH r AS (SELECT kit_id, cuisine, orders, RANK() OVER (PARTITION BY cuisine ORDER BY orders)::numeric / COUNT(*) OVER (PARTITION BY cuisine) AS pr,
                             CUME_DIST() OVER (PARTITION BY cuisine ORDER BY orders) AS cd FROM kits)
           SELECT kit_id, cuisine, orders, ROUND(pr, 3) AS pct_rank, ROUND(cd::numeric, 3) AS cume_dist,
                  CASE WHEN cd > 0.75 THEN 'yes' ELSE 'no' END AS top_quartile FROM r ORDER BY cuisine, orders, kit_id;
       """)),
     W("row_number_cume", "ROW_NUMBER / COUNT splits ties, so tied kits get different values", "ROW_NUMBER / COUNT tách các bộ bằng nhau thành giá trị khác nhau",
       sql("""
           WITH r AS (SELECT kit_id, cuisine, orders, PERCENT_RANK() OVER (PARTITION BY cuisine ORDER BY orders) AS pr,
                             ROW_NUMBER() OVER (PARTITION BY cuisine ORDER BY orders, kit_id)::numeric / COUNT(*) OVER (PARTITION BY cuisine) AS cd FROM kits)
           SELECT kit_id, cuisine, orders, ROUND(pr::numeric, 3) AS pct_rank, ROUND(cd, 3) AS cume_dist,
                  CASE WHEN cd > 0.75 THEN 'yes' ELSE 'no' END AS top_quartile FROM r ORDER BY cuisine, orders, kit_id;
       """)),
     W("whole_menu", "ranks across the whole menu instead of within the cuisine", "xếp hạng trên toàn thực đơn thay vì trong từng ẩm thực",
       sql("""
           WITH r AS (SELECT kit_id, cuisine, orders, PERCENT_RANK() OVER (ORDER BY orders) AS pr, CUME_DIST() OVER (ORDER BY orders) AS cd FROM kits)
           SELECT kit_id, cuisine, orders, ROUND(pr::numeric, 3) AS pct_rank, ROUND(cd::numeric, 3) AS cume_dist,
                  CASE WHEN cd > 0.75 THEN 'yes' ELSE 'no' END AS top_quartile FROM r ORDER BY cuisine, orders, kit_id;
       """))],
    ["`PERCENT_RANK() = (rank − 1) / (rows − 1)`; `CUME_DIST() = rows with a value ≤ current / rows`. Both treat ties equally.",
     "They return double precision: cast to numeric before ROUND with decimals.", "Compute them in a CTE, then derive the flag."],
    ["`PERCENT_RANK() = (hạng − 1) / (số dòng − 1)`; `CUME_DIST() = số dòng có giá trị ≤ dòng hiện tại / số dòng`. Cả hai xử lý đồng hạng như nhau.",
     "Hai hàm trả về double precision: ép sang numeric trước khi ROUND có số chữ số.", "Tính trong CTE, rồi suy ra cờ."],
    "Which kits are top-quartile in their cuisine but would look average on the whole menu?",
    "Bộ nào thuộc nhóm top trong ẩm thực của nó nhưng sẽ trông bình thường nếu xét cả thực đơn?",
    tags=["percent-rank", "cume-dist", "window-function"], sort_en="By `cuisine`, `orders`, then `kit_id` ascending.",
    sort_vi="Theo `cuisine`, `orders`, rồi `kit_id` tăng dần.",
)

# ---------------------------------------------------------------- 623 PERCENTILE_CONT median

DELIV = [("delivery_id", "INTEGER", "delivery id", "mã lượt giao"),
         ("city", "TEXT", "city", "thành phố"),
         ("minutes", "INTEGER", "delivery time in minutes", "thời gian giao (phút)")]


def _m623(rng, t):
    rows = []
    for k in range(1, size(t, (14, 17), (80, 140), rng) + 1):
        city = pick(rng, ["Lumora", "Brightwater", "Harbor"])
        m = ri(rng, 20, 50)
        if rng.random() < 0.12:
            m = ri(rng, 90, 180)  # outliers pull the mean up
        rows.append((k, city, m))
    return {"deliveries": rows}


P623 = S(
    "623", "median-delivery-time", "Median Delivery Time", "Thời gian giao trung vị", "medium",
    FRESH_EN + " A few deliveries got stuck in traffic for hours, so operations reports the **median**, not the mean.",
    FRESH_VI + " Vài lượt giao bị kẹt xe hàng giờ, nên bộ phận vận hành báo cáo **trung vị**, không dùng trung bình.",
    {"deliveries": DELIV}, _m623,
    ["Per city: `deliveries`, `median_minutes` = `PERCENTILE_CONT(0.5)` of minutes (with an even count it is the average of the "
     "two middle values), `p90_minutes` = `PERCENTILE_CONT(0.9)`, `avg_minutes` = mean. Round all three to 1 decimal."],
    ["Theo thành phố: `deliveries`, `median_minutes` = `PERCENTILE_CONT(0.5)` của minutes (số lượng chẵn thì là trung bình hai "
     "giá trị ở giữa), `p90_minutes` = `PERCENTILE_CONT(0.9)`, `avg_minutes` = trung bình. Làm tròn cả ba đến 1 chữ số."],
    [("city", "city", "thành phố"), ("deliveries", "deliveries", "số lượt giao"), ("median_minutes", "median, 1 decimal", "trung vị, 1 chữ số"),
     ("p90_minutes", "90th percentile, 1 decimal", "phân vị 90, 1 chữ số"), ("avg_minutes", "mean, 1 decimal", "trung bình, 1 chữ số")],
    sql("""
        SELECT
            city,
            COUNT(*) AS deliveries,
            ROUND((PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY minutes))::numeric, 1) AS median_minutes,
            ROUND((PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY minutes))::numeric, 1) AS p90_minutes,
            ROUND(AVG(minutes), 1)                                                     AS avg_minutes
        FROM deliveries
        GROUP BY city
        ORDER BY city;
    """),
    [W("percentile_disc", "PERCENTILE_DISC returns an existing value instead of interpolating", "PERCENTILE_DISC trả về một giá trị có sẵn thay vì nội suy",
       sql("""
           SELECT city, COUNT(*) AS deliveries, ROUND((PERCENTILE_DISC(0.5) WITHIN GROUP (ORDER BY minutes))::numeric, 1) AS median_minutes,
                  ROUND((PERCENTILE_DISC(0.9) WITHIN GROUP (ORDER BY minutes))::numeric, 1) AS p90_minutes, ROUND(AVG(minutes), 1) AS avg_minutes
           FROM deliveries GROUP BY city ORDER BY city;
       """)),
     W("mean_as_median", "uses the mean as the median", "dùng trung bình làm trung vị",
       sql("""
           SELECT city, COUNT(*) AS deliveries, ROUND(AVG(minutes), 1) AS median_minutes,
                  ROUND((PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY minutes))::numeric, 1) AS p90_minutes, ROUND(AVG(minutes), 1) AS avg_minutes
           FROM deliveries GROUP BY city ORDER BY city;
       """)),
     W("descending", "orders minutes descending, so 0.9 becomes the 10th percentile", "sắp minutes giảm dần nên 0.9 thành phân vị 10",
       sql("""
           SELECT city, COUNT(*) AS deliveries, ROUND((PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY minutes DESC))::numeric, 1) AS median_minutes,
                  ROUND((PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY minutes DESC))::numeric, 1) AS p90_minutes, ROUND(AVG(minutes), 1) AS avg_minutes
           FROM deliveries GROUP BY city ORDER BY city;
       """))],
    ["`PERCENTILE_CONT(p) WITHIN GROUP (ORDER BY col)` is an ordered-set aggregate: it works with GROUP BY like SUM.",
     "CONT interpolates between neighbours; DISC returns the first actual value at or above p.",
     "Cast the double-precision result to numeric before ROUND(…, 1)."],
    ["`PERCENTILE_CONT(p) WITHIN GROUP (ORDER BY cột)` là hàm tổng hợp có thứ tự: dùng với GROUP BY như SUM.",
     "CONT nội suy giữa hai giá trị kề nhau; DISC trả về giá trị thật đầu tiên từ mốc p trở lên.",
     "Ép kết quả double precision sang numeric trước ROUND(…, 1)."],
    "In which city does the mean hide a good typical delivery, and where is the slow tail a real problem?",
    "Ở thành phố nào trung bình che mất một lần giao điển hình tốt, và đâu là nơi phần đuôi chậm thật sự là vấn đề?",
    tags=["percentile-cont", "median", "ordered-set-aggregate"], sort_en="By `city` ascending.", sort_vi="Theo `city` tăng dần.",
)

# ---------------------------------------------------------------- 624 NTILE quartiles

SUBS = [("customer_id", "INTEGER", "customer id", "mã khách"),
        ("spend_90d", "INTEGER", "spend over the last 90 days (VND)", "chi tiêu 90 ngày qua (VND)")]


def _m624(rng, t):
    n = size(t, (10, 11), (45, 77), rng)
    return {"customers": [(k, ri(rng, 3, 60) * 50000) for k in range(1, n + 1)]}


P624 = S(
    "624", "spend-quartiles-with-ntile", "Spend Quartiles with NTILE", "Chia nhóm chi tiêu với NTILE", "easy",
    FRESH_EN + " Customers are split into four equal-size spend groups for a loyalty campaign.",
    FRESH_VI + " Khách được chia thành bốn nhóm chi tiêu có số người bằng nhau cho chiến dịch loyalty.",
    {"customers": SUBS}, _m624,
    ["`quartile`: `NTILE(4)` over customers ordered by `spend_90d` **descending** then `customer_id` ascending: 1 = biggest spenders. "
     "When the count is not divisible by 4 the first groups get one extra customer.",
     "`tier`: 1 → `'Gold'`, 2 → `'Silver'`, 3 → `'Bronze'`, 4 → `'Basic'`."],
    ["`quartile`: `NTILE(4)` trên khách sắp theo `spend_90d` **giảm dần** rồi `customer_id` tăng dần: 1 = nhóm chi nhiều nhất. "
     "Khi số khách không chia hết cho 4, các nhóm đầu có thêm một khách.",
     "`tier`: 1 → `'Gold'`, 2 → `'Silver'`, 3 → `'Bronze'`, 4 → `'Basic'`."],
    [("customer_id", "customer id", "mã khách"), ("spend_90d", "spend", "chi tiêu"), ("quartile", "1-4", "1-4"), ("tier", "Gold / Silver / Bronze / Basic", "Gold / Silver / Bronze / Basic")],
    sql("""
        WITH q AS (
            SELECT customer_id, spend_90d,
                   NTILE(4) OVER (ORDER BY spend_90d DESC, customer_id) AS quartile
            FROM customers
        )
        SELECT customer_id, spend_90d, quartile,
               CASE quartile WHEN 1 THEN 'Gold' WHEN 2 THEN 'Silver' WHEN 3 THEN 'Bronze' ELSE 'Basic' END AS tier
        FROM q
        ORDER BY quartile, spend_90d DESC, customer_id;
    """),
    [W("ascending", "orders ascending, so the smallest spenders become Gold", "sắp tăng dần nên khách chi ít nhất thành Gold",
       sql("""
           WITH q AS (SELECT customer_id, spend_90d, NTILE(4) OVER (ORDER BY spend_90d, customer_id) AS quartile FROM customers)
           SELECT customer_id, spend_90d, quartile, CASE quartile WHEN 1 THEN 'Gold' WHEN 2 THEN 'Silver' WHEN 3 THEN 'Bronze' ELSE 'Basic' END AS tier
           FROM q ORDER BY quartile, spend_90d DESC, customer_id;
       """)),
     W("value_buckets", "splits the spend range into 4 equal-width buckets instead of 4 equal-size groups",
       "chia khoảng chi tiêu thành 4 đoạn bằng nhau thay vì 4 nhóm có số người bằng nhau",
       sql("""
           WITH q AS (SELECT customer_id, spend_90d,
                             5 - WIDTH_BUCKET(spend_90d, (SELECT MIN(spend_90d) FROM customers), (SELECT MAX(spend_90d) + 1 FROM customers), 4) AS quartile
                      FROM customers)
           SELECT customer_id, spend_90d, quartile, CASE quartile WHEN 1 THEN 'Gold' WHEN 2 THEN 'Silver' WHEN 3 THEN 'Bronze' ELSE 'Basic' END AS tier
           FROM q ORDER BY quartile, spend_90d DESC, customer_id;
       """)),
     W("ties_by_id_desc", "breaks ties by customer_id descending", "tách đồng hạng theo customer_id giảm dần",
       sql("""
           WITH q AS (SELECT customer_id, spend_90d, NTILE(4) OVER (ORDER BY spend_90d DESC, customer_id DESC) AS quartile FROM customers)
           SELECT customer_id, spend_90d, quartile, CASE quartile WHEN 1 THEN 'Gold' WHEN 2 THEN 'Silver' WHEN 3 THEN 'Bronze' ELSE 'Basic' END AS tier
           FROM q ORDER BY quartile, spend_90d DESC, customer_id;
       """))],
    ["`NTILE(n)` deals the ordered rows into n groups of (almost) equal size.",
     "The direction of ORDER BY decides who lands in group 1; add a tie-breaker so the split is repeatable."],
    ["`NTILE(n)` chia các dòng đã sắp thành n nhóm có số lượng (gần) bằng nhau.",
     "Chiều của ORDER BY quyết định ai vào nhóm 1; thêm cột phụ để cách chia lặp lại được."],
    "How much of total spend comes from the Gold quarter?",
    "Nhóm Gold chiếm bao nhiêu phần tổng chi tiêu?",
    tags=["ntile", "window-function", "segmentation"], sort_en="By `quartile`, `spend_90d` descending, then `customer_id`.",
    sort_vi="Theo `quartile`, `spend_90d` giảm dần, rồi `customer_id`.",
)

# ---------------------------------------------------------------- 625 gaps & islands: login streaks

LOGINS = [("player_id", "INTEGER", "player id", "mã người chơi"),
          ("login_day", "DATE", "a day the player opened the game (one row per player and day)", "một ngày người chơi mở game (mỗi người, mỗi ngày một dòng)")]


def _m625(rng, t):
    rows = []
    for p in range(1, size(t, (3, 4), (12, 20), rng) + 1):
        day = d("2026-03-01") + timedelta(days=ri(rng, 0, 5))
        for _ in range(size(t, (5, 8), (6, 18), rng)):
            rows.append((p, iso(day)))
            day = day + timedelta(days=pick(rng, [1, 1, 1, 2, 4]))
    return {"logins": rows}


P625 = S(
    "625", "longest-login-streak", "Longest Login Streak", "Chuỗi đăng nhập dài nhất", "hard",
    PLAY_EN + " `logins` already keeps one row per player and day. A **streak** is a run of consecutive calendar days.",
    PLAY_VI + " Bảng `logins` đã giữ mỗi người chơi mỗi ngày một dòng. **Chuỗi** (streak) là các ngày lịch liên tiếp.",
    {"logins": LOGINS}, _m625,
    ["Per player: `longest_streak` = number of days of the longest run of consecutive days, and `streak_start` = first day of "
     "that run (if two runs are equally long, the earlier one).",
     "`active_days`: number of login days."],
    ["Theo người chơi: `longest_streak` = số ngày của chuỗi ngày liên tiếp dài nhất, và `streak_start` = ngày đầu của chuỗi đó "
     "(nếu hai chuỗi dài bằng nhau, lấy chuỗi sớm hơn).",
     "`active_days`: số ngày có đăng nhập."],
    [("player_id", "player id", "mã người chơi"), ("active_days", "login days", "số ngày đăng nhập"),
     ("longest_streak", "days in the longest run", "số ngày của chuỗi dài nhất"), ("streak_start", "first day of that run", "ngày đầu của chuỗi đó")],
    sql("""
        WITH g AS (
            SELECT player_id, login_day,
                   login_day - (ROW_NUMBER() OVER (PARTITION BY player_id ORDER BY login_day))::int AS grp
            FROM logins
        ), runs AS (
            SELECT player_id, MIN(login_day) AS run_start, COUNT(*) AS run_days
            FROM g
            GROUP BY player_id, grp
        ), best AS (
            SELECT player_id, run_start, run_days,
                   ROW_NUMBER() OVER (PARTITION BY player_id ORDER BY run_days DESC, run_start) AS rn,
                   SUM(run_days) OVER (PARTITION BY player_id) AS active_days
            FROM runs
        )
        SELECT player_id, active_days, run_days AS longest_streak, run_start AS streak_start
        FROM best
        WHERE rn = 1
        ORDER BY player_id;
    """),
    [W("days_not_streak", "reports the number of login days, not the longest run", "báo số ngày đăng nhập chứ không phải chuỗi dài nhất",
       sql("""
           SELECT player_id, COUNT(*) AS active_days, COUNT(*) AS longest_streak, MIN(login_day) AS streak_start
           FROM logins GROUP BY player_id ORDER BY player_id;
       """)),
     W("latest_run", "on equal length keeps the latest run instead of the earliest", "khi dài bằng nhau lại lấy chuỗi muộn nhất",
       sql("""
           WITH g AS (SELECT player_id, login_day, login_day - (ROW_NUMBER() OVER (PARTITION BY player_id ORDER BY login_day))::int AS grp FROM logins),
                runs AS (SELECT player_id, MIN(login_day) AS run_start, COUNT(*) AS run_days FROM g GROUP BY player_id, grp),
                best AS (SELECT player_id, run_start, run_days, ROW_NUMBER() OVER (PARTITION BY player_id ORDER BY run_days DESC, run_start DESC) AS rn,
                                SUM(run_days) OVER (PARTITION BY player_id) AS active_days FROM runs)
           SELECT player_id, active_days, run_days AS longest_streak, run_start AS streak_start FROM best WHERE rn = 1 ORDER BY player_id;
       """)),
     W("gap_two_ok", "lag test `<= 2 days` merges runs separated by one missing day", "điều kiện `<= 2 ngày` gộp các chuỗi cách nhau một ngày trống",
       sql("""
           WITH l AS (SELECT player_id, login_day, CASE WHEN login_day - LAG(login_day) OVER (PARTITION BY player_id ORDER BY login_day) <= 2 THEN 0 ELSE 1 END AS new_run FROM logins),
                g AS (SELECT player_id, login_day, SUM(new_run) OVER (PARTITION BY player_id ORDER BY login_day) AS grp FROM l),
                runs AS (SELECT player_id, MIN(login_day) AS run_start, COUNT(*) AS run_days FROM g GROUP BY player_id, grp),
                best AS (SELECT player_id, run_start, run_days, ROW_NUMBER() OVER (PARTITION BY player_id ORDER BY run_days DESC, run_start) AS rn,
                                SUM(run_days) OVER (PARTITION BY player_id) AS active_days FROM runs)
           SELECT player_id, active_days, run_days AS longest_streak, run_start AS streak_start FROM best WHERE rn = 1 ORDER BY player_id;
       """))],
    ["Gaps & islands trick: within a run of consecutive days, `day − ROW_NUMBER()` is constant; it changes after every gap.",
     "Group by that key to get one row per run (start, length).",
     "Pick the longest run per player with ROW_NUMBER ordered by length desc, start asc."],
    ["Mẹo gaps & islands: trong một chuỗi ngày liên tiếp, `ngày − ROW_NUMBER()` không đổi; nó thay đổi sau mỗi khoảng trống.",
     "GROUP BY theo khóa đó để có mỗi chuỗi một dòng (ngày bắt đầu, độ dài).",
     "Chọn chuỗi dài nhất của mỗi người bằng ROW_NUMBER sắp theo độ dài giảm dần, ngày bắt đầu tăng dần."],
    "How many players reach a 7-day streak, and when do streaks usually break?",
    "Bao nhiêu người chơi đạt chuỗi 7 ngày, và chuỗi thường đứt vào lúc nào?",
    tags=["gaps-and-islands", "row-number", "window-function"], sort_en="By `player_id` ascending.", sort_vi="Theo `player_id` tăng dần.",
)

# ---------------------------------------------------------------- 626 sessionization

OPENS = [("player_id", "INTEGER", "player id", "mã người chơi"),
         ("opened_at", "TIMESTAMP", "time the game was opened", "thời điểm mở game")]


def _m626(rng, t):
    rows = []
    for p in range(1, size(t, (3, 3), (10, 18), rng) + 1):
        at = datetime(2026, 3, 2, ri(rng, 7, 20), ri(rng, 0, 59))
        for _ in range(size(t, (5, 7), (5, 15), rng)):
            rows.append((p, iso(at)))
            at = at + timedelta(minutes=pick(rng, [3, 10, 25, 30, 30, 31, 45, 120, 600]))
    return {"app_opens": rows}


P626 = S(
    "626", "sessions-from-app-opens", "Sessions from App Opens", "Tách phiên chơi từ lượt mở app", "hard",
    PLAY_EN + " A **session** groups app opens of the same player that are **at most 30 minutes** apart; a gap of more than "
    "30 minutes starts a new session.",
    PLAY_VI + " Một **phiên** (session) gom các lượt mở app của cùng người chơi cách nhau **tối đa 30 phút**; khoảng cách hơn "
    "30 phút thì bắt đầu phiên mới.",
    {"app_opens": OPENS}, _m626,
    ["A gap of exactly 30 minutes stays in the same session; 31 minutes starts a new one.",
     "Per player: `sessions` (number of sessions), `opens` (number of app opens), `avg_opens_per_session` = opens / sessions, "
     "rounded to 2 decimals."],
    ["Khoảng cách đúng 30 phút vẫn cùng phiên; 31 phút thì sang phiên mới.",
     "Theo người chơi: `sessions` (số phiên), `opens` (số lượt mở app), `avg_opens_per_session` = opens / sessions, làm tròn 2 chữ số."],
    [("player_id", "player id", "mã người chơi"), ("sessions", "number of sessions", "số phiên"), ("opens", "app opens", "số lượt mở"),
     ("avg_opens_per_session", "opens / sessions, 2 decimals", "opens / sessions, 2 chữ số")],
    sql("""
        WITH f AS (
            SELECT player_id, opened_at,
                   CASE WHEN opened_at - LAG(opened_at) OVER (PARTITION BY player_id ORDER BY opened_at) <= INTERVAL '30 minutes'
                        THEN 0 ELSE 1 END AS new_session
            FROM app_opens
        )
        SELECT player_id,
               SUM(new_session)                                  AS sessions,
               COUNT(*)                                          AS opens,
               ROUND(COUNT(*)::numeric / SUM(new_session), 2)    AS avg_opens_per_session
        FROM f
        GROUP BY player_id
        ORDER BY player_id;
    """),
    [W("strict_gap", "`< 30 minutes`: a gap of exactly 30 minutes starts a new session", "`< 30 phút`: khoảng đúng 30 phút bị tách phiên mới",
       sql("""
           WITH f AS (SELECT player_id, opened_at, CASE WHEN opened_at - LAG(opened_at) OVER (PARTITION BY player_id ORDER BY opened_at) < INTERVAL '30 minutes' THEN 0 ELSE 1 END AS new_session FROM app_opens)
           SELECT player_id, SUM(new_session) AS sessions, COUNT(*) AS opens, ROUND(COUNT(*)::numeric / SUM(new_session), 2) AS avg_opens_per_session
           FROM f GROUP BY player_id ORDER BY player_id;
       """)),
     W("no_partition", "LAG without PARTITION BY compares with another player's open", "LAG không có PARTITION BY so với lượt mở của người khác",
       sql("""
           WITH f AS (SELECT player_id, opened_at, CASE WHEN opened_at - LAG(opened_at) OVER (ORDER BY opened_at) <= INTERVAL '30 minutes' THEN 0 ELSE 1 END AS new_session FROM app_opens)
           SELECT player_id, SUM(new_session) AS sessions, COUNT(*) AS opens, ROUND(COUNT(*)::numeric / SUM(new_session), 2) AS avg_opens_per_session
           FROM f GROUP BY player_id ORDER BY player_id;
       """)),
     W("first_open_not_counted", "the first open (LAG is NULL) does not start a session", "lượt mở đầu tiên (LAG là NULL) không được tính là bắt đầu phiên",
       sql("""
           WITH f AS (SELECT player_id, opened_at, CASE WHEN opened_at - LAG(opened_at) OVER (PARTITION BY player_id ORDER BY opened_at) > INTERVAL '30 minutes' THEN 1 ELSE 0 END AS new_session FROM app_opens)
           SELECT player_id, SUM(new_session) AS sessions, COUNT(*) AS opens, ROUND(COUNT(*)::numeric / NULLIF(SUM(new_session), 0), 2) AS avg_opens_per_session
           FROM f GROUP BY player_id ORDER BY player_id;
       """))],
    ["`LAG(opened_at)` per player gives the previous open; the difference is an INTERVAL.",
     "Flag 1 when there is no previous open (NULL) or the gap is more than 30 minutes; a CASE whose test is NULL goes to ELSE.",
     "The number of sessions is the sum of the flags."],
    ["`LAG(opened_at)` theo người chơi cho lượt mở trước; hiệu là một INTERVAL.",
     "Gắn cờ 1 khi không có lượt mở trước (NULL) hoặc khoảng cách hơn 30 phút; CASE có điều kiện NULL sẽ rơi vào ELSE.",
     "Số phiên là tổng các cờ."],
    "Do players come back several times a day in short sessions, or play once for a long time?",
    "Người chơi quay lại nhiều lần trong ngày với phiên ngắn, hay chơi một lần thật lâu?",
    tags=["sessionization", "lag", "window-function"], sort_en="By `player_id` ascending.", sort_vi="Theo `player_id` tăng dần.",
)

# ---------------------------------------------------------------- 627 latest record per key

ADDR = [("change_id", "INTEGER", "change id (increases with every change)", "mã lần thay đổi (tăng dần theo mỗi lần đổi)"),
        ("customer_id", "INTEGER", "customer", "khách hàng"),
        ("address", "TEXT", "delivery address", "địa chỉ giao hàng"),
        ("updated_at", "TIMESTAMP", "time of the change (two changes can share a timestamp)", "thời điểm thay đổi (hai lần đổi có thể cùng thời điểm)")]

STREETS = ["12 Le Loi", "45 Tran Hung Dao", "7 Nguyen Hue", "88 Hai Ba Trung", "3 Ly Thuong Kiet", "21 Pasteur", "9 Vo Van Tan"]


def _m627(rng, t):
    rows, cid = [], 1
    for c in range(1, size(t, (5, 6), (25, 45), rng) + 1):
        at = datetime(2025, ri(rng, 1, 12), ri(rng, 1, 28), ri(rng, 8, 20), 0)
        for _ in range(ri(rng, 1, 4)):
            rows.append([cid, c, pick(rng, STREETS), at])
            cid += 1
            at = at if rng.random() < 0.3 else at + timedelta(days=ri(rng, 1, 90))  # same timestamp sometimes
    rng.shuffle(rows)
    return {"address_changes": [(r[0], r[1], r[2], iso(r[3])) for r in rows]}


P627 = S(
    "627", "current-address-per-customer", "Current Address per Customer", "Địa chỉ hiện tại của mỗi khách", "medium",
    FRESH_EN + " Every address change is stored as a new row of `address_changes`; the delivery app needs the **current** address.",
    FRESH_VI + " Mỗi lần đổi địa chỉ được lưu thành một dòng mới của `address_changes`; app giao hàng cần địa chỉ **hiện tại**.",
    {"address_changes": ADDR}, _m627,
    ["The current address of a customer is the change with the latest `updated_at`; when two changes share that timestamp, "
     "the one with the larger `change_id` wins.",
     "Exactly one row per customer. `changes`: number of rows of that customer."],
    ["Địa chỉ hiện tại của khách là lần đổi có `updated_at` muộn nhất; khi hai lần đổi cùng thời điểm đó, "
     "lần có `change_id` lớn hơn được chọn.",
     "Đúng một dòng cho mỗi khách. `changes`: số dòng của khách đó."],
    [("customer_id", "customer id", "mã khách"), ("address", "current address", "địa chỉ hiện tại"),
     ("updated_at", "time of that change", "thời điểm của lần đổi đó"), ("changes", "number of changes", "số lần đổi")],
    sql("""
        WITH r AS (
            SELECT customer_id, address, updated_at,
                   ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC, change_id DESC) AS rn,
                   COUNT(*)     OVER (PARTITION BY customer_id) AS changes
            FROM address_changes
        )
        SELECT customer_id, address, updated_at, changes
        FROM r
        WHERE rn = 1
        ORDER BY customer_id;
    """),
    [W("max_join", "joins on MAX(updated_at): a tie returns two rows for one customer", "JOIN theo MAX(updated_at): đồng thời điểm trả hai dòng cho một khách",
       sql("""
           WITH m AS (SELECT customer_id, MAX(updated_at) AS last_at, COUNT(*) AS changes FROM address_changes GROUP BY customer_id)
           SELECT a.customer_id, a.address, a.updated_at, m.changes FROM address_changes a
           JOIN m ON m.customer_id = a.customer_id AND m.last_at = a.updated_at ORDER BY a.customer_id;
       """)),
     W("rank_ties", "RANK keeps every row tied at rank 1", "RANK giữ mọi dòng đồng hạng 1",
       sql("""
           WITH r AS (SELECT customer_id, address, updated_at, RANK() OVER (PARTITION BY customer_id ORDER BY updated_at DESC) AS rn,
                             COUNT(*) OVER (PARTITION BY customer_id) AS changes FROM address_changes)
           SELECT customer_id, address, updated_at, changes FROM r WHERE rn = 1 ORDER BY customer_id;
       """)),
     W("tie_smaller_id", "on a tie keeps the smaller change_id", "khi đồng thời điểm lại lấy change_id nhỏ hơn",
       sql("""
           WITH r AS (SELECT customer_id, address, updated_at, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC, change_id) AS rn,
                             COUNT(*) OVER (PARTITION BY customer_id) AS changes FROM address_changes)
           SELECT customer_id, address, updated_at, changes FROM r WHERE rn = 1 ORDER BY customer_id;
       """))],
    ["Number the rows of each customer from newest to oldest with ROW_NUMBER; the tie-breaker makes the order unique.",
     "Keep `rn = 1`. ROW_NUMBER never repeats a number, unlike RANK.", "A window COUNT gives the number of changes without a second query."],
    ["Đánh số các dòng của mỗi khách từ mới đến cũ bằng ROW_NUMBER; cột phụ làm thứ tự là duy nhất.",
     "Giữ `rn = 1`. ROW_NUMBER không bao giờ lặp số, khác với RANK.", "COUNT dạng window cho số lần đổi mà không cần query thứ hai."],
    "How often do customers change address, and could old addresses explain failed deliveries?",
    "Khách đổi địa chỉ thường xuyên đến mức nào, và địa chỉ cũ có giải thích được các lần giao thất bại?",
    tags=["row-number", "deduplication", "window-function"], sort_en="By `customer_id` ascending.", sort_vi="Theo `customer_id` tăng dần.",
)

# ---------------------------------------------------------------- 628 Pareto ABC

PRODUCTS = [("product_id", "INTEGER", "product id", "mã sản phẩm"),
            ("revenue", "INTEGER", "revenue last quarter (VND)", "doanh thu quý trước (VND)")]


def _m628(rng, t):
    n = size(t, (10, 12), (40, 70), rng)
    vals = [pick(rng, [5, 8, 8, 12, 20, 20, 35, 60, 90, 150]) * 1000000 for _ in range(n)]
    return {"products": [(k, v) for k, v in enumerate(vals, 1)]}


P628 = S(
    "628", "pareto-abc-classes", "Pareto ABC Classes", "Phân loại ABC theo Pareto", "hard",
    FRESH_EN + " Purchasing classifies products with the Pareto (ABC) rule.",
    FRESH_VI + " Bộ phận mua hàng phân loại sản phẩm theo quy tắc Pareto (ABC).",
    {"products": PRODUCTS}, _m628,
    ["Sort products by `revenue` descending, then `product_id` ascending.",
     "`cum_share`: running total of revenue in that order (**row by row**: products with equal revenue do not share a value) "
     "/ total revenue × 100, rounded to 2 decimals.",
     "`abc_class`: `'A'` while cum_share ≤ 80, `'B'` while ≤ 95, otherwise `'C'` (use the unrounded share)."],
    ["Sắp sản phẩm theo `revenue` giảm dần, rồi `product_id` tăng dần.",
     "`cum_share`: tổng lũy kế doanh thu theo thứ tự đó (**từng dòng một**: sản phẩm bằng doanh thu không dùng chung giá trị) "
     "/ tổng doanh thu × 100, làm tròn 2 chữ số.",
     "`abc_class`: `'A'` khi cum_share ≤ 80, `'B'` khi ≤ 95, còn lại `'C'` (dùng tỉ lệ chưa làm tròn)."],
    [("product_id", "product id", "mã sản phẩm"), ("revenue", "revenue", "doanh thu"), ("cum_share", "running % of revenue, 2 decimals", "% lũy kế, 2 chữ số"),
     ("abc_class", "A / B / C", "A / B / C")],
    sql("""
        WITH c AS (
            SELECT product_id, revenue,
                   SUM(revenue) OVER (ORDER BY revenue DESC, product_id
                                      ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) * 100.0
                   / SUM(revenue) OVER () AS share
            FROM products
        )
        SELECT product_id, revenue, ROUND(share, 2) AS cum_share,
               CASE WHEN share <= 80 THEN 'A' WHEN share <= 95 THEN 'B' ELSE 'C' END AS abc_class
        FROM c
        ORDER BY revenue DESC, product_id;
    """),
    [W("default_frame_ties", "ORDER BY revenue only uses the default RANGE frame: tied products get the same running total",
       "chỉ ORDER BY revenue dùng frame RANGE mặc định: sản phẩm bằng doanh thu có cùng tổng lũy kế",
       sql("""
           WITH c AS (SELECT product_id, revenue, SUM(revenue) OVER (ORDER BY revenue DESC) * 100.0 / SUM(revenue) OVER () AS share FROM products)
           SELECT product_id, revenue, ROUND(share, 2) AS cum_share, CASE WHEN share <= 80 THEN 'A' WHEN share <= 95 THEN 'B' ELSE 'C' END AS abc_class
           FROM c ORDER BY revenue DESC, product_id;
       """)),
     W("share_not_cumulative", "uses each product's own share instead of the running share", "dùng tỉ trọng riêng của từng sản phẩm thay vì tỉ trọng lũy kế",
       sql("""
           WITH c AS (SELECT product_id, revenue, revenue * 100.0 / SUM(revenue) OVER () AS share FROM products)
           SELECT product_id, revenue, ROUND(share, 2) AS cum_share, CASE WHEN share <= 80 THEN 'A' WHEN share <= 95 THEN 'B' ELSE 'C' END AS abc_class
           FROM c ORDER BY revenue DESC, product_id;
       """)),
     W("ascending", "accumulates from the smallest product", "cộng dồn từ sản phẩm nhỏ nhất",
       sql("""
           WITH c AS (SELECT product_id, revenue, SUM(revenue) OVER (ORDER BY revenue, product_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) * 100.0
                             / SUM(revenue) OVER () AS share FROM products)
           SELECT product_id, revenue, ROUND(share, 2) AS cum_share, CASE WHEN share <= 80 THEN 'A' WHEN share <= 95 THEN 'B' ELSE 'C' END AS abc_class
           FROM c ORDER BY revenue DESC, product_id;
       """))],
    ["With ORDER BY and no frame, a window SUM uses `RANGE UNBOUNDED PRECEDING`: rows with the same ORDER BY value are peers "
     "and all get the total up to the last of them.",
     "Write `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` (and a unique order) to accumulate row by row.",
     "Divide by `SUM(revenue) OVER ()`, the grand total."],
    ["Có ORDER BY mà không ghi frame, SUM dạng window dùng `RANGE UNBOUNDED PRECEDING`: các dòng cùng giá trị ORDER BY là "
     "peer và cùng nhận tổng tính đến dòng cuối của nhóm đó.",
     "Ghi `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` (và thứ tự duy nhất) để cộng dồn từng dòng.",
     "Chia cho `SUM(revenue) OVER ()`, tổng toàn bộ."],
    "How many products make up 80% of revenue, and are any C items worth delisting?",
    "Bao nhiêu sản phẩm tạo ra 80% doanh thu, và có mặt hàng nhóm C nào nên ngừng bán?",
    tags=["pareto", "running-total", "window-frame"], sort_en="By `revenue` descending, then `product_id` ascending.",
    sort_vi="Theo `revenue` giảm dần, rồi `product_id` tăng dần.",
)

PROBLEMS = [P621, P622, P623, P624, P625, P626, P627, P628]
