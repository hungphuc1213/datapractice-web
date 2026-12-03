# scripts/authoring/story_problems.py
"""Data Storytelling course, SQL problems sql-9TN (story-403 → sql-943, story-505 → sql-955). All data invented."""

from __future__ import annotations

from datetime import date, timedelta

from kpi_problems import pick, ri
from sql_authoring import S, W, sql

TOPIC_T4, TOPIC_T5 = "story-narrative-techniques", "story-insight-to-action"

LOTUS_EN = ("You are a Data Analyst at Lotus Mart, a fictional convenience-store chain in 8 cities. You are preparing a monthly "
            "business review and need the two things that make a story interesting: a divergence and a hidden gem.")
LOTUS_VI = ("Bạn là Data Analyst tại Lotus Mart, một chuỗi cửa hàng tiện lợi giả lập ở 8 thành phố. Bạn đang chuẩn bị buổi review "
            "kinh doanh tháng và cần hai thứ làm câu chuyện hấp dẫn: một điểm phân kỳ (divergence) và một viên ngọc ẩn (hidden gem).")

CITIES = ["Ha Noi", "Ho Chi Minh", "Da Nang", "Hai Phong", "Can Tho", "Hue", "Nha Trang", "Vung Tau"]


def _cities(rng, t):
    rows = []
    for c in CITIES:
        big = c in ("Ha Noi", "Ho Chi Minh")
        rev = ri(rng, 300, 500) if big else ri(rng, 20, 80)
        users = ri(rng, 3000, 6000) if big else ri(rng, 200, 900)
        g_rev, g_users = rng.uniform(-0.05, 0.12), rng.uniform(-0.05, 0.12)
        rows.append(("2026-05-01", c, rev * 1_000_000, users))
        rows.append(("2026-06-01", c, int(rev * (1 + g_rev)) * 1_000_000, int(users * (1 + g_users))))
    # one divergence (revenue up, new customers down) and one fast-growing small city
    div = pick(rng, ["Ha Noi", "Ho Chi Minh", "Da Nang"])
    gem = pick(rng, ["Can Tho", "Hue", "Nha Trang", "Vung Tau"])
    out = []
    for m, c, r, u in rows:
        if m == "2026-06-01" and c == div:
            prev = next(x for x in rows if x[0] == "2026-05-01" and x[1] == c)
            r, u = int(prev[2] * rng.uniform(1.06, 1.15)), int(prev[3] * rng.uniform(0.8, 0.92))
        if m == "2026-06-01" and c == gem:
            prev = next(x for x in rows if x[0] == "2026-05-01" and x[1] == c)
            r, u = int(prev[2] * rng.uniform(1.35, 1.6)), int(prev[3] * rng.uniform(1.2, 1.4))
        out.append((m, c, r, u))
    return {"city_monthly": out}


P943 = S(
    "943", "divergence-and-hidden-gem", "Find the Divergence and the Hidden Gem", "Tìm divergence và hidden gem", "medium", LOTUS_EN, LOTUS_VI,
    {"city_monthly": [("month", "DATE", "first day of the month (two months)", "ngày đầu tháng (hai tháng)"), ("city", "TEXT", "city", "thành phố"),
                      ("revenue", "BIGINT", "revenue (VND)", "doanh thu (VND)"), ("new_customers", "INTEGER", "first-time loyalty members", "thành viên mới lần đầu")]},
    _cities,
    ["Compare the later month with the earlier month per city: `revenue_growth` and `customer_growth` in % (2 decimals).",
     "`revenue_share` = city revenue in the later month / total revenue of the later month × 100 (2 decimals).",
     "`label` = 'divergence' when the two growths have opposite signs (one > 0, the other < 0);",
     "otherwise 'hidden gem' when revenue_share < 10 and revenue_growth > 2 × the chain's total revenue growth; otherwise 'normal'."],
    ["So sánh tháng sau với tháng trước theo thành phố: `revenue_growth` và `customer_growth` tính bằng % (2 chữ số).",
     "`revenue_share` = doanh thu thành phố ở tháng sau / tổng doanh thu tháng sau × 100 (2 chữ số).",
     "`label` = 'divergence' khi hai mức tăng trưởng trái dấu (một > 0, một < 0);",
     "ngược lại 'hidden gem' khi revenue_share < 10 và revenue_growth > 2 × tăng trưởng doanh thu của cả chuỗi; còn lại 'normal'."],
    [("city", "city", "thành phố"), ("revenue_share", "% of the later month's revenue", "% doanh thu tháng sau"),
     ("revenue_growth", "% revenue growth", "% tăng trưởng doanh thu"), ("customer_growth", "% new-customer growth", "% tăng trưởng khách mới"),
     ("label", "'divergence', 'hidden gem' or 'normal'", "'divergence', 'hidden gem' hoặc 'normal'")],
    sql("""
        WITH p AS (
            SELECT city,
                   SUM(revenue) FILTER (WHERE month = (SELECT MIN(month) FROM city_monthly)) AS rev0,
                   SUM(revenue) FILTER (WHERE month = (SELECT MAX(month) FROM city_monthly)) AS rev1,
                   SUM(new_customers) FILTER (WHERE month = (SELECT MIN(month) FROM city_monthly)) AS cus0,
                   SUM(new_customers) FILTER (WHERE month = (SELECT MAX(month) FROM city_monthly)) AS cus1
            FROM city_monthly
            GROUP BY city
        ),
        g AS (
            SELECT city,
                   rev1 * 100.0 / SUM(rev1) OVER () AS share,
                   (rev1 - rev0) * 100.0 / rev0 AS rg,
                   (cus1 - cus0) * 100.0 / cus0 AS cg,
                   (SUM(rev1) OVER () - SUM(rev0) OVER ()) * 100.0 / SUM(rev0) OVER () AS chain_rg
            FROM p
        )
        SELECT city, ROUND(share, 2) AS revenue_share, ROUND(rg, 2) AS revenue_growth, ROUND(cg, 2) AS customer_growth,
               CASE WHEN (rg > 0 AND cg < 0) OR (rg < 0 AND cg > 0) THEN 'divergence'
                    WHEN share < 10 AND rg > 2 * chain_rg THEN 'hidden gem'
                    ELSE 'normal' END AS label
        FROM g
        ORDER BY label, revenue_share DESC;
    """),
    [W("same_direction", "'divergence' when both growths are negative too", "gắn 'divergence' cả khi hai mức tăng trưởng cùng âm",
       sql("""
           WITH p AS (SELECT city, SUM(revenue) FILTER (WHERE month = (SELECT MIN(month) FROM city_monthly)) AS rev0,
                             SUM(revenue) FILTER (WHERE month = (SELECT MAX(month) FROM city_monthly)) AS rev1,
                             SUM(new_customers) FILTER (WHERE month = (SELECT MIN(month) FROM city_monthly)) AS cus0,
                             SUM(new_customers) FILTER (WHERE month = (SELECT MAX(month) FROM city_monthly)) AS cus1 FROM city_monthly GROUP BY city),
                g AS (SELECT city, rev1 * 100.0 / SUM(rev1) OVER () AS share, (rev1 - rev0) * 100.0 / rev0 AS rg, (cus1 - cus0) * 100.0 / cus0 AS cg,
                             (SUM(rev1) OVER () - SUM(rev0) OVER ()) * 100.0 / SUM(rev0) OVER () AS chain_rg FROM p)
           SELECT city, ROUND(share, 2) AS revenue_share, ROUND(rg, 2) AS revenue_growth, ROUND(cg, 2) AS customer_growth,
                  CASE WHEN rg < 0 OR cg < 0 THEN 'divergence' WHEN share < 10 AND rg > 2 * chain_rg THEN 'hidden gem' ELSE 'normal' END AS label
           FROM g ORDER BY label, revenue_share DESC;
       """)),
     W("avg_city_growth", "hidden gem compares with the average of the city growths instead of the chain's total growth",
       "hidden gem so với trung bình tăng trưởng các thành phố thay vì tăng trưởng của cả chuỗi",
       sql("""
           WITH p AS (SELECT city, SUM(revenue) FILTER (WHERE month = (SELECT MIN(month) FROM city_monthly)) AS rev0,
                             SUM(revenue) FILTER (WHERE month = (SELECT MAX(month) FROM city_monthly)) AS rev1,
                             SUM(new_customers) FILTER (WHERE month = (SELECT MIN(month) FROM city_monthly)) AS cus0,
                             SUM(new_customers) FILTER (WHERE month = (SELECT MAX(month) FROM city_monthly)) AS cus1 FROM city_monthly GROUP BY city),
                g0 AS (SELECT city, rev1 * 100.0 / SUM(rev1) OVER () AS share, (rev1 - rev0) * 100.0 / rev0 AS rg, (cus1 - cus0) * 100.0 / cus0 AS cg FROM p),
                g AS (SELECT *, AVG(rg) OVER () AS chain_rg FROM g0)
           SELECT city, ROUND(share, 2) AS revenue_share, ROUND(rg, 2) AS revenue_growth, ROUND(cg, 2) AS customer_growth,
                  CASE WHEN (rg > 0 AND cg < 0) OR (rg < 0 AND cg > 0) THEN 'divergence' WHEN share < 10 AND rg > 2 * chain_rg THEN 'hidden gem' ELSE 'normal' END AS label
           FROM g ORDER BY label, revenue_share DESC;
       """))],
    ["Pivot the two months onto one row per city with SUM(...) FILTER.", "Window SUMs over all cities give the shares and the chain's growth.",
     "Label with a CASE: the first matching condition wins, so put 'divergence' first."],
    ["Xoay hai tháng thành một dòng mỗi thành phố bằng SUM(...) FILTER.", "SUM dạng window trên mọi thành phố cho tỷ trọng và tăng trưởng của cả chuỗi.",
     "Gắn nhãn bằng CASE: điều kiện đầu tiên khớp sẽ thắng, nên đặt 'divergence' trước."],
    "Write the one-sentence headline for each labelled city. Which of the two would you open the review with, and why?",
    "Viết tiêu đề một câu cho mỗi thành phố được gắn nhãn. Bạn sẽ mở đầu buổi review bằng điểm nào trong hai điểm đó, và vì sao?",
    tags=["storytelling", "divergence", "hidden-gem", "window-function"],
    sort_en="By `label` A→Z, then `revenue_share` descending.", sort_vi="Theo `label` A→Z, rồi `revenue_share` giảm dần.",
)

PIXEL_EN = ("You are a Data Analyst at Pixel Farm, a fictional mini-game inside a super-app. Many players stopped playing last "
            "month. The product lead asks: who churned, and where should we act first?")
PIXEL_VI = ("Bạn là Data Analyst tại Pixel Farm, một mini-game giả lập trong một super-app. Nhiều người chơi đã ngừng chơi trong "
            "tháng trước. Product lead hỏi: ai đã rời bỏ, và nên hành động ở đâu trước?")


def _players(rng, t):
    rows = []
    snap = date(2026, 7, 1)
    for i in range(1, ri(rng, 30, 45)):
        ch = pick(rng, ["Home banner", "Push", "Friend invite"])
        join = snap - timedelta(days=ri(rng, 20, 90))
        level = ri(rng, 1, 30)
        paid = rng.random() < 0.25
        p_churn = 0.25 + (0.35 if level < 5 else 0) + (0.15 if ch == "Push" else 0) - (0.2 if paid else 0)
        last = snap - timedelta(days=ri(rng, 15, 40) if rng.random() < p_churn else ri(rng, 0, 13))
        rows.append((i, ch, str(join), level, paid, str(max(last, join))))
    n = len(rows)
    rows.append((n + 1, "Push", str(snap - timedelta(days=40)), 3, True, str(snap - timedelta(days=14))))  # exactly on the threshold
    rows.append((n + 2, "Home banner", str(snap - timedelta(days=60)), 12, True, str(snap - timedelta(days=30))))  # churned payer
    return {"players": rows, "report_settings": [(str(snap), 14)]}


P955 = S(
    "955", "churned-players-profile", "Who Churned from the Mini-game?", "Ai đã rời bỏ mini-game?", "hard", PIXEL_EN, PIXEL_VI,
    {"players": [("player_id", "INTEGER", "player", "người chơi"), ("channel", "TEXT", "how the player found the game", "kênh người chơi biết đến game"),
                 ("join_date", "DATE", "first play", "ngày chơi đầu tiên"), ("level_reached", "INTEGER", "highest level reached", "level cao nhất đạt được"),
                 ("is_payer", "BOOLEAN", "bought anything in the game", "đã mua vật phẩm trong game"), ("last_active_date", "DATE", "last day played", "ngày chơi gần nhất")],
     "report_settings": [("snapshot_date", "DATE", "date of the analysis", "ngày phân tích"), ("churn_days", "INTEGER", "days without playing that count as churn", "số ngày không chơi bị coi là rời bỏ")]},
    _players,
    ["A player has **churned** when `snapshot_date - last_active_date >= churn_days`.",
     "Segment players by `channel` and by level group: 'early' (level < 5) or 'engaged' (level ≥ 5).",
     "Per segment: `players`, `churned`, `churn_rate` (%, 2 decimals), `payer_share` = % of the segment's churned players who are payers (2 decimals; NULL if nobody churned).",
     "Only segments with at least 3 players."],
    ["Một người chơi **đã rời bỏ** khi `snapshot_date - last_active_date >= churn_days`.",
     "Chia người chơi theo `channel` và nhóm level: 'early' (level < 5) hoặc 'engaged' (level ≥ 5).",
     "Theo nhóm: `players`, `churned`, `churn_rate` (%, 2 chữ số), `payer_share` = % người đã rời bỏ trong nhóm là người trả tiền (2 chữ số; NULL nếu không ai rời bỏ).",
     "Chỉ các nhóm có ít nhất 3 người chơi."],
    [("channel", "acquisition channel", "kênh"), ("level_group", "'early' or 'engaged'", "'early' hoặc 'engaged'"), ("players", "players in the segment", "số người chơi"),
     ("churned", "churned players", "số người rời bỏ"), ("churn_rate", "% churned", "% rời bỏ"), ("payer_share", "% of churned players who paid", "% người rời bỏ có trả tiền")],
    sql("""
        WITH f AS (
            SELECT p.channel,
                   CASE WHEN p.level_reached < 5 THEN 'early' ELSE 'engaged' END AS level_group,
                   p.is_payer,
                   (s.snapshot_date - p.last_active_date) >= s.churn_days AS churned
            FROM players p
            CROSS JOIN report_settings s
        )
        SELECT channel, level_group, COUNT(*) AS players, COUNT(*) FILTER (WHERE churned) AS churned,
               ROUND(COUNT(*) FILTER (WHERE churned) * 100.0 / COUNT(*), 2) AS churn_rate,
               ROUND(COUNT(*) FILTER (WHERE churned AND is_payer) * 100.0 / NULLIF(COUNT(*) FILTER (WHERE churned), 0), 2) AS payer_share
        FROM f
        GROUP BY channel, level_group
        HAVING COUNT(*) >= 3
        ORDER BY churn_rate DESC, channel, level_group;
    """),
    [W("strict_threshold", "uses `>` instead of `>=` for the churn threshold", "dùng `>` thay vì `>=` cho ngưỡng rời bỏ",
       sql("""
           WITH f AS (SELECT p.channel, CASE WHEN p.level_reached < 5 THEN 'early' ELSE 'engaged' END AS level_group, p.is_payer,
                             (s.snapshot_date - p.last_active_date) > s.churn_days AS churned FROM players p CROSS JOIN report_settings s)
           SELECT channel, level_group, COUNT(*) AS players, COUNT(*) FILTER (WHERE churned) AS churned,
                  ROUND(COUNT(*) FILTER (WHERE churned) * 100.0 / COUNT(*), 2) AS churn_rate,
                  ROUND(COUNT(*) FILTER (WHERE churned AND is_payer) * 100.0 / NULLIF(COUNT(*) FILTER (WHERE churned), 0), 2) AS payer_share
           FROM f GROUP BY channel, level_group HAVING COUNT(*) >= 3 ORDER BY churn_rate DESC, channel, level_group;
       """)),
     W("payer_of_all", "payer_share divides by all players of the segment", "payer_share chia cho mọi người chơi trong nhóm",
       sql("""
           WITH f AS (SELECT p.channel, CASE WHEN p.level_reached < 5 THEN 'early' ELSE 'engaged' END AS level_group, p.is_payer,
                             (s.snapshot_date - p.last_active_date) >= s.churn_days AS churned FROM players p CROSS JOIN report_settings s)
           SELECT channel, level_group, COUNT(*) AS players, COUNT(*) FILTER (WHERE churned) AS churned,
                  ROUND(COUNT(*) FILTER (WHERE churned) * 100.0 / COUNT(*), 2) AS churn_rate,
                  ROUND(COUNT(*) FILTER (WHERE churned AND is_payer) * 100.0 / COUNT(*), 2) AS payer_share
           FROM f GROUP BY channel, level_group HAVING COUNT(*) >= 3 ORDER BY churn_rate DESC, channel, level_group;
       """))],
    ["CROSS JOIN the one-row settings table so the snapshot and threshold are available on every row.",
     "Subtracting two DATEs gives a number of days in PostgreSQL.", "Build the flags once, then aggregate with FILTER; HAVING drops tiny segments."],
    ["CROSS JOIN với bảng settings một dòng để mọi dòng có ngày snapshot và ngưỡng.",
     "Trừ hai DATE cho ra số ngày trong PostgreSQL.", "Tạo cờ một lần, rồi tổng hợp bằng FILTER; HAVING loại các nhóm quá nhỏ."],
    "Turn the top segment into one insight and one recommendation (who does what, measured how). Why do tiny segments need to be excluded?",
    "Biến nhóm đứng đầu thành một insight và một đề xuất (ai làm gì, đo bằng gì). Vì sao cần loại các nhóm quá nhỏ?",
    tags=["storytelling", "churn", "segmentation", "insight"],
    sort_en="By `churn_rate` descending, then `channel`, `level_group` A→Z.", sort_vi="Theo `churn_rate` giảm dần, rồi `channel`, `level_group` A→Z.",
)

TOPIC_PROBLEMS = {TOPIC_T4: [P943], TOPIC_T5: [P955]}

# 7 more problems (one per topic) live in story_problems_extra.py; merge them in topic order.
from story_problems_extra import EXTRA_TOPIC_PROBLEMS  # noqa: E402

for _topic, _extra in EXTRA_TOPIC_PROBLEMS.items():
    TOPIC_PROBLEMS[_topic] = sorted(TOPIC_PROBLEMS.get(_topic, []) + _extra, key=lambda p: p.num)
