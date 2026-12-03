# scripts/authoring/story_problems_extra.py
"""Data Storytelling course: 7 more SQL problems so every topic has practice (sql-913 … sql-973). All data invented.
Each solution is built by a small function so that each wrong solution differs from it by exactly one bug."""

from __future__ import annotations

from datetime import date, timedelta

from kpi_problems import pick, ri
from sql_authoring import S, W, sql

T1, T2, T3 = "story-what-is-storytelling", "story-audience-big-idea", "story-structure"
T4, T5, T6, T7 = "story-narrative-techniques", "story-insight-to-action", "story-visual-storytelling", "story-formats-delivery"

# ---------------------------------------------------------------- 913 · fact vs insight (easy)

BEAN_EN = ("You are a Data Analyst at Bean Corner, a fictional coffee chain. The weekly report only lists each store's revenue. "
           "A number alone is a fact; it starts to mean something when it is compared with something.")
BEAN_VI = ("Bạn là Data Analyst tại Bean Corner, một chuỗi cà phê giả lập. Báo cáo tuần chỉ liệt kê doanh thu từng cửa hàng. "
           "Một con số đứng một mình chỉ là fact; nó bắt đầu có ý nghĩa khi được so sánh với một thứ khác.")
STORES = ["Ben Thanh", "Thao Dien", "Phu My Hung", "Go Vap", "Tan Binh", "Binh Thanh", "Thu Duc", "District 7", "Cau Giay", "Hoan Kiem"]


def _bean(rng, t):
    rows = []
    for s in rng.permutation(STORES)[: ri(rng, 6, 9)]:
        last = ri(rng, 40, 160) * 1_000_000
        rows.append(("2026-10-05", str(s), last))
        rows.append(("2026-10-12", str(s), int(last * rng.uniform(0.7, 1.4)) // 1000 * 1000))
    return {"store_weekly": rows}


def _q913(base: str = "last_week", order: str = "change_pct DESC, store") -> str:
    return sql(f"""
        WITH w AS (
            SELECT store,
                   SUM(revenue) FILTER (WHERE week_start = (SELECT MAX(week_start) FROM store_weekly)) AS this_week,
                   SUM(revenue) FILTER (WHERE week_start = (SELECT MIN(week_start) FROM store_weekly)) AS last_week
            FROM store_weekly
            GROUP BY store
        )
        SELECT store, this_week, last_week, ROUND((this_week - last_week) * 100.0 / {base}, 2) AS change_pct
        FROM w
        ORDER BY {order};
    """)


P913 = S(
    "913", "fact-to-comparison", "Turn a Fact into a Comparison", "Biến fact thành phép so sánh", "easy", BEAN_EN, BEAN_VI,
    {"store_weekly": [("week_start", "DATE", "Monday of the week (two weeks)", "thứ Hai đầu tuần (hai tuần)"), ("store", "TEXT", "store", "cửa hàng"),
                      ("revenue", "BIGINT", "weekly revenue (VND)", "doanh thu tuần (VND)")]},
    _bean,
    ["Put the two weeks side by side for every store: `this_week` (later week) and `last_week` (earlier week).",
     "`change_pct` = (this_week − last_week) / last_week × 100, rounded to 2 decimals."],
    ["Đặt hai tuần cạnh nhau cho từng cửa hàng: `this_week` (tuần sau) và `last_week` (tuần trước).",
     "`change_pct` = (this_week − last_week) / last_week × 100, làm tròn 2 chữ số."],
    [("store", "store", "cửa hàng"), ("this_week", "revenue of the later week", "doanh thu tuần sau"),
     ("last_week", "revenue of the earlier week", "doanh thu tuần trước"), ("change_pct", "% change week over week", "% thay đổi so với tuần trước")],
    _q913(),
    [W("divide_by_this_week", "divides the change by this week instead of last week", "chia mức thay đổi cho tuần này thay vì tuần trước", _q913(base="this_week")),
     W("order_by_revenue", "sorts by this week's revenue instead of the change", "sắp xếp theo doanh thu tuần này thay vì mức thay đổi",
       _q913(order="this_week DESC, store"))],
    ["Pivot the two weeks with SUM(...) FILTER, using MIN / MAX of week_start to tell them apart.",
     "Compute the change against the earlier week (the baseline), multiply by 100.0 to avoid integer division."],
    ["Xoay hai tuần bằng SUM(...) FILTER, dùng MIN / MAX của week_start để phân biệt.",
     "Tính mức thay đổi so với tuần trước (mốc so sánh), nhân 100.0 để tránh chia số nguyên."],
    "Rewrite the top row as one sentence that a store manager would remember. Which comparison (last week, target, same week last year) would make it even stronger?",
    "Viết lại dòng đầu tiên thành một câu mà quản lý cửa hàng sẽ nhớ. Phép so sánh nào (tuần trước, target, cùng kỳ năm trước) sẽ làm câu đó mạnh hơn nữa?",
    tags=["storytelling", "fact-vs-insight", "comparison", "filter"],
    sort_en="By `change_pct` descending, then `store` A→Z.", sort_vi="Theo `change_pct` giảm dần, rồi `store` A→Z.",
)

# ---------------------------------------------------------------- 923 · big idea for the CFO (medium)

SHOP_EN = ("You are a Data Analyst at Mango Shop, a fictional fashion retailer that sells on its website, its app and two "
           "marketplaces. The CFO has five minutes and wants one big idea: where is revenue really coming from, and where is it leaking?")
SHOP_VI = ("Bạn là Data Analyst tại Mango Shop, một nhà bán lẻ thời trang giả lập bán qua website, app và hai sàn TMĐT. CFO chỉ có "
           "năm phút và muốn một big idea: doanh thu thật sự đến từ đâu, và đang rò rỉ ở đâu?")
CHANNELS = ["Website", "App", "Marketplace A", "Marketplace B"]


def _shop(rng, t):
    rows, start = [], date(2026, 10, 1)
    leak = pick(rng, CHANNELS)
    for i in range(1, ri(rng, 40, 60)):
        ch = pick(rng, CHANNELS)
        amount = ri(rng, 15, 120) * 10_000
        refund_p = 0.35 if ch == leak else 0.08
        rows.append((i, str(start + timedelta(days=ri(rng, 0, 29))), ch, amount, bool(rng.random() < refund_p)))
    # one big refunded order: refund rate by amount and by count disagree
    rows.append((len(rows) + 1, "2026-10-15", pick(rng, [c for c in CHANNELS if c != leak]), 2_500_000, True))
    return {"orders": rows}


def _q923(net: str = "FILTER (WHERE NOT is_refunded)", refund: str = "COUNT(*) FILTER (WHERE is_refunded) * 100.0 / COUNT(*)") -> str:
    return sql(f"""
        WITH c AS (
            SELECT channel,
                   COUNT(*) AS orders,
                   SUM(amount) {net} AS net_revenue,
                   {refund} AS refund_rate
            FROM orders
            GROUP BY channel
        )
        SELECT channel, orders, net_revenue,
               ROUND(net_revenue * 100.0 / SUM(net_revenue) OVER (), 2) AS net_share,
               ROUND(refund_rate, 2) AS refund_rate
        FROM c
        ORDER BY net_revenue DESC, channel;
    """)


P923 = S(
    "923", "big-idea-for-the-cfo", "One Big Idea for the CFO", "Một big idea cho CFO", "medium", SHOP_EN, SHOP_VI,
    {"orders": [("order_id", "INTEGER", "order", "đơn hàng"), ("order_date", "DATE", "order date", "ngày đặt"), ("channel", "TEXT", "sales channel", "kênh bán"),
                ("amount", "BIGINT", "order value (VND)", "giá trị đơn (VND)"), ("is_refunded", "BOOLEAN", "the order was refunded", "đơn đã bị hoàn tiền")]},
    _shop,
    ["Per `channel`: `orders` (all orders), `net_revenue` = total `amount` of orders that were **not** refunded.",
     "`net_share` = channel net revenue / net revenue of all channels × 100 (2 decimals).",
     "`refund_rate` = refunded orders / all orders of the channel × 100, counted in **orders**, not in money (2 decimals)."],
    ["Theo `channel`: `orders` (mọi đơn), `net_revenue` = tổng `amount` của các đơn **không** bị hoàn tiền.",
     "`net_share` = net revenue của kênh / net revenue của mọi kênh × 100 (2 chữ số).",
     "`refund_rate` = số đơn hoàn tiền / mọi đơn của kênh × 100, tính theo **số đơn**, không theo tiền (2 chữ số)."],
    [("channel", "sales channel", "kênh bán"), ("orders", "all orders", "mọi đơn"), ("net_revenue", "revenue without refunded orders", "doanh thu trừ đơn hoàn"),
     ("net_share", "% of all net revenue", "% tổng net revenue"), ("refund_rate", "% of orders refunded", "% đơn bị hoàn")],
    _q923(),
    [W("gross_revenue", "keeps refunded orders in net_revenue", "giữ cả đơn hoàn tiền trong net_revenue", _q923(net="")),
     W("refund_by_amount", "measures refund_rate in money instead of orders", "tính refund_rate theo tiền thay vì số đơn",
       _q923(refund="SUM(amount) FILTER (WHERE is_refunded) * 100.0 / SUM(amount)"))],
    ["Aggregate once per channel; FILTER keeps refunded orders out of the revenue but in the order count.",
     "A window SUM(...) OVER () over the aggregated rows gives each channel's share."],
    ["Tổng hợp một lần theo kênh; FILTER loại đơn hoàn khỏi doanh thu nhưng vẫn đếm trong số đơn.",
     "SUM(...) OVER () trên các dòng đã tổng hợp cho ra tỷ trọng của từng kênh."],
    "Write the big idea in one sentence (point of view + what is at stake). Why does the CFO need net revenue rather than gross revenue here?",
    "Viết big idea trong một câu (quan điểm + điều gì đang bị đe dọa). Vì sao ở đây CFO cần net revenue thay vì gross revenue?",
    tags=["storytelling", "big-idea", "audience", "window-function"],
    sort_en="By `net_revenue` descending, then `channel` A→Z.", sort_vi="Theo `net_revenue` giảm dần, rồi `channel` A→Z.",
)

# ---------------------------------------------------------------- 933 · SCQA: find the complication (medium)

GREEN_EN = ("You are a Data Analyst at Green Basket, a fictional grocery-delivery company in five regions. You are writing the "
            "monthly review with the SCQA structure, and you need the Complication: which regions are both behind target and shrinking?")
GREEN_VI = ("Bạn là Data Analyst tại Green Basket, một công ty giao đồ tạp hóa giả lập ở năm khu vực. Bạn đang viết báo cáo tháng "
            "theo cấu trúc SCQA và cần phần Complication: khu vực nào vừa chưa đạt target vừa đang đi xuống?")
REGIONS = ["North", "South", "Central", "Highlands", "Mekong"]


def _green(rng, t):
    rows, months = [], ["2026-07-01", "2026-08-01", "2026-09-01", "2026-10-01"]
    for r in REGIONS:
        rev = ri(rng, 800, 2000)
        for m in months:
            rev = int(rev * rng.uniform(0.85, 1.15))
            target = int(rev * rng.uniform(0.9, 1.15))
            rows.append((m, r, rev * 1_000_000, target * 1_000_000))
    # one region lands exactly on 95 % attainment in the latest month (the boundary of the rule)
    edge = pick(rng, REGIONS)
    i = max(k for k, row in enumerate(rows) if row[1] == edge)
    m, r, rev, _ = rows[i]
    rev = rev // 19_000_000 * 19_000_000
    rows[i] = (m, r, rev, rev // 19 * 20)
    return {"monthly_kpi": rows}


def _q933(prev: str = "LAG(revenue) OVER (PARTITION BY region ORDER BY month_start)", cut: str = "<") -> str:
    return sql(f"""
        WITH k AS (
            SELECT month_start, region, revenue, target,
                   {prev} AS prev_revenue
            FROM monthly_kpi
        )
        SELECT region,
               ROUND(revenue * 100.0 / target, 2) AS attainment,
               ROUND((revenue - prev_revenue) * 100.0 / prev_revenue, 2) AS mom_change,
               CASE WHEN revenue * 100.0 / target {cut} 95 AND revenue < prev_revenue THEN 'complication'
                    WHEN revenue * 100.0 / target {cut} 95 THEN 'watch'
                    ELSE 'on track' END AS verdict
        FROM k
        WHERE month_start = (SELECT MAX(month_start) FROM monthly_kpi)
        ORDER BY attainment, region;
    """)


P933 = S(
    "933", "scqa-find-the-complication", "SCQA: Find the Complication", "SCQA: tìm Complication", "medium", GREEN_EN, GREEN_VI,
    {"monthly_kpi": [("month_start", "DATE", "first day of the month", "ngày đầu tháng"), ("region", "TEXT", "region", "khu vực"),
                     ("revenue", "BIGINT", "revenue (VND)", "doanh thu (VND)"), ("target", "BIGINT", "revenue target (VND)", "target doanh thu (VND)")]},
    _green,
    ["Look only at the **latest** month. Per region: `attainment` = revenue / target × 100 (2 decimals).",
     "`mom_change` = % change of revenue versus the **previous** month of the same region (2 decimals).",
     "`verdict` = 'complication' when attainment < 95 **and** revenue fell versus the previous month; 'watch' when only attainment < 95; otherwise 'on track'."],
    ["Chỉ xét tháng **gần nhất**. Theo khu vực: `attainment` = revenue / target × 100 (2 chữ số).",
     "`mom_change` = % thay đổi doanh thu so với tháng **liền trước** của cùng khu vực (2 chữ số).",
     "`verdict` = 'complication' khi attainment < 95 **và** doanh thu giảm so với tháng trước; 'watch' khi chỉ có attainment < 95; còn lại 'on track'."],
    [("region", "region", "khu vực"), ("attainment", "% of target reached", "% target đạt được"), ("mom_change", "% change vs previous month", "% thay đổi so với tháng trước"),
     ("verdict", "'complication', 'watch' or 'on track'", "'complication', 'watch' hoặc 'on track'")],
    _q933(),
    [W("first_month_baseline", "compares with the first month of the data instead of the previous month", "so với tháng đầu tiên của dữ liệu thay vì tháng liền trước",
       _q933(prev="FIRST_VALUE(revenue) OVER (PARTITION BY region ORDER BY month_start)")),
     W("inclusive_cut", "uses <= 95 instead of < 95", "dùng <= 95 thay vì < 95", _q933(cut="<="))],
    ["LAG(revenue) OVER (PARTITION BY region ORDER BY month_start) brings the previous month onto the same row.",
     "Filter to the latest month **after** the window function, otherwise LAG has no previous row to read.",
     "Order the CASE from the most specific condition to the least specific."],
    ["LAG(revenue) OVER (PARTITION BY region ORDER BY month_start) đưa tháng trước lên cùng dòng.",
     "Lọc tháng gần nhất **sau** window function, nếu không LAG sẽ không có dòng trước để đọc.",
     "Sắp CASE từ điều kiện cụ thể nhất đến chung nhất."],
    "Write the S, C, Q and A of the review in four short sentences, using the 'complication' regions as the C.",
    "Viết S, C, Q và A của báo cáo trong bốn câu ngắn, dùng các khu vực 'complication' làm phần C.",
    tags=["storytelling", "scqa", "lag", "target"],
    sort_en="By `attainment` ascending, then `region` A→Z.", sort_vi="Theo `attainment` tăng dần, rồi `region` A→Z.",
)

# ---------------------------------------------------------------- 944 · storyboard the funnel (medium)

TICKET_EN = ("You are a Data Analyst at GoTicket, a fictional movie-ticket app. You are storyboarding a deck about the purchase "
             "funnel and want the slide that shows where people drop off. Events can be logged more than once per user.")
TICKET_VI = ("Bạn là Data Analyst tại GoTicket, một app đặt vé xem phim giả lập. Bạn đang lên storyboard cho bộ slide về phễu "
             "mua vé và cần slide cho thấy người dùng rơi rụng ở đâu. Một sự kiện có thể được ghi nhiều lần cho cùng một người.")
STEPS = ["open_app", "pick_movie", "pick_seat", "pay"]


def _ticket(rng, t):
    rows = []
    keep = [1.0, rng.uniform(0.55, 0.85), rng.uniform(0.35, 0.8), rng.uniform(0.4, 0.9)]
    for u in range(1, ri(rng, 40, 70)):
        for i, s in enumerate(STEPS):
            if rng.random() > keep[i]:
                break
            for _ in range(ri(rng, 1, 3) if i < 2 else 1):  # repeated logs on the early steps
                rows.append((u, s, str(date(2026, 11, 1) + timedelta(days=ri(rng, 0, 6)))))
    return {"funnel_events": rows}


def _q944(cnt: str = "COUNT(DISTINCT user_id)", base: str = "LAG(users) OVER (ORDER BY step_no)") -> str:
    return sql(f"""
        WITH s AS (
            SELECT funnel_step,
                   CASE funnel_step WHEN 'open_app' THEN 1 WHEN 'pick_movie' THEN 2 WHEN 'pick_seat' THEN 3 ELSE 4 END AS step_no,
                   {cnt} AS users
            FROM funnel_events
            GROUP BY funnel_step
        ),
        c AS (
            SELECT funnel_step, step_no, users, {base} AS prev_users
            FROM s
        )
        SELECT funnel_step, users,
               ROUND(users * 100.0 / prev_users, 2) AS step_conversion,
               prev_users - users AS lost_users
        FROM c
        ORDER BY step_no;
    """)


P944 = S(
    "944", "storyboard-the-funnel", "Storyboard the Funnel", "Storyboard cho phễu mua vé", "medium", TICKET_EN, TICKET_VI,
    {"funnel_events": [("user_id", "INTEGER", "user", "người dùng"), ("funnel_step", "TEXT", "'open_app', 'pick_movie', 'pick_seat' or 'pay'", "'open_app', 'pick_movie', 'pick_seat' hoặc 'pay'"),
                       ("event_date", "DATE", "day of the event", "ngày phát sinh sự kiện")]},
    _ticket,
    ["Funnel order: open_app → pick_movie → pick_seat → pay. Per step: `users` = **distinct** users who reached it.",
     "`step_conversion` = users of the step / users of the **previous** step × 100 (2 decimals; NULL for the first step).",
     "`lost_users` = users of the previous step − users of the step (NULL for the first step)."],
    ["Thứ tự phễu: open_app → pick_movie → pick_seat → pay. Theo bước: `users` = số người dùng **khác nhau** đã tới bước đó.",
     "`step_conversion` = users của bước / users của bước **liền trước** × 100 (2 chữ số; NULL ở bước đầu).",
     "`lost_users` = users bước liền trước − users của bước (NULL ở bước đầu)."],
    [("funnel_step", "funnel step", "bước trong phễu"), ("users", "distinct users", "số người dùng khác nhau"),
     ("step_conversion", "% of the previous step", "% so với bước trước"), ("lost_users", "users lost since the previous step", "số người rơi rụng so với bước trước")],
    _q944(),
    [W("count_events", "counts events instead of distinct users", "đếm sự kiện thay vì người dùng khác nhau", _q944(cnt="COUNT(*)")),
     W("vs_first_step", "compares every step with the first step instead of the previous one", "so mọi bước với bước đầu thay vì bước liền trước",
       _q944(base="CASE WHEN step_no = 1 THEN NULL ELSE FIRST_VALUE(users) OVER (ORDER BY step_no) END"))],
    ["Map each step name to its position with a CASE, so the funnel can be ordered.",
     "COUNT(DISTINCT user_id) removes the repeated logs.", "LAG over the step position gives the previous step's users."],
    ["Ánh xạ tên bước sang vị trí bằng CASE để sắp thứ tự phễu.",
     "COUNT(DISTINCT user_id) loại các lần ghi lặp.", "LAG theo vị trí bước cho số users của bước liền trước."],
    "Write the message title of the funnel slide (the 'so what', not 'Funnel by step'). Which step would you zoom in on in the next slide?",
    "Viết tiêu đề thông điệp cho slide phễu (phần 'so what', không phải 'Funnel theo bước'). Bạn sẽ phóng to bước nào ở slide tiếp theo?",
    tags=["storytelling", "storyboard", "funnel", "lag"],
    sort_en="In funnel order (open_app first).", sort_vi="Theo thứ tự phễu (open_app trước).",
)

# ---------------------------------------------------------------- 954 · size the recommendation (hard)

MART_EN = ("You are a Data Analyst at Lotus Mart, a fictional convenience-store chain. Your insight: some stores convert far fewer "
           "visitors into buyers than their neighbours. Before recommending anything, the COO asks: how much is it worth?")
MART_VI = ("Bạn là Data Analyst tại Lotus Mart, một chuỗi cửa hàng tiện lợi giả lập. Insight của bạn: một số cửa hàng biến ít khách ghé "
           "thành người mua hơn hẳn các cửa hàng cùng khu vực. Trước khi đề xuất, COO hỏi: việc này đáng giá bao nhiêu?")


def _mart(rng, t):
    rows, sid = [], 1
    for r in ["North", "South", "Central"]:
        for _ in range(ri(rng, 4, 7)):
            visitors = ri(rng, 3000, 12000)
            conv = rng.uniform(0.12, 0.35)
            rows.append((sid, r, visitors, int(visitors * conv), ri(rng, 45, 120) * 1000))
            sid += 1
    rows.append((sid, "South", 20000, 1600, 60000))  # a big laggard pulls the average far below the median
    return {"store_metrics": rows}


def _q954(center: str = "PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY conv)", keep: str = "WHERE s.conv < m.center_conv") -> str:
    return sql(f"""
        WITH s AS (
            SELECT store_id, region, visitors, avg_basket, buyers * 1.0 / visitors AS conv
            FROM store_metrics
        ),
        m AS (
            SELECT region, {center} AS center_conv
            FROM s
            GROUP BY region
        )
        SELECT s.region,
               COUNT(*) AS stores_below,
               ROUND(SUM(s.visitors * (m.center_conv - s.conv) * s.avg_basket)) AS extra_revenue
        FROM s
        JOIN m ON m.region = s.region
        {keep}
        GROUP BY s.region
        ORDER BY extra_revenue DESC, s.region;
    """)


P954 = S(
    "954", "size-the-recommendation", "Size the Recommendation", "Định lượng giá trị của đề xuất", "hard", MART_EN, MART_VI,
    {"store_metrics": [("store_id", "INTEGER", "store", "cửa hàng"), ("region", "TEXT", "region", "khu vực"), ("visitors", "INTEGER", "visitors last month", "lượt khách ghé tháng trước"),
                       ("buyers", "INTEGER", "visitors who bought", "số khách có mua"), ("avg_basket", "INTEGER", "average basket (VND)", "giá trị giỏ hàng trung bình (VND)")]},
    _mart,
    ["`conversion` of a store = buyers / visitors. The benchmark of a region is the **median** conversion of its stores (PERCENTILE_CONT(0.5)).",
     "For every store **below** its region's median: extra revenue = visitors × (median − conversion) × avg_basket.",
     "Per region: `stores_below` and `extra_revenue` (sum, rounded to a whole number). Regions with no store below the median do not appear."],
    ["`conversion` của cửa hàng = buyers / visitors. Mốc so sánh của khu vực là **trung vị** conversion các cửa hàng trong khu vực (PERCENTILE_CONT(0.5)).",
     "Với mỗi cửa hàng **dưới** trung vị khu vực: doanh thu tăng thêm = visitors × (trung vị − conversion) × avg_basket.",
     "Theo khu vực: `stores_below` và `extra_revenue` (tổng, làm tròn số nguyên). Khu vực không có cửa hàng nào dưới trung vị thì không xuất hiện."],
    [("region", "region", "khu vực"), ("stores_below", "stores below the regional median", "số cửa hàng dưới trung vị khu vực"),
     ("extra_revenue", "revenue if they reached the median (VND)", "doanh thu tăng thêm nếu đạt trung vị (VND)")],
    _q954(),
    [W("average_benchmark", "uses the average conversion as the benchmark instead of the median", "dùng conversion trung bình làm mốc thay vì trung vị",
       _q954(center="AVG(conv)")),
     W("all_stores", "keeps stores above the median (negative gaps reduce the total)", "giữ cả cửa hàng trên trung vị (khoảng cách âm làm giảm tổng)",
       _q954(keep="WHERE s.conv <> m.center_conv"))],
    ["Compute conversion with * 1.0 so the division is not an integer division.",
     "PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY conv) with GROUP BY region gives the regional median; join it back to the stores.",
     "Keep only the stores below the median before summing, otherwise stores above it cancel out the opportunity."],
    ["Tính conversion với * 1.0 để phép chia không phải chia số nguyên.",
     "PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY conv) với GROUP BY region cho trung vị khu vực; join lại với các cửa hàng.",
     "Chỉ giữ cửa hàng dưới trung vị trước khi cộng, nếu không các cửa hàng trên trung vị sẽ triệt tiêu cơ hội."],
    "Write the recommendation as 'who does what, by when, measured how', and quote the sized opportunity. Why is the median a fairer benchmark than the average here?",
    "Viết đề xuất theo dạng 'ai làm gì, khi nào, đo bằng gì' và nêu giá trị cơ hội đã tính. Vì sao trung vị là mốc công bằng hơn trung bình ở đây?",
    tags=["storytelling", "recommendation", "impact-sizing", "percentile"],
    sort_en="By `extra_revenue` descending, then `region` A→Z.", sort_vi="Theo `extra_revenue` giảm dần, rồi `region` A→Z.",
)

# ---------------------------------------------------------------- 963 · what to annotate (medium)

FIT_EN = ("You are a Data Analyst at FitNow, a fictional fitness app. You are making a line chart of daily sign-ups for the "
          "marketing team and want to annotate only three points: the peak, the trough and the latest day.")
FIT_VI = ("Bạn là Data Analyst tại FitNow, một app tập luyện giả lập. Bạn đang vẽ biểu đồ đường số đăng ký mỗi ngày cho team "
          "marketing và chỉ muốn chú thích ba điểm: đỉnh, đáy và ngày gần nhất.")


def _fit(rng, t):
    start, n = date(2026, 10, 1), ri(rng, 20, 30)
    vals = [ri(rng, 80, 220) for _ in range(n)]
    i, j = sorted(rng.choice(n - 1, size=2, replace=False))  # tie the peak twice, never on the last day
    vals[j] = vals[i] = max(vals) + ri(rng, 5, 30)
    return {"daily_signups": [(str(start + timedelta(days=k)), v) for k, v in enumerate(vals)]}


def _q963(tie: str = "signup_date", base: str = "a.avg_signups") -> str:
    return sql(f"""
        WITH a AS (SELECT AVG(signups) AS avg_signups FROM daily_signups),
        pts AS (
            (SELECT 'peak' AS marker, signup_date, signups FROM daily_signups ORDER BY signups DESC, {tie} LIMIT 1)
            UNION ALL
            (SELECT 'trough', signup_date, signups FROM daily_signups ORDER BY signups, {tie} LIMIT 1)
            UNION ALL
            (SELECT 'latest', signup_date, signups FROM daily_signups ORDER BY signup_date DESC LIMIT 1)
        )
        SELECT p.marker, p.signup_date, p.signups, ROUND((p.signups - a.avg_signups) * 100.0 / {base}, 2) AS vs_avg_pct
        FROM pts p
        CROSS JOIN a
        ORDER BY p.signup_date;
    """)


P963 = S(
    "963", "points-to-annotate", "Pick the Points to Annotate", "Chọn điểm cần chú thích", "medium", FIT_EN, FIT_VI,
    {"daily_signups": [("signup_date", "DATE", "day", "ngày"), ("signups", "INTEGER", "new sign-ups that day", "số đăng ký mới trong ngày")]},
    _fit,
    ["Return exactly three rows, `marker` = 'peak' (most sign-ups), 'trough' (fewest) and 'latest' (last day).",
     "On a tie for peak or trough, take the **earliest** day.",
     "`vs_avg_pct` = (signups − average daily signups) / average × 100 (2 decimals), the average taken over all days."],
    ["Trả về đúng ba dòng, `marker` = 'peak' (nhiều đăng ký nhất), 'trough' (ít nhất) và 'latest' (ngày cuối).",
     "Nếu đỉnh hoặc đáy bằng nhau, lấy ngày **sớm nhất**.",
     "`vs_avg_pct` = (signups − số đăng ký trung bình mỗi ngày) / trung bình × 100 (2 chữ số), trung bình tính trên mọi ngày."],
    [("marker", "'peak', 'trough' or 'latest'", "'peak', 'trough' hoặc 'latest'"), ("signup_date", "day", "ngày"), ("signups", "sign-ups that day", "số đăng ký"),
     ("vs_avg_pct", "% above (+) or below (−) the daily average", "% cao hơn (+) hoặc thấp hơn (−) trung bình ngày")],
    _q963(),
    [W("latest_tie", "breaks ties with the latest day instead of the earliest", "phá thế hòa bằng ngày muộn nhất thay vì sớm nhất", _q963(tie="signup_date DESC")),
     W("divide_by_point", "divides by the point's own sign-ups instead of the average", "chia cho chính số đăng ký của điểm thay vì trung bình", _q963(base="p.signups"))],
    ["Three small ORDER BY … LIMIT 1 queries joined with UNION ALL give the three points (wrap each in parentheses).",
     "Add the date as a second sort key to break ties.", "CROSS JOIN a one-row CTE with the average to compare every point with it."],
    ["Ba truy vấn nhỏ ORDER BY … LIMIT 1 nối bằng UNION ALL cho ba điểm (bọc mỗi truy vấn trong ngoặc).",
     "Thêm ngày làm khóa sắp xếp thứ hai để phá thế hòa.", "CROSS JOIN với CTE một dòng chứa trung bình để so mọi điểm với nó."],
    "Write the annotation text for each point (≤ 8 words). Which one deserves the strongest colour, and what title would you give the chart?",
    "Viết chú thích cho từng điểm (≤ 8 từ). Điểm nào xứng đáng được tô màu nổi nhất, và bạn đặt tiêu đề gì cho biểu đồ?",
    tags=["storytelling", "annotation", "union", "visual"],
    sort_en="By `signup_date` ascending.", sort_vi="Theo `signup_date` tăng dần.",
)

# ---------------------------------------------------------------- 973 · the weekly update message (medium)

PAY_EN = ("You are a Data Analyst at ZenPay, a fictional e-wallet. Every Monday you post a three-line KPI update in the team "
          "channel: this week vs last week, with an arrow per KPI. Build the numbers behind the message.")
PAY_VI = ("Bạn là Data Analyst tại ZenPay, một ví điện tử giả lập. Mỗi thứ Hai bạn gửi một tin cập nhật KPI ba dòng vào kênh team: "
          "tuần này so với tuần trước, kèm mũi tên cho từng KPI. Hãy dựng số liệu cho tin nhắn đó.")


def _pay(rng, t):
    rows, end = [], date(2026, 11, 22)
    base = {"payments": ri(rng, 450, 750) * 20, "new_users": ri(rng, 15, 45) * 20, "tpv_million": ri(rng, 75, 200) * 20}  # multiples of 20: ×1.05 stays exact
    trend = {k: rng.uniform(-0.15, 0.15) for k in base}
    for k in base:
        trend[k] = pick(rng, [0.05, -0.05]) if rng.random() < 0.3 else trend[k]  # sometimes land exactly on the ±5 % threshold
    for k, b in base.items():
        for d in range(15):  # 15 days: one day older than the two weeks compared
            day = end - timedelta(days=d)
            factor = (1 + trend[k]) if d < 7 else 1.0
            rows.append((str(day), k, int(round(b * factor))))
    return {"kpi_daily": rows}


def _q973(span: int = 7, up: str = ">=") -> str:
    down = "<=" if up == ">=" else "<"
    return sql(f"""
        WITH r AS (SELECT MAX(report_date) AS last_day FROM kpi_daily),
        w AS (
            SELECT k.kpi,
                   SUM(k.amount) FILTER (WHERE k.report_date > r.last_day - {span}) AS this_week,
                   SUM(k.amount) FILTER (WHERE k.report_date <= r.last_day - {span} AND k.report_date > r.last_day - {2 * span}) AS last_week
            FROM kpi_daily k
            CROSS JOIN r
            GROUP BY k.kpi
        )
        SELECT kpi, this_week, last_week,
               ROUND((this_week - last_week) * 100.0 / last_week, 2) AS change_pct,
               CASE WHEN (this_week - last_week) * 100.0 / last_week {up} 5 THEN 'up'
                    WHEN (this_week - last_week) * 100.0 / last_week {down} -5 THEN 'down'
                    ELSE 'flat' END AS trend
        FROM w
        ORDER BY kpi;
    """)


P973 = S(
    "973", "weekly-update-message", "Numbers for the Weekly Update", "Số liệu cho tin cập nhật hằng tuần", "medium", PAY_EN, PAY_VI,
    {"kpi_daily": [("report_date", "DATE", "day", "ngày"), ("kpi", "TEXT", "'payments', 'new_users' or 'tpv_million'", "'payments', 'new_users' hoặc 'tpv_million'"),
                   ("amount", "INTEGER", "daily figure of the KPI", "số liệu trong ngày của KPI")]},
    _pay,
    ["`this_week` = the last 7 days of the data (the latest `report_date` and the 6 days before it); `last_week` = the 7 days before those.",
     "`change_pct` = (this_week − last_week) / last_week × 100 (2 decimals).",
     "`trend` = 'up' when the change is ≥ 5 %, 'down' when it is ≤ −5 %, otherwise 'flat' (compare the unrounded change)."],
    ["`this_week` = 7 ngày cuối của dữ liệu (`report_date` gần nhất và 6 ngày trước đó); `last_week` = 7 ngày trước nữa.",
     "`change_pct` = (this_week − last_week) / last_week × 100 (2 chữ số).",
     "`trend` = 'up' khi mức thay đổi ≥ 5 %, 'down' khi ≤ −5 %, còn lại 'flat' (so sánh trên giá trị chưa làm tròn)."],
    [("kpi", "KPI", "KPI"), ("this_week", "total of the last 7 days", "tổng 7 ngày gần nhất"), ("last_week", "total of the 7 days before", "tổng 7 ngày trước đó"),
     ("change_pct", "% change", "% thay đổi"), ("trend", "'up', 'down' or 'flat'", "'up', 'down' hoặc 'flat'")],
    _q973(),
    [W("eight_day_weeks", "builds 8-day windows (off by one on the dates)", "tạo cửa sổ 8 ngày (lệch một ngày)", _q973(span=8)),
     W("strict_threshold", "uses > 5 / < −5, so exactly ±5 % counts as flat", "dùng > 5 / < −5, nên đúng ±5 % bị tính là flat", _q973(up=">"))],
    ["Anchor both windows on MAX(report_date) from a one-row CTE; subtracting an integer from a DATE moves it by days.",
     "Two SUM(...) FILTER clauses build both weeks in one pass.", "Use the unrounded expression in the CASE so rounding never moves a KPI across the threshold."],
    ["Neo hai cửa sổ vào MAX(report_date) từ một CTE một dòng; trừ một số nguyên khỏi DATE là lùi số ngày đó.",
     "Hai mệnh đề SUM(...) FILTER tạo cả hai tuần trong một lần quét.", "Dùng biểu thức chưa làm tròn trong CASE để việc làm tròn không đẩy KPI qua ngưỡng."],
    "Write the three-line update (one line per KPI, arrow + number + one-word reason). What would you put first if one KPI is 'down'?",
    "Viết tin cập nhật ba dòng (mỗi KPI một dòng: mũi tên + con số + lý do một từ). Bạn sẽ đặt gì lên đầu nếu có một KPI 'down'?",
    tags=["storytelling", "kpi-update", "date-window", "filter"],
    sort_en="By `kpi` A→Z.", sort_vi="Theo `kpi` A→Z.",
)

EXTRA_TOPIC_PROBLEMS = {T1: [P913], T2: [P923], T3: [P933], T4: [P944], T5: [P954], T6: [P963], T7: [P973]}
