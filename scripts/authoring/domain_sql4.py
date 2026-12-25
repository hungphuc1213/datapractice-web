# scripts/authoring/domain_sql4.py
"""SaaS & Product (sas) and Healthcare (hlc) courses: SQL problems sql-038 … sql-053. Companies, patients and data are invented."""

from __future__ import annotations

from datetime import date, datetime, timedelta

from domain_sql2 import P
from domain_sql3 import DAY, INT, NUM, TS, TXT, R, mix
from kpi_problems import pick, ri

NODARA = ("You are a Product Analyst at **Nodara**, a (fictional) project-management app sold by subscription.", "Bạn là Product Analyst tại **Nodara**, một ứng dụng quản lý dự án bán theo thuê bao (hư cấu).")
LAMG = ("You are a Data Analyst at **Lam Giang Hospital**, a (fictional) general hospital.", "Bạn là Data Analyst tại **Bệnh viện Lam Giang**, một bệnh viện đa khoa (hư cấu).")
END = date(2026, 6, 30)


def f01(rng):
    return float(rng.random())


# ================================================================= SaaS 1: subscription revenue
def _mrr(rng, t):
    rows = []
    for i in range(1, ri(rng, 30, 42)):
        plan = pick(rng, ["Starter", "Team", "Team", "Business"])
        yearly = rng.random() < .45
        seat = {"Starter": 60, "Team": 120, "Business": 210}[plan] * 1000
        start = date(2025, 1, 1) + timedelta(days=ri(rng, 0, 560))
        x = rng.random()
        end = None if x < .6 else END + timedelta(days=ri(rng, 1, 60)) if x < .78 else max(start + timedelta(days=30), END - timedelta(days=ri(rng, 0, 150)))
        rows.append((f"A{i:03d}", plan, "yearly" if yearly else "monthly", ri(rng, 2, 40), seat * 10 if yearly else seat, start, end))
    return {"subscriptions": [(k + 1, *r) for k, r in enumerate(mix(rng, rows))]}


_MRR = """
    SELECT plan, COUNT(*) AS accounts,
           ROUND(SUM(seats * price_per_seat * 1.0 / CASE WHEN billing = 'yearly' THEN 12 ELSE 1 END), 0) AS mrr,
           ROUND(SUM(seats * price_per_seat * 1.0 / CASE WHEN billing = 'yearly' THEN 12 ELSE 1 END) / COUNT(*), 0) AS arpa
    FROM subscriptions
    WHERE start_date <= DATE '2026-06-30' AND (end_date IS NULL OR end_date > DATE '2026-06-30')
    GROUP BY plan ORDER BY plan;
"""
P38 = P(
    "038", "mrr-on-a-date", "MRR on 30 June", "MRR tại ngày 30/6", "easy", NODARA,
    "The board asks one question every month: how much recurring revenue do we have today? Some customers pay monthly, others pay a whole year in advance.",
    "Ban điều hành tháng nào cũng hỏi một câu: hiện giờ chúng ta có bao nhiêu doanh thu định kỳ? Có khách trả theo tháng, có khách trả trước cả năm.",
    {"subscriptions": [("sub_id", INT, "subscription", "thuê bao"), ("account", TXT, "customer account (one subscription each)", "tài khoản khách hàng (mỗi tài khoản một thuê bao)"), ("plan", TXT, "'Starter', 'Team' or 'Business'", "'Starter', 'Team' hoặc 'Business'"), ("billing", TXT, "'monthly' or 'yearly'", "'monthly' hoặc 'yearly'"),
                       ("seats", INT, "seats paid for", "số seat trả tiền"), ("price_per_seat", INT, "price per seat for one billing period (VND)", "giá mỗi seat cho một kỳ thanh toán (VND)"), ("start_date", DAY, "first day", "ngày bắt đầu"), ("end_date", DAY, "first day without access, NULL when no end is known", "ngày đầu tiên không còn quyền dùng, NULL khi chưa có ngày kết thúc")]}, _mrr,
    ["Count subscriptions that are active on **2026-06-30**: started on or before that day, and `end_date` is empty or **after** it.", "MRR of a yearly subscription = seats × price / 12.", "`arpa` = MRR / accounts. `mrr` and `arpa` with 0 decimals."],
    ["Chỉ tính thuê bao đang hoạt động vào ngày **2026-06-30**: bắt đầu vào hoặc trước ngày đó, và `end_date` để trống hoặc **sau** ngày đó.", "MRR của thuê bao trả theo năm = số seat × giá / 12.", "`arpa` = MRR / số tài khoản. `mrr` và `arpa` lấy 0 chữ số thập phân."],
    [("plan", "plan", "gói"), ("accounts", "active accounts", "số tài khoản đang hoạt động"), ("mrr", "monthly recurring revenue (VND)", "doanh thu định kỳ hằng tháng (VND)"), ("arpa", "average MRR per account (VND)", "MRR trung bình mỗi tài khoản (VND)")],
    _MRR,
    [("yearly_as_month", "adds a whole year of payment to one month", "cộng tiền của cả năm vào một tháng", R(_MRR, ("CASE WHEN billing = 'yearly' THEN 12 ELSE 1 END", "1"))),
     ("open_only", "drops customers who gave notice but still pay on 30 June", "bỏ mất khách đã báo ngừng nhưng vẫn còn trả tiền vào 30/6", R(_MRR, ("(end_date IS NULL OR end_date > DATE '2026-06-30')", "end_date IS NULL")))],
    ["Write the condition for one day first: it started, and it has not ended yet.", "Bring both billing periods to one month with `CASE`."],
    ["Viết điều kiện cho một ngày trước: đã bắt đầu và chưa kết thúc.", "Dùng `CASE` để đưa cả hai kỳ thanh toán về một tháng."],
    "Several accounts already have an end date in July. How would you show this risk next to the MRR?", "Một số tài khoản đã có ngày kết thúc trong tháng 7. Bạn trình bày rủi ro này cạnh MRR thế nào?",
    ["saas", "mrr", "subscription"], "By `plan` A→Z.", "Theo `plan` A→Z.")


def _mov(rng, t):
    rows = []
    for i in range(1, ri(rng, 26, 36)):
        a, v = f"A{i:03d}", 0
        first = 0 if rng.random() < .6 else ri(rng, 1, 5)
        gone = False
        for m in range(6):
            if m < first:
                continue
            x = rng.random()
            if m == first:
                v = ri(rng, 4, 60) * 100
            elif gone:
                if x < .45:
                    v, gone = ri(rng, 4, 60) * 100, False
            elif x < .13:
                v, gone = 0, True
            elif x < .27:
                v += ri(rng, 2, 20) * 100
            elif x < .38 and v > 600:
                v -= ri(rng, 1, max(1, v // 200)) * 100
            if v:
                rows.append((date(2026, m + 1, 1), a, v))
    return {"account_mrr": mix(rng, rows)}


_MOV = """
    WITH months AS (SELECT generate_series(DATE '2026-02-01', DATE '2026-06-01', INTERVAL '1 month')::date AS month),
    firsts AS (SELECT account, MIN(month) AS first_month FROM account_mrr GROUP BY account),
    pairs AS (
        SELECT m.month, f.first_month, COALESCE(p.mrr, 0) AS before, COALESCE(c.mrr, 0) AS after
        FROM months m CROSS JOIN firsts f
        LEFT JOIN account_mrr p ON p.account = f.account AND p.month = (m.month - INTERVAL '1 month')::date
        LEFT JOIN account_mrr c ON c.account = f.account AND c.month = m.month
    )
    SELECT month, COALESCE(SUM(after) FILTER (WHERE before = 0 AND first_month = month), 0) AS new_mrr,
           COALESCE(SUM(after) FILTER (WHERE before = 0 AND first_month < month), 0) AS reactivation_mrr,
           COALESCE(SUM(after - before) FILTER (WHERE before > 0 AND after > before), 0) AS expansion_mrr,
           COALESCE(SUM(before - after) FILTER (WHERE after > 0 AND after < before), 0) AS contraction_mrr,
           COALESCE(SUM(before) FILTER (WHERE before > 0 AND after = 0), 0) AS churned_mrr,
           SUM(after - before) AS net_new_mrr
    FROM pairs GROUP BY month ORDER BY month;
"""
P39 = P(
    "039", "mrr-movements", "Where Did the MRR Come From?", "MRR tăng nhờ đâu?", "hard", NODARA,
    "MRR went up a little. Behind the same net number there can be a healthy month or a month in which many customers left. Split every monthly change into its five movements.",
    "MRR tăng nhẹ. Cùng một con số ròng đó có thể là một tháng khỏe mạnh, cũng có thể là tháng nhiều khách rời đi. Hãy tách thay đổi của từng tháng thành năm loại biến động.",
    {"account_mrr": [("month", DAY, "first day of the month", "ngày đầu tháng"), ("account", TXT, "customer account", "tài khoản khách hàng"), ("mrr", INT, "MRR in that month (thousand VND); there is no row when the account does not pay", "MRR trong tháng (nghìn VND); không có dòng nào khi tài khoản không trả tiền")]}, _mov,
    ["One row for each month from February to June 2026, compared with the month before. Show 0 when a movement did not happen.", "`new_mrr`: the account pays for the **first time ever**. `reactivation_mrr`: it paid earlier, not in the month before, and pays again.", "`expansion_mrr` / `contraction_mrr`: it paid in both months and the amount rose / fell. `churned_mrr`: it paid the month before and does not pay now. All of them are positive numbers.", "`net_new_mrr` = new + reactivation + expansion − contraction − churned."],
    ["Mỗi tháng từ 02 đến 06/2026 một dòng, so với tháng liền trước. Loại biến động không xảy ra thì ghi 0.", "`new_mrr`: tài khoản trả tiền **lần đầu tiên**. `reactivation_mrr`: trước đây từng trả, tháng trước không trả, nay trả lại.", "`expansion_mrr` / `contraction_mrr`: trả tiền ở cả hai tháng và số tiền tăng / giảm. `churned_mrr`: tháng trước có trả, tháng này không. Tất cả đều là số dương.", "`net_new_mrr` = new + reactivation + expansion − contraction − churned."],
    [("month", "month", "tháng"), ("new_mrr", "from first-time customers", "từ khách lần đầu"), ("reactivation_mrr", "from returning customers", "từ khách quay lại"), ("expansion_mrr", "increase of existing customers", "phần tăng của khách hiện có"), ("contraction_mrr", "decrease of existing customers", "phần giảm của khách hiện có"), ("churned_mrr", "MRR of customers who left", "MRR của khách rời đi"), ("net_new_mrr", "net change", "thay đổi ròng")],
    _MOV,
    [("returning_as_new", "counts returning customers as new", "tính khách quay lại là khách mới", R(_MOV, ("before = 0 AND first_month = month", "before = 0"), ("before = 0 AND first_month < month", "false"))),
     ("lost_accounts_forgotten", "starts from the accounts that pay this month, so churn is always 0", "xuất phát từ các tài khoản đang trả tiền trong tháng nên churn luôn bằng 0", R(_MOV, ("LEFT JOIN account_mrr c ON", "JOIN account_mrr c ON")))],
    ["Build all combinations of month and account, then join the MRR of the month before and of this month.", "Every combination falls into exactly one group, so the five movements must add up to the net change.", "The first month with a payment separates new from returning customers."],
    ["Tạo mọi tổ hợp tháng và tài khoản, rồi nối MRR của tháng trước và tháng này.", "Mỗi tổ hợp chỉ rơi vào đúng một nhóm, nên năm loại biến động cộng lại phải bằng thay đổi ròng.", "Tháng trả tiền đầu tiên giúp phân biệt khách mới với khách quay lại."],
    "Two months both add 20 million. In one month churn is 5 million, in the other 60 million. What do you tell the sales team?", "Hai tháng cùng tăng ròng 20 triệu. Một tháng churn 5 triệu, tháng kia churn 60 triệu. Bạn nói gì với đội sales?",
    ["saas", "mrr", "left-join"], "By `month`.", "Theo `month`.")


# ================================================================= SaaS 2: activation & usage
def _act(rng, t):
    u, e = [], []
    for i in range(1, ri(rng, 46, 62)):
        s = datetime(2026, 5, 20) + timedelta(hours=ri(rng, 0, 24 * 41))
        src = pick(rng, ["Ads", "Ads", "Referral", "Search"])
        u.append((i, s, src))
        p = {"Ads": .45, "Referral": .85, "Search": .65}[src]
        if rng.random() < p + .1:
            h = ri(rng, 1, 90) if rng.random() < .8 else ri(rng, 180, 400)
            e.append((i, "create_project", s + timedelta(hours=h)))
            if rng.random() < .4:
                e.append((i, "create_project", s + timedelta(hours=h + ri(rng, 5, 60))))
        if rng.random() < p:
            h = ri(rng, 2, 120) if rng.random() < .75 else ri(rng, 175, 420)
            e.append((i, "invite_teammate", s + timedelta(hours=h)))
    return {"users": mix(rng, u), "events": [r for r in mix(rng, e) if r[2] < datetime(2026, 7, 1)]}


_ACT = """
    WITH mature AS (SELECT * FROM users WHERE signed_up_at < TIMESTAMP '2026-06-24 00:00:00'),
    a AS (
        SELECT u.user_id, u.source,
               COUNT(DISTINCT e.event) FILTER (WHERE e.event IN ('create_project', 'invite_teammate') AND e.event_at < u.signed_up_at + INTERVAL '7 days') AS steps
        FROM mature u LEFT JOIN events e ON e.user_id = u.user_id GROUP BY u.user_id, u.source
    )
    SELECT source, COUNT(*) AS signups, COUNT(*) FILTER (WHERE steps = 2) AS activated, ROUND(COUNT(*) FILTER (WHERE steps = 2) * 100.0 / COUNT(*), 1) AS activation_pct
    FROM a GROUP BY source ORDER BY source;
"""
P40 = P(
    "040", "activation-rate-by-source", "Activation Rate by Source", "Activation rate theo nguồn đăng ký", "medium", NODARA,
    "Users who create a project **and** invite a teammate in their first week tend to stay. The team calls that activation. Which source brings users who activate?",
    "Người dùng tạo dự án **và** mời đồng đội ngay trong tuần đầu thường ở lại. Team gọi đó là activation. Nguồn nào mang về người dùng đạt activation?",
    {"users": [("user_id", INT, "user", "người dùng"), ("signed_up_at", TS, "time of sign-up", "thời điểm đăng ký"), ("source", TXT, "where the user came from", "nguồn của người dùng")], "events": [("user_id", INT, "user", "người dùng"), ("event", TXT, "'create_project' or 'invite_teammate'; can happen several times", "'create_project' hoặc 'invite_teammate'; có thể xảy ra nhiều lần"), ("event_at", TS, "time of the event", "thời điểm xảy ra")]}, _act,
    ["The data ends on 2026-06-30. Only use users who had a full 7 days: signed up **before** 2026-06-24.", "`activated` = both events happened within 7 days (7 × 24 hours) after sign-up.", "`activation_pct` = activated / sign-ups × 100, 1 decimal. Users without any event stay in the denominator."],
    ["Dữ liệu kết thúc ngày 2026-06-30. Chỉ xét người dùng đã có đủ 7 ngày: đăng ký **trước** 2026-06-24.", "`activated` = cả hai sự kiện xảy ra trong vòng 7 ngày (7 × 24 giờ) sau khi đăng ký.", "`activation_pct` = số người activated / số đăng ký × 100, 1 chữ số. Người dùng không có sự kiện nào vẫn nằm trong mẫu số."],
    [("source", "source", "nguồn"), ("signups", "sign-ups with a full week", "số đăng ký đã đủ một tuần"), ("activated", "activated users", "số người đạt activation"), ("activation_pct", "activation rate", "activation rate")],
    _ACT,
    [("no_time_limit", "accepts events of any age: old users look better every week", "chấp nhận sự kiện ở bất kỳ thời điểm nào: người dùng cũ mỗi tuần lại đẹp hơn", R(_ACT, (" AND e.event_at < u.signed_up_at + INTERVAL '7 days'", ""))),
     ("too_young", "includes users who signed up yesterday and had no time to activate", "tính cả người mới đăng ký hôm qua, chưa kịp dùng", R(_ACT, (" WHERE signed_up_at < TIMESTAMP '2026-06-24 00:00:00'", ""))),
     ("inner_join", "loses the users who never did anything", "làm mất những người chưa từng làm gì", R(_ACT, ("LEFT JOIN", "JOIN")))],
    ["Filter the users first, then join the events.", "`COUNT(DISTINCT event)` with a filter gives 2 when both steps were done.", "Use a `LEFT JOIN`, so that silent users stay."],
    ["Lọc người dùng trước, rồi mới nối sự kiện.", "`COUNT(DISTINCT event)` kèm điều kiện sẽ ra 2 khi đủ cả hai bước.", "Dùng `LEFT JOIN` để giữ lại người dùng im lặng."],
    "Referral has the highest activation rate but the fewest sign-ups. What would you test next?", "Referral có activation rate cao nhất nhưng ít đăng ký nhất. Bạn sẽ thử nghiệm gì tiếp theo?",
    ["saas", "activation", "left-join"], "By `source` A→Z.", "Theo `source` A→Z.")


def _dau(rng, t):
    rows = []
    uid = 0
    for plan, n, p, weekend in (("Business", ri(rng, 7, 10), .75, False), ("Free", ri(rng, 14, 20), .09, True), ("Team", ri(rng, 9, 13), .45, True)):
        for _ in range(n):
            uid += 1
            q = p * (.6 + .8 * f01(rng))
            for d in range(30):
                x = date(2026, 6, 1) + timedelta(days=d)
                if (weekend or x.weekday() < 5) and rng.random() < q:
                    rows.append((uid, plan, x, "project"))
                    if rng.random() < .35:
                        rows.append((uid, plan, x, "comment"))
    return {"activity": mix(rng, rows)}


_DAU = """
    WITH d AS (SELECT plan, activity_date, COUNT(DISTINCT user_id) AS dau FROM activity GROUP BY plan, activity_date),
    m AS (SELECT plan, COUNT(DISTINCT user_id) AS mau FROM activity GROUP BY plan)
    SELECT m.plan, m.mau, ROUND(SUM(d.dau) / 30.0, 2) AS avg_dau, ROUND(SUM(d.dau) / 30.0 / m.mau * 100, 1) AS stickiness_pct
    FROM m JOIN d ON d.plan = m.plan GROUP BY m.plan, m.mau ORDER BY stickiness_pct DESC, m.plan;
"""
P41 = P(
    "041", "stickiness-dau-mau", "How Often Do They Come Back? DAU / MAU", "Người dùng quay lại thường xuyên không? DAU / MAU", "medium", NODARA,
    "Monthly active users look great in every plan. The product team wants to know how much of a month a typical user really spends in the app.",
    "Monthly active users ở gói nào cũng đẹp. Đội sản phẩm muốn biết một người dùng điển hình thật sự dùng ứng dụng bao nhiêu ngày trong tháng.",
    {"activity": [("user_id", INT, "user", "người dùng"), ("plan", TXT, "plan of the user", "gói của người dùng"), ("activity_date", DAY, "day in June 2026", "ngày trong tháng 6/2026"), ("area", TXT, "part of the app; one user can have several rows per day", "khu vực trong ứng dụng; một người có thể có nhiều dòng mỗi ngày")]}, _dau,
    ["`mau` = different users active in June.", "`avg_dau` = average number of different users per day over **all 30 days** of June, 2 decimals. A day without activity counts as 0.", "`stickiness_pct` = average DAU (unrounded) / MAU × 100, 1 decimal."],
    ["`mau` = số người dùng khác nhau có hoạt động trong tháng 6.", "`avg_dau` = số người dùng khác nhau trung bình mỗi ngày trên **cả 30 ngày** của tháng 6, 2 chữ số. Ngày không có hoạt động tính là 0.", "`stickiness_pct` = DAU trung bình (chưa làm tròn) / MAU × 100, 1 chữ số."],
    [("plan", "plan", "gói"), ("mau", "monthly active users", "số người dùng hoạt động trong tháng"), ("avg_dau", "average daily active users", "số người dùng hoạt động trung bình mỗi ngày"), ("stickiness_pct", "DAU / MAU", "DAU / MAU")],
    _DAU,
    [("counts_rows", "counts rows instead of users: one busy user looks like three", "đếm dòng thay vì người dùng: một người dùng nhiều trông như ba người", R(_DAU, ("COUNT(DISTINCT user_id) AS dau", "COUNT(user_id) AS dau"))),
     ("skips_quiet_days", "averages only the days with activity: weekends disappear", "chỉ lấy trung bình những ngày có hoạt động: cuối tuần biến mất", R(_DAU, ("ROUND(SUM(d.dau) / 30.0, 2)", "ROUND(AVG(d.dau), 2)"), ("ROUND(SUM(d.dau) / 30.0 / m.mau * 100, 1)", "ROUND(AVG(d.dau) / m.mau * 100, 1)")))],
    ["Two steps: users per day, then the average over the month.", "Divide the sum by 30. `AVG` only sees the days that have rows."],
    ["Hai bước: đếm người dùng theo ngày, rồi lấy trung bình cả tháng.", "Lấy tổng chia 30. `AVG` chỉ nhìn thấy những ngày có dòng."],
    "Business customers work Monday to Friday. Which stickiness is the best they can reach?", "Khách gói Business làm việc từ thứ Hai đến thứ Sáu. Stickiness cao nhất họ có thể đạt là bao nhiêu?",
    ["saas", "dau-mau", "distinct"], "By `stickiness_pct` from high to low, then `plan`.", "Theo `stickiness_pct` giảm dần, rồi `plan`.")


# ================================================================= SaaS 3: retention & churn
def _nrr(rng, t):
    rows = []
    for i in range(1, ri(rng, 34, 46)):
        s = pick(rng, ["Enterprise", "Mid-market", "Small business", "Small business"])
        k = {"Enterprise": 12, "Mid-market": 5, "Small business": 1}[s]
        a, v = f"A{i:03d}", ri(rng, 4, 14) * 100 * k
        x = rng.random()
        if x < .25:
            rows.append((date(2026, 6, 1), a, s, v))
            continue
        rows.append((date(2025, 6, 1), a, s, v))
        churn = {"Enterprise": .05, "Mid-market": .15, "Small business": .35}[s]
        y = rng.random()
        if y > churn:
            z = rng.random()
            rows.append((date(2026, 6, 1), a, s, v if z < .3 else int(v * (1.1 + .7 * f01(rng))) if z < .8 else int(v * (.5 + .4 * f01(rng)))))
    for j, s in enumerate(("Enterprise", "Mid-market", "Small business")):
        rows += [(date(2025, 6, 1), f"B{j}", s, 5000), (date(2026, 6, 1), f"B{j}", s, 7000), (date(2025, 6, 1), f"C{j}", s, 3000), (date(2026, 6, 1), f"D{j}", s, 4000)]
    return {"account_mrr": mix(rng, rows)}


_NRR = """
    WITH c AS (
        SELECT s.segment, s.account, s.mrr AS before, COALESCE(e.mrr, 0) AS after
        FROM account_mrr s LEFT JOIN account_mrr e ON e.account = s.account AND e.month = DATE '2026-06-01'
        WHERE s.month = DATE '2025-06-01'
    )
    SELECT segment, COUNT(*) AS accounts, ROUND(COUNT(*) FILTER (WHERE after > 0) * 100.0 / COUNT(*), 1) AS logo_retention_pct,
           ROUND(SUM(LEAST(after, before)) * 100.0 / SUM(before), 1) AS grr_pct, ROUND(SUM(after) * 100.0 / SUM(before), 1) AS nrr_pct
    FROM c GROUP BY segment ORDER BY segment;
"""
P42 = P(
    "042", "nrr-and-grr", "Net and Gross Revenue Retention", "Net và gross revenue retention", "medium", NODARA,
    "An investor asks: if you stopped selling to new customers today, would revenue grow or shrink? Answer with the customers of one year ago.",
    "Một nhà đầu tư hỏi: nếu hôm nay ngừng bán cho khách mới, doanh thu sẽ tăng hay giảm? Hãy trả lời bằng nhóm khách của một năm trước.",
    {"account_mrr": [("month", DAY, "2025-06-01 or 2026-06-01", "2025-06-01 hoặc 2026-06-01"), ("account", TXT, "customer account", "tài khoản khách hàng"), ("segment", TXT, "customer segment", "phân khúc khách hàng"), ("mrr", INT, "MRR in that month (thousand VND); no row when the account does not pay", "MRR trong tháng (nghìn VND); không có dòng khi tài khoản không trả tiền")]}, _nrr,
    ["Base group: accounts with MRR in June 2025. Accounts that joined later do **not** count.", "`logo_retention_pct` = accounts of the group that still pay in June 2026 / accounts of the group × 100.", "`nrr_pct` = MRR of the group in June 2026 / its MRR in June 2025 × 100.", "`grr_pct`: the same, but each account counts at most its MRR of June 2025. All rates with 1 decimal."],
    ["Nhóm gốc: các tài khoản có MRR trong tháng 6/2025. Tài khoản tham gia sau đó **không** được tính.", "`logo_retention_pct` = số tài khoản trong nhóm còn trả tiền vào tháng 6/2026 / số tài khoản của nhóm × 100.", "`nrr_pct` = MRR của nhóm vào tháng 6/2026 / MRR của nhóm vào tháng 6/2025 × 100.", "`grr_pct`: tính tương tự, nhưng mỗi tài khoản chỉ được tính tối đa bằng MRR tháng 6/2025 của nó. Mọi tỷ lệ lấy 1 chữ số."],
    [("segment", "segment", "phân khúc"), ("accounts", "accounts in the base group", "số tài khoản trong nhóm gốc"), ("logo_retention_pct", "customers kept", "tỷ lệ khách giữ được"), ("grr_pct", "gross revenue retention", "gross revenue retention"), ("nrr_pct", "net revenue retention", "net revenue retention")],
    _NRR,
    [("includes_new", "divides the whole MRR of 2026 by that of 2025, new customers included", "lấy toàn bộ MRR 2026 chia cho MRR 2025, gồm cả khách mới", """
    WITH b AS (SELECT segment, COUNT(*) AS n, SUM(mrr) AS v FROM account_mrr WHERE month = DATE '2025-06-01' GROUP BY segment),
    e AS (SELECT segment, SUM(mrr) AS v FROM account_mrr WHERE month = DATE '2026-06-01' GROUP BY segment),
    c AS (SELECT s.segment, s.mrr AS before, COALESCE(x.mrr, 0) AS after FROM account_mrr s LEFT JOIN account_mrr x ON x.account = s.account AND x.month = DATE '2026-06-01' WHERE s.month = DATE '2025-06-01')
    SELECT c.segment, COUNT(*) AS accounts, ROUND(COUNT(*) FILTER (WHERE after > 0) * 100.0 / COUNT(*), 1) AS logo_retention_pct,
           ROUND(SUM(LEAST(after, before)) * 100.0 / SUM(before), 1) AS grr_pct, ROUND(MAX(e.v) * 100.0 / MAX(b.v), 1) AS nrr_pct
    FROM c JOIN b ON b.segment = c.segment JOIN e ON e.segment = c.segment GROUP BY c.segment ORDER BY c.segment;
"""),
     ("grr_not_capped", "lets expansion hide the losses in GRR", "để phần mở rộng che mất phần mất đi trong GRR", R(_NRR, ("SUM(LEAST(after, before))", "SUM(after)"))),
     ("forgets_churn", "keeps only accounts that exist in both months", "chỉ giữ tài khoản có mặt ở cả hai tháng", R(_NRR, ("LEFT JOIN", "JOIN")))],
    ["Start from the rows of June 2025 and look up the same account one year later.", "`COALESCE(…, 0)` turns a lost customer into MRR 0.", "`LEAST(after, before)` caps each account."],
    ["Bắt đầu từ các dòng của tháng 6/2025 rồi tìm lại đúng tài khoản đó sau một năm.", "`COALESCE(…, 0)` biến khách đã rời đi thành MRR 0.", "`LEAST(after, before)` đặt mức trần cho từng tài khoản."],
    "Small business has a GRR of 60% and Enterprise an NRR of 125%. Where should the next customer-success hire work?", "Small business có GRR 60%, Enterprise có NRR 125%. Nhân sự customer success tuyển thêm nên phụ trách phân khúc nào?",
    ["saas", "nrr", "cohort"], "By `segment` A→Z.", "Theo `segment` A→Z.")


def _srv(rng, t):
    rows = []
    for i in range(1, ri(rng, 60, 85)):
        k = 0
        status = "active"
        limit = ri(rng, 1, 8)
        while k < limit:
            k += 1
            if rng.random() < (.05, .06, .22, .08, .05, .04, .03, .03)[k - 1]:
                status = "churned"
                break
        rows.append((f"A{i:03d}", k, status))
    return {"accounts": mix(rng, rows)}


_SRV = """
    WITH m AS (SELECT generate_series(1, 6) AS month_no),
    r AS (
        SELECT m.month_no, COUNT(*) FILTER (WHERE a.months_paid >= m.month_no) AS at_risk,
               COUNT(*) FILTER (WHERE a.months_paid = m.month_no AND a.status = 'churned') AS churned
        FROM m CROSS JOIN accounts a GROUP BY m.month_no
    )
    SELECT month_no, at_risk, churned, ROUND(churned * 100.0 / at_risk, 1) AS churn_pct,
           ROUND(EXP(SUM(LN(1 - churned * 1.0 / at_risk)) OVER (ORDER BY month_no)) * 100, 1) AS survival_pct
    FROM r ORDER BY month_no;
"""
P43 = P(
    "043", "when-do-customers-leave", "In Which Month Do Customers Leave?", "Khách rời đi vào tháng thứ mấy?", "hard", NODARA,
    "Overall churn says nothing about timing. Some accounts are only two months old, so they cannot tell you anything about month five. Build a survival table that uses each account only as long as it was observed.",
    "Churn tổng không cho biết khách rời đi lúc nào. Có tài khoản mới dùng hai tháng nên không nói được gì về tháng thứ năm. Hãy lập một bảng survival, mỗi tài khoản chỉ được tính trong khoảng thời gian đã quan sát được.",
    {"accounts": [("account", TXT, "customer account", "tài khoản khách hàng"), ("months_paid", INT, "months paid so far (or until the account left)", "số tháng đã trả tiền (hoặc đến khi rời đi)"), ("status", TXT, "'active' or 'churned' (left at the end of the last paid month)", "'active' hoặc 'churned' (rời đi vào cuối tháng trả tiền cuối cùng)")]}, _srv,
    ["One row for each month number from 1 to 6.", "`at_risk` = accounts that paid at least `month_no` months. `churned` = accounts that left at the end of exactly this month.", "`churn_pct` = churned / at risk × 100, 1 decimal.", "`survival_pct` = product of (1 − churned / at risk) from month 1 to this month × 100, 1 decimal. Multiply unrounded values."],
    ["Mỗi số thứ tự tháng từ 1 đến 6 một dòng.", "`at_risk` = số tài khoản đã trả ít nhất `month_no` tháng. `churned` = số tài khoản rời đi vào cuối đúng tháng này.", "`churn_pct` = churned / at_risk × 100, 1 chữ số.", "`survival_pct` = tích của (1 − churned / at_risk) từ tháng 1 đến tháng này × 100, 1 chữ số. Nhân các giá trị chưa làm tròn."],
    [("month_no", "month of the subscription", "tháng thứ mấy của thuê bao"), ("at_risk", "accounts observed in this month", "số tài khoản quan sát được trong tháng này"), ("churned", "accounts that left", "số tài khoản rời đi"), ("churn_pct", "churn rate of the month", "churn rate của tháng"), ("survival_pct", "share that is still a customer", "tỷ lệ còn là khách hàng")],
    _SRV,
    [("all_accounts", "divides by all accounts, even those too young to reach the month", "chia cho mọi tài khoản, kể cả tài khoản chưa đủ tuổi", R(_SRV, ("COUNT(*) FILTER (WHERE a.months_paid >= m.month_no) AS at_risk", "COUNT(*) AS at_risk"))),
     ("young_as_churned", "treats active accounts as lost when their history ends", "coi tài khoản đang hoạt động là đã rời đi khi lịch sử kết thúc", R(_SRV, (" AND a.status = 'churned'", ""))),],
    ["`generate_series(1, 6)` gives the month numbers.", "`CROSS JOIN` and count with `FILTER`.", "SQL has no running product: use `EXP(SUM(LN(x)) OVER (ORDER BY …))`."],
    ["`generate_series(1, 6)` tạo số thứ tự tháng.", "`CROSS JOIN` rồi đếm bằng `FILTER`.", "SQL không có tích lũy kế: dùng `EXP(SUM(LN(x)) OVER (ORDER BY …))`."],
    "Churn is highest in month 3, exactly when the introductory price ends. Which two tests would you propose?", "Churn cao nhất ở tháng thứ 3, đúng lúc hết giá ưu đãi. Bạn đề xuất hai thử nghiệm nào?",
    ["saas", "churn", "survival"], "By `month_no`.", "Theo `month_no`.")


# ================================================================= SaaS 4: growth economics
def _tri(rng, t):
    rows = []
    for i in range(1, ri(rng, 55, 80)):
        s = date(2026, 5, 10) + timedelta(days=ri(rng, 0, 50))
        src = pick(rng, ["Ads", "Ads", "Partner", "Webinar"])
        p = {"Ads": .22, "Partner": .55, "Webinar": .4}[src]
        c = s + timedelta(days=ri(rng, 1, 14)) if rng.random() < p else None
        rows.append((i, src, s, c if c and c <= END else None))
    return {"trials": mix(rng, rows)}


_TRI = """
    SELECT source, COUNT(*) AS finished_trials, COUNT(converted_on) AS converted, ROUND(COUNT(converted_on) * 100.0 / COUNT(*), 1) AS conversion_pct,
           ROUND(AVG(converted_on - started_on), 1) AS avg_days_to_convert
    FROM trials WHERE started_on + 14 <= DATE '2026-06-30' GROUP BY source ORDER BY conversion_pct DESC, source;
"""
P44 = P(
    "044", "trial-to-paid", "From Trial to Paid", "Từ dùng thử đến trả tiền", "easy", NODARA,
    "Everyone can try Nodara for 14 days. Marketing says conversion collapsed in late June. Check whether the latest trials are simply not finished.",
    "Ai cũng được dùng thử Nodara 14 ngày. Marketing nói tỷ lệ chuyển đổi cuối tháng 6 lao dốc. Hãy kiểm tra xem có phải các lượt dùng thử mới nhất chỉ là chưa kết thúc.",
    {"trials": [("trial_id", INT, "trial", "lượt dùng thử"), ("source", TXT, "where the trial came from", "nguồn"), ("started_on", DAY, "first day", "ngày bắt đầu"), ("converted_on", DAY, "day of the first payment, NULL when there is none", "ngày trả tiền đầu tiên, NULL khi chưa trả")]}, _tri,
    ["As of 2026-06-30. Only finished trials count: `started_on` + 14 days is on or before that day.", "`conversion_pct` = converted / finished trials × 100, 1 decimal.", "`avg_days_to_convert` = average days from start to payment among converted trials, 1 decimal."],
    ["Tính đến 2026-06-30. Chỉ xét lượt dùng thử đã kết thúc: `started_on` + 14 ngày không muộn hơn ngày đó.", "`conversion_pct` = số lượt trả tiền / số lượt đã kết thúc × 100, 1 chữ số.", "`avg_days_to_convert` = số ngày trung bình từ lúc bắt đầu đến lúc trả tiền trong các lượt đã trả, 1 chữ số."],
    [("source", "source", "nguồn"), ("finished_trials", "finished trials", "số lượt đã kết thúc"), ("converted", "trials that became paid", "số lượt chuyển thành trả tiền"), ("conversion_pct", "trial-to-paid rate", "trial-to-paid rate"), ("avg_days_to_convert", "average days until payment", "số ngày trung bình đến khi trả tiền")],
    _TRI,
    [("running_trials", "includes trials that still have days left", "tính cả lượt dùng thử còn hạn", R(_TRI, (" WHERE started_on + 14 <= DATE '2026-06-30'", ""))),
     ("only_converted", "divides by all trials of the shop instead of the source", "chia cho mọi lượt dùng thử thay vì của từng nguồn", R(_TRI, ("COUNT(converted_on) * 100.0 / COUNT(*)", "COUNT(converted_on) * 100.0 / SUM(COUNT(*)) OVER ()")))],
    ["In PostgreSQL a date plus 14 is the date two weeks later.", "`COUNT(converted_on)` skips the NULLs."],
    ["Trong PostgreSQL, ngày cộng 14 là ngày của hai tuần sau.", "`COUNT(converted_on)` bỏ qua các giá trị NULL."],
    "Most customers pay on day 13 or 14. What does that suggest about the reminder e-mail?", "Phần lớn khách trả tiền vào ngày 13 hoặc 14. Điều đó gợi ý gì về e-mail nhắc hạn?",
    ["saas", "trial", "conversion"], "By `conversion_pct` from high to low, then `source`.", "Theo `conversion_pct` giảm dần, rồi `source`.")


def _seat(rng, t):
    a, u = [], []
    uid = 0
    for i in range(1, ri(rng, 11, 15)):
        s = ri(rng, 5, 24)
        a.append((f"A{i:02d}", s, ri(rng, 9, 21) * 10))
        k = 0 if i == 3 else int(s * pick(rng, [.2, .4, .6, .8, .92, 1.0]))
        for _ in range(k):
            uid += 1
            for _ in range(ri(rng, 1, 3)):
                u.append((f"A{i:02d}", uid, END - timedelta(days=ri(rng, 0, 29))))
        for _ in range(ri(rng, 0, 4)):
            uid += 1
            u.append((f"A{i:02d}", uid, END - timedelta(days=ri(rng, 32, 80))))
    return {"accounts": mix(rng, a), "logins": mix(rng, u)}


_SEAT = """
    WITH u AS (SELECT account, COUNT(DISTINCT user_id) AS used FROM logins WHERE login_date > DATE '2026-06-30' - 30 GROUP BY account)
    SELECT a.account, a.seats, COALESCE(u.used, 0) AS seats_used, ROUND(COALESCE(u.used, 0) * 100.0 / a.seats, 1) AS utilisation_pct,
           CASE WHEN COALESCE(u.used, 0) >= 0.9 * a.seats THEN 'Offer more seats' WHEN COALESCE(u.used, 0) < 0.5 * a.seats THEN 'Downgrade risk' ELSE 'Healthy' END AS action,
           (a.seats - COALESCE(u.used, 0)) * a.price_per_seat AS unused_mrr
    FROM accounts a LEFT JOIN u ON u.account = a.account ORDER BY unused_mrr DESC, a.account;
"""
P45 = P(
    "045", "seat-utilisation", "Paid Seats Nobody Uses", "Seat trả tiền mà không ai dùng", "medium", NODARA,
    "Contracts are renewed next month. Customers notice when they pay for seats nobody uses. Find these accounts before they ask for a smaller contract.",
    "Tháng sau là kỳ gia hạn hợp đồng. Khách sẽ nhận ra nếu họ trả tiền cho những seat không ai dùng. Hãy tìm các tài khoản này trước khi họ đòi giảm hợp đồng.",
    {"accounts": [("account", TXT, "customer account", "tài khoản khách hàng"), ("seats", INT, "seats paid for", "số seat trả tiền"), ("price_per_seat", INT, "monthly price per seat (thousand VND)", "giá mỗi seat một tháng (nghìn VND)")], "logins": [("account", TXT, "customer account", "tài khoản khách hàng"), ("user_id", INT, "user", "người dùng"), ("login_date", DAY, "day of the login; a user can have many rows", "ngày đăng nhập; một người có thể có nhiều dòng")]}, _seat,
    ["`seats_used` = **different** users who logged in during the last 30 days (2026-06-01 to 2026-06-30).", "`utilisation_pct` = seats used / seats × 100, 1 decimal. An account without logins has 0.", "`action`: at least 90% → `Offer more seats`; below 50% → `Downgrade risk`; otherwise `Healthy`.", "`unused_mrr` = unused seats × price per seat."],
    ["`seats_used` = số người dùng **khác nhau** có đăng nhập trong 30 ngày gần nhất (2026-06-01 đến 2026-06-30).", "`utilisation_pct` = seat đang dùng / số seat × 100, 1 chữ số. Tài khoản không có lượt đăng nhập nào thì bằng 0.", "`action`: từ 90% → `Offer more seats`; dưới 50% → `Downgrade risk`; còn lại `Healthy`.", "`unused_mrr` = số seat không dùng × giá mỗi seat."],
    [("account", "account", "tài khoản"), ("seats", "seats paid for", "số seat trả tiền"), ("seats_used", "seats used", "số seat đang dùng"), ("utilisation_pct", "seat utilisation", "tỷ lệ sử dụng seat"), ("action", "recommended action", "hành động đề xuất"), ("unused_mrr", "MRR of unused seats (thousand VND)", "MRR của seat không dùng (nghìn VND)")],
    _SEAT,
    [("counts_logins", "counts logins, so ten visits of one user fill ten seats", "đếm lượt đăng nhập nên mười lần vào của một người lấp đầy mười seat", R(_SEAT, ("COUNT(DISTINCT user_id)", "COUNT(user_id)"))),
     ("any_time", "counts people who left the team months ago", "tính cả người đã rời team từ mấy tháng trước", R(_SEAT, (" WHERE login_date > DATE '2026-06-30' - 30", ""))),
     ("silent_account_lost", "an inner join hides the account that nobody uses at all", "inner join làm mất đúng tài khoản không ai dùng", R(_SEAT, ("LEFT JOIN", "JOIN")))],
    ["Aggregate the logins per account first.", "`LEFT JOIN` from the accounts keeps the silent one.", "Compare the numbers without rounding."],
    ["Gộp lượt đăng nhập theo tài khoản trước.", "`LEFT JOIN` từ bảng tài khoản để giữ tài khoản im lặng.", "So sánh bằng giá trị chưa làm tròn."],
    "Would you tell the customer about the unused seats, or stay silent and hope for the renewal?", "Bạn sẽ báo cho khách về số seat không dùng, hay im lặng và hy vọng họ gia hạn?",
    ["saas", "seats", "left-join"], "By `unused_mrr` from high to low, then `account`.", "Theo `unused_mrr` giảm dần, rồi `account`.")


# ================================================================= Healthcare 1: access
DEP = ["Cardiology", "Dermatology", "Orthopedics", "Pediatrics"]


def _nos(rng, t):
    rows = []
    for k in range(ri(rng, 90, 130)):
        d = pick(rng, DEP)
        p = {"Cardiology": .1, "Dermatology": .3, "Orthopedics": .18, "Pediatrics": .14}[d]
        x = rng.random()
        s = "cancelled" if x < .15 else "no_show" if x < .15 + p else "done"
        rows.append((k + 1, d, date(2026, 6, 1) + timedelta(days=ri(rng, 0, 29)), s, ri(rng, 15, 60) * 10))
    return {"appointments": mix(rng, rows)}


_NOS = """
    SELECT department, COUNT(*) AS expected_visits, COUNT(*) FILTER (WHERE status = 'no_show') AS no_shows,
           ROUND(COUNT(*) FILTER (WHERE status = 'no_show') * 100.0 / COUNT(*), 1) AS no_show_pct, COALESCE(SUM(fee) FILTER (WHERE status = 'no_show'), 0) AS lost_fees
    FROM appointments WHERE status <> 'cancelled' GROUP BY department ORDER BY no_show_pct DESC, department;
"""
P46 = P(
    "046", "no-show-rate", "Patients Who Did Not Come", "Những bệnh nhân không đến khám", "easy", LAMG,
    "A doctor waits, the patient does not come, and nobody else gets the slot. A patient who cancels in time is different: the slot can be given away.",
    "Bác sĩ chờ, bệnh nhân không đến, và cũng không ai khác được dùng khung giờ đó. Bệnh nhân hủy hẹn đúng hạn thì khác: khung giờ có thể dành cho người khác.",
    {"appointments": [("appointment_id", INT, "appointment", "lịch hẹn"), ("department", TXT, "department", "khoa"), ("appointment_date", DAY, "day in June 2026", "ngày trong tháng 6/2026"), ("status", TXT, "'done', 'no_show' or 'cancelled' (cancelled in time)", "'done', 'no_show' hoặc 'cancelled' (hủy đúng hạn)"), ("fee", INT, "consultation fee (thousand VND)", "phí khám (nghìn VND)")]}, _nos,
    ["`expected_visits` = appointments that were **not** cancelled.", "`no_show_pct` = no-shows / expected visits × 100, 1 decimal.", "`lost_fees` = fees of the no-shows (0 when there are none)."],
    ["`expected_visits` = số lịch hẹn **không** bị hủy.", "`no_show_pct` = số lượt vắng / expected_visits × 100, 1 chữ số.", "`lost_fees` = tổng phí của các lượt vắng (0 khi không có)."],
    [("department", "department", "khoa"), ("expected_visits", "visits the doctor prepared for", "số lượt khám đã xếp chỗ"), ("no_shows", "patients who did not come", "số lượt vắng hẹn"), ("no_show_pct", "no-show rate", "no-show rate"), ("lost_fees", "fees lost (thousand VND)", "phí bị mất (nghìn VND)")],
    _NOS,
    [("cancelled_in_base", "keeps cancelled appointments in the denominator: the rate looks lower", "giữ lịch đã hủy trong mẫu số nên tỷ lệ trông thấp hơn", R(_NOS, (" WHERE status <> 'cancelled'", ""))),
     ("cancelled_as_no_show", "counts cancelled appointments as no-shows", "tính cả lịch đã hủy là vắng hẹn", R(_NOS, (" WHERE status <> 'cancelled'", ""), ("status = 'no_show'", "status <> 'done'")))],
    ["Filter the cancelled appointments first.", "`FILTER` counts and sums inside the same group."],
    ["Lọc bỏ lịch đã hủy trước.", "`FILTER` giúp đếm và cộng có điều kiện trong cùng một nhóm."],
    "Dermatology loses three out of ten slots. Would you start with a reminder message or with overbooking?", "Khoa Da liễu mất ba trong mười khung giờ. Bạn bắt đầu bằng tin nhắn nhắc hẹn hay bằng cách nhận hẹn dư?",
    ["healthcare", "no-show", "filter"], "By `no_show_pct` from high to low, then `department`.", "Theo `no_show_pct` giảm dần, rồi `department`.")


def _wait(rng, t):
    rows = []
    for k in range(ri(rng, 90, 125)):
        lv = pick(rng, ["1 Emergency", "2 Urgent", "3 Standard", "3 Standard"])
        a = datetime(2026, 6, 1) + timedelta(minutes=ri(rng, 0, 30 * 1440))
        base = {"1": 6, "2": 28, "3": 70}[lv[0]]
        w = int(base * (.3 + 1.2 * f01(rng)) + (base * 5 * f01(rng) if rng.random() < .15 else 0))
        gone = lv[0] == "3" and rng.random() < .16
        rows.append((k + 1, lv, a, None if gone else a + timedelta(minutes=max(1, w))))
    return {"visits": mix(rng, rows), "targets": [("1 Emergency", 10), ("2 Urgent", 30), ("3 Standard", 90)]}


_WAIT = """
    WITH w AS (SELECT v.level, t.target_min, EXTRACT(EPOCH FROM v.seen_at - v.arrived_at) / 60 AS wait_min FROM visits v JOIN targets t ON t.level = v.level)
    SELECT level, COUNT(*) AS arrivals, ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY wait_min)::numeric, 1) AS median_wait,
           ROUND(PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY wait_min)::numeric, 1) AS p90_wait, ROUND(COUNT(*) FILTER (WHERE wait_min <= target_min) * 100.0 / COUNT(*), 1) AS within_target_pct,
           COUNT(*) FILTER (WHERE wait_min IS NULL) AS left_without_being_seen
    FROM w GROUP BY level ORDER BY level;
"""
P47 = P(
    "047", "emergency-waiting-time", "Waiting Time in the Emergency Room", "Thời gian chờ ở phòng cấp cứu", "medium", LAMG,
    "The average waiting time is on target, and the complaints keep coming. Report what a typical patient and an unlucky patient experience, for each triage level.",
    "Thời gian chờ trung bình đạt mục tiêu mà phàn nàn vẫn nhiều. Hãy báo cáo trải nghiệm của một bệnh nhân điển hình và một bệnh nhân kém may mắn, theo từng mức triage.",
    {"visits": [("visit_id", INT, "visit", "lượt đến"), ("level", TXT, "triage level, 1 = most urgent", "mức triage, 1 = khẩn cấp nhất"), ("arrived_at", TS, "arrival", "thời điểm đến"), ("seen_at", TS, "first contact with a doctor, NULL when the patient left before", "thời điểm gặp bác sĩ, NULL khi bệnh nhân bỏ về trước đó")], "targets": [("level", TXT, "triage level", "mức triage"), ("target_min", INT, "longest acceptable wait in minutes", "thời gian chờ tối đa chấp nhận được (phút)")]}, _wait,
    ["Waiting time = minutes from arrival to the doctor. `median_wait` and `p90_wait` use `PERCENTILE_CONT` over patients who were seen, 1 decimal.", "`within_target_pct` = patients seen within the target / **all arrivals** × 100, 1 decimal. Someone who gave up was not treated in time.", "`left_without_being_seen` = arrivals without `seen_at`."],
    ["Thời gian chờ = số phút từ lúc đến tới lúc gặp bác sĩ. `median_wait` và `p90_wait` dùng `PERCENTILE_CONT` trên những bệnh nhân đã gặp bác sĩ, 1 chữ số.", "`within_target_pct` = số bệnh nhân được khám trong mục tiêu / **mọi lượt đến** × 100, 1 chữ số. Người bỏ về thì không được khám đúng hạn.", "`left_without_being_seen` = số lượt đến không có `seen_at`."],
    [("level", "triage level", "mức triage"), ("arrivals", "arrivals", "số lượt đến"), ("median_wait", "median wait in minutes", "trung vị thời gian chờ (phút)"), ("p90_wait", "90th percentile in minutes", "phân vị 90 (phút)"), ("within_target_pct", "seen within the target", "tỷ lệ khám đúng mục tiêu"), ("left_without_being_seen", "left before seeing a doctor", "số người bỏ về trước khi gặp bác sĩ")],
    _WAIT,
    [("mean_as_median", "reports the average as the typical wait", "lấy trung bình làm mức chờ điển hình", R(_WAIT, ("PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY wait_min)::numeric", "AVG(wait_min)::numeric"))),
     ("ignores_those_who_left", "leaves out patients who gave up: the worst cases improve the figure", "bỏ qua người đã bỏ về: những ca tệ nhất lại làm con số đẹp lên", R(_WAIT, ("(WHERE wait_min <= target_min) * 100.0 / COUNT(*)", "(WHERE wait_min <= target_min) * 100.0 / COUNT(wait_min)")))],
    ["Subtracting two timestamps gives an interval. `EXTRACT(EPOCH FROM …) / 60` turns it into minutes.", "Percentiles ignore NULL, `COUNT(*)` does not."],
    ["Trừ hai timestamp sẽ ra một interval. `EXTRACT(EPOCH FROM …) / 60` đổi nó sang phút.", "Hàm phân vị bỏ qua NULL, còn `COUNT(*)` thì không."],
    "Level 3 has a median of 70 and a p90 of 240 minutes. What happens on the days behind the p90?", "Mức 3 có trung vị 70 phút và p90 240 phút. Chuyện gì xảy ra ở những ngày nằm sau con số p90?",
    ["healthcare", "waiting-time", "percentile"], "By `level`.", "Theo `level`.")


# ================================================================= Healthcare 2: beds
def _bed(rng, t):
    rows, beds = [], []
    i = 0
    for w, b, k in (("ICU", 8, .95), ("Maternity", 14, .55), ("Surgery", 20, .8), ("Internal", 24, .9)):
        beds.append((w, b))
        for _ in range(b):
            d = date(2026, 5, 12) + timedelta(days=ri(rng, 0, 8))
            while d < date(2026, 7, 8):
                if rng.random() > k:
                    d += timedelta(days=ri(rng, 2, 8))
                    continue
                n = ri(rng, 1, 14 if w != "Maternity" else 5)
                i += 1
                e = d + timedelta(days=n)
                rows.append((w, d, e if e <= END + timedelta(days=5) else None))
                d = e + timedelta(days=ri(rng, 0, 1))
    return {"stays": [(j + 1, *r) for j, r in enumerate(mix(rng, rows))], "wards": mix(rng, beds)}


_BED = """
    WITH d AS (
        SELECT ward, LEAST(COALESCE(discharged_on, DATE '2026-07-01'), DATE '2026-07-01') - GREATEST(admitted_on, DATE '2026-06-01') AS days
        FROM stays WHERE admitted_on < DATE '2026-07-01' AND (discharged_on IS NULL OR discharged_on > DATE '2026-06-01')
    )
    SELECT w.ward, w.beds, SUM(d.days) AS patient_days, ROUND(SUM(d.days) / 30.0, 1) AS avg_census, ROUND(SUM(d.days) * 100.0 / (w.beds * 30), 1) AS occupancy_pct
    FROM wards w JOIN d ON d.ward = w.ward GROUP BY w.ward, w.beds ORDER BY occupancy_pct DESC, w.ward;
"""
P48 = P(
    "048", "bed-occupancy", "Bed Occupancy in June", "Công suất giường tháng 6", "medium", LAMG,
    "Is a ward really full, or does it only feel that way? Many patients arrived in May and some are still in bed in July. Only the nights in June count.",
    "Một khoa thật sự đầy hay chỉ có cảm giác như vậy? Nhiều bệnh nhân nhập viện từ tháng 5, có người sang tháng 7 vẫn còn nằm. Chỉ những đêm trong tháng 6 mới được tính.",
    {"stays": [("stay_id", INT, "hospital stay", "đợt nằm viện"), ("ward", TXT, "ward", "khoa"), ("admitted_on", DAY, "admission", "ngày nhập viện"), ("discharged_on", DAY, "discharge, NULL while the patient is still here", "ngày xuất viện, NULL khi bệnh nhân còn nằm")], "wards": [("ward", TXT, "ward", "khoa"), ("beds", INT, "available beds", "số giường")]}, _bed,
    ["`patient_days` = nights spent in the ward from the night of 1 June to the night of 30 June 2026. The day of admission counts, the day of discharge does not.", "Cut stays that began before June or ended after it. A stay without a discharge date lasts beyond June.", "`avg_census` = patient days / 30. `occupancy_pct` = patient days / (beds × 30) × 100. Both with 1 decimal."],
    ["`patient_days` = số đêm nằm viện từ đêm 1/6 đến đêm 30/6/2026. Ngày nhập viện được tính, ngày xuất viện thì không.", "Cắt bỏ phần nằm trước tháng 6 hoặc sau tháng 6. Đợt nằm viện chưa có ngày xuất viện thì kéo dài qua tháng 6.", "`avg_census` = patient_days / 30. `occupancy_pct` = patient_days / (số giường × 30) × 100. Cả hai lấy 1 chữ số."],
    [("ward", "ward", "khoa"), ("beds", "available beds", "số giường"), ("patient_days", "nights in June", "số đêm trong tháng 6"), ("avg_census", "average patients per night", "số bệnh nhân trung bình mỗi đêm"), ("occupancy_pct", "bed occupancy", "công suất giường")],
    _BED,
    [("admitted_in_june", "looks only at patients admitted in June", "chỉ xét bệnh nhân nhập viện trong tháng 6", R(_BED, ("admitted_on < DATE '2026-07-01' AND (discharged_on", "admitted_on < DATE '2026-07-01' AND admitted_on >= DATE '2026-06-01' AND (discharged_on"))),
     ("whole_stay", "adds nights of May to June", "cộng cả những đêm của tháng 5 vào tháng 6", R(_BED, ("GREATEST(admitted_on, DATE '2026-06-01')", "admitted_on"))),
     ("forgets_current", "ignores patients who are still in the ward", "bỏ quên bệnh nhân còn đang nằm viện", R(_BED, ("(discharged_on IS NULL OR discharged_on > DATE '2026-06-01')", "discharged_on > DATE '2026-06-01'")))],
    ["First find the stays that overlap June.", "Then cut both ends: `GREATEST` for the start, `LEAST` for the end.", "The day after the last night is 1 July, so the difference of the two dates is the number of nights."],
    ["Trước hết tìm các đợt nằm viện có giao với tháng 6.", "Sau đó cắt hai đầu: `GREATEST` cho ngày bắt đầu, `LEAST` cho ngày kết thúc.", "Ngày sau đêm cuối cùng là 1/7, nên hiệu hai ngày chính là số đêm."],
    "The ICU is at 97% and Maternity at 60%. Why can the hospital not simply share the beds?", "ICU ở mức 97%, khoa Sản ở mức 60%. Vì sao bệnh viện không thể đơn giản là dùng chung giường?",
    ["healthcare", "occupancy", "dates"], "By `occupancy_pct` from high to low, then `ward`.", "Theo `occupancy_pct` giảm dần, rồi `ward`.")


def _los(rng, t):
    g = [("Appendectomy", 3), ("Childbirth", 2), ("Hip replacement", 7), ("Pneumonia", 6)]
    rows = []
    for n, e in g:
        for _ in range(ri(rng, 9, 15)):
            d = date(2026, 5, 1) + timedelta(days=ri(rng, 0, 50))
            x = rng.random()
            k = 0 if x < .12 and e < 4 else ri(rng, max(1, e - 2), e + 2) if x < .8 else ri(rng, 2 * e + 1, 4 * e)
            rows.append((n, d, None if rng.random() < .1 else d + timedelta(days=k)))
    return {"stays": [(i + 1, *r) for i, r in enumerate(mix(rng, rows))], "benchmarks": g}


_LOS = """
    WITH s AS (
        SELECT s.procedure, b.expected_days, GREATEST(s.discharged_on - s.admitted_on, 1) AS los
        FROM stays s JOIN benchmarks b ON b.procedure = s.procedure WHERE s.discharged_on IS NOT NULL
    )
    SELECT procedure, COUNT(*) AS stays, ROUND(AVG(los), 2) AS alos, ROUND(PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY los)::numeric, 1) AS median_los, expected_days,
           COUNT(*) FILTER (WHERE los > 2 * expected_days) AS long_stays, SUM(GREATEST(los - expected_days, 0)) AS excess_days
    FROM s GROUP BY procedure, expected_days ORDER BY excess_days DESC, procedure;
"""
P49 = P(
    "049", "length-of-stay", "Length of Stay against the Benchmark", "Số ngày nằm viện so với mức chuẩn", "easy", LAMG,
    "A few very long stays can raise the average of a whole procedure. Show the average, the median and the bed days above the benchmark side by side.",
    "Chỉ vài ca nằm rất lâu cũng đủ kéo trung bình của cả một thủ thuật lên. Hãy đặt cạnh nhau trung bình, trung vị và số ngày giường vượt mức chuẩn.",
    {"stays": [("stay_id", INT, "hospital stay", "đợt nằm viện"), ("procedure", TXT, "reason for the stay", "lý do nằm viện"), ("admitted_on", DAY, "admission", "ngày nhập viện"), ("discharged_on", DAY, "discharge, NULL while the patient is still here", "ngày xuất viện, NULL khi bệnh nhân còn nằm")], "benchmarks": [("procedure", TXT, "reason for the stay", "lý do nằm viện"), ("expected_days", INT, "usual length of stay", "số ngày nằm viện thông thường")]}, _los,
    ["Use discharged patients only. Length of stay (LOS) = discharge − admission in days; a stay that begins and ends on the same day counts as **1**.", "`alos` = average LOS, 2 decimals. `median_los` = median (`PERCENTILE_CONT`), 1 decimal.", "`long_stays` = stays longer than **twice** the expected days. `excess_days` = Σ of the days above the expected number (never negative)."],
    ["Chỉ xét bệnh nhân đã xuất viện. Số ngày nằm viện (LOS) = ngày xuất viện − ngày nhập viện; vào và ra trong cùng một ngày tính là **1**.", "`alos` = LOS trung bình, 2 chữ số. `median_los` = trung vị (`PERCENTILE_CONT`), 1 chữ số.", "`long_stays` = số đợt nằm lâu hơn **hai lần** số ngày dự kiến. `excess_days` = tổng số ngày vượt mức dự kiến (không âm)."],
    [("procedure", "reason for the stay", "lý do nằm viện"), ("stays", "finished stays", "số đợt đã xuất viện"), ("alos", "average length of stay", "số ngày nằm viện trung bình"), ("median_los", "median length of stay", "trung vị số ngày nằm viện"), ("expected_days", "benchmark", "mức chuẩn"), ("long_stays", "unusually long stays", "số đợt nằm lâu bất thường"), ("excess_days", "bed days above the benchmark", "số ngày giường vượt chuẩn")],
    _LOS,
    [("same_day_zero", "counts same-day stays as 0 days", "tính ca ra viện trong ngày là 0 ngày", R(_LOS, ("GREATEST(s.discharged_on - s.admitted_on, 1)", "(s.discharged_on - s.admitted_on)"))),
     ("negative_excess", "lets short stays cancel out the long ones", "để ca nằm ngắn bù trừ cho ca nằm dài", R(_LOS, ("SUM(GREATEST(los - expected_days, 0))", "SUM(los - expected_days)")))],
    ["Subtracting two dates gives whole days.", "`GREATEST(x, 1)` and `GREATEST(x, 0)` set the lower limits."],
    ["Trừ hai ngày cho nhau sẽ ra số ngày nguyên.", "`GREATEST(x, 1)` và `GREATEST(x, 0)` đặt mức sàn."],
    "The median equals the benchmark, the average is two days higher. What do you investigate?", "Trung vị bằng mức chuẩn, trung bình cao hơn hai ngày. Bạn tìm hiểu điều gì?",
    ["healthcare", "length-of-stay", "median"], "By `excess_days` from high to low, then `procedure`.", "Theo `excess_days` giảm dần, rồi `procedure`.")


# ================================================================= Healthcare 3: quality
def _rea(rng, t):
    rows = []
    for p in range(1, ri(rng, 60, 80)):
        d = date(2026, 1, 5) + timedelta(days=ri(rng, 0, 140))
        dep = pick(rng, ["Cardiology", "Internal", "Surgery"])
        for _ in range(4):
            e = d + timedelta(days=ri(rng, 1, 10))
            died = rng.random() < .05
            rows.append((f"P{p:03d}", dep, d, e, "yes" if rows and rows[-1][0] == f"P{p:03d}" and rng.random() < .3 else "no", "yes" if died else "no"))
            if died or rng.random() > {"Cardiology": .45, "Internal": .3, "Surgery": .2}[dep]:
                break
            d = e + timedelta(days=ri(rng, 2, 55))
            if rng.random() < .35:
                dep = pick(rng, ["Cardiology", "Internal", "Surgery"])
        if rng.random() < .2:
            pass
    return {"stays": [(i + 1, *r) for i, r in enumerate(mix(rng, rows))]}


_REA = """
    WITH idx AS (SELECT * FROM stays WHERE discharged_on BETWEEN DATE '2026-01-01' AND DATE '2026-05-31' AND died = 'no'),
    r AS (
        SELECT i.stay_id, i.department, EXISTS (
            SELECT 1 FROM stays s WHERE s.patient_id = i.patient_id AND s.planned = 'no' AND s.admitted_on > i.discharged_on AND s.admitted_on <= i.discharged_on + 30
        ) AS back
        FROM idx i
    )
    SELECT department, COUNT(*) AS discharges, COUNT(*) FILTER (WHERE back) AS readmitted, ROUND(COUNT(*) FILTER (WHERE back) * 100.0 / COUNT(*), 1) AS readmission_pct
    FROM r GROUP BY department ORDER BY department;
"""
P50 = P(
    "050", "readmission-30-days", "Back within 30 Days", "Tái nhập viện trong vòng 30 ngày", "hard", LAMG,
    "A patient who returns soon after discharge may have gone home too early. The data runs until 30 June 2026, so the last discharges cannot be judged yet.",
    "Bệnh nhân quay lại ngay sau khi xuất viện có thể đã được cho về quá sớm. Dữ liệu dừng ở 30/6/2026, nên những ca xuất viện cuối cùng chưa thể kết luận.",
    {"stays": [("stay_id", INT, "hospital stay", "đợt nằm viện"), ("patient_id", TXT, "patient (pseudonym)", "bệnh nhân (mã giả danh)"), ("department", TXT, "department", "khoa"), ("admitted_on", DAY, "admission", "ngày nhập viện"), ("discharged_on", DAY, "discharge", "ngày xuất viện"), ("planned", TXT, "'yes' when the admission was arranged in advance", "'yes' khi đợt nhập viện đã hẹn trước"), ("died", TXT, "'yes' when the patient died during the stay", "'yes' khi bệnh nhân tử vong trong đợt nằm viện")]}, _rea,
    ["Index stays: discharged from 2026-01-01 to **2026-05-31**, and the patient left alive.", "Readmitted = the same patient has an **unplanned** admission 1 to 30 days after the discharge, in **any** department.", "The readmission counts for the department that **discharged** the patient. `readmission_pct` with 1 decimal."],
    ["Đợt nằm viện gốc: xuất viện từ 2026-01-01 đến **2026-05-31** và bệnh nhân còn sống khi rời viện.", "Tái nhập viện = cùng bệnh nhân có một đợt nhập viện **không hẹn trước** trong vòng 1 đến 30 ngày sau khi xuất viện, ở **bất kỳ** khoa nào.", "Ca tái nhập viện được tính cho khoa đã **cho xuất viện**. `readmission_pct` lấy 1 chữ số."],
    [("department", "department that discharged the patient", "khoa cho xuất viện"), ("discharges", "index stays", "số đợt nằm viện gốc"), ("readmitted", "followed by a readmission", "số đợt có tái nhập viện"), ("readmission_pct", "30-day readmission rate", "tỷ lệ tái nhập viện 30 ngày")],
    _REA,
    [("planned_included", "counts planned follow-up treatment as a failure", "coi điều trị tiếp theo đã hẹn trước là thất bại", R(_REA, (" AND s.planned = 'no'", ""))),
     ("same_department", "only looks for a return to the same department", "chỉ tìm ca quay lại đúng khoa cũ", R(_REA, ("s.patient_id = i.patient_id", "s.patient_id = i.patient_id AND s.department = i.department"))),
     ("too_recent", "includes June discharges, whose 30 days are not over", "tính cả ca xuất viện trong tháng 6, khi chưa đủ 30 ngày", R(_REA, ("DATE '2026-05-31'", "DATE '2026-06-30'")))],
    ["Define the index stays in a first step.", "`EXISTS` answers yes or no, so two returns are not counted twice.", "`discharged_on + 30` is the last day that counts."],
    ["Xác định các đợt nằm viện gốc ở bước đầu.", "`EXISTS` chỉ trả lời có hoặc không, nên hai lần quay lại không bị đếm hai lần.", "`discharged_on + 30` là ngày cuối cùng được tính."],
    "Cardiology has the highest rate. Which facts about its patients do you need before you judge the doctors?", "Khoa Tim mạch có tỷ lệ cao nhất. Bạn cần biết gì về bệnh nhân của khoa trước khi đánh giá bác sĩ?",
    ["healthcare", "readmission", "exists"], "By `department` A→Z.", "Theo `department` A→Z.")


def _inf(rng, t):
    wd, inf = [], []
    k = 0
    for w, hi, rate in (("ICU", (420, 700), 4.2), ("Internal", (280, 560), 1.6), ("Maternity", (15, 60), 0), ("Surgery", (300, 600), 2.4), ("Urology", (40, 100), 6)):
        tot = 0
        for m in (4, 5, 6):
            d = ri(rng, *hi)
            tot += d
            wd.append((date(2026, m, 1), w, d))
        n = max(1 if rate else 0, int(tot * rate / 1000 * (.7 + .6 * f01(rng)) + .5))
        for _ in range(n):
            k += 1
            inf.append((k, w, date(2026, 4, 1) + timedelta(days=ri(rng, 0, 90)), "confirmed"))
        for _ in range(ri(rng, 0, 3)):
            k += 1
            inf.append((k, w, date(2026, 4, 1) + timedelta(days=ri(rng, 0, 90)), "suspected"))
    return {"line_days": mix(rng, wd), "infections": mix(rng, inf)}


_INF = """
    WITH d AS (SELECT ward, SUM(line_days) AS line_days FROM line_days GROUP BY ward),
    i AS (SELECT ward, COUNT(*) AS n FROM infections WHERE status = 'confirmed' GROUP BY ward)
    SELECT d.ward, d.line_days, COALESCE(i.n, 0) AS infections, ROUND(COALESCE(i.n, 0) * 1000.0 / d.line_days, 2) AS rate_per_1000,
           CASE WHEN d.line_days < 500 THEN 'Too few line days' WHEN COALESCE(i.n, 0) * 1000.0 / d.line_days > 2 THEN 'Above target' ELSE 'On target' END AS note
    FROM d LEFT JOIN i ON i.ward = d.ward ORDER BY d.ward;
"""
P51 = P(
    "051", "infections-per-1000-line-days", "Infections per 1,000 Line Days", "Nhiễm khuẩn trên 1.000 ngày đặt catheter", "medium", LAMG,
    "The ICU has the most catheter infections, and also the most patients with a catheter. A fair comparison divides by the days at risk.",
    "ICU có nhiều ca nhiễm khuẩn catheter nhất, và cũng có nhiều bệnh nhân đặt catheter nhất. Muốn so sánh công bằng thì phải chia cho số ngày có nguy cơ.",
    {"line_days": [("month", DAY, "month", "tháng"), ("ward", TXT, "ward", "khoa"), ("line_days", INT, "days on which a patient had a catheter, added over all patients", "tổng số ngày bệnh nhân có đặt catheter")], "infections": [("case_id", INT, "case", "ca"), ("ward", TXT, "ward", "khoa"), ("detected_on", DAY, "day of detection", "ngày phát hiện"), ("status", TXT, "'confirmed' or 'suspected'", "'confirmed' hoặc 'suspected'")]}, _inf,
    ["Use the whole second quarter (three months). Count `confirmed` infections only.", "`rate_per_1000` = infections / line days × 1,000, 2 decimals. A ward without infections has 0.", "`note`: fewer than 500 line days → `Too few line days`; rate (unrounded) above 2 → `Above target`; otherwise `On target`."],
    ["Tính cho cả quý 2 (ba tháng). Chỉ đếm ca `confirmed`.", "`rate_per_1000` = số ca / số ngày đặt catheter × 1.000, 2 chữ số. Khoa không có ca nào thì bằng 0.", "`note`: dưới 500 ngày đặt catheter → `Too few line days`; tỷ lệ (chưa làm tròn) trên 2 → `Above target`; còn lại `On target`."],
    [("ward", "ward", "khoa"), ("line_days", "days at risk", "số ngày có nguy cơ"), ("infections", "confirmed infections", "số ca nhiễm khuẩn đã xác nhận"), ("rate_per_1000", "infections per 1,000 line days", "số ca trên 1.000 ngày đặt catheter"), ("note", "reading aid", "ghi chú đọc số")],
    _INF,
    [("months_multiplied", "joins before adding up, so every infection is counted three times", "nối bảng trước khi cộng nên mỗi ca bị đếm ba lần", """
    SELECT d.ward, SUM(d.line_days) AS line_days, COUNT(i.case_id) AS infections, ROUND(COUNT(i.case_id) * 1000.0 / SUM(d.line_days), 2) AS rate_per_1000,
           CASE WHEN SUM(d.line_days) < 500 THEN 'Too few line days' WHEN COUNT(i.case_id) * 1000.0 / SUM(d.line_days) > 2 THEN 'Above target' ELSE 'On target' END AS note
    FROM line_days d LEFT JOIN infections i ON i.ward = d.ward AND i.status = 'confirmed' GROUP BY d.ward ORDER BY d.ward;
"""),
     ("suspected_included", "adds suspected cases that were never confirmed", "cộng cả ca nghi ngờ chưa được xác nhận", R(_INF, (" WHERE status = 'confirmed'", ""))),
     ("clean_ward_missing", "loses the ward without infections", "làm mất khoa không có ca nhiễm khuẩn nào", R(_INF, ("LEFT JOIN", "JOIN")))],
    ["Add up both tables per ward before you join them.", "Check the small denominators before you judge a rate."],
    ["Cộng cả hai bảng theo khoa trước khi nối.", "Kiểm tra mẫu số nhỏ trước khi kết luận về một tỷ lệ."],
    "Urology has one infection and the highest rate of the hospital. How do you write this in the report?", "Khoa Tiết niệu có một ca mà tỷ lệ cao nhất viện. Bạn viết điều này trong báo cáo thế nào?",
    ["healthcare", "infection-rate", "left-join"], "By `ward` A→Z.", "Theo `ward` A→Z.")


# ================================================================= Healthcare 4: claims
def _den(rng, t):
    rows = []
    for k in range(ri(rng, 80, 115)):
        ins = pick(rng, ["Public fund", "Public fund", "Alpha Care", "Beta Life"])
        p = {"Public fund": .09, "Alpha Care": .2, "Beta Life": .3}[ins]
        x = rng.random()
        s = "pending" if x < .17 else "denied" if x < .17 + p else "paid"
        rows.append((k + 1, ins, ri(rng, 5, 160) * 100, s, pick(rng, ["Missing document", "Wrong code", "Late submission", "Not covered"]) if s == "denied" else None))
    return {"claims": mix(rng, rows)}


_DEN = """
    SELECT insurer, COUNT(*) FILTER (WHERE status <> 'pending') AS decided, COUNT(*) FILTER (WHERE status = 'denied') AS denied,
           ROUND(COUNT(*) FILTER (WHERE status = 'denied') * 100.0 / COUNT(*) FILTER (WHERE status <> 'pending'), 1) AS denial_pct,
           ROUND(COALESCE(SUM(amount) FILTER (WHERE status = 'denied'), 0) * 100.0 / SUM(amount) FILTER (WHERE status <> 'pending'), 1) AS denied_value_pct,
           COALESCE(SUM(amount) FILTER (WHERE status = 'pending'), 0) AS pending_amount
    FROM claims GROUP BY insurer ORDER BY insurer;
"""
P52 = P(
    "052", "claim-denial-rate", "Which Insurer Refuses to Pay?", "Bên bảo hiểm nào hay từ chối thanh toán?", "easy", LAMG,
    "The hospital treats first and sends the bill to the insurer afterwards. Finance wants the denial rate by number of claims and by value.",
    "Bệnh viện điều trị trước rồi mới gửi hồ sơ thanh toán cho bên bảo hiểm. Phòng tài chính cần tỷ lệ từ chối tính theo số hồ sơ và theo giá trị.",
    {"claims": [("claim_id", INT, "claim", "hồ sơ"), ("insurer", TXT, "insurer", "bên bảo hiểm"), ("amount", INT, "amount claimed (thousand VND)", "số tiền đề nghị thanh toán (nghìn VND)"), ("status", TXT, "'paid', 'denied' or 'pending'", "'paid', 'denied' hoặc 'pending'"), ("denial_reason", TXT, "reason, NULL unless denied", "lý do, NULL nếu không bị từ chối")]}, _den,
    ["A claim is decided when it is paid or denied. Pending claims are not in the rates.", "`denial_pct` = denied / decided claims × 100. `denied_value_pct` = denied amount / decided amount × 100. Both with 1 decimal.", "`pending_amount` = amount still waiting for a decision."],
    ["Hồ sơ đã có kết quả là hồ sơ được trả hoặc bị từ chối. Hồ sơ đang chờ không nằm trong các tỷ lệ.", "`denial_pct` = số hồ sơ bị từ chối / số hồ sơ đã có kết quả × 100. `denied_value_pct` = số tiền bị từ chối / số tiền đã có kết quả × 100. Cả hai lấy 1 chữ số.", "`pending_amount` = số tiền còn chờ kết quả."],
    [("insurer", "insurer", "bên bảo hiểm"), ("decided", "claims with a decision", "số hồ sơ đã có kết quả"), ("denied", "denied claims", "số hồ sơ bị từ chối"), ("denial_pct", "denial rate by number", "tỷ lệ từ chối theo số hồ sơ"), ("denied_value_pct", "denial rate by value", "tỷ lệ từ chối theo giá trị"), ("pending_amount", "amount without a decision", "số tiền chưa có kết quả")],
    _DEN,
    [("pending_in_base", "divides by all claims: the rate drops whenever many new claims are sent", "chia cho mọi hồ sơ: cứ gửi nhiều hồ sơ mới là tỷ lệ giảm", R(_DEN, ("* 100.0 / COUNT(*) FILTER (WHERE status <> 'pending')", "* 100.0 / COUNT(*)"))),
     ("pending_as_denied", "treats every unpaid claim as denied", "coi mọi hồ sơ chưa trả là bị từ chối", R(_DEN, ("COUNT(*) FILTER (WHERE status = 'denied') AS denied", "COUNT(*) FILTER (WHERE status <> 'paid') AS denied")))],
    ["Use `FILTER` with the same condition above and below the line.", "By number and by value can tell different stories."],
    ["Dùng `FILTER` với cùng phạm vi cho tử số và mẫu số.", "Tính theo số hồ sơ và theo giá trị có thể cho hai câu chuyện khác nhau."],
    "One insurer denies 10% of the claims but 35% of the value. What kind of claim does it refuse?", "Một bên từ chối 10% số hồ sơ nhưng 35% giá trị. Họ đang từ chối loại hồ sơ nào?",
    ["healthcare", "claims", "filter"], "By `insurer` A→Z.", "Theo `insurer` A→Z.")


def _ar(rng, t):
    inv, pay = [], []
    k = 0
    for i in range(1, ri(rng, 40, 55)):
        d = END - timedelta(days=ri(rng, 1, 170))
        a = ri(rng, 10, 200) * 100
        inv.append((i, pick(rng, ["Public fund", "Private insurer", "Patient"]), d, a))
        x = rng.random()
        parts = [] if x < .4 else [a] if x < .62 else [a // 2] if x < .82 else [a // 4, a // 4]
        for p in parts:
            k += 1
            pay.append((k, i, min(END, d + timedelta(days=ri(rng, 5, 60))), p))
    return {"invoices": mix(rng, inv), "payments": mix(rng, pay)}


_AR = """
    WITH p AS (SELECT invoice_id, SUM(amount) AS paid FROM payments GROUP BY invoice_id),
    o AS (
        SELECT i.payer, DATE '2026-06-30' - i.sent_on AS age, i.amount - COALESCE(p.paid, 0) AS open_amount
        FROM invoices i LEFT JOIN p ON p.invoice_id = i.invoice_id
    )
    SELECT payer, SUM(open_amount) AS open_amount, COALESCE(SUM(open_amount) FILTER (WHERE age <= 30), 0) AS days_0_30, COALESCE(SUM(open_amount) FILTER (WHERE age BETWEEN 31 AND 60), 0) AS days_31_60,
           COALESCE(SUM(open_amount) FILTER (WHERE age BETWEEN 61 AND 90), 0) AS days_61_90, COALESCE(SUM(open_amount) FILTER (WHERE age > 90), 0) AS days_over_90,
           ROUND(COALESCE(SUM(open_amount) FILTER (WHERE age > 90), 0) * 100.0 / SUM(open_amount), 1) AS over_90_pct
    FROM o WHERE open_amount > 0 GROUP BY payer ORDER BY payer;
"""
P53 = P(
    "053", "receivables-ageing", "How Old Is the Unpaid Money?", "Khoản phải thu đã bao nhiêu ngày?", "medium", LAMG,
    "The hospital earned the money months ago and still waits for part of it. An ageing report shows which payer is slow. Some invoices are paid in several parts.",
    "Bệnh viện đã cung cấp dịch vụ từ nhiều tháng trước mà vẫn chưa thu đủ tiền. Báo cáo tuổi nợ cho biết bên nào trả chậm. Có hóa đơn được trả thành nhiều lần.",
    {"invoices": [("invoice_id", INT, "invoice", "hóa đơn"), ("payer", TXT, "who has to pay", "bên phải trả"), ("sent_on", DAY, "day the invoice was sent", "ngày gửi hóa đơn"), ("amount", INT, "invoice amount (thousand VND)", "giá trị hóa đơn (nghìn VND)")], "payments": [("payment_id", INT, "payment", "lần thanh toán"), ("invoice_id", INT, "invoice", "hóa đơn"), ("paid_on", DAY, "day of the payment", "ngày trả"), ("amount", INT, "amount paid (thousand VND)", "số tiền trả (nghìn VND)")]}, _ar,
    ["As of 2026-06-30. Open amount = invoice amount − all payments. Ignore invoices that are fully paid.", "Age = days since the invoice was sent. Buckets: 0–30, 31–60, 61–90 and over 90 days, 0 when empty.", "`over_90_pct` = open amount over 90 days / total open amount × 100, 1 decimal."],
    ["Tính đến 2026-06-30. Số tiền còn nợ = giá trị hóa đơn − tổng các lần đã trả. Bỏ qua hóa đơn đã trả đủ.", "Tuổi nợ = số ngày kể từ ngày gửi hóa đơn. Các nhóm: 0–30, 31–60, 61–90 và trên 90 ngày, ghi 0 khi trống.", "`over_90_pct` = số tiền nợ trên 90 ngày / tổng số tiền còn nợ × 100, 1 chữ số."],
    [("payer", "payer", "bên phải trả"), ("open_amount", "open amount", "số tiền còn nợ"), ("days_0_30", "up to 30 days", "đến 30 ngày"), ("days_31_60", "31 to 60 days", "31 đến 60 ngày"), ("days_61_90", "61 to 90 days", "61 đến 90 ngày"), ("days_over_90", "over 90 days", "trên 90 ngày"), ("over_90_pct", "share over 90 days", "tỷ trọng trên 90 ngày")],
    _AR,
    [("invoice_repeated", "joins the payments without adding them up: an invoice paid in two parts is counted twice", "nối thẳng các lần trả mà không cộng trước: hóa đơn trả hai lần bị tính hai lần", R(_AR, ("SELECT invoice_id, SUM(amount) AS paid FROM payments GROUP BY invoice_id", "SELECT invoice_id, amount AS paid FROM payments"))),
     ("unpaid_only", "forgets partly paid invoices", "bỏ quên hóa đơn mới trả một phần", R(_AR, ("WHERE open_amount > 0", "WHERE open_amount > 0 AND open_amount NOT IN (SELECT i.amount - p.paid FROM invoices i JOIN p ON p.invoice_id = i.invoice_id)")))],
    ["Add up the payments per invoice first.", "`LEFT JOIN` keeps invoices without any payment.", "Subtracting two dates gives the age in days."],
    ["Cộng các lần thanh toán theo hóa đơn trước.", "`LEFT JOIN` giữ lại hóa đơn chưa trả lần nào.", "Trừ hai ngày cho nhau sẽ ra tuổi nợ."],
    "The public fund always pays, but after 100 days. How does this affect the hospital although nothing is lost?", "Quỹ công luôn trả đủ nhưng sau 100 ngày. Điều đó ảnh hưởng gì đến bệnh viện dù không mất đồng nào?",
    ["healthcare", "receivables", "ageing"], "By `payer` A→Z.", "Theo `payer` A→Z.")

SQL_PROBLEMS_4 = {
    "sas-subscription-revenue": [P38, P39], "sas-activation-usage": [P40, P41], "sas-retention-churn": [P42, P43], "sas-growth-economics": [P44, P45],
    "hlc-patient-access": [P46, P47], "hlc-beds-capacity": [P49, P48], "hlc-quality-safety": [P51, P50], "hlc-claims-revenue": [P52, P53],
}
