# scripts/authoring/domain_sql3.py
"""Marketing (mkt), HR (hrm) and Manufacturing (mfg) courses: SQL problems sql-014 … sql-037. Companies and data are invented."""

from __future__ import annotations

from datetime import date, datetime, timedelta

from domain_sql2 import P
from kpi_problems import pick, ri

MIRA = ("You are a Data Analyst at **Mira Beauty**, a (fictional) online cosmetics shop.", "Bạn là Data Analyst tại **Mira Beauty**, một shop mỹ phẩm online (hư cấu).")
ORION = ("You are a People Analyst at **Orion Tech**, a (fictional) software company.", "Bạn là People Analyst tại **Orion Tech**, một công ty phần mềm (hư cấu).")
KOVA = ("You are a Data Analyst at **Kova Works**, a (fictional) bicycle factory.", "Bạn là Data Analyst tại **Kova Works**, một nhà máy sản xuất xe đạp (hư cấu).")
INT, TXT, DAY, TS, NUM = "INTEGER", "TEXT", "DATE", "TIMESTAMP", "NUMERIC(10,2)"


def R(src: str, *pairs) -> str:
    """The solution with one mistake: every (old, new) must really change the text."""
    for a, b in pairs:
        if a not in src:
            raise ValueError(f"not found: {a}")
        src = src.replace(a, b)
    return src


def mix(rng, rows):
    return [rows[int(i)] for i in rng.permutation(len(rows))]


D0 = date(2026, 6, 1)

# ================================================================= Marketing
def _kpi(rng, t):
    rows = []
    for c, ctr, cvr in (("Video", 3.0, 0.4), ("Search", 6.0, 4.5), ("Influencer", 1.5, 1.0), ("Banner", 0.3, 0.0)):
        for d in range(ri(rng, 6, 9)):
            imp = ri(rng, 2, 90) * 1000
            clk = int(imp * ctr / 100 * (0.5 + float(rng.random())))
            o = int(clk * cvr / 100 * (0.5 + float(rng.random())))
            rows.append((D0 + timedelta(days=d), c, imp, clk, ri(rng, 3, 60) * 50000, o, o * ri(rng, 25, 60) * 10000))
    return {"ad_days": mix(rng, rows)}


_KPI = """
    SELECT campaign, SUM(spend) AS spend, ROUND(SUM(clicks) * 100.0 / SUM(impressions), 2) AS ctr_pct,
           ROUND(SUM(orders) * 100.0 / SUM(clicks), 2) AS cvr_pct, ROUND(SUM(spend) * 1.0 / NULLIF(SUM(orders), 0), 0) AS cpa,
           ROUND(SUM(revenue) * 1.0 / SUM(spend), 2) AS roas
    FROM ad_days GROUP BY campaign ORDER BY campaign;
"""
P14 = P(
    "014", "campaign-kpis", "Campaign KPIs in One Table", "KPI chiến dịch trong một bảng", "easy", MIRA,
    "Four campaigns ran in June. The team wants one row per campaign with the metrics everybody discusses in the weekly meeting.",
    "Bốn chiến dịch chạy trong tháng 6. Team muốn mỗi chiến dịch một dòng với các chỉ số được bàn trong buổi họp tuần.",
    {"ad_days": [("day", DAY, "day", "ngày"), ("campaign", TXT, "campaign", "chiến dịch"), ("impressions", INT, "times the ad was shown", "số lần hiển thị"), ("clicks", INT, "clicks", "số click"), ("spend", INT, "advertising cost (VND)", "chi phí quảng cáo (VND)"), ("orders", INT, "orders", "số đơn"), ("revenue", INT, "revenue (VND)", "doanh thu (VND)")]}, _kpi,
    ["`ctr_pct` = clicks / impressions × 100 and `cvr_pct` = orders / clicks × 100, both from the **totals** of the campaign, 2 decimals.", "`cpa` = spend / orders, 0 decimals. NULL when the campaign has no order.", "`roas` = revenue / spend, 2 decimals."],
    ["`ctr_pct` = click / impressions × 100 và `cvr_pct` = đơn / click × 100, đều tính từ **tổng** của chiến dịch, 2 chữ số.", "`cpa` = chi phí / số đơn, 0 chữ số. NULL khi chiến dịch chưa có đơn.", "`roas` = doanh thu / chi phí, 2 chữ số."],
    [("campaign", "campaign", "chiến dịch"), ("spend", "total cost", "tổng chi phí"), ("ctr_pct", "click-through rate", "tỷ lệ click"), ("cvr_pct", "conversion rate", "tỷ lệ chuyển đổi"), ("cpa", "cost per order", "chi phí mỗi đơn"), ("roas", "revenue per VND spent", "doanh thu trên mỗi đồng chi")],
    _KPI,
    [("average_of_rates", "averages the daily rates: a tiny day counts as much as a big one", "lấy trung bình tỷ lệ từng ngày: ngày rất nhỏ nặng ngang ngày lớn", R(_KPI, ("ROUND(SUM(clicks) * 100.0 / SUM(impressions), 2)", "ROUND(AVG(clicks * 100.0 / impressions), 2)"))),
     ("zero_cpa", "shows a CPA of 0 for a campaign without orders, which then looks like the best one", "ghi CPA bằng 0 cho chiến dịch không có đơn, khiến nó trông tốt nhất", R(_KPI, ("ROUND(SUM(spend) * 1.0 / NULLIF(SUM(orders), 0), 0)", "COALESCE(ROUND(SUM(spend) * 1.0 / NULLIF(SUM(orders), 0), 0), 0)")))],
    ["Group by campaign and sum everything first.", "Divide the sums, not the daily rates.", "`NULLIF(SUM(orders), 0)` protects the division."],
    ["Nhóm theo chiến dịch và cộng tất cả trước.", "Chia các tổng cho nhau, không lấy trung bình tỷ lệ từng ngày.", "`NULLIF(SUM(orders), 0)` bảo vệ phép chia."],
    "Video has a high CTR and a poor ROAS. Is the problem the ad or the landing page?", "Video có CTR cao nhưng ROAS kém. Vấn đề nằm ở quảng cáo hay trang đích?",
    ["marketing", "ctr", "roas"], "By `campaign` A→Z.", "Theo `campaign` A→Z.")

STEPS = ("visit", "product", "cart", "order")


def _fun(rng, t):
    rows, i = [], 0
    for s in range(1, ri(rng, 70, 100)):
        at = datetime(2026, 6, 1, 8) + timedelta(minutes=ri(rng, 0, 20000))
        for step, p in zip(STEPS, (1, 0.7, 0.45, 0.5), strict=True):
            if rng.random() > p:
                break
            for _ in range(pick(rng, [1, 1, 2, 3]) if step in ("product", "cart") else 1):
                i += 1
                at += timedelta(minutes=ri(rng, 1, 6))
                rows.append((i, s, step, at))
    return {"events": mix(rng, rows)}


_FUN = """
    WITH s AS (
        SELECT event_type AS step, CASE event_type WHEN 'visit' THEN 1 WHEN 'product' THEN 2 WHEN 'cart' THEN 3 ELSE 4 END AS step_no,
               COUNT(DISTINCT session_id) AS sessions
        FROM events GROUP BY event_type
    )
    SELECT step_no, step, sessions, ROUND(sessions * 100.0 / LAG(sessions) OVER (ORDER BY step_no), 1) AS step_rate_pct,
           LAG(sessions) OVER (ORDER BY step_no) - sessions AS lost
    FROM s ORDER BY step_no;
"""
P15 = P(
    "015", "funnel-weakest-step", "Find the Weakest Step of the Funnel", "Tìm bước yếu nhất của phễu", "medium", MIRA,
    "The shop knows that 2% of visitors buy. It does not know where the others leave. Build the funnel from the event log.",
    "Shop biết 2% khách ghé thăm có mua hàng, nhưng không biết số còn lại rời đi ở đâu. Hãy dựng phễu từ log sự kiện.",
    {"events": [("event_id", INT, "event", "sự kiện"), ("session_id", INT, "visit session", "phiên truy cập"), ("event_type", TXT, "'visit', 'product', 'cart' or 'order'; the same step can appear several times in a session", "'visit', 'product', 'cart' hoặc 'order'; một bước có thể lặp lại trong cùng một phiên"), ("event_time", TS, "time", "thời điểm")]}, _fun,
    ["Steps in the order 1 visit, 2 product, 3 cart, 4 order.", "`sessions` counts each session **once** per step.", "`step_rate_pct` = sessions of this step / sessions of the **previous** step × 100, 1 decimal. `lost` = sessions lost since the previous step. Both NULL for step 1."],
    ["Thứ tự bước: 1 visit, 2 product, 3 cart, 4 order.", "`sessions` đếm mỗi phiên **một lần** ở mỗi bước.", "`step_rate_pct` = số phiên của bước này / số phiên của bước **liền trước** × 100, 1 chữ số. `lost` = số phiên mất đi so với bước trước. Cả hai NULL ở bước 1."],
    [("step_no", "1 to 4", "1 đến 4"), ("step", "name of the step", "tên bước"), ("sessions", "sessions reaching the step", "số phiên tới bước này"), ("step_rate_pct", "share of the previous step", "tỷ lệ so với bước trước"), ("lost", "sessions lost", "số phiên bị mất")],
    _FUN,
    [("counts_events", "counts events: a person who opens three products is counted three times", "đếm sự kiện: người mở ba sản phẩm bị đếm ba lần", R(_FUN, ("COUNT(DISTINCT session_id)", "COUNT(*)"))),
     ("rate_of_first", "divides by the visits, so the weakest step stays hidden", "chia cho số visit nên không thấy bước yếu nhất", R(_FUN, ("sessions * 100.0 / LAG(sessions) OVER (ORDER BY step_no)", "sessions * 100.0 / NULLIF(FIRST_VALUE(sessions) OVER (ORDER BY step_no), CASE WHEN step_no = 1 THEN sessions END)")))],
    ["`COUNT(DISTINCT session_id)` per step.", "A `CASE` gives the steps a number to sort by.", "`LAG` reads the previous step."],
    ["`COUNT(DISTINCT session_id)` cho từng bước.", "`CASE` đánh số bước để sắp xếp.", "`LAG` đọc giá trị của bước trước."],
    "Half of the carts are never paid. Which two things would you check on the payment page?", "Một nửa giỏ hàng không được thanh toán. Bạn sẽ kiểm tra hai điều gì ở trang thanh toán?",
    ["marketing", "funnel", "window-functions"], "By `step_no`.", "Theo `step_no`.")

CH = ["Video", "Search", "E-mail", "Social"]


def _att(rng, t):
    orders, tp = [], []
    for o in range(1, ri(rng, 18, 26)):
        at = datetime(2026, 6, 10, 9) + timedelta(hours=ri(rng, 0, 400), minutes=7 * o)
        orders.append((o, 100 + o, at, ri(rng, 10, 90) * 12000))
        n = ri(rng, 0, 4)
        for k in range(n):
            tp.append((100 + o, "Video" if k == n - 1 and rng.random() < .6 else pick(rng, CH), at - timedelta(hours=ri(rng, 1, 230) + k, minutes=k)))
        if rng.random() < .35:
            tp.append((100 + o, pick(rng, CH), at + timedelta(hours=ri(rng, 2, 40))))
    return {"orders": mix(rng, orders), "touchpoints": [(i + 1, *r) for i, r in enumerate(mix(rng, tp))]}


_ATT = """
    WITH t AS (
        SELECT o.order_id, o.amount, COALESCE(p.channel, 'Direct') AS channel,
               ROW_NUMBER() OVER (PARTITION BY o.order_id ORDER BY p.touched_at DESC, p.touch_id DESC) AS from_last,
               ROW_NUMBER() OVER (PARTITION BY o.order_id ORDER BY p.touched_at, p.touch_id) AS from_first,
               COUNT(*) OVER (PARTITION BY o.order_id) AS n
        FROM orders o LEFT JOIN touchpoints p ON p.customer_id = o.customer_id AND p.touched_at <= o.ordered_at AND p.touched_at > o.ordered_at - INTERVAL '7 days'
    )
    SELECT channel, COALESCE(SUM(amount) FILTER (WHERE from_last = 1), 0) AS last_click, COALESCE(SUM(amount) FILTER (WHERE from_first = 1), 0) AS first_click,
           ROUND(SUM(amount * 1.0 / n), 0) AS linear
    FROM t GROUP BY channel ORDER BY channel;
"""
P16 = P(
    "016", "attribution-three-models", "Three Attribution Models Side by Side", "Ba mô hình attribution cạnh nhau", "hard", MIRA,
    "Each channel manager uses the model that flatters the own channel. Show last click, first click and linear in one table, so that everybody talks about the same numbers.",
    "Quản lý kênh nào cũng dùng mô hình có lợi cho kênh của mình. Hãy đặt last click, first click và linear trong một bảng để mọi người nói về cùng một bộ số.",
    {"orders": [("order_id", INT, "order", "đơn hàng"), ("customer_id", INT, "customer (one order each)", "khách hàng (mỗi khách một đơn)"), ("ordered_at", TS, "time of the order", "thời điểm đặt"), ("amount", INT, "order value (VND)", "giá trị đơn (VND)")],
     "touchpoints": [("touch_id", INT, "contact", "lần tiếp xúc"), ("customer_id", INT, "customer", "khách hàng"), ("channel", TXT, "channel", "kênh"), ("touched_at", TS, "time of the contact", "thời điểm tiếp xúc")]}, _att,
    ["A contact counts if it happened **before or at** the order and **less than 7 days** before it.", "`last_click` and `first_click` give the whole amount to one contact, `linear` shares it equally between all contacts of the order (0 decimals at the end). 0 when a channel receives nothing.", "Orders without a counted contact go to the channel `Direct`."],
    ["Một lần tiếp xúc được tính nếu diễn ra **trước hoặc đúng lúc** đặt đơn và cách đơn **dưới 7 ngày**.", "`last_click` và `first_click` ghi toàn bộ giá trị cho một lần tiếp xúc, `linear` chia đều cho mọi lần tiếp xúc của đơn (0 chữ số ở bước cuối). Ghi 0 khi kênh không được gì.", "Đơn không có lần tiếp xúc nào được tính thì thuộc kênh `Direct`."],
    [("channel", "channel or Direct", "kênh hoặc Direct"), ("last_click", "revenue, last click", "doanh thu theo last click"), ("first_click", "revenue, first click", "doanh thu theo first click"), ("linear", "revenue, linear", "doanh thu theo linear")],
    _ATT,
    [("touches_after_order", "also counts contacts after the purchase, which cannot have caused it", "tính cả lần tiếp xúc sau khi mua, vốn không thể tạo ra đơn", R(_ATT, ("p.touched_at <= o.ordered_at AND ", ""))),
     ("drops_direct", "an inner join drops the orders without a contact, so the total is too small", "inner join làm mất đơn không có tiếp xúc nên tổng bị thiếu", R(_ATT, ("LEFT JOIN", "JOIN"))),
     ("full_credit", "gives the full amount to every contact: the same sale is counted several times", "ghi đủ giá trị cho mọi lần tiếp xúc: cùng một đơn bị tính nhiều lần", R(_ATT, ("amount * 1.0 / n", "amount * 1.0")))],
    ["Put both time conditions into the `ON` part of a `LEFT JOIN`.", "Number the contacts from the start and from the end, and count them.", "Check: each of the three columns adds up to the total of `orders` (up to rounding)."],
    ["Đặt cả hai điều kiện thời gian vào `ON` của `LEFT JOIN`.", "Đánh số lần tiếp xúc từ đầu và từ cuối, đồng thời đếm số lần.", "Kiểm tra: mỗi cột trong ba cột đều cộng lại bằng tổng của `orders` (sai lệch do làm tròn)."],
    "Video is strong with first click and weak with last click. What does this say about its job?", "Video mạnh theo first click và yếu theo last click. Điều đó nói gì về vai trò của nó?",
    ["marketing", "attribution", "window-functions"], "By `channel` A→Z.", "Theo `channel` A→Z.")


def _hold(rng, t):
    rows, i = [], 0
    for c, a, b in (("Birthday voucher", .55, .50), ("Free shipping", .5, .28), ("Win-back mail", .3, .1)):
        for g, n, p in (("exposed", ri(rng, 40, 60), a), ("holdout", ri(rng, 15, 25), b)):
            for _ in range(n):
                i += 1
                rows.append((i, c, g, int(rng.random() < p)))
    return {"campaign_customers": mix(rng, rows)}


_HOLD = """
    WITH g AS (
        SELECT campaign, COUNT(*) FILTER (WHERE grp = 'exposed') AS reached, SUM(bought) FILTER (WHERE grp = 'exposed') AS buyers,
               AVG(bought) FILTER (WHERE grp = 'exposed') AS r1, AVG(bought) FILTER (WHERE grp = 'holdout') AS r0
        FROM campaign_customers GROUP BY campaign
    )
    SELECT campaign, reached, buyers, ROUND(r1 * 100, 1) AS exposed_rate_pct, ROUND(r0 * 100, 1) AS holdout_rate_pct, ROUND(reached * (r1 - r0), 1) AS incremental_buyers
    FROM g ORDER BY campaign;
"""
P17 = P(
    "017", "holdout-incremental-buyers", "How Many Buyers Did the Campaign Really Add?", "Chiến dịch thật sự tạo thêm bao nhiêu người mua?", "easy", MIRA,
    "For each campaign, a random part of the customers received nothing (the holdout). Compare both groups to see what the campaign added.",
    "Ở mỗi chiến dịch, một phần khách ngẫu nhiên không nhận được gì (nhóm holdout). Hãy so hai nhóm để biết chiến dịch tạo thêm được gì.",
    {"campaign_customers": [("customer_id", INT, "customer", "khách hàng"), ("campaign", TXT, "campaign", "chiến dịch"), ("grp", TXT, "'exposed' or 'holdout'", "'exposed' hoặc 'holdout'"), ("bought", INT, "1 = bought during the campaign, 0 = did not", "1 = có mua trong thời gian chiến dịch, 0 = không")]}, _hold,
    ["`reached` and `buyers` count the exposed group only.", "Both rates = buyers / customers of the group × 100, 1 decimal.", "`incremental_buyers` = reached × (exposed rate − holdout rate), using the unrounded rates, 1 decimal."],
    ["`reached` và `buyers` chỉ đếm nhóm exposed.", "Hai tỷ lệ = số người mua / số khách của nhóm × 100, 1 chữ số.", "`incremental_buyers` = reached × (tỷ lệ exposed − tỷ lệ holdout), dùng tỷ lệ chưa làm tròn, 1 chữ số."],
    [("campaign", "campaign", "chiến dịch"), ("reached", "customers reached", "số khách được tiếp cận"), ("buyers", "buyers among them", "số người mua trong đó"), ("exposed_rate_pct", "rate of the exposed group", "tỷ lệ của nhóm exposed"), ("holdout_rate_pct", "rate of the holdout", "tỷ lệ của nhóm holdout"), ("incremental_buyers", "buyers added", "số người mua tạo thêm")],
    _HOLD,
    [("all_buyers", "credits the campaign with every buyer, also those who would have come anyway", "ghi công mọi người mua cho chiến dịch, kể cả người đằng nào cũng mua", R(_HOLD, ("reached * (r1 - r0)", "reached * r1"))),
     ("difference_of_counts", "subtracts the numbers of buyers, although the groups have different sizes", "trừ số người mua cho nhau dù hai nhóm khác quy mô", R(_HOLD, ("ROUND(reached * (r1 - r0), 1)", "ROUND(buyers - (SELECT SUM(bought) FROM campaign_customers c WHERE c.campaign = g.campaign AND grp = 'holdout'), 1)")))],
    ["The average of a 0/1 column is a rate.", "`FILTER` separates the two groups.", "The holdout shows what happens without the campaign."],
    ["Trung bình của cột 0/1 chính là tỷ lệ.", "`FILTER` tách hai nhóm.", "Nhóm holdout cho biết chuyện gì xảy ra nếu không có chiến dịch."],
    "The birthday voucher has the most buyers and almost no effect. What do you recommend?", "Voucher sinh nhật có nhiều người mua nhất mà gần như không có tác động. Bạn đề xuất gì?",
    ["marketing", "incrementality", "holdout"], "By `campaign` A→Z.", "Theo `campaign` A→Z.")


def _srm(rng, t):
    rows = []
    for k, e in enumerate(("Checkout text", "Free gift", "Homepage banner", "Product video")):
        n = ri(rng, 20, 90) * 100
        z = [ri(rng, 0, 25) / 10, ri(rng, 32, 60) / 10, -ri(rng, 32, 50) / 10, ri(rng, 4, 28) / 10][k]
        d = int(z * (n * .25) ** .5)
        rows += [(e, "A", n // 2 - d), (e, "B", n - n // 2 + d)]
    return {"experiment_groups": mix(rng, rows)}


_SRM = """
    WITH g AS (
        SELECT experiment, SUM(visitors) FILTER (WHERE variant = 'A') AS visitors_a, SUM(visitors) FILTER (WHERE variant = 'B') AS visitors_b, SUM(visitors) AS n
        FROM experiment_groups GROUP BY experiment
    ), z AS (SELECT *, ROUND((visitors_b - n / 2.0) / SQRT(n * 0.25), 2) AS z FROM g)
    SELECT experiment, visitors_a, visitors_b, z AS z_score, CASE WHEN ABS(z) > 3 THEN 'Broken split' ELSE 'OK' END AS status
    FROM z ORDER BY experiment;
"""
P18 = P(
    "018", "sample-ratio-check", "Did the 50/50 Split Work?", "Việc chia 50/50 có đúng không?", "easy", MIRA,
    "Before anyone reads a test result, the group sizes must be checked. All four experiments were planned as 50/50.",
    "Trước khi đọc kết quả thử nghiệm, phải kiểm tra quy mô nhóm. Cả bốn thử nghiệm đều được lên kế hoạch chia 50/50.",
    {"experiment_groups": [("experiment", TXT, "experiment", "thử nghiệm"), ("variant", TXT, "'A' or 'B'", "'A' hoặc 'B'"), ("visitors", INT, "visitors assigned", "số khách được phân vào")]}, _srm,
    ["`z_score` = (visitors in B − half of all visitors) / √(all visitors × 0.25), 2 decimals.", "`status` = `Broken split` when the **size** of `z_score` is above 3, otherwise `OK`."],
    ["`z_score` = (khách ở B − một nửa tổng số khách) / √(tổng số khách × 0,25), 2 chữ số.", "`status` = `Broken split` khi **độ lớn** của `z_score` trên 3, ngược lại `OK`."],
    [("experiment", "experiment", "thử nghiệm"), ("visitors_a", "visitors in A", "số khách ở A"), ("visitors_b", "visitors in B", "số khách ở B"), ("z_score", "distance from a fair split", "độ lệch so với chia đều"), ("status", "OK or Broken split", "OK hoặc Broken split")],
    _SRM,
    [("only_too_many", "tests z > 3 only: a group B that is too small is not noticed", "chỉ xét z > 3: không phát hiện nhóm B quá nhỏ", R(_SRM, ("ABS(z) > 3", "z > 3"))),
     ("no_root", "forgets the square root, so every split looks fine", "quên căn bậc hai nên cách chia nào trông cũng ổn", R(_SRM, ("SQRT(n * 0.25)", "(n * 0.25)")))],
    ["Bring A and B into one row with `FILTER`.", "Half of the total is the expected size.", "`ABS` catches both directions."],
    ["Đưa A và B về cùng một dòng bằng `FILTER`.", "Một nửa tổng số là quy mô kỳ vọng.", "`ABS` bắt được cả hai chiều lệch."],
    "The split is broken, but version B wins clearly. May you use the result?", "Nhóm chia bị lệch nhưng bản B thắng rõ ràng. Có được dùng kết quả này không?",
    ["marketing", "ab-test", "srm"], "By `experiment` A→Z.", "Theo `experiment` A→Z.")


def _ab(rng, t):
    vis, od, i, o = [], [], 0, 0
    for e in ("Bundle offer", "Short form"):
        for v, p, rf in (("A", .22, .1), ("B", .3, .35)):
            for _ in range(ri(rng, 40, 60)):
                i += 1
                vis.append((i, e, v))
                if rng.random() < p:
                    for _ in range(pick(rng, [1, 1, 2])):
                        o += 1
                        od.append((o, i, ri(rng, 10, 60) * 10000, int(rng.random() < rf)))
    return {"visitors": mix(rng, vis), "orders": od}


_AB = """
    WITH b AS (SELECT visitor_id, SUM(amount) FILTER (WHERE refunded = 0) AS kept, COUNT(*) AS orders, SUM(refunded) AS refunds FROM orders GROUP BY visitor_id)
    SELECT v.experiment, v.variant, COUNT(*) AS visitors, COUNT(b.visitor_id) AS buyers, ROUND(COUNT(b.visitor_id) * 100.0 / COUNT(*), 2) AS cvr_pct,
           ROUND(SUM(b.refunds) * 100.0 / NULLIF(SUM(b.orders), 0), 2) AS refund_rate_pct, ROUND(COALESCE(SUM(b.kept), 0) * 1.0 / COUNT(*), 0) AS kept_revenue_per_visitor
    FROM visitors v LEFT JOIN b ON b.visitor_id = v.visitor_id GROUP BY v.experiment, v.variant ORDER BY v.experiment, v.variant;
"""
P19 = P(
    "019", "ab-test-with-guardrail", "A/B Test Result with a Guardrail", "Kết quả A/B test kèm guardrail", "medium", MIRA,
    "Two experiments are finished. Report the primary metric (conversion) and the guardrail (refunds) in the same table.",
    "Hai thử nghiệm đã kết thúc. Hãy báo cáo chỉ số chính (conversion) và guardrail (hoàn tiền) trong cùng một bảng.",
    {"visitors": [("visitor_id", INT, "visitor", "khách ghé thăm"), ("experiment", TXT, "experiment", "thử nghiệm"), ("variant", TXT, "'A' or 'B'", "'A' hoặc 'B'")], "orders": [("order_id", INT, "order", "đơn hàng"), ("visitor_id", INT, "visitor; some place two orders", "khách; có người đặt hai đơn"), ("amount", INT, "order value (VND)", "giá trị đơn (VND)"), ("refunded", INT, "1 = refunded", "1 = đã hoàn tiền")]}, _ab,
    ["`cvr_pct` = visitors with at least one order / **all** visitors × 100, 2 decimals. A refunded order still counts here.", "`refund_rate_pct` = refunded orders / orders × 100, 2 decimals.", "`kept_revenue_per_visitor` = amount of the orders **not** refunded / all visitors, 0 decimals."],
    ["`cvr_pct` = số khách có ít nhất một đơn / **tất cả** khách × 100, 2 chữ số. Đơn đã hoàn tiền vẫn được tính ở đây.", "`refund_rate_pct` = số đơn hoàn tiền / số đơn × 100, 2 chữ số.", "`kept_revenue_per_visitor` = giá trị các đơn **không** bị hoàn / tất cả khách, 0 chữ số."],
    [("experiment", "experiment", "thử nghiệm"), ("variant", "variant", "phiên bản"), ("visitors", "visitors", "số khách"), ("buyers", "visitors with an order", "số khách có đơn"), ("cvr_pct", "conversion", "conversion"), ("refund_rate_pct", "guardrail", "guardrail"), ("kept_revenue_per_visitor", "revenue kept per visitor", "doanh thu giữ lại mỗi khách")],
    _AB,
    [("orders_as_buyers", "joins the orders directly: a visitor with two orders is counted twice", "join thẳng bảng đơn: khách có hai đơn bị đếm hai lần", """
    SELECT v.experiment, v.variant, COUNT(*) AS visitors, COUNT(o.order_id) AS buyers, ROUND(COUNT(o.order_id) * 100.0 / COUNT(*), 2) AS cvr_pct,
           ROUND(SUM(o.refunded) * 100.0 / NULLIF(COUNT(o.order_id), 0), 2) AS refund_rate_pct, ROUND(COALESCE(SUM(o.amount) FILTER (WHERE o.refunded = 0), 0) * 1.0 / COUNT(*), 0) AS kept_revenue_per_visitor
    FROM visitors v LEFT JOIN orders o ON o.visitor_id = v.visitor_id GROUP BY v.experiment, v.variant ORDER BY v.experiment, v.variant;
"""),
     ("only_buyers", "drops the visitors without an order, so everybody converts", "bỏ khách không có đơn nên ai cũng chuyển đổi", R(_AB, ("LEFT JOIN b", "JOIN b"))),
     ("refunded_revenue", "keeps the revenue of refunded orders", "vẫn tính doanh thu của đơn đã hoàn tiền", R(_AB, ("SUM(amount) FILTER (WHERE refunded = 0)", "SUM(amount)")))],
    ["Reduce `orders` to one row per visitor first.", "`LEFT JOIN` keeps visitors who did not buy.", "Divide both revenue and buyers by all visitors."],
    ["Gộp `orders` về một dòng mỗi khách trước.", "`LEFT JOIN` giữ lại khách không mua.", "Chia cả doanh thu lẫn người mua cho tất cả khách."],
    "B converts better but keeps less revenue per visitor. Which number decides?", "B có conversion cao hơn nhưng giữ được ít doanh thu mỗi khách hơn. Con số nào quyết định?",
    ["marketing", "ab-test", "left-join"], "By `experiment`, then `variant`.", "Theo `experiment`, rồi `variant`.")


def _rfm(rng, t):
    rows, i, end = [], 0, date(2026, 6, 30)
    for c in range(1, ri(rng, 20, 28)):
        kind = pick(rng, ["champ", "risk", "new", "lost", "border"])
        rec = {"champ": ri(rng, 1, 40), "risk": ri(rng, 91, 180), "new": ri(rng, 1, 60), "lost": ri(rng, 95, 300), "border": 90}[kind]
        n = {"champ": ri(rng, 5, 9), "risk": ri(rng, 5, 8), "new": ri(rng, 1, 3), "lost": ri(rng, 1, 3), "border": 5}[kind]
        for k in range(n):
            i += 1
            rows.append((i, c, end - timedelta(days=rec + 12 * k), ri(rng, 10, 90) * 10000, "completed"))
        if rng.random() < .45:
            i += 1
            rows.append((i, c, end - timedelta(days=ri(rng, 0, 5)), ri(rng, 10, 90) * 10000, "cancelled"))
        if rng.random() < .3:
            i += 1
            rows.append((i, c, end + timedelta(days=ri(rng, 1, 9)), ri(rng, 10, 90) * 10000, "completed"))
    return {"orders": mix(rng, rows)}


_RFM = """
    WITH r AS (
        SELECT customer_id, DATE '2026-06-30' - MAX(order_date) AS recency_days, COUNT(*) AS frequency, SUM(amount) AS monetary
        FROM orders WHERE status = 'completed' AND order_date <= DATE '2026-06-30' GROUP BY customer_id
    )
    SELECT customer_id, recency_days, frequency, monetary,
           CASE WHEN recency_days <= 90 AND frequency >= 5 THEN 'Champion' WHEN recency_days <= 90 THEN 'Active' WHEN frequency >= 5 THEN 'At risk' ELSE 'Lost' END AS segment
    FROM r ORDER BY customer_id;
"""
P20 = P(
    "020", "rfm-segments", "RFM Segments for the CRM Team", "Phân nhóm RFM cho team CRM", "medium", MIRA,
    "The CRM team wants to write to different customers in different ways. Give each one a segment, as of 30 June 2026.",
    "Team CRM muốn nhắn mỗi nhóm khách một kiểu. Hãy gán nhóm cho từng khách, tính tới 30/6/2026.",
    {"orders": [("order_id", INT, "order", "đơn hàng"), ("customer_id", INT, "customer", "khách hàng"), ("order_date", DAY, "order date; a few are after 30 June", "ngày đặt; một số sau 30/6"), ("amount", INT, "order value (VND)", "giá trị đơn (VND)"), ("status", TXT, "'completed' or 'cancelled'", "'completed' hoặc 'cancelled'")]}, _rfm,
    ["Use `completed` orders up to and including 2026-06-30.", "`recency_days` = days between the last such order and 2026-06-30.", "`segment`: up to 90 days and at least 5 orders → `Champion`; up to 90 days → `Active`; at least 5 orders → `At risk`; everybody else → `Lost`."],
    ["Dùng đơn `completed` đến hết ngày 2026-06-30.", "`recency_days` = số ngày từ đơn cuối đó đến 2026-06-30.", "`segment`: tối đa 90 ngày và ít nhất 5 đơn → `Champion`; tối đa 90 ngày → `Active`; ít nhất 5 đơn → `At risk`; còn lại → `Lost`."],
    [("customer_id", "customer", "khách hàng"), ("recency_days", "days since the last order", "số ngày từ đơn cuối"), ("frequency", "orders", "số đơn"), ("monetary", "total amount", "tổng giá trị"), ("segment", "segment", "nhóm")],
    _RFM,
    [("cancelled_orders", "counts cancelled orders: a lost customer looks active", "tính cả đơn hủy: khách đã mất trông như còn hoạt động", R(_RFM, ("status = 'completed' AND ", ""))),
     ("no_end_date", "includes orders after the reference date and gets negative recency", "lấy cả đơn sau ngày chốt nên recency bị âm", R(_RFM, (" AND order_date <= DATE '2026-06-30'", ""))),
     ("border_90", "uses < 90 and moves customers at exactly 90 days", "dùng < 90 nên chuyển nhầm khách đúng 90 ngày", R(_RFM, ("recency_days <= 90", "recency_days < 90")))],
    ["Filter first, then one row per customer.", "In PostgreSQL, date − date is a number of days.", "The order of the `CASE` branches matters."],
    ["Lọc trước, rồi gộp mỗi khách một dòng.", "Trong PostgreSQL, ngày − ngày ra số ngày.", "Thứ tự các nhánh `CASE` rất quan trọng."],
    "Which segment deserves a personal message, and which one no message at all?", "Nhóm nào đáng nhận một tin nhắn riêng, nhóm nào không cần nhắn?",
    ["marketing", "rfm", "case"], "By `customer_id`.", "Theo `customer_id`.")


def _coh(rng, t):
    rows, i = [], 0
    for m, n in ((1, ri(rng, 12, 18)), (2, ri(rng, 10, 16)), (3, ri(rng, 18, 26))):
        for c in range(n):
            cid = m * 100 + c
            for k in range(0, 5 - m):
                if k == 0 or rng.random() < (.5 if m < 3 else .2):
                    for _ in range(pick(rng, [1, 1, 2])):
                        i += 1
                        rows.append((i, cid, date(2026, m + k, ri(rng, 1, 28))))
    return {"orders": mix(rng, rows)}


_COH = """
    WITH f AS (SELECT customer_id, DATE_TRUNC('month', MIN(order_date)) AS m0 FROM orders GROUP BY customer_id),
    a AS (
        SELECT f.m0, (EXTRACT(YEAR FROM o.order_date) - EXTRACT(YEAR FROM f.m0)) * 12 + EXTRACT(MONTH FROM o.order_date) - EXTRACT(MONTH FROM f.m0) AS month_no,
               COUNT(DISTINCT o.customer_id) AS customers
        FROM orders o JOIN f ON f.customer_id = o.customer_id GROUP BY 1, 2
    )
    SELECT TO_CHAR(m0, 'YYYY-MM') AS cohort, month_no::int AS month_no, customers, ROUND(customers * 100.0 / FIRST_VALUE(customers) OVER (PARTITION BY m0 ORDER BY month_no), 1) AS retention_pct
    FROM a ORDER BY cohort, month_no;
"""
P21 = P(
    "021", "cohort-retention", "Cohort Retention from Raw Orders", "Cohort retention từ đơn hàng thô", "hard", MIRA,
    "The March voucher brought many new customers. Did they come back? Build the retention table from the orders of January to April.",
    "Voucher tháng 3 mang về nhiều khách mới. Họ có quay lại không? Hãy dựng bảng retention từ đơn hàng tháng 1 đến tháng 4.",
    {"orders": [("order_id", INT, "order", "đơn hàng"), ("customer_id", INT, "customer", "khách hàng"), ("order_date", DAY, "order date, January to April 2026", "ngày đặt, tháng 1 đến tháng 4/2026")]}, _coh,
    ["`cohort` = month of the customer's **first** order, as `YYYY-MM`.", "`month_no` = calendar months after the cohort month (0 = the same month).", "`customers` counts each customer once per month. `retention_pct` = customers / customers of the cohort in month 0 × 100, 1 decimal.", "Months without any returning customer get no row."],
    ["`cohort` = tháng của đơn **đầu tiên** của khách, dạng `YYYY-MM`.", "`month_no` = số tháng lịch sau tháng cohort (0 = cùng tháng).", "`customers` đếm mỗi khách một lần mỗi tháng. `retention_pct` = số khách / số khách của cohort ở tháng 0 × 100, 1 chữ số.", "Tháng không có khách quay lại thì không có dòng."],
    [("cohort", "month of the first order", "tháng của đơn đầu"), ("month_no", "months later", "số tháng sau đó"), ("customers", "active customers", "số khách hoạt động"), ("retention_pct", "share of the cohort", "tỷ lệ so với cohort")],
    _COH,
    [("counts_orders", "counts orders: a customer with two orders looks like two returning customers", "đếm đơn: khách có hai đơn trông như hai khách quay lại", R(_COH, ("COUNT(DISTINCT o.customer_id)", "COUNT(*)"))),
     ("previous_month", "divides by the previous month instead of the size of the cohort", "chia cho tháng liền trước thay vì quy mô cohort", R(_COH, ("FIRST_VALUE(customers) OVER (PARTITION BY m0 ORDER BY month_no)", "COALESCE(LAG(customers) OVER (PARTITION BY m0 ORDER BY month_no), customers)"))),
     ],
    ["First CTE: the first month of each customer.", "Second CTE: distinct customers per cohort and month number.", "`FIRST_VALUE` returns the size of month 0."],
    ["CTE đầu: tháng đầu tiên của mỗi khách.", "CTE thứ hai: số khách khác nhau theo cohort và số tháng.", "`FIRST_VALUE` trả về quy mô của tháng 0."],
    "M1 of March is half of February. Which two facts do you need before you call the voucher a failure?", "M1 của tháng 3 chỉ bằng nửa tháng 2. Cần thêm hai dữ kiện nào trước khi gọi voucher là thất bại?",
    ["marketing", "cohort", "retention"], "By `cohort`, then `month_no`.", "Theo `cohort`, rồi `month_no`.")

# ================================================================= HR
DEP = ["Engineering", "Sales", "Support", "Finance"]


def _emp(rng, t, n=(36, 50)):
    rows = []
    for i in range(1, ri(rng, *n)):
        h = date(2022, 1, 1) + timedelta(days=ri(rng, 0, 1500))
        lv = None
        if rng.random() < .45:
            lv = h + timedelta(days=ri(rng, 40, 900))
        rows.append([i, DEP[i % 4], h, lv, pick(rng, [100, 100, 100, 80, 50])])
    rows[0][2:4] = [date(2024, 3, 1), date(2025, 12, 31)]
    rows[1][2:4] = [date(2025, 12, 31), None]
    rows[2][2:4] = [date(2023, 5, 2), date(2026, 2, 1)]
    rows[3][2:4] = [date(2026, 1, 15), None]
    return rows


_EMP_COLS = [("employee_id", INT, "employee", "nhân viên"), ("department", TXT, "department", "phòng ban"), ("hire_date", DAY, "first day of work", "ngày làm việc đầu tiên"), ("leave_date", DAY, "first day of absence, NULL = still employed", "ngày đầu tiên không còn làm việc, NULL = còn làm")]
_HC = """
    SELECT department, COUNT(*) AS headcount, ROUND(SUM(workload_pct) / 100.0, 2) AS fte
    FROM employees WHERE hire_date <= DATE '2025-12-31' AND (leave_date IS NULL OR leave_date > DATE '2025-12-31')
    GROUP BY department ORDER BY department;
"""
P22 = P(
    "022", "headcount-and-fte", "Headcount and FTE on 31 December", "Headcount và FTE ngày 31/12", "easy", ORION,
    "The annual report needs the staff as it was on 31 December 2025, not as it is today.",
    "Báo cáo thường niên cần số nhân sự đúng tại ngày 31/12/2025, không phải hôm nay.",
    {"employees": [*_EMP_COLS, ("workload_pct", INT, "contract, 100 = full time", "hợp đồng, 100 = toàn thời gian")]}, lambda rng, t: {"employees": [tuple(r) for r in mix(rng, _emp(rng, t))]},
    ["Count employees present on 2025-12-31: hired on or before that day, and not yet gone. `leave_date` is the **first day of absence**.", "`fte` = sum of `workload_pct` / 100, 2 decimals."],
    ["Đếm nhân viên có mặt ngày 2025-12-31: vào làm từ ngày đó trở về trước và chưa nghỉ. `leave_date` là **ngày đầu tiên không còn làm việc**.", "`fte` = tổng `workload_pct` / 100, 2 chữ số."],
    [("department", "department", "phòng ban"), ("headcount", "people", "số người"), ("fte", "full-time equivalents", "FTE")],
    _HC,
    [("todays_staff", "uses leave_date IS NULL: people who left since then disappear", "dùng leave_date IS NULL: người nghỉ sau đó bị biến mất", R(_HC, ("(leave_date IS NULL OR leave_date > DATE '2025-12-31')", "leave_date IS NULL"))),
     ("ignores_hire_date", "also counts people who joined later", "đếm cả người vào làm sau đó", R(_HC, ("hire_date <= DATE '2025-12-31' AND ", ""))),
     ("last_day", "counts someone whose first day of absence is 31 December", "đếm cả người có ngày nghỉ đầu tiên là 31/12", R(_HC, ("leave_date > DATE", "leave_date >= DATE")))],
    ["Two conditions: already here, and not gone yet.", "The brackets around the `OR` are essential."],
    ["Hai điều kiện: đã vào làm và chưa nghỉ.", "Bắt buộc có ngoặc quanh phần `OR`."],
    "Headcount grew by 5% and FTE stayed flat. What has changed in the company?", "Headcount tăng 5% còn FTE đi ngang. Công ty đã thay đổi điều gì?",
    ["hr", "headcount", "fte"], "By `department` A→Z.", "Theo `department` A→Z.")


def _turn(rng, t):
    rows = _emp(rng, t, (60, 80))
    out = []
    for r in rows:
        lv = r[3]
        out.append((r[0], r[1], r[2], lv, None if lv is None else pick(rng, ["resigned", "resigned", "dismissed", "contract ended"])))
    return {"employees": mix(rng, out)}


_TURN = """
    WITH d AS (
        SELECT department,
               COUNT(*) FILTER (WHERE hire_date <= DATE '2025-01-01' AND (leave_date IS NULL OR leave_date > DATE '2025-01-01')) AS hc_start,
               COUNT(*) FILTER (WHERE hire_date <= DATE '2025-12-31' AND (leave_date IS NULL OR leave_date > DATE '2025-12-31')) AS hc_end,
               COUNT(*) FILTER (WHERE leave_date BETWEEN DATE '2025-01-02' AND DATE '2025-12-31') AS leavers,
               COUNT(*) FILTER (WHERE leave_date BETWEEN DATE '2025-01-02' AND DATE '2025-12-31' AND reason = 'resigned') AS voluntary
        FROM employees GROUP BY department
    )
    SELECT department, hc_start, hc_end, leavers, ROUND(leavers * 100.0 / NULLIF((hc_start + hc_end) / 2.0, 0), 1) AS turnover_pct,
           ROUND(voluntary * 100.0 / NULLIF((hc_start + hc_end) / 2.0, 0), 1) AS voluntary_pct
    FROM d ORDER BY department;
"""
P23 = P(
    "023", "turnover-by-department", "Turnover by Department", "Turnover theo phòng ban", "medium", ORION,
    "The management wants the turnover of 2025 for each department, and how much of it was the employees' own decision.",
    "Ban lãnh đạo muốn biết turnover năm 2025 của từng phòng ban, và bao nhiêu trong đó do nhân viên tự quyết định.",
    {"employees": [*_EMP_COLS, ("reason", TXT, "'resigned', 'dismissed' or 'contract ended'; NULL = still employed", "'resigned', 'dismissed' hoặc 'contract ended'; NULL = còn làm")]}, _turn,
    ["`hc_start` = present on 2025-01-01, `hc_end` = present on 2025-12-31 (`leave_date` is the first day of absence).", "`leavers` = `leave_date` from 2025-01-02 to 2025-12-31. (Someone with `leave_date` 1 January is not part of `hc_start`.)", "`turnover_pct` = leavers / average of `hc_start` and `hc_end` × 100, 1 decimal. `voluntary_pct` = the same with `resigned` only."],
    ["`hc_start` = có mặt ngày 2025-01-01, `hc_end` = có mặt ngày 2025-12-31 (`leave_date` là ngày đầu tiên không còn làm).", "`leavers` = `leave_date` từ 2025-01-02 đến 2025-12-31. (Người có `leave_date` ngày 1/1 không thuộc `hc_start`.)", "`turnover_pct` = leavers / trung bình của `hc_start` và `hc_end` × 100, 1 chữ số. `voluntary_pct` = tương tự nhưng chỉ tính `resigned`."],
    [("department", "department", "phòng ban"), ("hc_start", "headcount 1 January", "headcount ngày 1/1"), ("hc_end", "headcount 31 December", "headcount ngày 31/12"), ("leavers", "departures", "số người nghỉ"), ("turnover_pct", "turnover", "turnover"), ("voluntary_pct", "voluntary turnover", "turnover tự nguyện")],
    _TURN,
    [("end_headcount", "divides by the staff at the end of the year instead of the average", "chia cho số nhân sự cuối năm thay vì bình quân", R(_TURN, ("(hc_start + hc_end) / 2.0", "hc_end"))),
     ("all_leavers", "counts the departures of every year", "đếm người nghỉ của mọi năm", R(_TURN, ("leave_date BETWEEN DATE '2025-01-02' AND DATE '2025-12-31') AS leavers", "leave_date IS NOT NULL) AS leavers")))],
    ["Four conditional counts in one pass.", "Divide by the average headcount.", "Show the number of departures next to the rate."],
    ["Bốn phép đếm có điều kiện trong một lần quét.", "Chia cho headcount bình quân.", "Đặt số người nghỉ cạnh tỷ lệ."],
    "Which department would you analyse further, and by which column?", "Bạn sẽ phân tích sâu phòng ban nào, và theo cột nào?",
    ["hr", "turnover", "conditional-aggregation"], "By `department` A→Z.", "Theo `department` A→Z.")

SRC = ["Agency", "Job site", "Referral"]


def _rec(rng, t):
    rows, i = [], 0
    for s, n, p1, p2 in (("Agency", 14, .7, .4), ("Job site", 60, .3, .3), ("Referral", 16, .7, .6)):
        for _ in range(ri(rng, n - 3, n + 6)):
            i += 1
            iv = rng.random() < p1
            of = iv and rng.random() < p2
            rows.append((i, s, "yes" if iv else "no", "none" if not of else pick(rng, ["accepted", "accepted", "declined"])))
    return {"applications": mix(rng, rows), "source_costs": [("Agency", ri(rng, 90, 200) * 10**6), ("Job site", ri(rng, 30, 80) * 10**6), ("Referral", ri(rng, 10, 30) * 10**6), ("University fair", 25 * 10**6)]}


_REC = """
    SELECT c.source, COUNT(a.application_id) AS applicants, COUNT(*) FILTER (WHERE a.interviewed = 'yes') AS interviewed,
           COUNT(*) FILTER (WHERE a.offer IN ('accepted', 'declined')) AS offers, COUNT(*) FILTER (WHERE a.offer = 'accepted') AS hires,
           ROUND(COUNT(*) FILTER (WHERE a.offer = 'accepted') * 100.0 / NULLIF(COUNT(*) FILTER (WHERE a.offer IN ('accepted', 'declined')), 0), 1) AS offer_acceptance_pct,
           ROUND(MAX(c.cost) * 1.0 / NULLIF(COUNT(*) FILTER (WHERE a.offer = 'accepted'), 0), 0) AS cost_per_hire
    FROM source_costs c LEFT JOIN applications a ON a.source = c.source GROUP BY c.source ORDER BY c.source;
"""
P24 = P(
    "024", "hiring-funnel-by-source", "Hiring Funnel and Cost per Hire", "Phễu tuyển dụng và chi phí mỗi người tuyển được", "easy", ORION,
    "Recruitment pays for four sources. Compare them from the first application to the accepted offer.",
    "Bộ phận tuyển dụng trả tiền cho bốn nguồn. Hãy so sánh từ hồ sơ đầu tiên đến khi nhận offer.",
    {"applications": [("application_id", INT, "application", "hồ sơ"), ("source", TXT, "source", "nguồn"), ("interviewed", TXT, "'yes' or 'no'", "'yes' hoặc 'no'"), ("offer", TXT, "'none', 'accepted' or 'declined'", "'none', 'accepted' hoặc 'declined'")], "source_costs": [("source", TXT, "source", "nguồn"), ("cost", INT, "total cost of the source (VND)", "tổng chi phí của nguồn (VND)")]}, _rec,
    ["One row for **every** source in `source_costs`, also without applications.", "`offers` = accepted + declined. `hires` = accepted.", "`offer_acceptance_pct` = hires / offers × 100, 1 decimal. `cost_per_hire` = cost / hires, 0 decimals. NULL when the divisor is 0."],
    ["Mỗi nguồn trong `source_costs` **đều có** một dòng, kể cả khi không có hồ sơ.", "`offers` = accepted + declined. `hires` = accepted.", "`offer_acceptance_pct` = hires / offers × 100, 1 chữ số. `cost_per_hire` = chi phí / hires, 0 chữ số. NULL khi mẫu số bằng 0."],
    [("source", "source", "nguồn"), ("applicants", "applications", "số hồ sơ"), ("interviewed", "interviewed", "được phỏng vấn"), ("offers", "offers made", "số offer"), ("hires", "offers accepted", "số người nhận việc"), ("offer_acceptance_pct", "acceptance rate", "tỷ lệ nhận offer"), ("cost_per_hire", "cost per hire", "chi phí mỗi người")],
    _REC,
    [("sum_after_join", "adds the cost once per application", "cộng chi phí theo từng hồ sơ", R(_REC, ("MAX(c.cost)", "SUM(c.cost)"))),
     ("drops_source", "an inner join hides the source that cost money and brought nobody", "inner join che mất nguồn tốn tiền mà không có ai", R(_REC, ("LEFT JOIN", "JOIN"))),
     ("counts_null_row", "COUNT(*) shows one applicant for a source without applications", "COUNT(*) ghi một ứng viên cho nguồn không có hồ sơ", R(_REC, ("COUNT(a.application_id) AS applicants", "COUNT(*) AS applicants")))],
    ["Start from `source_costs` and `LEFT JOIN` the applications.", "After the join the cost repeats: take `MAX`, not `SUM`.", "`COUNT(column)` ignores NULL."],
    ["Bắt đầu từ `source_costs` rồi `LEFT JOIN` hồ sơ.", "Sau khi join, chi phí bị lặp: lấy `MAX`, không lấy `SUM`.", "`COUNT(cột)` bỏ qua NULL."],
    "The university fair brought nobody yet. Which argument could still speak for it?", "Hội chợ đại học chưa mang về ai. Lý do nào vẫn có thể ủng hộ nó?",
    ["hr", "recruitment", "left-join"], "By `source` A→Z.", "Theo `source` A→Z.")


def _ttf(rng, t):
    rows, i = [], 0
    for d in DEP:
        for k in range(ri(rng, 5, 8)):
            i += 1
            o = date(2026, 1, 1) + timedelta(days=ri(rng, 0, 120))
            n = ri(rng, 150, 200) if k == 0 else ri(rng, 15, 60)
            acc = o + timedelta(days=n)
            rows.append((i, d, o, acc if acc <= date(2026, 6, 30) and not (k == 1 and d != "Finance") else None))
    return {"positions": mix(rng, rows)}


_TTF = """
    SELECT department, COUNT(accepted_on) AS filled, ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY accepted_on - opened_on)::numeric, 1) AS median_days_to_fill,
           COUNT(*) - COUNT(accepted_on) AS still_open, MAX(DATE '2026-06-30' - opened_on) FILTER (WHERE accepted_on IS NULL) AS oldest_open_days
    FROM positions GROUP BY department ORDER BY department;
"""
P25 = P(
    "025", "time-to-fill-open-positions", "Time to Fill Without Hiding Open Positions", "Time to fill không giấu vị trí còn trống", "medium", ORION,
    "The last report praised a short time to fill. It did not mention the positions that nobody can fill. Show both sides, as of 30 June 2026.",
    "Báo cáo lần trước khen time to fill ngắn, nhưng không nhắc tới những vị trí chưa ai lấp được. Hãy cho thấy cả hai mặt, tính tới 30/6/2026.",
    {"positions": [("position_id", INT, "position", "vị trí"), ("department", TXT, "department", "phòng ban"), ("opened_on", DAY, "opened", "ngày mở"), ("accepted_on", DAY, "offer accepted, NULL = still open", "ngày nhận offer, NULL = còn trống")]}, _ttf,
    ["`median_days_to_fill` = median of `accepted_on` − `opened_on` over the filled positions, 1 decimal.", "`still_open` = positions without `accepted_on`. `oldest_open_days` = age of the oldest of them on 2026-06-30, NULL when none is open."],
    ["`median_days_to_fill` = trung vị của `accepted_on` − `opened_on` trên các vị trí đã lấp, 1 chữ số.", "`still_open` = số vị trí chưa có `accepted_on`. `oldest_open_days` = tuổi của vị trí trống lâu nhất tại 2026-06-30, NULL khi không còn vị trí trống."],
    [("department", "department", "phòng ban"), ("filled", "positions filled", "số vị trí đã lấp"), ("median_days_to_fill", "median time to fill", "trung vị time to fill"), ("still_open", "positions open", "số vị trí còn trống"), ("oldest_open_days", "age of the oldest one", "tuổi của vị trí trống lâu nhất")],
    _TTF,
    [("average", "uses the average: one position of 170 days decides everything", "dùng trung bình: một vị trí 170 ngày quyết định tất cả", R(_TTF, ("PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY accepted_on - opened_on)::numeric", "AVG(accepted_on - opened_on)"))),
     ("open_as_filled", "counts open positions as if they were filled on 30 June", "coi vị trí còn trống như đã lấp vào ngày 30/6", R(_TTF, ("ORDER BY accepted_on - opened_on", "ORDER BY COALESCE(accepted_on, DATE '2026-06-30') - opened_on")))],
    ["`PERCENTILE_CONT(0.5)` ignores NULL.", "`COUNT(accepted_on)` counts the filled positions.", "`FILTER` restricts the maximum to open ones."],
    ["`PERCENTILE_CONT(0.5)` bỏ qua NULL.", "`COUNT(accepted_on)` đếm vị trí đã lấp.", "`FILTER` giới hạn phép lấy max cho vị trí còn trống."],
    "The median is 32 days and the oldest open position is 170 days old. What do you tell the management?", "Trung vị là 32 ngày, vị trí trống lâu nhất đã 170 ngày. Bạn nói gì với ban lãnh đạo?",
    ["hr", "time-to-fill", "median"], "By `department` A→Z.", "Theo `department` A→Z.")

LV = [("Junior", 14, 24), ("Analyst", 20, 30), ("Senior", 28, 42), ("Lead", 40, 60)]


def _comp(rng, t):
    e = []
    for i in range(1, ri(rng, 26, 36)):
        n, a, b = LV[i % 4]
        e.append((i, DEP[ri(rng, 0, 3)], n, round((a + (b - a) * (float(rng.random()) * 1.25 - .15)) * 10) * 100000))
    return {"employees": mix(rng, e), "salary_ranges": [(n, a * 10**6, (a + b) // 2 * 10**6, b * 10**6) for n, a, b in LV]}


_COMP = """
    SELECT e.employee_id, e.level, e.salary, ROUND(e.salary * 1.0 / r.midpoint, 2) AS compa_ratio,
           ROUND((e.salary - r.min_salary) * 100.0 / (r.max_salary - r.min_salary), 1) AS range_position_pct
    FROM employees e JOIN salary_ranges r ON r.level = e.level WHERE e.salary < r.min_salary OR e.salary * 1.0 / r.midpoint < 0.9
    ORDER BY compa_ratio, e.employee_id;
"""
P26 = P(
    "026", "compa-ratio-watchlist", "Who Is Paid Too Little for the Job?", "Ai được trả thấp so với vị trí?", "easy", ORION,
    "Before the salary round, HR needs the list of employees who sit low in the range of their level.",
    "Trước đợt điều chỉnh lương, HR cần danh sách nhân viên đang ở vùng thấp trong khung lương của cấp bậc mình.",
    {"employees": [("employee_id", INT, "employee code", "mã nhân viên"), ("department", TXT, "department", "phòng ban"), ("level", TXT, "level", "cấp bậc"), ("salary", INT, "monthly salary (VND)", "lương tháng (VND)")], "salary_ranges": [("level", TXT, "level", "cấp bậc"), ("min_salary", INT, "minimum", "tối thiểu"), ("midpoint", INT, "midpoint", "điểm giữa"), ("max_salary", INT, "maximum", "tối đa")]}, _comp,
    ["Keep employees with a compa-ratio (salary / midpoint, unrounded) **below 0.9**, or a salary below the minimum of the range.", "`compa_ratio` with 2 decimals. `range_position_pct` = (salary − minimum) / (maximum − minimum) × 100, 1 decimal. It is negative below the minimum."],
    ["Giữ nhân viên có compa-ratio (lương / midpoint, chưa làm tròn) **dưới 0,9**, hoặc lương thấp hơn mức tối thiểu của khung.", "`compa_ratio` 2 chữ số. `range_position_pct` = (lương − tối thiểu) / (tối đa − tối thiểu) × 100, 1 chữ số. Giá trị âm khi dưới mức tối thiểu."],
    [("employee_id", "employee code", "mã nhân viên"), ("level", "level", "cấp bậc"), ("salary", "salary", "lương"), ("compa_ratio", "salary / midpoint", "lương / midpoint"), ("range_position_pct", "position in the range", "vị trí trong khung")],
    _COMP,
    [("position_from_zero", "measures the position from 0 instead of from the minimum", "đo vị trí từ 0 thay vì từ mức tối thiểu", R(_COMP, ("(e.salary - r.min_salary) * 100.0 / (r.max_salary - r.min_salary)", "e.salary * 100.0 / r.max_salary"))),
     ("company_average", "compares with the average of the company: every junior looks underpaid", "so với trung bình công ty: junior nào cũng trông bị trả thấp", R(_COMP, ("e.salary < r.min_salary OR e.salary * 1.0 / r.midpoint < 0.9", "e.salary < 0.9 * (SELECT AVG(salary) FROM employees)")))],
    ["Join the range by level.", "Filter with the unrounded ratio, round only in the output."],
    ["Join khung lương theo cấp bậc.", "Lọc bằng tỷ số chưa làm tròn, chỉ làm tròn khi xuất kết quả."],
    "Someone new to the level sits at 0.85. Is this a problem?", "Một người mới lên cấp đang ở mức 0,85. Đó có phải vấn đề không?",
    ["hr", "compensation", "compa-ratio"], "By `compa_ratio`, then `employee_id`.", "Theo `compa_ratio`, rồi `employee_id`.")


def _gap(rng, t):
    e, i = [], 0
    for lv, base, f, m, g in (("Junior", 20, 14, 5, 0), ("Analyst", 27, 9, 8, .02), ("Senior", 38, 6, 12, .1), ("Lead", 52, 0 if t != "sample_2" else 2, 4, .05)):
        for s, n in (("F", f), ("M", m)):
            for _ in range(n + (ri(rng, 0, 3) if n else 0)):
                i += 1
                e.append((i, lv, s, round(base * (1 - (g if s == "F" else 0)) * (.92 + .16 * float(rng.random())) * 10) * 100000))
    return {"employees": mix(rng, e)}


_GAP = """
    SELECT COALESCE(level, 'All levels') AS level, COUNT(*) FILTER (WHERE gender = 'F') AS women, COUNT(*) FILTER (WHERE gender = 'M') AS men,
           ROUND(AVG(salary) FILTER (WHERE gender = 'F'), 0) AS avg_women, ROUND(AVG(salary) FILTER (WHERE gender = 'M'), 0) AS avg_men,
           ROUND((AVG(salary) FILTER (WHERE gender = 'M') - AVG(salary) FILTER (WHERE gender = 'F')) * 100.0 / AVG(salary) FILTER (WHERE gender = 'M'), 1) AS gap_pct
    FROM employees GROUP BY GROUPING SETS ((level), ()) ORDER BY GROUPING(level), level;
"""
P27 = P(
    "027", "pay-gap-two-numbers", "The Pay Gap: Per Level and Overall", "Chênh lệch lương: theo cấp bậc và toàn công ty", "hard", ORION,
    "A newspaper asks for the pay gap. One number would mislead. Prepare the gap per level and, in the last row, for the whole company.",
    "Một tờ báo hỏi về chênh lệch lương giữa nam và nữ. Một con số duy nhất sẽ gây hiểu lầm. Hãy chuẩn bị chênh lệch theo từng cấp bậc và, ở dòng cuối, cho toàn công ty.",
    {"employees": [("employee_id", INT, "employee code", "mã nhân viên"), ("level", TXT, "level", "cấp bậc"), ("gender", TXT, "'F' or 'M'", "'F' hoặc 'M'"), ("salary", INT, "monthly salary (VND)", "lương tháng (VND)")]}, _gap,
    ["`gap_pct` = (average of men − average of women) / average of men × 100, from the unrounded averages, 1 decimal.", "NULL for `avg_women` and `gap_pct` when a level has no women.", "The last row is `All levels` and is calculated from **all employees**, not from the averages of the levels."],
    ["`gap_pct` = (trung bình nam − trung bình nữ) / trung bình nam × 100, tính từ trung bình chưa làm tròn, 1 chữ số.", "`avg_women` và `gap_pct` là NULL khi cấp bậc không có nữ.", "Dòng cuối là `All levels`, tính từ **toàn bộ nhân viên**, không tính từ trung bình của các cấp bậc."],
    [("level", "level or All levels", "cấp bậc hoặc All levels"), ("women", "number of women", "số nữ"), ("men", "number of men", "số nam"), ("avg_women", "average salary, women", "lương trung bình của nữ"), ("avg_men", "average salary, men", "lương trung bình của nam"), ("gap_pct", "pay gap", "chênh lệch")],
    _GAP,
    [("women_as_base", "divides by the average of women", "chia cho trung bình của nữ", R(_GAP, ("* 100.0 / AVG(salary) FILTER (WHERE gender = 'M')", "* 100.0 / AVG(salary) FILTER (WHERE gender = 'F')"))),
     ("average_of_levels", "averages the level averages in the last row and hides who holds the senior jobs", "lấy trung bình các cấp bậc ở dòng cuối nên che mất việc ai giữ vị trí senior", """
    WITH l AS (SELECT level, COUNT(*) FILTER (WHERE gender = 'F') AS women, COUNT(*) FILTER (WHERE gender = 'M') AS men, AVG(salary) FILTER (WHERE gender = 'F') AS f, AVG(salary) FILTER (WHERE gender = 'M') AS m FROM employees GROUP BY level),
    u AS (SELECT 0 AS k, * FROM l UNION ALL SELECT 1, 'All levels', SUM(women), SUM(men), AVG(f), AVG(m) FROM l)
    SELECT level, women, men, ROUND(f, 0) AS avg_women, ROUND(m, 0) AS avg_men, ROUND((m - f) * 100.0 / m, 1) AS gap_pct FROM u ORDER BY k, level;
""")],
    ["`GROUPING SETS ((level), ())` adds a total row that is calculated from the raw rows.", "`FILTER` separates women and men.", "`GROUPING(level)` is 1 for the total row: use it for the order."],
    ["`GROUPING SETS ((level), ())` thêm dòng tổng được tính từ dữ liệu gốc.", "`FILTER` tách nữ và nam.", "`GROUPING(level)` bằng 1 ở dòng tổng: dùng để sắp xếp."],
    "The gap is small in each level but large overall. Which question should HR ask next?", "Chênh lệch nhỏ ở từng cấp nhưng lớn ở toàn công ty. HR nên đặt câu hỏi gì tiếp theo?",
    ["hr", "pay-gap", "grouping-sets"], "Levels A→Z, `All levels` last.", "Cấp bậc A→Z, `All levels` ở cuối.")


def _enps(rng, t):
    team, ans = [], []
    for n, size, rate, mood in (("Backend", 24, .8, 1), ("Design", 6, .5, 0), ("Marketing", 16, .4, -1), ("Sales", 30, .85, 0), ("Support", 26, .6, -1)):
        k = int(size * rate) if n != "Design" else ri(rng, 1, 4)
        team.append((n, size))
        for _ in range(max(k, 1)):
            ans.append((n, pick(rng, {1: [6, 8, 9, 9, 10, 10], 0: [4, 7, 8, 9, 10], -1: [2, 5, 6, 7, 8, 9]}[mood])))
    team.append(("Legal", 3))
    return {"teams": mix(rng, team), "answers": [(i + 1, *r) for i, r in enumerate(mix(rng, ans))]}


_ENPS = """
    SELECT t.team, t.employees, COUNT(a.answer_id) AS answers, ROUND(COUNT(a.answer_id) * 100.0 / t.employees, 1) AS response_rate_pct,
           CASE WHEN COUNT(a.answer_id) >= 5 THEN ROUND((COUNT(*) FILTER (WHERE a.score >= 9) - COUNT(*) FILTER (WHERE a.score <= 6)) * 100.0 / COUNT(a.answer_id), 1) END AS enps
    FROM teams t LEFT JOIN answers a ON a.team = t.team GROUP BY t.team, t.employees ORDER BY t.team;
"""
P28 = P(
    "028", "enps-protect-small-teams", "eNPS That Protects Small Teams", "eNPS có bảo vệ nhóm nhỏ", "easy", ORION,
    "The survey is closed. HR promised that nobody can be identified. Calculate the eNPS and keep that promise.",
    "Khảo sát đã đóng. HR đã hứa không ai bị nhận diện. Hãy tính eNPS và giữ lời hứa đó.",
    {"teams": [("team", TXT, "team", "team"), ("employees", INT, "employees invited", "số nhân viên được mời")], "answers": [("answer_id", INT, "answer", "câu trả lời"), ("team", TXT, "team", "team"), ("score", INT, "0 to 10", "0 đến 10")]}, _enps,
    ["One row for every team, also without answers.", "`response_rate_pct` = answers / employees × 100, 1 decimal.", "`enps` = % of scores 9–10 minus % of scores 0–6, 1 decimal, over **all** answers of the team. NULL when there are fewer than 5 answers."],
    ["Mỗi team một dòng, kể cả team không có câu trả lời.", "`response_rate_pct` = số câu trả lời / số nhân viên × 100, 1 chữ số.", "`enps` = % điểm 9–10 trừ % điểm 0–6, 1 chữ số, tính trên **tất cả** câu trả lời của team. NULL khi có ít hơn 5 câu trả lời."],
    [("team", "team", "team"), ("employees", "employees invited", "số nhân viên được mời"), ("answers", "answers", "số câu trả lời"), ("response_rate_pct", "response rate", "tỷ lệ phản hồi"), ("enps", "eNPS or NULL", "eNPS hoặc NULL")],
    _ENPS,
    [("no_protection", "publishes the score of a team with fewer than 5 answers", "công bố điểm của team có dưới 5 câu trả lời", R(_ENPS, ("COUNT(a.answer_id) >= 5", "COUNT(a.answer_id) >= 1"))),
     ("without_passives", "divides by promoters and detractors only: scores 7 and 8 are forgotten", "chỉ chia cho promoters và detractors: quên điểm 7 và 8", R(_ENPS, ("* 100.0 / COUNT(a.answer_id), 1) END", "* 100.0 / NULLIF(COUNT(*) FILTER (WHERE a.score >= 9 OR a.score <= 6), 0), 1) END")))],
    ["Start from `teams` with a `LEFT JOIN`.", "`CASE` without `ELSE` returns NULL.", "Passives stay in the denominator."],
    ["Bắt đầu từ `teams` với `LEFT JOIN`.", "`CASE` không có `ELSE` trả về NULL.", "Passives vẫn nằm trong mẫu số."],
    "The table also shows the eNPS of the whole company. When could a reader calculate the hidden team?", "Bảng còn có eNPS toàn công ty. Khi nào người đọc tính ngược được team bị ẩn?",
    ["hr", "enps", "privacy"], "By `team` A→Z.", "Theo `team` A→Z.")


def _abs(rng, t):
    emp = [(i, pick(rng, DEP[:3])) for i in range(1, ri(rng, 16, 22))]
    sp, i = [], 0
    for e, _ in emp:
        for _ in range(pick(rng, [0, 1, 1, 2])):
            i += 1
            a = date(2026, 5, 20) + timedelta(days=ri(rng, 0, 45))
            sp.append((i, e, a, a + timedelta(days=ri(rng, 0, 11)), pick(rng, ["sick", "sick", "sick", "holiday"])))
    return {"employees": emp, "absences": mix(rng, sp)}


_ABS = """
    WITH cal AS (SELECT d::date AS d FROM GENERATE_SERIES(DATE '2026-06-01', DATE '2026-06-30', INTERVAL '1 day') d WHERE EXTRACT(ISODOW FROM d) < 6),
    x AS (
        SELECT a.employee_id, a.absence_id, cal.d FROM absences a JOIN cal ON cal.d BETWEEN a.start_date AND a.end_date WHERE a.kind = 'sick'
    )
    SELECT e.department, COUNT(DISTINCT e.employee_id) AS employees, COUNT(DISTINCT x.employee_id) AS persons_absent, COUNT(DISTINCT (x.employee_id, x.d)) FILTER (WHERE x.d IS NOT NULL) AS absent_days,
           ROUND(COUNT(DISTINCT (x.employee_id, x.d)) FILTER (WHERE x.d IS NOT NULL) * 100.0 / (COUNT(DISTINCT e.employee_id) * (SELECT COUNT(*) FROM cal)), 2) AS absence_rate_pct
    FROM employees e LEFT JOIN x ON x.employee_id = e.employee_id GROUP BY e.department ORDER BY e.department;
"""
P29 = P(
    "029", "absence-rate-working-days", "Absence Rate in Working Days", "Tỷ lệ vắng mặt theo ngày làm việc", "hard", ORION,
    "Absences are stored as periods. Some began in May, some end in July, and many include a weekend. Calculate the sick rate of June 2026.",
    "Các đợt vắng được lưu theo khoảng thời gian. Có đợt bắt đầu từ tháng 5, có đợt kéo sang tháng 7, nhiều đợt đi qua cuối tuần. Hãy tính tỷ lệ nghỉ ốm của tháng 6/2026.",
    {"employees": [("employee_id", INT, "employee code", "mã nhân viên"), ("department", TXT, "department", "phòng ban")], "absences": [("absence_id", INT, "period", "đợt vắng"), ("employee_id", INT, "employee", "nhân viên"), ("start_date", DAY, "first day", "ngày đầu"), ("end_date", DAY, "last day (included)", "ngày cuối (tính cả ngày này)"), ("kind", TXT, "'sick' or 'holiday'", "'sick' hoặc 'holiday'")]}, _abs,
    ["Count only `sick` days from Monday to Friday between 2026-06-01 and 2026-06-30 (22 working days; no public holiday).", "If two periods of a person overlap, a day counts **once**.", "`absence_rate_pct` = absent days / (employees × 22) × 100, 2 decimals. All employees count, also those without absence."],
    ["Chỉ tính ngày `sick` từ thứ Hai đến thứ Sáu trong khoảng 2026-06-01 đến 2026-06-30 (22 ngày làm việc, không có ngày lễ).", "Nếu hai đợt của một người chồng nhau, mỗi ngày chỉ tính **một lần**.", "`absence_rate_pct` = số ngày vắng / (số nhân viên × 22) × 100, 2 chữ số. Tính mọi nhân viên, kể cả người không vắng ngày nào."],
    [("department", "department", "phòng ban"), ("employees", "employees", "số nhân viên"), ("persons_absent", "persons with a sick day in June", "số người có ngày ốm trong tháng 6"), ("absent_days", "sick working days", "số ngày làm việc bị ốm"), ("absence_rate_pct", "absence rate", "tỷ lệ vắng mặt")],
    _ABS,
    [("calendar_days", "counts Saturdays and Sundays as absence", "tính cả thứ Bảy và Chủ nhật là vắng", R(_ABS, (" WHERE EXTRACT(ISODOW FROM d) < 6", ""), ("(SELECT COUNT(*) FROM cal)", "22"))),
     ("with_holidays", "adds planned holidays to the sick rate", "cộng cả nghỉ phép vào tỷ lệ nghỉ ốm", R(_ABS, (" WHERE a.kind = 'sick'", ""))),
     ("full_periods", "attributes the whole period to June, also the days in May and July", "ghi cả đợt vắng vào tháng 6, kể cả ngày thuộc tháng 5 và 7", R(_ABS, ("DATE '2026-06-01', DATE '2026-06-30'", "DATE '2026-05-01', DATE '2026-07-31'"), ("(SELECT COUNT(*) FROM cal)", "22")))],
    ["`GENERATE_SERIES` creates the calendar of June; keep Monday to Friday.", "Joining the periods to the calendar turns them into single days.", "`LEFT JOIN` from the employees keeps the denominator complete."],
    ["`GENERATE_SERIES` tạo lịch tháng 6; giữ thứ Hai đến thứ Sáu.", "Join các đợt với lịch để tách thành từng ngày.", "`LEFT JOIN` từ bảng nhân viên giữ mẫu số đầy đủ."],
    "Two departments have a rate of 5%, one with 1 person absent and one with 9. How do you react?", "Hai phòng ban cùng có tỷ lệ 5%, một bên 1 người vắng, một bên 9 người. Bạn phản ứng thế nào?",
    ["hr", "absence", "generate-series"], "By `department` A→Z.", "Theo `department` A→Z.")

# ================================================================= Manufacturing
def _oee(rng, t):
    rows = []
    for ln, cyc, av, pf, q in (("Line 1", 1.0, .92, .93, .97), ("Line 2", 0.8, .75, .95, .96), ("Line 3", 1.5, .95, .68, .985)):
        for d in range(ri(rng, 5, 8)):
            plan = pick(rng, [450, 450, 240])
            run = int(plan * av * (.75 if plan == 240 else 1) * (.95 + .07 * float(rng.random())))
            tot = int(run / cyc * pf * (.95 + .06 * float(rng.random())))
            rows.append((D0 + timedelta(days=d), ln, plan, run, cyc, tot, int(tot * q)))
    return {"shifts": mix(rng, rows)}


_OEE = """
    SELECT line, ROUND(SUM(run_min) * 100.0 / SUM(planned_min), 1) AS availability_pct, ROUND(SUM(total_units * ideal_cycle_min) * 100.0 / SUM(run_min), 1) AS performance_pct,
           ROUND(SUM(good_units) * 100.0 / SUM(total_units), 1) AS quality_pct, ROUND(SUM(good_units * ideal_cycle_min) * 100.0 / SUM(planned_min), 1) AS oee_pct
    FROM shifts GROUP BY line ORDER BY line;
"""
P30 = P(
    "030", "oee-by-line", "OEE by Line", "OEE theo chuyền", "easy", KOVA,
    "Some shifts last 450 minutes, others only 240. Calculate the OEE of each line for the whole week.",
    "Có ca 450 phút, có ca chỉ 240 phút. Hãy tính OEE của từng chuyền cho cả tuần.",
    {"shifts": [("shift_date", DAY, "date", "ngày"), ("line", TXT, "line", "chuyền"), ("planned_min", INT, "planned minutes", "số phút kế hoạch"), ("run_min", INT, "minutes the line was running", "số phút chuyền chạy"), ("ideal_cycle_min", NUM, "ideal minutes per unit", "số phút lý tưởng mỗi sản phẩm"), ("total_units", INT, "units made", "số sản phẩm làm ra"), ("good_units", INT, "good units", "số sản phẩm đạt")]}, _oee,
    ["Add up the shifts **first**, then divide. All results in %, 1 decimal.", "`availability_pct` = run / planned, `performance_pct` = total units × ideal cycle / run, `quality_pct` = good / total.", "`oee_pct` = good units × ideal cycle / planned."],
    ["Cộng các ca **trước**, rồi mới chia. Mọi kết quả tính theo %, 1 chữ số.", "`availability_pct` = chạy / kế hoạch, `performance_pct` = tổng sản phẩm × cycle lý tưởng / chạy, `quality_pct` = đạt / tổng.", "`oee_pct` = sản phẩm đạt × cycle lý tưởng / kế hoạch."],
    [("line", "line", "chuyền"), ("availability_pct", "availability", "availability"), ("performance_pct", "performance", "performance"), ("quality_pct", "quality", "quality"), ("oee_pct", "OEE", "OEE")],
    _OEE,
    [("average_of_shifts", "averages the OEE of the shifts: a short shift counts as much as a long one", "lấy trung bình OEE các ca: ca ngắn nặng ngang ca dài", R(_OEE, ("SUM(good_units * ideal_cycle_min) * 100.0 / SUM(planned_min)", "AVG(good_units * ideal_cycle_min * 100.0 / planned_min)"))),
     ("no_cycle", "forgets the ideal cycle time, so performance has no meaning", "quên cycle time lý tưởng nên performance vô nghĩa", R(_OEE, ("SUM(total_units * ideal_cycle_min) * 100.0", "SUM(total_units) * 100.0")))],
    ["Units × ideal cycle = the minutes that were really needed.", "Check: the product of the three factors equals the OEE (up to rounding)."],
    ["Sản phẩm × cycle lý tưởng = số phút thật sự cần.", "Kiểm tra: tích của ba thành phần bằng OEE (sai lệch do làm tròn)."],
    "Which line would you improve first, and which of the three factors?", "Bạn sẽ cải tiến chuyền nào trước, và thành phần nào trong ba thành phần?",
    ["manufacturing", "oee", "weighted-average"], "By `line` A→Z.", "Theo `line` A→Z.")

RS = ["Breakdown", "Changeover", "No material", "Sensor stop", "Planned maintenance"]


def _stop(rng, t):
    rows = []
    for ln in ("Line 1", "Line 2", "Line 3"):
        big = pick(rng, RS[:3])
        for _ in range(ri(rng, 14, 22)):
            r = pick(rng, [*RS, "Sensor stop", "Sensor stop"])
            rows.append((ln, r, D0 + timedelta(days=ri(rng, 0, 29)), ri(rng, 100, 180) if r == "Planned maintenance" else ri(rng, 1, 5) if r == "Sensor stop" else ri(rng, 12, 60) + (30 if r == big else 0)))
        rows.append((ln, big, D0, 40))
    return {"stops": [(i + 1, *r) for i, r in enumerate(mix(rng, rows))]}


_STOP = """
    WITH r AS (SELECT line, reason, COUNT(*) AS stops, SUM(minutes) AS minutes FROM stops WHERE reason <> 'Planned maintenance' GROUP BY line, reason),
    k AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY line ORDER BY minutes DESC, reason) AS rn, SUM(minutes) OVER (PARTITION BY line) AS total FROM r)
    SELECT line, reason AS top_reason, stops, minutes, ROUND(minutes * 100.0 / total, 1) AS share_pct FROM k WHERE rn = 1 ORDER BY line;
"""
P31 = P(
    "031", "downtime-top-reason", "The Biggest Downtime Reason per Line", "Nguyên nhân dừng máy lớn nhất mỗi chuyền", "medium", KOVA,
    "The maintenance team can work on one topic per line this month. Which reason costs the most minutes?",
    "Tháng này đội bảo trì chỉ xử lý được một vấn đề mỗi chuyền. Nguyên nhân nào làm mất nhiều phút nhất?",
    {"stops": [("stop_id", INT, "stop", "lần dừng"), ("line", TXT, "line", "chuyền"), ("reason", TXT, "reason", "nguyên nhân"), ("stop_date", DAY, "date", "ngày"), ("minutes", INT, "duration", "thời lượng (phút)")]}, _stop,
    ["Ignore `Planned maintenance`: it is not a loss to repair.", "`top_reason` = the reason with the most **minutes** on the line. Equal minutes: the first in alphabetical order.", "`share_pct` = its minutes / all counted minutes of the line × 100, 1 decimal."],
    ["Bỏ qua `Planned maintenance`: đó không phải tổn thất cần sửa.", "`top_reason` = nguyên nhân chiếm nhiều **phút** nhất trên chuyền. Bằng nhau thì lấy tên đứng trước theo bảng chữ cái.", "`share_pct` = số phút của nó / tổng số phút được tính của chuyền × 100, 1 chữ số."],
    [("line", "line", "chuyền"), ("top_reason", "biggest reason", "nguyên nhân lớn nhất"), ("stops", "number of stops", "số lần dừng"), ("minutes", "minutes lost", "số phút mất"), ("share_pct", "share of the line", "tỷ trọng trong chuyền")],
    _STOP,
    [("most_frequent", "picks the most frequent reason: many stops of three minutes beat one long breakdown", "chọn nguyên nhân xảy ra nhiều nhất: nhiều lần dừng ba phút thắng một lần hỏng dài", R(_STOP, ("ORDER BY minutes DESC", "ORDER BY stops DESC"))),
     ("planned_included", "treats planned maintenance as the biggest problem", "coi bảo trì theo kế hoạch là vấn đề lớn nhất", R(_STOP, (" WHERE reason <> 'Planned maintenance'", "")))],
    ["Group by line and reason, then rank inside the line.", "The window total gives the denominator without a second query."],
    ["Nhóm theo chuyền và nguyên nhân, rồi xếp hạng trong từng chuyền.", "Tổng bằng window function cho mẫu số mà không cần truy vấn thứ hai."],
    "Sensor stops cost few minutes here but occur daily. Which factor of OEE do they hurt?", "Dừng do cảm biến mất ít phút nhưng xảy ra mỗi ngày. Chúng làm giảm thành phần nào của OEE?",
    ["manufacturing", "downtime", "ranking"], "By `line` A→Z.", "Theo `line` A→Z.")


def _par(rng, t):
    n = {"Scratched paint": ri(rng, 22, 30), "Loose bolt": ri(rng, 12, 16), "Crooked wheel": ri(rng, 7, 10), "Wrong label": ri(rng, 3, 6), "Bent rim": ri(rng, 1, 3), "Missing reflector": ri(rng, 1, 3)}
    rows = [(d, D0 + timedelta(days=ri(rng, 0, 29))) for d, k in n.items() for _ in range(k)]
    return {"defects": [(i + 1, *r) for i, r in enumerate(mix(rng, rows))]}


_PAR = """
    WITH c AS (SELECT defect_type, COUNT(*) AS cases FROM defects GROUP BY defect_type),
    p AS (SELECT defect_type, cases, SUM(cases) OVER (ORDER BY cases DESC, defect_type) AS running, SUM(cases) OVER () AS total FROM c)
    SELECT defect_type, cases, ROUND(cases * 100.0 / total, 1) AS share_pct, ROUND(running * 100.0 / total, 1) AS cumulative_pct,
           CASE WHEN (running - cases) * 100.0 / total < 80 THEN 'Focus' ELSE 'Later' END AS priority
    FROM p ORDER BY cases DESC, defect_type;
"""
P32 = P(
    "032", "pareto-of-defects", "Pareto of Defects", "Pareto các loại lỗi", "medium", KOVA,
    "The quality team wants to stop working on everything at once. Show which defects make up the first 80%.",
    "Team chất lượng muốn thôi xử lý mọi thứ cùng lúc. Hãy chỉ ra những lỗi nào tạo nên 80% đầu tiên.",
    {"defects": [("defect_id", INT, "case", "lần lỗi"), ("defect_type", TXT, "type", "loại lỗi"), ("found_on", DAY, "date", "ngày phát hiện")]}, _par,
    ["Sort by number of cases, largest first; equal numbers alphabetically.", "`cumulative_pct` = running total / all cases × 100. Both percentages with 1 decimal.", "`priority` = `Focus` while the cumulative share **before** the row is below 80%, so the type that crosses the 80% still belongs to it. Otherwise `Later`."],
    ["Xếp theo số lần lỗi, lớn nhất trước; bằng nhau thì theo bảng chữ cái.", "`cumulative_pct` = tổng cộng dồn / tổng số lỗi × 100. Hai tỷ lệ đều 1 chữ số.", "`priority` = `Focus` khi tỷ trọng cộng dồn **trước** dòng đó còn dưới 80%, nên loại lỗi vượt mốc 80% vẫn thuộc nhóm này. Còn lại là `Later`."],
    [("defect_type", "type", "loại lỗi"), ("cases", "cases", "số lần"), ("share_pct", "share", "tỷ trọng"), ("cumulative_pct", "running share", "tỷ trọng cộng dồn"), ("priority", "Focus or Later", "Focus hoặc Later")],
    _PAR,
    [("cut_too_early", "tests the cumulative share including the row, so the type crossing 80% is lost", "xét tỷ trọng cộng dồn gồm cả dòng đó nên loại vượt mốc 80% bị bỏ ra", R(_PAR, ("(running - cases) * 100.0 / total < 80", "running * 100.0 / total < 80"))),
     ("alphabetical_running", "accumulates in alphabetical order", "cộng dồn theo thứ tự bảng chữ cái", R(_PAR, ("OVER (ORDER BY cases DESC, defect_type)", "OVER (ORDER BY defect_type)")))],
    ["Count first, then a running total in descending order.", "running − cases is the share before the row."],
    ["Đếm trước, rồi cộng dồn theo thứ tự giảm dần.", "running − cases là phần trước dòng hiện tại."],
    "One rare defect can injure a rider. Where does it belong in your plan?", "Một lỗi hiếm gặp có thể làm người đi xe bị thương. Nó nằm ở đâu trong kế hoạch của bạn?",
    ["manufacturing", "pareto", "running-total"], "By `cases` descending, then `defect_type`.", "Theo `cases` giảm dần, rồi `defect_type`.")


def _rty(rng, t):
    rows, u = [], 0
    for m, n in (("City", ri(rng, 30, 40)), ("Mountain", ri(rng, 30, 40))):
        for _ in range(n):
            u += 1
            for s, p in (("Weld", .1), ("Paint", .06 if m == "City" else .3), ("Assembly", .2)):
                k = 1
                while rng.random() < p and k < 4:
                    rows.append((u, m, s, k, "fail"))
                    k += 1
                rows.append((u, m, s, k, "pass"))
    return {"inspections": mix(rng, rows)}


_RTY = """
    WITH s AS (
        SELECT model, step, COUNT(*) FILTER (WHERE attempt = 1 AND result = 'pass') * 1.0 / COUNT(*) FILTER (WHERE attempt = 1) AS fpy
        FROM inspections GROUP BY model, step
    ), w AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY model ORDER BY fpy, step) AS rn FROM s)
    SELECT model, ROUND(EXP(SUM(LN(fpy))) * 100, 1) AS rty_pct, MAX(step) FILTER (WHERE rn = 1) AS weakest_step, ROUND(MIN(fpy) * 100, 1) AS weakest_fpy_pct
    FROM w GROUP BY model ORDER BY model;
"""
P33 = P(
    "033", "rolled-throughput-yield", "The Hidden Rework: Rolled Yield", "Phần sửa hàng bị giấu: rolled yield", "hard", KOVA,
    "In the end every bicycle passes. But how many went through all three steps without rework?",
    "Cuối cùng chiếc xe nào cũng đạt. Nhưng bao nhiêu chiếc đi qua cả ba công đoạn mà không phải sửa?",
    {"inspections": [("unit_id", INT, "bicycle", "chiếc xe"), ("model", TXT, "model", "dòng xe"), ("step", TXT, "'Weld', 'Paint' or 'Assembly'", "'Weld', 'Paint' hoặc 'Assembly'"), ("attempt", INT, "1 = first check, 2 and more = after rework", "1 = lần kiểm tra đầu, từ 2 = sau khi sửa"), ("result", TXT, "'pass' or 'fail'", "'pass' hoặc 'fail'")]}, _rty,
    ["First-pass yield of a step = units passing at attempt 1 / units checked at the step.", "`rty_pct` = **product** of the three first-pass yields × 100, 1 decimal.", "`weakest_step` = step with the lowest first-pass yield (equal: alphabetically first), `weakest_fpy_pct` = its yield in %, 1 decimal."],
    ["First-pass yield của một công đoạn = số xe đạt ở lần 1 / số xe được kiểm tra tại công đoạn đó.", "`rty_pct` = **tích** của ba first-pass yield × 100, 1 chữ số.", "`weakest_step` = công đoạn có first-pass yield thấp nhất (bằng nhau: đứng trước theo bảng chữ cái), `weakest_fpy_pct` = yield của nó theo %, 1 chữ số."],
    [("model", "model", "dòng xe"), ("rty_pct", "rolled throughput yield", "rolled throughput yield"), ("weakest_step", "weakest step", "công đoạn yếu nhất"), ("weakest_fpy_pct", "its first-pass yield", "first-pass yield của nó")],
    _RTY,
    [("pass_rate_of_checks", "divides passes by all checks, rework included", "lấy số lần đạt chia cho mọi lần kiểm tra, gồm cả lần sửa", R(_RTY, ("COUNT(*) FILTER (WHERE attempt = 1 AND result = 'pass') * 1.0 / COUNT(*) FILTER (WHERE attempt = 1)", "COUNT(*) FILTER (WHERE result = 'pass') * 1.0 / COUNT(*)"))),
     ("average_yield", "averages the three yields instead of multiplying them", "lấy trung bình ba yield thay vì nhân", R(_RTY, ("EXP(SUM(LN(fpy)))", "AVG(fpy)")))],
    ["Look at `attempt = 1` only.", "SQL has no PRODUCT: use `EXP(SUM(LN(x)))`.", "Rank the steps inside each model for the weakest one."],
    ["Chỉ xét `attempt = 1`.", "SQL không có hàm PRODUCT: dùng `EXP(SUM(LN(x)))`.", "Xếp hạng công đoạn trong từng dòng xe để tìm chỗ yếu nhất."],
    "The final inspection reports 99%. How do you explain an RTY of 65% to the manager?", "Kiểm tra cuối báo 99%. Bạn giải thích RTY 65% cho quản đốc thế nào?",
    ["manufacturing", "yield", "rty"], "By `model` A→Z.", "Theo `model` A→Z.")


def _bom(rng, t):
    b = [("City bike", "Frame", 1), ("City bike", "Wheel", 2), ("City bike", "Bolt", ri(rng, 6, 12)), ("Cargo bike", "Frame", 1), ("Cargo bike", "Wheel", 3), ("Cargo bike", "Box", 1), ("Wheel", "Rim", 1), ("Wheel", "Spoke", pick(rng, [28, 32, 36])), ("Wheel", "Hub", 1), ("Hub", "Bolt", ri(rng, 2, 4)),
         ("Hub", "Bearing", 2), ("Frame", "Tube", ri(rng, 6, 9)), ("Box", "Panel", 5), ("Box", "Bolt", ri(rng, 10, 20))]
    return {"bom": mix(rng, b), "orders": [("City bike", ri(rng, 5, 60) * 10), ("Cargo bike", ri(rng, 2, 20) * 10)]}


_BOM = """
    WITH RECURSIVE x AS (
        SELECT product AS item, quantity::bigint AS qty FROM orders
        UNION ALL
        SELECT b.component, x.qty * b.quantity FROM x JOIN bom b ON b.parent = x.item
    )
    SELECT item AS component, SUM(qty)::bigint AS needed FROM x WHERE item NOT IN (SELECT parent FROM bom) GROUP BY item ORDER BY item;
"""
P34 = P(
    "034", "bom-explosion", "BOM Explosion with a Recursive Query", "Bung BOM bằng truy vấn đệ quy", "hard", KOVA,
    "Purchasing needs the raw parts for two orders. The bill of materials has several levels, and bolts are used in more than one place.",
    "Phòng mua hàng cần số linh kiện thô cho hai đơn hàng. BOM có nhiều cấp, và bu lông được dùng ở nhiều chỗ.",
    {"bom": [("parent", TXT, "product or assembly", "sản phẩm hoặc cụm lắp ráp"), ("component", TXT, "part it contains", "linh kiện bên trong"), ("quantity", INT, "pieces per parent", "số lượng cho mỗi parent")], "orders": [("product", TXT, "bicycle", "loại xe"), ("quantity", INT, "bicycles ordered", "số xe được đặt")]}, _bom,
    ["Follow the BOM to the lowest level and **multiply** the quantities on the way.", "Return only purchased parts: components that are not a parent themselves (no Wheel, Hub, Frame or Box).", "One row per part, with the total over both orders and all places where it is used."],
    ["Đi theo BOM đến cấp thấp nhất và **nhân** số lượng trên đường đi.", "Chỉ trả về linh kiện mua ngoài: những thứ không còn là parent (không có Wheel, Hub, Frame hay Box).", "Mỗi linh kiện một dòng, tổng của cả hai đơn và mọi vị trí sử dụng."],
    [("component", "purchased part", "linh kiện mua ngoài"), ("needed", "pieces needed", "số lượng cần")],
    _BOM,
    [("two_levels_only", "stops after two levels: the parts inside the hub are missing", "dừng sau hai cấp: thiếu linh kiện bên trong hub", """
    WITH x AS (SELECT b.component AS item, o.quantity * b.quantity AS qty FROM orders o JOIN bom b ON b.parent = o.product),
    y AS (SELECT * FROM x UNION ALL SELECT b.component, x.qty * b.quantity FROM x JOIN bom b ON b.parent = x.item)
    SELECT item AS component, SUM(qty)::bigint AS needed FROM y WHERE item NOT IN (SELECT parent FROM bom) GROUP BY item ORDER BY item;
"""),
     ("adds_levels", "forgets the quantity of the level above: spokes for one wheel per bicycle", "quên số lượng của cấp trên: chỉ tính nan hoa cho một bánh mỗi xe", """
    WITH RECURSIVE x AS (
        SELECT product AS item, quantity::bigint AS qty, quantity::bigint AS n FROM orders
        UNION ALL SELECT b.component, x.n * b.quantity, x.n FROM x JOIN bom b ON b.parent = x.item
    )
    SELECT item AS component, SUM(qty)::bigint AS needed FROM x WHERE item NOT IN (SELECT parent FROM bom) GROUP BY item ORDER BY item;
""")],
    ["Start with the ordered bicycles.", "Each recursion replaces an item by its components, quantity × quantity.", "At the end keep the items that never appear as `parent`, and sum them."],
    ["Bắt đầu với số xe được đặt.", "Mỗi vòng đệ quy thay một mục bằng các linh kiện của nó, số lượng × số lượng.", "Cuối cùng giữ những mục không bao giờ là `parent` rồi cộng lại."],
    "3% of the spokes break during assembly. How does the purchase quantity change?", "3% nan hoa bị gãy khi lắp. Số lượng mua thay đổi thế nào?",
    ["manufacturing", "bom", "recursive-cte"], "By `component` A→Z.", "Theo `component` A→Z.")


def _var(rng, t):
    s, a = [], []
    units = ri(rng, 6, 14) * 100
    for m, q, p in (("Aluminium", 3.0, 90), ("Paint", 0.5, 40), ("Rubber", 1.2, 30), ("Steel tube", 2.5, 27)):
        s.append((m, q, p * 1000))
        left = int(units * q * (.92 + .18 * float(rng.random())))
        n = ri(rng, 2, 3)
        for k in range(n):
            x = left // n if k < n - 1 else left - left // n * (n - 1)
            a.append((m, x + (k - .5) * 0, int(p * (.88 + .24 * float(rng.random()))) * 1000))
    return {"standards": s, "purchases": [(i + 1, r[0], int(r[1]), r[2]) for i, r in enumerate(mix(rng, a))], "production": [("Week 1", units // 2), ("Week 2", units - units // 2)]}


_VAR = """
    WITH u AS (SELECT SUM(units) AS units FROM production),
    a AS (SELECT material, SUM(kg) AS kg, SUM(kg * price_per_kg) AS cost FROM purchases GROUP BY material)
    SELECT s.material, a.cost AS actual_cost, ROUND(u.units * s.kg_per_unit * s.std_price, 0) AS standard_cost,
           ROUND(a.cost - a.kg * s.std_price, 0) AS price_variance, ROUND((a.kg - u.units * s.kg_per_unit) * s.std_price, 0) AS usage_variance
    FROM standards s JOIN a ON a.material = s.material CROSS JOIN u ORDER BY s.material;
"""
P35 = P(
    "035", "price-usage-variance", "Price or Usage? Split the Cost Difference", "Do giá hay do lượng? Tách chênh lệch chi phí", "medium", KOVA,
    "Material cost more than planned. Purchasing and production blame each other. Split the difference for each material.",
    "Nguyên liệu tốn hơn kế hoạch. Phòng mua hàng và xưởng đổ lỗi cho nhau. Hãy tách chênh lệch cho từng nguyên liệu.",
    {"standards": [("material", TXT, "material", "nguyên liệu"), ("kg_per_unit", NUM, "standard kg per bicycle", "số kg chuẩn mỗi xe"), ("std_price", INT, "standard price per kg (VND)", "giá chuẩn mỗi kg (VND)")], "purchases": [("purchase_id", INT, "purchase", "lần mua"), ("material", TXT, "material", "nguyên liệu"), ("kg", INT, "kg bought and used", "số kg mua và đã dùng"), ("price_per_kg", INT, "price paid per kg (VND)", "giá mua mỗi kg (VND)")], "production": [("week", TXT, "week", "tuần"), ("units", INT, "bicycles made", "số xe làm ra")]}, _var,
    ["`standard_cost` = bicycles really made × standard kg × standard price.", "`price_variance` = actual cost − actual kg × standard price.", "`usage_variance` = (actual kg − standard kg for the bicycles made) × standard price. Everything with 0 decimals; positive = more expensive than planned."],
    ["`standard_cost` = số xe thực sự làm ra × kg chuẩn × giá chuẩn.", "`price_variance` = chi phí thực tế − kg thực tế × giá chuẩn.", "`usage_variance` = (kg thực tế − kg chuẩn cho số xe đã làm) × giá chuẩn. Tất cả 0 chữ số; dương = đắt hơn kế hoạch."],
    [("material", "material", "nguyên liệu"), ("actual_cost", "cost paid", "chi phí thực tế"), ("standard_cost", "cost at standard", "chi phí chuẩn"), ("price_variance", "effect of the price", "phần do giá"), ("usage_variance", "effect of the quantity", "phần do lượng")],
    _VAR,
    [("simple_average_price", "uses the plain average of the prices, ignoring how much was bought", "dùng trung bình đơn giản của giá, bỏ qua lượng mua", R(_VAR, ("SUM(kg * price_per_kg) AS cost", "SUM(kg) * AVG(price_per_kg) AS cost"))),
     ("usage_at_actual_price", "values the extra quantity at the actual price, so the two parts no longer add up", "tính phần lượng theo giá thực tế nên hai phần không còn cộng lại đủ", R(_VAR, ("(a.kg - u.units * s.kg_per_unit) * s.std_price", "(a.kg - u.units * s.kg_per_unit) * a.cost / a.kg")))],
    ["Aggregate purchases and production before joining.", "Check: price variance + usage variance = actual cost − standard cost."],
    ["Gộp bảng mua hàng và sản lượng trước khi join.", "Kiểm tra: price variance + usage variance = chi phí thực tế − chi phí chuẩn."],
    "Paint shows a favourable price and an unfavourable usage. What could connect the two?", "Sơn có phần giá có lợi và phần lượng bất lợi. Điều gì có thể liên kết hai kết quả này?",
    ["manufacturing", "variance", "cost"], "By `material` A→Z.", "Theo `material` A→Z.")


def _mtb(rng, t):
    rows, m = [], []
    for n, k, lo, hi in (("Press", 9, 20, 90), ("Welder", 3, 400, 900), ("Paint robot", 4, 60, 200), ("Conveyor", 0, 0, 0)):
        m.append((n, ri(rng, 300, 420)))
        k = max(k + ri(rng, -1, 2), 1) if k else 0
        rows += [(n, "failure", ri(rng, lo, hi)) for _ in range(k)] + [(n, "planned", ri(rng, 30, 120)) for _ in range(ri(rng, 1, 4))]
    return {"machines": m, "maintenance": [(i + 1, *r) for i, r in enumerate(mix(rng, rows))]}


_MTB = """
    SELECT m.machine, COUNT(j.job_id) AS failures, ROUND(m.run_hours * 1.0 / NULLIF(COUNT(j.job_id), 0), 1) AS mtbf_hours, ROUND(AVG(j.minutes) / 60.0, 2) AS mttr_hours,
           ROUND(m.run_hours * 100.0 / (m.run_hours + COALESCE(SUM(j.minutes), 0) / 60.0), 1) AS availability_pct
    FROM machines m LEFT JOIN maintenance j ON j.machine = m.machine AND j.kind = 'failure' GROUP BY m.machine, m.run_hours ORDER BY m.machine;
"""
P36 = P(
    "036", "mtbf-mttr", "MTBF and MTTR per Machine", "MTBF và MTTR theo máy", "easy", KOVA,
    "One maintenance team, four machines. Which one fails often, and which one takes long to repair?",
    "Một đội bảo trì, bốn máy. Máy nào hay hỏng, máy nào sửa lâu?",
    {"machines": [("machine", TXT, "machine", "máy"), ("run_hours", INT, "hours of running in June", "số giờ chạy trong tháng 6")], "maintenance": [("job_id", INT, "job", "công việc"), ("machine", TXT, "machine", "máy"), ("kind", TXT, "'failure' or 'planned'", "'failure' hoặc 'planned'"), ("minutes", INT, "duration in minutes", "thời lượng (phút)")]}, _mtb,
    ["Count `failure` jobs only. Planned maintenance is not a failure.", "`mtbf_hours` = run hours / failures, 1 decimal. `mttr_hours` = average failure duration in **hours**, 2 decimals. Both NULL without a failure.", "`availability_pct` = run hours / (run hours + repair hours) × 100, 1 decimal (100 without a failure)."],
    ["Chỉ đếm công việc `failure`. Bảo trì theo kế hoạch không phải hỏng máy.", "`mtbf_hours` = giờ chạy / số lần hỏng, 1 chữ số. `mttr_hours` = thời gian sửa trung bình tính bằng **giờ**, 2 chữ số. Cả hai NULL khi không hỏng lần nào.", "`availability_pct` = giờ chạy / (giờ chạy + giờ sửa) × 100, 1 chữ số (100 khi không hỏng lần nào)."],
    [("machine", "machine", "máy"), ("failures", "failures", "số lần hỏng"), ("mtbf_hours", "hours between failures", "số giờ giữa hai lần hỏng"), ("mttr_hours", "hours per repair", "số giờ mỗi lần sửa"), ("availability_pct", "technical availability", "availability kỹ thuật")],
    _MTB,
    [("planned_as_failure", "counts planned maintenance: the best-kept machine looks unreliable", "tính cả bảo trì kế hoạch: máy được chăm kỹ trông kém tin cậy", R(_MTB, (" AND j.kind = 'failure'", ""))),
     ("filter_in_where", "filters in WHERE, so the machine without a failure disappears", "lọc trong WHERE nên máy không hỏng bị biến mất", R(_MTB, (" AND j.kind = 'failure' GROUP BY", " WHERE j.kind = 'failure' GROUP BY")))],
    ["Put the condition on `kind` into the `ON` part.", "Minutes / 60 = hours.", "`NULLIF` protects the machine without a failure."],
    ["Đặt điều kiện `kind` vào phần `ON`.", "Phút / 60 = giờ.", "`NULLIF` bảo vệ máy không hỏng lần nào."],
    "The welder fails rarely but each repair takes ten hours. What do you propose?", "Máy hàn ít hỏng nhưng mỗi lần sửa mất mười giờ. Bạn đề xuất gì?",
    ["manufacturing", "maintenance", "left-join"], "By `machine` A→Z.", "Theo `machine` A→Z.")


def _sch(rng, t):
    pl, pr = [], []
    for w in range(1, 5):
        for m in ("City", "Mountain", "Kids", "Cargo"):
            q = ri(rng, 6, 20) * 10
            if not (m == "Cargo" and w == 2):
                pl.append((w, m, q))
            f = pick(rng, [1, 1, .5, 1.4, 0])
            for _ in range(2):
                if f:
                    pr.append((w, m, int(q * f / 2)))
    return {"plan": mix(rng, pl), "produced": [(i + 1, *r) for i, r in enumerate(mix(rng, pr))]}


_SCH = """
    WITH a AS (SELECT week_no, model, SUM(quantity) AS qty FROM produced GROUP BY week_no, model)
    SELECT p.week_no, SUM(p.quantity) AS planned, SUM(COALESCE(a.qty, 0)) AS produced_of_plan, ROUND(SUM(LEAST(COALESCE(a.qty, 0), p.quantity)) * 100.0 / SUM(p.quantity), 1) AS attainment_pct,
           COUNT(*) FILTER (WHERE COALESCE(a.qty, 0) < p.quantity) AS models_short
    FROM plan p LEFT JOIN a ON a.week_no = p.week_no AND a.model = p.model GROUP BY p.week_no ORDER BY p.week_no;
"""
P37 = P(
    "037", "schedule-attainment", "Was the Production Plan Really Followed?", "Kế hoạch sản xuất có thật sự được thực hiện?", "medium", KOVA,
    "The factory reports 100% of the planned quantity. Customers still wait for their models. Measure the plan model by model.",
    "Nhà máy báo đạt 100% số lượng kế hoạch, mà khách vẫn chờ dòng xe của mình. Hãy đo kế hoạch theo từng dòng xe.",
    {"plan": [("week_no", INT, "week", "tuần"), ("model", TXT, "model", "dòng xe"), ("quantity", INT, "planned units", "số lượng kế hoạch")], "produced": [("batch_id", INT, "batch", "lô"), ("week_no", INT, "week", "tuần"), ("model", TXT, "model; sometimes one that was not planned", "dòng xe; đôi khi là dòng không có trong kế hoạch"), ("quantity", INT, "units made", "số lượng làm ra")]}, _sch,
    ["Add up the batches per week and model first.", "`produced_of_plan` = units made of the **planned** models. Unplanned models are left out.", "`attainment_pct` = Σ of the smaller value of made and planned per model / Σ planned × 100, 1 decimal.", "`models_short` = planned models with fewer units than planned (also those not made at all)."],
    ["Cộng các lô theo tuần và dòng xe trước.", "`produced_of_plan` = số lượng đã làm của các dòng **có trong kế hoạch**. Bỏ qua dòng ngoài kế hoạch.", "`attainment_pct` = Σ số nhỏ hơn giữa thực tế và kế hoạch theo từng dòng / Σ kế hoạch × 100, 1 chữ số.", "`models_short` = số dòng có trong kế hoạch mà làm thiếu (kể cả dòng không làm chiếc nào)."],
    [("week_no", "week", "tuần"), ("planned", "planned units", "số lượng kế hoạch"), ("produced_of_plan", "units made of planned models", "số lượng đã làm của dòng trong kế hoạch"), ("attainment_pct", "schedule attainment", "schedule attainment"), ("models_short", "models short", "số dòng làm thiếu")],
    _SCH,
    [("total_ratio", "divides total by total: 40 extra city bikes hide 40 missing mountain bikes", "chia tổng cho tổng: dư 40 xe city che mất thiếu 40 xe mountain", R(_SCH, ("SUM(LEAST(COALESCE(a.qty, 0), p.quantity)) * 100.0", "SUM(COALESCE(a.qty, 0)) * 100.0"))),
     ("batch_level", "joins the batches without adding them up, so the plan is repeated", "join thẳng các lô mà không cộng trước nên kế hoạch bị lặp", R(_SCH, ("SELECT week_no, model, SUM(quantity) AS qty FROM produced GROUP BY week_no, model", "SELECT week_no, model, quantity AS qty FROM produced"))),
     ("forgets_missing", "an inner join forgets planned models that were not made at all", "inner join bỏ quên dòng trong kế hoạch mà không làm chiếc nào", R(_SCH, ("LEFT JOIN", "JOIN")))],
    ["One row per week and model on both sides.", "`LEAST(made, planned)`: extra units earn nothing.", "`LEFT JOIN` from the plan."],
    ["Mỗi bên một dòng cho mỗi tuần và dòng xe.", "`LEAST(thực tế, kế hoạch)`: làm dư không được cộng.", "`LEFT JOIN` từ bảng kế hoạch."],
    "Why does a factory like to produce more of the easy model?", "Vì sao nhà máy thích làm dư dòng xe dễ?",
    ["manufacturing", "planning", "least"], "By `week_no`.", "Theo `week_no`.")

SQL_PROBLEMS_3 = {
    "mkt-channels-funnel": [P14, P15], "mkt-attribution": [P17, P16], "mkt-experiments": [P18, P19], "mkt-retention-crm": [P20, P21],
    "hrm-workforce": [P22, P23], "hrm-recruitment": [P24, P25], "hrm-performance-pay": [P26, P27], "hrm-engagement-attrition": [P28, P29],
    "mfg-production-oee": [P30, P31], "mfg-quality-spc": [P32, P33], "mfg-cost-yield": [P35, P34], "mfg-maintenance-planning": [P36, P37],
}
