# scripts/authoring/sqlx_funnel.py
"""Intermediate SQL, topic "Funnel & Conversion Analysis": sql-541 … sql-548.
Fictional company: Bloomly, an online florist (all data invented)."""

from __future__ import annotations

from datetime import datetime, timedelta

from sql_authoring import S, W, sql
from sqlx_common import d, iso, pick, ri, size

TOPIC = "sql-funnel-conversion"

CTX_EN = ("You are a Data Analyst at Bloomly, a fictional online florist. The website logs every step a visitor takes in "
          "`events`; the funnel is `visit` → `view_product` → `add_to_cart` → `checkout` → `purchase`.")
CTX_VI = ("Bạn là Data Analyst tại Bloomly, một shop hoa online giả lập. Website ghi mọi bước của khách vào bảng `events`; "
          "phễu là `visit` → `view_product` → `add_to_cart` → `checkout` → `purchase`.")

STEPS = ["visit", "view_product", "add_to_cart", "checkout", "purchase"]

USERS = [("user_id", "INTEGER", "user id", "mã người dùng"),
         ("signup_date", "DATE", "day the account was created", "ngày tạo tài khoản"),
         ("channel", "TEXT", "acquisition channel", "kênh thu hút")]
EVENTS = [("user_id", "INTEGER", "user", "người dùng"),
          ("event_time", "TIMESTAMP", "time of the event", "thời điểm sự kiện"),
          ("event", "TEXT", "'visit', 'view_product', 'add_to_cart', 'checkout' or 'purchase'",
           "'visit', 'view_product', 'add_to_cart', 'checkout' hoặc 'purchase'")]

CHANNELS = ["Search", "Social", "Email", "Referral"]


def _world(rng, t, n_small=(9, 11), n_big=(60, 110), out_of_order=0.1, channels=CHANNELS, dead_channel=False,
           start="2026-02-01", days=28, early_cart=0.0, offsets=(0, 0, 0, 1, 3, 9)):
    users, events = [], []
    n = size(t, n_small, n_big, rng)
    for u in range(1, n + 1):
        su = d(start) + timedelta(days=ri(rng, 0, days - 1))
        ch = pick(rng, channels)
        users.append((u, iso(su), ch))
        at = datetime(su.year, su.month, su.day, ri(rng, 7, 22), ri(rng, 0, 59)) + timedelta(days=pick(rng, list(offsets)))
        depth = pick(rng, [1, 1, 2, 2, 3, 3, 4, 5, 5])
        if depth >= 2 and rng.random() < early_cart:  # cart right after the visit, before any product view
            events.append((u, at + timedelta(minutes=1), "add_to_cart"))
        if dead_channel and ch == "Referral":
            depth = min(depth, 3)
        for s in STEPS[:depth]:
            events.append((u, at, s))
            if rng.random() < 0.3:  # repeated event
                events.append((u, at + timedelta(minutes=ri(rng, 1, 20)), s))
            at = at + timedelta(minutes=ri(rng, 2, 600))
        if rng.random() < out_of_order:  # a cart before any product view: not in an ordered funnel
            events.append((u, datetime(su.year, su.month, su.day, 6, 0) - timedelta(days=1), "add_to_cart"))
    if dead_channel:
        users.append((n + 1, start, "Referral"))
    events.sort(key=lambda e: (e[1], e[0]))
    return {"users": users, "events": [(u, iso(at), e) for u, at, e in events]}


def _m(rng, t):
    return _world(rng, t)


STEP_CTE = """WITH steps(step_no, step) AS (
    VALUES (1, 'visit'), (2, 'view_product'), (3, 'add_to_cart'), (4, 'checkout'), (5, 'purchase')
)"""

# ---------------------------------------------------------------- 541 funnel counts

P541 = S(
    "541", "funnel-step-counts", "Funnel Step Counts", "Số người ở từng bước phễu", "easy",
    CTX_EN, CTX_VI, {"events": EVENTS}, _m,
    ["One row per funnel step, in funnel order, with `step_no` 1-5.",
     "`users`: number of **different users** who logged that event at least once (a user can log an event several times).",
     "A step nobody reached still appears with 0."],
    ["Mỗi bước của phễu một dòng, theo thứ tự phễu, với `step_no` từ 1 đến 5.",
     "`users`: số **người dùng khác nhau** đã có sự kiện đó ít nhất một lần (một người có thể có một sự kiện nhiều lần).",
     "Bước không ai đạt tới vẫn hiện với giá trị 0."],
    [("step_no", "1-5", "1-5"), ("step", "event name", "tên sự kiện"), ("users", "distinct users", "số người dùng khác nhau")],
    sql(f"""
        {STEP_CTE}
        SELECT s.step_no, s.step, COUNT(DISTINCT e.user_id) AS users
        FROM steps s
        LEFT JOIN events e ON e.event = s.step
        GROUP BY s.step_no, s.step
        ORDER BY s.step_no;
    """),
    [W("count_events", "COUNT(*) counts events, so repeated events inflate the step", "COUNT(*) đếm sự kiện nên sự kiện lặp làm phình bước",
       sql(f"""
           {STEP_CTE}
           SELECT s.step_no, s.step, COUNT(e.user_id) AS users FROM steps s LEFT JOIN events e ON e.event = s.step
           GROUP BY s.step_no, s.step ORDER BY s.step_no;
       """)),
     W("alphabetical", "sorts the steps alphabetically", "sắp các bước theo bảng chữ cái",
       sql(f"""
           {STEP_CTE}
           SELECT s.step_no, s.step, COUNT(DISTINCT e.user_id) AS users FROM steps s LEFT JOIN events e ON e.event = s.step
           GROUP BY s.step_no, s.step ORDER BY s.step;
       """)),
     W("group_events_only", "groups the events table only: no step_no and no row for an unreached step",
       "chỉ GROUP BY bảng events: không có step_no và không có dòng cho bước chưa ai đạt",
       sql("""
           SELECT CASE event WHEN 'visit' THEN 1 WHEN 'view_product' THEN 2 WHEN 'add_to_cart' THEN 3 WHEN 'checkout' THEN 4 ELSE 5 END AS step_no,
                  event AS step, COUNT(*) AS users
           FROM events GROUP BY event ORDER BY step_no;
       """))],
    ["A small list of steps with their order (`VALUES` in a CTE) fixes the funnel order and guarantees a row for each step.",
     "LEFT JOIN the events and count `DISTINCT user_id`; COUNT of a column gives 0 for a step without events."],
    ["Một danh sách bước kèm thứ tự (`VALUES` trong CTE) cố định thứ tự phễu và bảo đảm mỗi bước có một dòng.",
     "LEFT JOIN events rồi đếm `DISTINCT user_id`; COUNT một cột cho 0 với bước không có sự kiện."],
    "Where is the biggest drop between two steps?",
    "Khách rơi nhiều nhất giữa hai bước nào?",
    tags=["funnel", "count-distinct", "values", "left-join"], sort_en="By `step_no` ascending.", sort_vi="Theo `step_no` tăng dần.",
)

# ---------------------------------------------------------------- 542 ordered funnel


def _m542(rng, t):
    return _world(rng, t, out_of_order=0.25, early_cart=0.3)


ORDERED = """WITH f AS (
    SELECT user_id,
           MIN(event_time) FILTER (WHERE event = 'visit')        AS t1,
           MIN(event_time) FILTER (WHERE event = 'view_product') AS t2,
           MIN(event_time) FILTER (WHERE event = 'add_to_cart')  AS t3
    FROM events
    GROUP BY user_id
)"""

P542 = S(
    "542", "ordered-funnel", "Ordered Funnel", "Phễu có thứ tự", "hard",
    CTX_EN + " A step only counts if it happened **after** the previous step (a cart added from a saved link before any visit "
    "does not count).",
    CTX_VI + " Một bước chỉ được tính nếu xảy ra **sau** bước trước (thêm vào giỏ từ link đã lưu trước khi có lượt visit thì không tính).",
    {"events": EVENTS}, _m542,
    ["Use the **first** time each user logged each event (`MIN(event_time)` per event).",
     "`visited`: users with a visit. `viewed`: users whose first view_product is at or after their first visit. "
     "`carted`: users counted in `viewed` whose first add_to_cart is at or after their first view_product.",
     "Return one row with the three counts."],
    ["Dùng thời điểm **đầu tiên** mỗi người có từng sự kiện (`MIN(event_time)` theo sự kiện).",
     "`visited`: số người có visit. `viewed`: số người có view_product đầu tiên từ lúc visit đầu tiên trở đi. "
     "`carted`: số người thuộc `viewed` có add_to_cart đầu tiên từ lúc view_product đầu tiên trở đi.",
     "Trả về một dòng gồm ba con số."],
    [("visited", "users who visited", "số người có visit"), ("viewed", "users who viewed after visiting", "số người xem sản phẩm sau khi visit"),
     ("carted", "users who added to cart after viewing", "số người thêm giỏ sau khi xem")],
    sql(f"""
        {ORDERED}
        SELECT
            COUNT(t1)                                                    AS visited,
            COUNT(*) FILTER (WHERE t2 >= t1)                             AS viewed,
            COUNT(*) FILTER (WHERE t2 >= t1 AND t3 >= t2)                AS carted
        FROM f;
    """),
    [W("unordered", "counts every user with the event, ignoring the order", "đếm mọi người có sự kiện, bỏ qua thứ tự",
       sql(f"""
           {ORDERED}
           SELECT COUNT(t1) AS visited, COUNT(t2) AS viewed, COUNT(t3) AS carted FROM f;
       """)),
     W("cart_after_visit", "checks the cart against the visit instead of the view", "so thời điểm thêm giỏ với visit thay vì với lượt xem",
       sql(f"""
           {ORDERED}
           SELECT COUNT(t1) AS visited, COUNT(*) FILTER (WHERE t2 >= t1) AS viewed, COUNT(*) FILTER (WHERE t3 >= t1) AS carted FROM f;
       """)),
     W("last_event", "uses the last time of each event (MAX)", "dùng thời điểm cuối cùng của mỗi sự kiện (MAX)",
       sql("""
           WITH f AS (SELECT user_id, MAX(event_time) FILTER (WHERE event = 'visit') AS t1, MAX(event_time) FILTER (WHERE event = 'view_product') AS t2,
                             MAX(event_time) FILTER (WHERE event = 'add_to_cart') AS t3 FROM events GROUP BY user_id)
           SELECT COUNT(t1) AS visited, COUNT(*) FILTER (WHERE t2 >= t1) AS viewed, COUNT(*) FILTER (WHERE t2 >= t1 AND t3 >= t2) AS carted FROM f;
       """))],
    ["Pivot the events to one row per user with the first time of each step (`MIN(...) FILTER`).",
     "A comparison with NULL is not true, so a user who never reached a step is excluded automatically.",
     "Chain the conditions: carted requires viewed's condition too."],
    ["Pivot sự kiện thành mỗi người một dòng với thời điểm đầu tiên của từng bước (`MIN(...) FILTER`).",
     "So sánh với NULL không bao giờ đúng, nên người chưa tới bước đó tự bị loại.",
     "Nối chuỗi điều kiện: carted phải thỏa cả điều kiện của viewed."],
    "How many carts come from people who skipped the product page, and does that change the funnel story?",
    "Bao nhiêu lượt thêm giỏ đến từ người bỏ qua trang sản phẩm, và điều đó có đổi câu chuyện của phễu không?",
    tags=["funnel", "filter", "min"], sort_en="", sort_vi="",
)

# ---------------------------------------------------------------- 543 conversion rates

P543 = S(
    "543", "step-conversion-rates", "Step and Overall Conversion", "Tỉ lệ chuyển đổi từng bước và toàn phễu", "medium",
    CTX_EN, CTX_VI, {"events": EVENTS}, _m,
    ["Distinct users per step as in the funnel count (every step appears, 0 if nobody).",
     "`step_rate`: users / users of the **previous** step × 100, rounded to 1 decimal; NULL for step 1 (and when the previous step has 0 users).",
     "`overall_rate`: users / users of step 1 (`visit`) × 100, rounded to 1 decimal."],
    ["Số người dùng khác nhau theo từng bước như bài đếm phễu (mọi bước đều hiện, 0 nếu không có ai).",
     "`step_rate`: users / users của bước **ngay trước** × 100, làm tròn 1 chữ số; NULL ở bước 1 (và khi bước trước có 0 người).",
     "`overall_rate`: users / users của bước 1 (`visit`) × 100, làm tròn 1 chữ số."],
    [("step_no", "1-5", "1-5"), ("step", "event", "sự kiện"), ("users", "distinct users", "số người"),
     ("step_rate", "% of the previous step, 1 decimal", "% so với bước trước, 1 chữ số"), ("overall_rate", "% of visitors, 1 decimal", "% so với lượt visit, 1 chữ số")],
    sql(f"""
        {STEP_CTE}, c AS (
            SELECT s.step_no, s.step, COUNT(DISTINCT e.user_id) AS users
            FROM steps s LEFT JOIN events e ON e.event = s.step
            GROUP BY s.step_no, s.step
        )
        SELECT step_no, step, users,
               ROUND(users * 100.0 / NULLIF(LAG(users) OVER (ORDER BY step_no), 0), 1)   AS step_rate,
               ROUND(users * 100.0 / NULLIF(FIRST_VALUE(users) OVER (ORDER BY step_no), 0), 1) AS overall_rate
        FROM c
        ORDER BY step_no;
    """),
    [W("swap_rates", "step_rate divides by step 1 and overall_rate by the previous step", "step_rate chia cho bước 1 còn overall_rate chia cho bước trước",
       sql(f"""
           {STEP_CTE}, c AS (SELECT s.step_no, s.step, COUNT(DISTINCT e.user_id) AS users FROM steps s LEFT JOIN events e ON e.event = s.step GROUP BY s.step_no, s.step)
           SELECT step_no, step, users, ROUND(users * 100.0 / NULLIF(FIRST_VALUE(users) OVER (ORDER BY step_no), 0), 1) AS step_rate,
                  ROUND(users * 100.0 / NULLIF(LAG(users) OVER (ORDER BY step_no), 0), 1) AS overall_rate FROM c ORDER BY step_no;
       """)),
     W("events_not_users", "rates computed on event counts", "tỉ lệ tính trên số sự kiện",
       sql(f"""
           {STEP_CTE}, c AS (SELECT s.step_no, s.step, COUNT(e.user_id) AS users FROM steps s LEFT JOIN events e ON e.event = s.step GROUP BY s.step_no, s.step)
           SELECT step_no, step, users, ROUND(users * 100.0 / NULLIF(LAG(users) OVER (ORDER BY step_no), 0), 1) AS step_rate,
                  ROUND(users * 100.0 / NULLIF(FIRST_VALUE(users) OVER (ORDER BY step_no), 0), 1) AS overall_rate FROM c ORDER BY step_no;
       """)),
     W("lead_not_lag", "uses LEAD (next step) instead of LAG", "dùng LEAD (bước sau) thay vì LAG",
       sql(f"""
           {STEP_CTE}, c AS (SELECT s.step_no, s.step, COUNT(DISTINCT e.user_id) AS users FROM steps s LEFT JOIN events e ON e.event = s.step GROUP BY s.step_no, s.step)
           SELECT step_no, step, users, ROUND(users * 100.0 / NULLIF(LEAD(users) OVER (ORDER BY step_no), 0), 1) AS step_rate,
                  ROUND(users * 100.0 / NULLIF(FIRST_VALUE(users) OVER (ORDER BY step_no), 0), 1) AS overall_rate FROM c ORDER BY step_no;
       """))],
    ["Count distinct users per step in a CTE.", "`LAG(users) OVER (ORDER BY step_no)` = previous step; `FIRST_VALUE(users)` = step 1.",
     "Protect divisions with NULLIF(…, 0) and multiply by 100.0."],
    ["Đếm người dùng khác nhau theo bước trong một CTE.", "`LAG(users) OVER (ORDER BY step_no)` = bước trước; `FIRST_VALUE(users)` = bước 1.",
     "Bảo vệ phép chia bằng NULLIF(…, 0) và nhân với 100.0."],
    "Which step has the worst step rate, and would fixing it move the overall rate the most?",
    "Bước nào có tỉ lệ chuyển đổi tệ nhất, và sửa bước đó có làm tăng tỉ lệ toàn phễu nhiều nhất không?",
    tags=["funnel", "lag", "first-value", "conversion-rate"], sort_en="By `step_no` ascending.", sort_vi="Theo `step_no` tăng dần.",
)

# ---------------------------------------------------------------- 544 time to convert


def _m544(rng, t):
    w = _world(rng, t)
    return {"users": w["users"], "events": w["events"]}


P544 = S(
    "544", "time-to-first-purchase", "Time to First Purchase", "Thời gian đến lần mua đầu", "medium",
    CTX_EN, CTX_VI, {"users": USERS, "events": EVENTS}, _m544,
    ["For each user who purchased: hours from their **first visit** to their **first purchase** "
     "(`EXTRACT(EPOCH FROM …) / 3600`).",
     "Per acquisition `channel` (from `users`): `buyers`, `median_hours` (`PERCENTILE_CONT(0.5)`), rounded to 1 decimal.",
     "Channels without buyers do not appear."],
    ["Với mỗi người đã mua: số giờ từ **lượt visit đầu tiên** đến **lần mua đầu tiên** (`EXTRACT(EPOCH FROM …) / 3600`).",
     "Theo `channel` thu hút (từ `users`): `buyers`, `median_hours` (`PERCENTILE_CONT(0.5)`), làm tròn 1 chữ số.",
     "Kênh không có người mua thì không hiện."],
    [("channel", "acquisition channel", "kênh thu hút"), ("buyers", "users who purchased", "số người đã mua"),
     ("median_hours", "median hours from first visit to first purchase, 1 decimal", "trung vị số giờ từ visit đầu đến lần mua đầu, 1 chữ số")],
    sql("""
        WITH f AS (
            SELECT user_id,
                   MIN(event_time) FILTER (WHERE event = 'visit')    AS first_visit,
                   MIN(event_time) FILTER (WHERE event = 'purchase') AS first_purchase
            FROM events
            GROUP BY user_id
        )
        SELECT u.channel,
               COUNT(*) AS buyers,
               ROUND((PERCENTILE_CONT(0.5) WITHIN GROUP (
                   ORDER BY EXTRACT(EPOCH FROM f.first_purchase - f.first_visit) / 3600))::numeric, 1) AS median_hours
        FROM f
        JOIN users u ON u.user_id = f.user_id
        WHERE f.first_purchase IS NOT NULL
        GROUP BY u.channel
        ORDER BY u.channel;
    """),
    [W("last_visit", "measures from the last visit", "tính từ lượt visit cuối cùng",
       sql("""
           WITH f AS (SELECT user_id, MAX(event_time) FILTER (WHERE event = 'visit') AS first_visit, MIN(event_time) FILTER (WHERE event = 'purchase') AS first_purchase
                      FROM events GROUP BY user_id)
           SELECT u.channel, COUNT(*) AS buyers, ROUND((PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY EXTRACT(EPOCH FROM f.first_purchase - f.first_visit) / 3600))::numeric, 1) AS median_hours
           FROM f JOIN users u ON u.user_id = f.user_id WHERE f.first_purchase IS NOT NULL GROUP BY u.channel ORDER BY u.channel;
       """)),
     W("mean_hours", "averages instead of taking the median", "lấy trung bình thay vì trung vị",
       sql("""
           WITH f AS (SELECT user_id, MIN(event_time) FILTER (WHERE event = 'visit') AS first_visit, MIN(event_time) FILTER (WHERE event = 'purchase') AS first_purchase
                      FROM events GROUP BY user_id)
           SELECT u.channel, COUNT(*) AS buyers, ROUND(AVG(EXTRACT(EPOCH FROM f.first_purchase - f.first_visit) / 3600), 1) AS median_hours
           FROM f JOIN users u ON u.user_id = f.user_id WHERE f.first_purchase IS NOT NULL GROUP BY u.channel ORDER BY u.channel;
       """)),
     W("hour_field", "EXTRACT(HOUR FROM interval) drops the days of the interval", "EXTRACT(HOUR FROM interval) bỏ mất phần ngày của khoảng thời gian",
       sql("""
           WITH f AS (SELECT user_id, MIN(event_time) FILTER (WHERE event = 'visit') AS first_visit, MIN(event_time) FILTER (WHERE event = 'purchase') AS first_purchase
                      FROM events GROUP BY user_id)
           SELECT u.channel, COUNT(*) AS buyers, ROUND((PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY EXTRACT(HOUR FROM f.first_purchase - f.first_visit)))::numeric, 1) AS median_hours
           FROM f JOIN users u ON u.user_id = f.user_id WHERE f.first_purchase IS NOT NULL GROUP BY u.channel ORDER BY u.channel;
       """))],
    ["One row per user with the first visit and the first purchase (`MIN … FILTER`).",
     "EPOCH turns the whole interval into seconds; / 3600 gives hours.", "Median per channel with PERCENTILE_CONT."],
    ["Mỗi người một dòng với visit đầu tiên và lần mua đầu tiên (`MIN … FILTER`).",
     "EPOCH đổi cả khoảng thời gian ra giây; / 3600 ra giờ.", "Trung vị theo kênh bằng PERCENTILE_CONT."],
    "Which channel brings buyers who decide fastest, and should reminders be timed differently per channel?",
    "Kênh nào mang lại người mua quyết định nhanh nhất, và có nên canh giờ nhắc nhở khác nhau theo kênh?",
    tags=["funnel", "time-to-convert", "percentile-cont"], sort_en="By `channel` ascending.", sort_vi="Theo `channel` tăng dần.",
)

# ---------------------------------------------------------------- 545 calendar spine


def _m545(rng, t):
    w = _world(rng, t, start="2026-03-01", days=14)
    ev = [e for e in w["events"] if not (e[2] == "purchase" and e[1][:10] in ("2026-03-04", "2026-03-11"))]  # two empty days
    ev = [e for e in ev if "2026-03-01" <= e[1][:10] <= "2026-03-14"]
    return {"events": ev}


P545 = S(
    "545", "daily-purchases-with-calendar", "Daily Purchases with a Calendar", "Số đơn mua mỗi ngày với dãy ngày", "medium",
    CTX_EN + " The daily chart must show every day of 2026-03-01 … 2026-03-14, including days without any purchase.",
    CTX_VI + " Biểu đồ theo ngày phải có đủ mọi ngày từ 2026-03-01 đến 2026-03-14, kể cả ngày không có đơn mua nào.",
    {"events": EVENTS}, _m545,
    ["One row per day from **2026-03-01 to 2026-03-14** (14 rows), built with `generate_series`.",
     "`purchases`: number of purchase events that day (0 when none); `buyers`: distinct users who purchased that day (0 when none)."],
    ["Mỗi ngày một dòng từ **2026-03-01 đến 2026-03-14** (14 dòng), tạo bằng `generate_series`.",
     "`purchases`: số sự kiện purchase trong ngày (0 nếu không có); `buyers`: số người khác nhau mua trong ngày (0 nếu không có)."],
    [("day", "calendar day", "ngày"), ("purchases", "purchase events", "số sự kiện purchase"), ("buyers", "distinct buyers", "số người mua khác nhau")],
    sql("""
        WITH cal AS (
            SELECT generate_series(DATE '2026-03-01', DATE '2026-03-14', INTERVAL '1 day')::date AS day
        )
        SELECT c.day,
               COUNT(e.user_id)          AS purchases,
               COUNT(DISTINCT e.user_id) AS buyers
        FROM cal c
        LEFT JOIN events e
               ON e.event = 'purchase'
              AND e.event_time >= c.day
              AND e.event_time <  c.day + 1
        GROUP BY c.day
        ORDER BY c.day;
    """),
    [W("no_spine", "groups the events only: days without purchases disappear", "chỉ GROUP BY events: ngày không có đơn mua biến mất",
       sql("""
           SELECT event_time::date AS day, COUNT(*) AS purchases, COUNT(DISTINCT user_id) AS buyers FROM events
           WHERE event = 'purchase' AND event_time >= '2026-03-01' AND event_time < '2026-03-15' GROUP BY 1 ORDER BY 1;
       """)),
     W("filter_in_where", "puts `event = 'purchase'` in WHERE, which turns the LEFT JOIN into an inner join",
       "đặt `event = 'purchase'` ở WHERE, biến LEFT JOIN thành INNER JOIN",
       sql("""
           WITH cal AS (SELECT generate_series(DATE '2026-03-01', DATE '2026-03-14', INTERVAL '1 day')::date AS day)
           SELECT c.day, COUNT(e.user_id) AS purchases, COUNT(DISTINCT e.user_id) AS buyers FROM cal c
           LEFT JOIN events e ON e.event_time >= c.day AND e.event_time < c.day + 1 WHERE e.event = 'purchase'
           GROUP BY c.day ORDER BY c.day;
       """)),
     W("count_star", "COUNT(*) gives 1 on empty days", "COUNT(*) ra 1 vào ngày trống",
       sql("""
           WITH cal AS (SELECT generate_series(DATE '2026-03-01', DATE '2026-03-14', INTERVAL '1 day')::date AS day)
           SELECT c.day, COUNT(*) AS purchases, COUNT(DISTINCT e.user_id) AS buyers FROM cal c
           LEFT JOIN events e ON e.event = 'purchase' AND e.event_time >= c.day AND e.event_time < c.day + 1
           GROUP BY c.day ORDER BY c.day;
       """))],
    ["`generate_series(start, stop, INTERVAL '1 day')` creates one row per day (a date spine).",
     "LEFT JOIN the events with every condition **in ON**, matching the half-open day `[day, day + 1)`.",
     "Count a column of the events table so empty days give 0."],
    ["`generate_series(đầu, cuối, INTERVAL '1 day')` tạo mỗi ngày một dòng (date spine).",
     "LEFT JOIN events với mọi điều kiện **trong ON**, khớp khoảng nửa mở `[day, day + 1)`.",
     "Đếm một cột của bảng events để ngày trống ra 0."],
    "Do the zero days line up with a site problem, or are they normal quiet days?",
    "Các ngày bằng 0 có trùng với sự cố website không, hay chỉ là ngày vắng bình thường?",
    tags=["generate-series", "date-spine", "left-join"], sort_en="By `day` ascending.", sort_vi="Theo `day` tăng dần.",
)

# ---------------------------------------------------------------- 546 conversion by channel


def _m546(rng, t):
    return _world(rng, t, dead_channel=True)


P546 = S(
    "546", "conversion-by-channel", "Conversion by Channel", "Tỉ lệ chuyển đổi theo kênh", "medium",
    CTX_EN, CTX_VI, {"users": USERS, "events": EVENTS}, _m546,
    ["One row per acquisition `channel` of `users`, including a channel whose users never purchased.",
     "`users`: users of the channel; `buyers`: those with at least one purchase event; "
     "`conversion` = buyers / users × 100, rounded to 1 decimal."],
    ["Mỗi `channel` thu hút trong `users` một dòng, kể cả kênh không có người nào mua.",
     "`users`: số người của kênh; `buyers`: số người có ít nhất một sự kiện purchase; "
     "`conversion` = buyers / users × 100, làm tròn 1 chữ số."],
    [("channel", "channel", "kênh"), ("users", "users", "số người"), ("buyers", "users who purchased", "số người đã mua"),
     ("conversion", "% buyers, 1 decimal", "% người mua, 1 chữ số")],
    sql("""
        WITH b AS (
            SELECT DISTINCT user_id FROM events WHERE event = 'purchase'
        )
        SELECT u.channel,
               COUNT(*)                                          AS users,
               COUNT(b.user_id)                                  AS buyers,
               ROUND(COUNT(b.user_id) * 100.0 / COUNT(*), 1)     AS conversion
        FROM users u
        LEFT JOIN b ON b.user_id = u.user_id
        GROUP BY u.channel
        ORDER BY conversion DESC, u.channel;
    """),
    [W("inner_join", "an inner join drops the channel without buyers", "INNER JOIN làm mất kênh không có người mua",
       sql("""
           WITH b AS (SELECT DISTINCT user_id FROM events WHERE event = 'purchase')
           SELECT u.channel, COUNT(*) AS users, COUNT(b.user_id) AS buyers, ROUND(COUNT(b.user_id) * 100.0 / COUNT(*), 1) AS conversion
           FROM users u JOIN b ON b.user_id = u.user_id GROUP BY u.channel ORDER BY conversion DESC, u.channel;
       """)),
     W("join_events", "joins purchase events directly: a user who bought twice counts twice", "JOIN thẳng sự kiện purchase: người mua hai lần bị đếm hai lần",
       sql("""
           SELECT u.channel, COUNT(*) AS users, COUNT(e.user_id) AS buyers, ROUND(COUNT(e.user_id) * 100.0 / COUNT(*), 1) AS conversion
           FROM users u LEFT JOIN events e ON e.user_id = u.user_id AND e.event = 'purchase'
           GROUP BY u.channel ORDER BY conversion DESC, u.channel;
       """)),
     W("visitors_denominator", "divides by users who visited instead of all users of the channel",
       "chia cho số người có visit thay vì mọi người của kênh",
       sql("""
           WITH b AS (SELECT DISTINCT user_id FROM events WHERE event = 'purchase'), v AS (SELECT DISTINCT user_id FROM events WHERE event = 'visit')
           SELECT u.channel, COUNT(*) AS users, COUNT(b.user_id) AS buyers, ROUND(COUNT(b.user_id) * 100.0 / NULLIF(COUNT(v.user_id), 0), 1) AS conversion
           FROM users u LEFT JOIN b ON b.user_id = u.user_id LEFT JOIN v ON v.user_id = u.user_id GROUP BY u.channel ORDER BY conversion DESC, u.channel;
       """))],
    ["Reduce purchases to one row per buyer first (`DISTINCT user_id`).", "LEFT JOIN users to it so every user and every channel stays.",
     "`COUNT(*)` = users, `COUNT(b.user_id)` = buyers."],
    ["Thu gọn purchase thành mỗi người mua một dòng trước (`DISTINCT user_id`).", "LEFT JOIN users với nó để giữ mọi người và mọi kênh.",
     "`COUNT(*)` = số người, `COUNT(b.user_id)` = số người mua."],
    "Is any channel bringing traffic that never buys, and should its budget move?",
    "Có kênh nào mang lượt truy cập nhưng không bao giờ mua, và có nên chuyển ngân sách của nó?",
    tags=["conversion-rate", "left-join", "funnel"], sort_en="By `conversion` descending, then `channel`.",
    sort_vi="Theo `conversion` giảm dần, rồi `channel`.",
)

# ---------------------------------------------------------------- 547 weekly signup cohort, purchase within 7 days


def _m547(rng, t):
    w = _world(rng, t, start="2026-02-02", days=28, offsets=(0, 0, 1, 5, 6, 7, 9))
    return {"users": w["users"], "events": w["events"]}


P547 = S(
    "547", "purchase-within-seven-days", "Purchase Within 7 Days of Sign-up", "Mua trong 7 ngày kể từ khi đăng ký", "hard",
    CTX_EN + " Growth tracks how many new accounts buy during their **first 7 days**.",
    CTX_VI + " Đội growth theo dõi bao nhiêu tài khoản mới mua hàng trong **7 ngày đầu**.",
    {"users": USERS, "events": EVENTS}, _m547,
    ["Cohort = the week of `signup_date`: `signup_week` = `DATE_TRUNC('week', signup_date)::date` (weeks start on Monday).",
     "A user converts if they have a purchase event with `event_time` **before** `signup_date + 7 days` "
     "(signed up on 2026-02-02 → any time up to 2026-02-08 23:59:59).",
     "Per cohort: `signups`, `converted`, `conversion_7d` = converted / signups × 100, rounded to 1 decimal."],
    ["Cohort = tuần của `signup_date`: `signup_week` = `DATE_TRUNC('week', signup_date)::date` (tuần bắt đầu từ Thứ Hai).",
     "Một người được tính là chuyển đổi nếu có sự kiện purchase với `event_time` **trước** `signup_date + 7 ngày` "
     "(đăng ký ngày 2026-02-02 → mọi thời điểm đến hết 2026-02-08 23:59:59).",
     "Theo cohort: `signups`, `converted`, `conversion_7d` = converted / signups × 100, làm tròn 1 chữ số."],
    [("signup_week", "Monday of the sign-up week", "Thứ Hai của tuần đăng ký"), ("signups", "new accounts", "số tài khoản mới"),
     ("converted", "bought within 7 days", "số người mua trong 7 ngày"), ("conversion_7d", "% converted, 1 decimal", "% chuyển đổi, 1 chữ số")],
    sql("""
        WITH conv AS (
            SELECT DISTINCT u.user_id
            FROM users u
            JOIN events e ON e.user_id = u.user_id
                         AND e.event = 'purchase'
                         AND e.event_time < u.signup_date + 7
        )
        SELECT DATE_TRUNC('week', u.signup_date)::date              AS signup_week,
               COUNT(*)                                             AS signups,
               COUNT(c.user_id)                                     AS converted,
               ROUND(COUNT(c.user_id) * 100.0 / COUNT(*), 1)        AS conversion_7d
        FROM users u
        LEFT JOIN conv c ON c.user_id = u.user_id
        GROUP BY 1
        ORDER BY 1;
    """),
    [W("eight_days", "`<= signup_date + 7` also counts purchases on day 8", "`<= signup_date + 7` tính cả lần mua của ngày thứ 8",
       sql("""
           WITH conv AS (SELECT DISTINCT u.user_id FROM users u JOIN events e ON e.user_id = u.user_id AND e.event = 'purchase'
                         AND e.event_time::date <= u.signup_date + 7)
           SELECT DATE_TRUNC('week', u.signup_date)::date AS signup_week, COUNT(*) AS signups, COUNT(c.user_id) AS converted,
                  ROUND(COUNT(c.user_id) * 100.0 / COUNT(*), 1) AS conversion_7d
           FROM users u LEFT JOIN conv c ON c.user_id = u.user_id GROUP BY 1 ORDER BY 1;
       """)),
     W("any_time", "counts any purchase, whenever it happened", "tính mọi lần mua, bất kể lúc nào",
       sql("""
           WITH conv AS (SELECT DISTINCT user_id FROM events WHERE event = 'purchase')
           SELECT DATE_TRUNC('week', u.signup_date)::date AS signup_week, COUNT(*) AS signups, COUNT(c.user_id) AS converted,
                  ROUND(COUNT(c.user_id) * 100.0 / COUNT(*), 1) AS conversion_7d
           FROM users u LEFT JOIN conv c ON c.user_id = u.user_id GROUP BY 1 ORDER BY 1;
       """)),
     W("month_cohort", "cohorts by month instead of by week", "chia cohort theo tháng thay vì theo tuần",
       sql("""
           WITH conv AS (SELECT DISTINCT u.user_id FROM users u JOIN events e ON e.user_id = u.user_id AND e.event = 'purchase' AND e.event_time < u.signup_date + 7)
           SELECT DATE_TRUNC('month', u.signup_date)::date AS signup_week, COUNT(*) AS signups, COUNT(c.user_id) AS converted,
                  ROUND(COUNT(c.user_id) * 100.0 / COUNT(*), 1) AS conversion_7d
           FROM users u LEFT JOIN conv c ON c.user_id = u.user_id GROUP BY 1 ORDER BY 1;
       """))],
    ["`signup_date + 7` is a DATE (midnight of day 8); comparing the TIMESTAMP with `<` keeps the whole 7th day.",
     "Build the set of converted users first (DISTINCT), then LEFT JOIN all users to it.",
     "`DATE_TRUNC('week', …)` returns the Monday of the week."],
    ["`signup_date + 7` là một DATE (0 giờ ngày thứ 8); so TIMESTAMP với `<` giữ trọn ngày thứ 7.",
     "Tạo tập người đã chuyển đổi trước (DISTINCT), rồi LEFT JOIN mọi người dùng với tập đó.",
     "`DATE_TRUNC('week', …)` trả về Thứ Hai của tuần."],
    "Is the 7-day conversion of new cohorts improving after the onboarding change?",
    "Tỉ lệ mua trong 7 ngày của các cohort mới có cải thiện sau khi đổi onboarding không?",
    tags=["cohort", "conversion-rate", "date-trunc", "left-join"], sort_en="By `signup_week` ascending.", sort_vi="Theo `signup_week` tăng dần.",
)

# ---------------------------------------------------------------- 548 drop-off report

P548 = S(
    "548", "funnel-drop-off-report", "Funnel Drop-off Report", "Báo cáo rơi rụng của phễu", "hard",
    CTX_EN, CTX_VI, {"events": EVENTS}, _m,
    ["For steps 1-4 (visit … checkout): `users` = distinct users with that event, `reached_next` = those of them who also "
     "logged the **next** step (any time), `dropped` = users − reached_next, `drop_rate` = dropped / users × 100, rounded to 1 decimal "
     "(NULL when users = 0).",
     "`biggest_drop`: `'yes'` on the step(s) with the highest drop_rate, otherwise `'no'`."],
    ["Với các bước 1-4 (visit … checkout): `users` = số người khác nhau có sự kiện đó, `reached_next` = số người trong đó cũng có "
     "bước **kế tiếp** (bất kỳ lúc nào), `dropped` = users − reached_next, `drop_rate` = dropped / users × 100, làm tròn 1 chữ số "
     "(NULL khi users = 0).",
     "`biggest_drop`: `'yes'` ở bước (hoặc các bước) có drop_rate cao nhất, còn lại `'no'`."],
    [("step_no", "1-4", "1-4"), ("step", "event", "sự kiện"), ("users", "distinct users", "số người"), ("reached_next", "also reached the next step", "cũng đạt bước kế"),
     ("dropped", "users − reached_next", "users − reached_next"), ("drop_rate", "% dropped, 1 decimal", "% rơi rụng, 1 chữ số"),
     ("biggest_drop", "'yes' / 'no'", "'yes' / 'no'")],
    sql(f"""
        {STEP_CTE}, ue AS (
            SELECT DISTINCT user_id, event FROM events
        ), c AS (
            SELECT s.step_no, s.step,
                   COUNT(cur.user_id) AS users,
                   COUNT(nxt.user_id) AS reached_next
            FROM steps s
            JOIN steps n       ON n.step_no = s.step_no + 1
            LEFT JOIN ue cur   ON cur.event = s.step
            LEFT JOIN ue nxt   ON nxt.event = n.step AND nxt.user_id = cur.user_id
            GROUP BY s.step_no, s.step
        ), r AS (
            SELECT *, users - reached_next AS dropped,
                   (users - reached_next) * 100.0 / NULLIF(users, 0) AS dr
            FROM c
        )
        SELECT step_no, step, users, reached_next, dropped, ROUND(dr, 1) AS drop_rate,
               CASE WHEN dr = MAX(dr) OVER () THEN 'yes' ELSE 'no' END AS biggest_drop
        FROM r
        ORDER BY step_no;
    """),
    [W("next_any_user", "reached_next counts every user of the next step, not only users of this step",
       "reached_next đếm mọi người của bước kế, không chỉ người của bước này",
       sql(f"""
           {STEP_CTE}, ue AS (SELECT DISTINCT user_id, event FROM events),
           cnt AS (SELECT s.step_no, s.step, COUNT(ue.user_id) AS users FROM steps s LEFT JOIN ue ON ue.event = s.step GROUP BY s.step_no, s.step),
           c AS (SELECT a.step_no, a.step, a.users, b.users AS reached_next FROM cnt a JOIN cnt b ON b.step_no = a.step_no + 1),
           r AS (SELECT *, users - reached_next AS dropped, (users - reached_next) * 100.0 / NULLIF(users, 0) AS dr FROM c)
           SELECT step_no, step, users, reached_next, dropped, ROUND(dr, 1) AS drop_rate, CASE WHEN dr = MAX(dr) OVER () THEN 'yes' ELSE 'no' END AS biggest_drop
           FROM r ORDER BY step_no;
       """)),
     W("events_not_users", "counts events, not distinct users", "đếm sự kiện chứ không phải người dùng khác nhau",
       sql(f"""
           {STEP_CTE}, c AS (SELECT s.step_no, s.step, COUNT(cur.user_id) AS users, COUNT(nxt.user_id) AS reached_next FROM steps s
                     JOIN steps n ON n.step_no = s.step_no + 1 LEFT JOIN events cur ON cur.event = s.step
                     LEFT JOIN LATERAL (SELECT DISTINCT user_id FROM events x WHERE x.event = n.step AND x.user_id = cur.user_id) nxt ON true
                     GROUP BY s.step_no, s.step),
           r AS (SELECT *, users - reached_next AS dropped, (users - reached_next) * 100.0 / NULLIF(users, 0) AS dr FROM c)
           SELECT step_no, step, users, reached_next, dropped, ROUND(dr, 1) AS drop_rate, CASE WHEN dr = MAX(dr) OVER () THEN 'yes' ELSE 'no' END AS biggest_drop
           FROM r ORDER BY step_no;
       """)),
     W("max_dropped_count", "flags the step with the most dropped users, not the highest rate", "đánh dấu bước có nhiều người rơi nhất chứ không phải tỉ lệ cao nhất",
       sql(f"""
           {STEP_CTE}, ue AS (SELECT DISTINCT user_id, event FROM events),
           c AS (SELECT s.step_no, s.step, COUNT(cur.user_id) AS users, COUNT(nxt.user_id) AS reached_next FROM steps s
                 JOIN steps n ON n.step_no = s.step_no + 1 LEFT JOIN ue cur ON cur.event = s.step
                 LEFT JOIN ue nxt ON nxt.event = n.step AND nxt.user_id = cur.user_id GROUP BY s.step_no, s.step),
           r AS (SELECT *, users - reached_next AS dropped, (users - reached_next) * 100.0 / NULLIF(users, 0) AS dr FROM c)
           SELECT step_no, step, users, reached_next, dropped, ROUND(dr, 1) AS drop_rate,
                  CASE WHEN dropped = MAX(dropped) OVER () THEN 'yes' ELSE 'no' END AS biggest_drop
           FROM r ORDER BY step_no;
       """))],
    ["Deduplicate to one row per user and event first.", "Join each step to the next step (`step_no + 1`), then LEFT JOIN the users of the "
     "current step and, **for the same user**, the next step.", "A window `MAX(dr) OVER ()` finds the highest rate to flag."],
    ["Bỏ trùng trước: mỗi người, mỗi sự kiện một dòng.", "Nối mỗi bước với bước kế (`step_no + 1`), rồi LEFT JOIN người của bước hiện tại và, "
     "**cùng người đó**, bước kế tiếp.", "Window `MAX(dr) OVER ()` tìm tỉ lệ cao nhất để đánh dấu."],
    "Is the biggest leak before or after the cart, and which team owns that step?",
    "Chỗ rò lớn nhất nằm trước hay sau giỏ hàng, và đội nào chịu trách nhiệm bước đó?",
    tags=["funnel", "drop-off", "window-function"], sort_en="By `step_no` ascending.", sort_vi="Theo `step_no` tăng dần.",
)

PROBLEMS = [P541, P542, P543, P544, P545, P546, P547, P548]
