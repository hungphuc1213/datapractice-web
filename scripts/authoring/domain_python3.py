# scripts/authoring/domain_python3.py
"""Marketing (mkt), HR (hrm) and Manufacturing (mfg) courses: pandas problems python-020 … python-043. Companies and data are invented."""

from __future__ import annotations

import pandas as pd

from domain_python import P, T
from domain_python2 import DF, day
from domain_sql3 import KOVA, MIRA, ORION, R
from kpi_problems import pick, ri

INT, TXT, DAY, TS, NUM = "INTEGER", "TEXT", "DATE", "TIMESTAMP", "NUMERIC(10,4)"


def f01(rng):
    return float(rng.random())


def mix(rng, rows):
    return [rows[int(i)] for i in rng.permutation(len(rows))]


# ================================================================= Marketing
def m20(rng, t):
    rows = []
    for n, mg, r in (("Video", 30, 2.2), ("Search", 30, 4.6), ("Influencer", 45, 2.6), ("Outlet ads", 12, 5.5), ("Newsletter", 40, 9)):
        s = ri(rng, 20, 90) * 10**6
        rows.append((n, s, int(s * r * (.85 + .3 * f01(rng))), mg))
    return {"campaigns": DF(mix(rng, rows), "campaign", "spend", "revenue", "margin_pct")}


_20 = """
    def solve(campaigns):
        d = campaigns.copy()
        d["roas"] = (d["revenue"] / d["spend"]).round(2)
        d["break_even_roas"] = (100 / d["margin_pct"]).round(2)
        d["profit"] = (d["revenue"] * d["margin_pct"] / 100 - d["spend"]).round(0)
        d["decision"] = np.where(d["profit"] > 0, "Scale", "Fix or stop")
        return d.sort_values("profit", ascending=False)[["campaign", "roas", "break_even_roas", "profit", "decision"]]
"""
P20 = P("python-020-break-even-roas", "mkt-channels-funnel", "ROAS Is Not Profit", "ROAS không phải lợi nhuận", "easy", ["roas", "margin"], MIRA,
    "The outlet ads have a ROAS above 5 and the team wants to double them. The products in the outlet have a margin of 12%.", "Quảng cáo hàng outlet có ROAS trên 5 và team muốn tăng gấp đôi. Sản phẩm outlet chỉ có biên lãi 12%.",
    [T("campaigns", ("campaign", TXT, "Campaign", "Chiến dịch"), ("spend", INT, "Advertising cost (VND)", "Chi phí quảng cáo (VND)"), ("revenue", INT, "Revenue (VND)", "Doanh thu (VND)"), ("margin_pct", INT, "Margin of the products before advertising, in %", "Biên lãi sản phẩm trước quảng cáo, theo %"))], m20,
    ["`roas` = revenue / spend and `break_even_roas` = 100 / `margin_pct`, 2 decimals.", "`profit` = revenue × margin − spend, 0 decimals.", "`decision` = `Scale` when the profit is above 0, otherwise `Fix or stop`."],
    ["`roas` = doanh thu / chi phí và `break_even_roas` = 100 / `margin_pct`, 2 chữ số.", "`profit` = doanh thu × biên lãi − chi phí, 0 chữ số.", "`decision` = `Scale` khi lợi nhuận trên 0, ngược lại `Fix or stop`."],
    [("campaign", "Campaign", "Chiến dịch"), ("roas", "Return on ad spend", "Doanh thu trên chi phí quảng cáo"), ("break_even_roas", "ROAS needed", "ROAS cần có để hòa vốn"), ("profit", "Profit after ads", "Lợi nhuận sau quảng cáo"), ("decision", "Scale or Fix or stop", "Scale hoặc Fix or stop")],
    "`profit` descending", "`profit` giảm dần", _20,
    [("revenue_minus_spend", "Subtracts the spend from the revenue and forgets the cost of the products", "Lấy doanh thu trừ chi phí quảng cáo, quên giá vốn", R(_20, ('d["revenue"] * d["margin_pct"] / 100 - d["spend"]', 'd["revenue"] - d["spend"]'))),
     ("same_target", "Uses a ROAS of 3 for every product, whatever its margin", "Dùng mốc ROAS bằng 3 cho mọi sản phẩm, bất kể biên lãi", R(_20, ('d["profit"] > 0', 'd["roas"] >= 3')))],
    ["Turn the margin into money first.", "`np.where` writes the decision."], ["Đổi biên lãi thành tiền trước.", "`np.where` ghi quyết định."])


def m21(rng, t):
    rows = []
    for d, a, b, ca, cb in (("Mobile", 30, 75, 1.5, 1.45), ("Desktop", 50, 30, 4.2, 4.3), ("Tablet", 10, 8, 2.5, 2.4)):
        for p, n, c in (("before", a, ca), ("after", b, cb)):
            v = int(n * 1000 * (.85 + .3 * f01(rng)))
            rows.append((p, d, v, int(v * c / 100 * (.92 + .16 * f01(rng)))))
    return {"visits": DF(mix(rng, rows), "period", "device", "visits", "orders")}


_21 = """
    def solve(visits):
        p = visits.pivot(index="device", columns="period", values=["visits", "orders"])
        v0, v1 = p["visits"]["before"], p["visits"]["after"]
        c0, c1 = p["orders"]["before"] / v0, p["orders"]["after"] / v1
        s0, s1 = v0 / v0.sum(), v1 / v1.sum()
        total0 = (s0 * c0).sum()
        out = pd.DataFrame({"cvr_before_pct": c0 * 100, "cvr_after_pct": c1 * 100, "mix_effect": (s1 - s0) * (c0 - total0) * 100, "rate_effect": s1 * (c1 - c0) * 100})
        return out.astype(float).round(3).reset_index().sort_values("device")
"""
P21 = P("python-021-mix-or-rate", "mkt-channels-funnel", "Did the Conversion Fall, or Did the Mix Change?", "Conversion giảm, hay cơ cấu khách thay đổi?", "hard", ["mix-effect", "decomposition"], MIRA,
    "The conversion of the shop fell. The web team suspects a bug. The marketing team has just bought a lot of mobile traffic. Split the change between the two explanations.", "Conversion của shop giảm. Team web nghi có bug. Team marketing vừa mua rất nhiều traffic mobile. Hãy chia mức thay đổi cho hai cách giải thích.",
    [T("visits", ("period", TXT, "`before` or `after`", "`before` hoặc `after`"), ("device", TXT, "Device", "Thiết bị"), ("visits", INT, "Visits", "Lượt ghé thăm"), ("orders", INT, "Orders", "Số đơn"))], m21,
    ["Share = visits of the device / visits of all devices in the same period. CVR = orders / visits.", "`mix_effect` = (share after − share before) × (CVR before − **total** CVR before).", "`rate_effect` = share **after** × (CVR after − CVR before).", "All values in percentage points, 3 decimals. Summed over the devices, both effects give the change of the total CVR."],
    ["Tỷ trọng = lượt ghé của thiết bị / lượt ghé của mọi thiết bị trong cùng kỳ. CVR = số đơn / lượt ghé.", "`mix_effect` = (tỷ trọng sau − tỷ trọng trước) × (CVR trước − CVR **tổng** trước).", "`rate_effect` = tỷ trọng **sau** × (CVR sau − CVR trước).", "Mọi giá trị tính theo điểm phần trăm, 3 chữ số. Cộng qua các thiết bị, hai phần bằng đúng thay đổi của CVR tổng."],
    [("device", "Device", "Thiết bị"), ("cvr_before_pct", "Conversion before", "Conversion trước"), ("cvr_after_pct", "Conversion after", "Conversion sau"), ("mix_effect", "Change caused by the mix", "Phần do cơ cấu"), ("rate_effect", "Change caused by the rate", "Phần do tỷ lệ")],
    "`device` A → Z", "`device` A → Z", _21,
    [("rate_at_old_share", "Weights the rate change with the old share, so the parts do not add up", "Nhân thay đổi tỷ lệ với tỷ trọng cũ nên hai phần không cộng lại đủ", R(_21, ("s1 * (c1 - c0)", "s0 * (c1 - c0)"))),
     ("no_reference", "Multiplies the mix with the plain CVR: every growing device looks like a gain", "Nhân cơ cấu với CVR thường: thiết bị nào tăng cũng trông như có lợi", R(_21, ("(c0 - total0)", "c0")))],
    ["Pivot to one row per device.", "Compare each device with the total rate before.", "Check that both columns together equal the total change."], ["Pivot về mỗi thiết bị một dòng.", "So từng thiết bị với tỷ lệ tổng ở kỳ trước.", "Kiểm tra hai cột cộng lại bằng thay đổi của tổng."])


def m22(rng, t):
    o, tp = [], []
    for i in range(1, ri(rng, 16, 24)):
        o.append((i, ri(rng, 10, 90) * 12000))
        n = pick(rng, [1, 2, 3, 3, 4, 5])
        at = pd.Timestamp("2026-06-01 09:00") + pd.Timedelta(hours=ri(rng, 0, 500))
        for k in range(n):
            at += pd.Timedelta(minutes=ri(rng, 30, 3000))
            tp.append((i, pick(rng, ["Video", "Social"]) if k == 0 else pick(rng, ["Search", "E-mail", "Social", "Video"]), at))
    return {"orders": DF(mix(rng, o), "order_id", "amount"), "touches": DF(mix(rng, tp), "order_id", "channel", "touched_at")}


_22 = """
    def solve(orders, touches):
        t = touches.sort_values(["order_id", "touched_at"]).merge(orders, on="order_id")
        g = t.groupby("order_id")["channel"]
        n, k = g.transform("size"), g.cumcount()
        w = np.where(n == 1, 1.0, np.where(n == 2, 0.5, np.where((k == 0) | (k == n - 1), 0.4, 0.2 / (n - 2).clip(lower=1))))
        t["revenue"] = t["amount"] * w
        out = t.groupby("channel", as_index=False).agg(touches=("revenue", "size"), revenue=("revenue", "sum"))
        out["share_pct"] = (out["revenue"] / out["revenue"].sum() * 100).round(2)
        out["revenue"] = out["revenue"].round(0)
        return out.sort_values("channel")
"""
P22 = P("python-022-position-based-attribution", "mkt-attribution", "Position-Based Attribution (40/20/40)", "Attribution theo vị trí (40/20/40)", "hard", ["attribution", "groupby-transform"], MIRA,
    "Last click ignores the start of a journey, linear overrates the middle. The team agrees on a compromise: 40% for the first contact, 40% for the last, 20% for everything between.", "Last click bỏ qua phần đầu hành trình, linear đánh giá quá cao phần giữa. Team thống nhất một cách dung hòa: 40% cho lần tiếp xúc đầu, 40% cho lần cuối, 20% cho mọi thứ ở giữa.",
    [T("orders", ("order_id", INT, "Order", "Đơn hàng"), ("amount", INT, "Order value (VND)", "Giá trị đơn (VND)")), T("touches", ("order_id", INT, "Order it belongs to (already matched)", "Đơn tương ứng (đã ghép sẵn)"), ("channel", TXT, "Channel", "Kênh"), ("touched_at", TS, "Time (rows are not sorted)", "Thời điểm (dòng chưa sắp xếp)"))], m22,
    ["3 contacts or more: first 40%, last 40%, the other 20% shared equally between the middle ones.", "2 contacts: 50% each. 1 contact: 100%.", "`revenue` with 0 decimals; `share_pct` = share of the total revenue, 2 decimals, from the unrounded values."],
    ["Từ 3 lần tiếp xúc: lần đầu 40%, lần cuối 40%, 20% còn lại chia đều cho các lần ở giữa.", "2 lần: mỗi lần 50%. 1 lần: 100%.", "`revenue` 0 chữ số; `share_pct` = tỷ trọng trong tổng doanh thu, 2 chữ số, tính từ giá trị chưa làm tròn."],
    [("channel", "Channel", "Kênh"), ("touches", "Contacts", "Số lần tiếp xúc"), ("revenue", "Revenue credited", "Doanh thu được ghi"), ("share_pct", "Share of revenue", "Tỷ trọng doanh thu")],
    "`channel` A → Z", "`channel` A → Z", _22,
    [("not_sorted", "Forgets to sort by time: first and last contact are random", "Quên sắp xếp theo thời gian: lần đầu và lần cuối là ngẫu nhiên", R(_22, ('touches.sort_values(["order_id", "touched_at"])', "touches"))),
     ("two_touches_lose_20", "Gives 40% + 40% to journeys with two contacts: 20% of the sale is lost", "Cho hành trình hai lần tiếp xúc 40% + 40%: mất 20% giá trị đơn", R(_22, ("n == 2, 0.5", "n == 2, 0.4"))),
     ("middle_gets_20_each", "Gives 20% to every middle contact: long journeys exceed 100%", "Cho mỗi lần ở giữa 20%: hành trình dài vượt 100%", R(_22, ("0.2 / (n - 2).clip(lower=1)", "0.2")))],
    ["Sort, then number the contacts with `cumcount` and count them with `transform(\"size\")`.", "Handle 1 and 2 contacts separately.", "Check: the revenue column adds up to the orders."], ["Sắp xếp, đánh số bằng `cumcount` và đếm bằng `transform(\"size\")`.", "Xử lý riêng trường hợp 1 và 2 lần.", "Kiểm tra: cột doanh thu cộng lại bằng tổng đơn hàng."])


def m23(rng, t):
    o, tp = [], []
    for i in range(1, ri(rng, 40, 60)):
        at = pd.Timestamp("2026-06-01") + pd.Timedelta(hours=ri(rng, 800, 1500))
        o.append((i, at))
        for _ in range(ri(rng, 0, 3)):
            c = pick(rng, ["Video", "Search", "E-mail"])
            h = ri(rng, 200, 700) if c == "Video" else ri(rng, 2, 220)
            tp.append((i, c, at - pd.Timedelta(hours=h, minutes=ri(rng, 1, 59))))
    return {"orders": DF(o, "customer_id", "ordered_at"), "touches": DF(mix(rng, tp), "customer_id", "channel", "touched_at")}


_23 = """
    def solve(orders, touches):
        m = orders.merge(touches, on="customer_id", how="left")
        age = m["ordered_at"] - m["touched_at"]
        res = {}
        for name, days in (("orders_7d", 7), ("orders_30d", 30)):
            last = m[age <= pd.Timedelta(days=days)].sort_values("touched_at").drop_duplicates("customer_id", keep="last")
            ch = orders["customer_id"].map(last.set_index("customer_id")["channel"]).fillna("Direct")
            res[name] = ch.value_counts()
        out = pd.DataFrame(res).fillna(0).astype(int).rename_axis("channel").reset_index()
        out["change"] = out["orders_30d"] - out["orders_7d"]
        return out.sort_values("channel")
"""
P23 = P("python-023-lookback-window", "mkt-attribution", "How Much Does the Window Decide?", "Lookback window quyết định bao nhiêu?", "medium", ["attribution", "lookback-window"], MIRA,
    "One tool uses a window of 7 days, another one 30 days. Before the teams argue about channels, show how the last-click result changes with the window alone.", "Một công cụ dùng window 7 ngày, công cụ khác 30 ngày. Trước khi các team tranh cãi về kênh, hãy cho thấy kết quả last click thay đổi thế nào chỉ vì window.",
    [T("orders", ("customer_id", INT, "Customer (one order each)", "Khách hàng (mỗi khách một đơn)"), ("ordered_at", TS, "Time of the order", "Thời điểm đặt")), T("touches", ("customer_id", INT, "Customer", "Khách hàng"), ("channel", TXT, "Channel", "Kênh"), ("touched_at", TS, "Contact, always before the order", "Lần tiếp xúc, luôn trước khi đặt"))], m23,
    ["For each window (7 and 30 days), an order belongs to the channel of its **last** contact that is at most that many days old.", "Orders without a contact in the window belong to `Direct`.", "Both columns add up to the number of orders. `change` = `orders_30d` − `orders_7d`."],
    ["Với mỗi window (7 và 30 ngày), đơn thuộc về kênh của lần tiếp xúc **cuối cùng** không quá số ngày đó.", "Đơn không có tiếp xúc trong window thuộc `Direct`.", "Hai cột đều cộng lại bằng số đơn. `change` = `orders_30d` − `orders_7d`."],
    [("channel", "Channel or Direct", "Kênh hoặc Direct"), ("orders_7d", "Orders with 7 days", "Số đơn với 7 ngày"), ("orders_30d", "Orders with 30 days", "Số đơn với 30 ngày"), ("change", "Difference", "Chênh lệch")],
    "`channel` A → Z", "`channel` A → Z", _23,
    [("no_direct", "Loses the orders without a contact", "Làm mất đơn không có tiếp xúc", R(_23, ('.fillna("Direct")', ""))),
     ("first_contact", "Takes the first contact in the window instead of the last", "Lấy lần tiếp xúc đầu trong window thay vì lần cuối", R(_23, ('keep="last"', 'keep="first"'))),
     ("all_contacts", "Counts every contact, so an order is counted several times", "Đếm mọi lần tiếp xúc nên một đơn bị tính nhiều lần", R(_23, ('.sort_values("touched_at").drop_duplicates("customer_id", keep="last")', ""), ('orders["customer_id"].map(last.set_index("customer_id")["channel"]).fillna("Direct")', 'pd.concat([last["channel"], pd.Series(["Direct"] * int((~orders["customer_id"].isin(last["customer_id"])).sum()), dtype=object)])')))],
    ["Filter by age first, then keep the last contact per customer.", "`map` returns NaN for customers without a contact.", "Search and e-mail happen late, video early: watch who gains."], ["Lọc theo tuổi trước, rồi giữ lần tiếp xúc cuối của mỗi khách.", "`map` trả về NaN cho khách không có tiếp xúc.", "Search và e-mail đến muộn, video đến sớm: xem kênh nào được lợi."])


def m24(rng, t):
    rows = []
    for e, n, p, d in (("Free gift", 9000, .04, .012), ("New photo", 5000, .06, .001), ("Red button", 3000, .05, .006), ("Long form", 8000, .07, -.014)):
        for v, q in (("A", p), ("B", p + d)):
            k = ri(rng, n - 60, n + 60)
            rows.append((e, v, k, int(k * q * (.97 + .06 * f01(rng)))))
    return {"results": DF(mix(rng, rows), "experiment", "variant", "visitors", "buyers")}


_24 = """
    def solve(results):
        p = results.pivot(index="experiment", columns="variant", values=["visitors", "buyers"])
        na, nb = p["visitors"]["A"], p["visitors"]["B"]
        ra, rb = p["buyers"]["A"] / na, p["buyers"]["B"] / nb
        se = np.sqrt(ra * (1 - ra) / na + rb * (1 - rb) / nb)
        d = rb - ra
        out = pd.DataFrame({"diff_points": d * 100, "low": (d - 1.96 * se) * 100, "high": (d + 1.96 * se) * 100})
        out["verdict"] = np.select([out["low"] > 0, out["high"] < 0], ["B better", "B worse"], "Not proven")
        return out.round(2).reset_index().sort_values("experiment")
"""
P24 = P("python-024-ab-confidence-interval", "mkt-experiments", "Report the Interval, Not Only the Winner", "Báo cáo khoảng tin cậy, đừng chỉ báo người thắng", "medium", ["ab-test", "confidence-interval"], MIRA,
    "Four experiments are finished. The product managers want to know who won. Tell them also how sure you are.", "Bốn thử nghiệm đã kết thúc. Các product manager muốn biết bên nào thắng. Hãy cho họ biết cả mức độ chắc chắn.",
    [T("results", ("experiment", TXT, "Experiment", "Thử nghiệm"), ("variant", TXT, "`A` or `B`", "`A` hoặc `B`"), ("visitors", INT, "Visitors", "Số khách"), ("buyers", INT, "Visitors who bought", "Số khách có mua"))], m24,
    ["`diff_points` = (rate B − rate A) in percentage points.", "Standard error = √(pA(1 − pA)/nA + pB(1 − pB)/nB). `low` and `high` = difference ∓ 1.96 × standard error, in points.", "`verdict`: `B better` when `low` > 0, `B worse` when `high` < 0, otherwise `Not proven`. Decide before rounding; round to 2 decimals."],
    ["`diff_points` = (tỷ lệ B − tỷ lệ A) theo điểm phần trăm.", "Sai số chuẩn = √(pA(1 − pA)/nA + pB(1 − pB)/nB). `low` và `high` = chênh lệch ∓ 1,96 × sai số chuẩn, theo điểm phần trăm.", "`verdict`: `B better` khi `low` > 0, `B worse` khi `high` < 0, còn lại `Not proven`. Kết luận trước khi làm tròn; làm tròn 2 chữ số."],
    [("experiment", "Experiment", "Thử nghiệm"), ("diff_points", "Difference", "Chênh lệch"), ("low", "Lower end", "Đầu dưới"), ("high", "Upper end", "Đầu trên"), ("verdict", "B better, B worse or Not proven", "B better, B worse hoặc Not proven")],
    "`experiment` A → Z", "`experiment` A → Z", _24,
    [("sign_only", "Names a winner from the sign of the difference", "Tuyên bố người thắng chỉ dựa vào dấu của chênh lệch", R(_24, ('[out["low"] > 0, out["high"] < 0]', '[out["diff_points"] > 0, out["diff_points"] < 0]'))),
     ("one_standard_error", "Uses one standard error: only 68% confidence", "Chỉ dùng một sai số chuẩn: độ tin cậy 68%", R(_24, ("1.96 * se", "se")))],
    ["Pivot to one row per experiment.", "An interval that contains 0 proves nothing in either direction."], ["Pivot về mỗi thử nghiệm một dòng.", "Khoảng chứa số 0 thì chưa chứng minh được gì theo cả hai chiều."])


def m25(rng, t):
    return {"plans": DF([(n, b, e, ri(rng, 4, 60) * 100) for n, b, e in (("Checkout text", ri(rng, 20, 40) / 10, .5), ("Free gift", ri(rng, 30, 60) / 10, 1.0), ("Homepage banner", ri(rng, 10, 20) / 10, .2), ("Product video", ri(rng, 40, 80) / 10, 1.5))], "experiment", "base_rate_pct", "min_effect_points", "visitors_per_day")}


_25 = """
    def solve(plans):
        d = plans.copy()
        p, e = d["base_rate_pct"] / 100, d["min_effect_points"] / 100
        n = np.ceil((16 * p * (1 - p) / e**2).round(6))
        d["visitors_per_group"] = n.astype(int)
        d["days_needed"] = np.maximum(np.ceil(2 * n / d["visitors_per_day"]), 14).astype(int)
        d["feasible"] = np.where(d["days_needed"] <= 42, "yes", "no")
        return d.sort_values("experiment")[["experiment", "visitors_per_group", "days_needed", "feasible"]]
"""
P25 = P("python-025-sample-size-planner", "mkt-experiments", "Plan the Test Before You Start It", "Lên kế hoạch thử nghiệm trước khi chạy", "easy", ["ab-test", "sample-size"], MIRA,
    "Four ideas are waiting. For some of them the shop simply has too few visitors. Find out before the work begins.", "Bốn ý tưởng đang chờ. Với vài ý tưởng, shop đơn giản là không đủ khách. Hãy tìm ra điều đó trước khi bắt tay làm.",
    [T("plans", ("experiment", TXT, "Experiment", "Thử nghiệm"), ("base_rate_pct", NUM, "Conversion today, in %", "Conversion hiện tại, theo %"), ("min_effect_points", NUM, "Smallest effect worth finding, in percentage points", "Tác động nhỏ nhất đáng phát hiện, theo điểm phần trăm"), ("visitors_per_day", INT, "Visitors per day, both groups together", "Số khách mỗi ngày, cả hai nhóm"))], m25,
    ["`visitors_per_group` = 16 × p × (1 − p) / effect², with p and the effect as **fractions** (3% = 0.03), rounded **up**.", "`days_needed` = days until **both** groups are full, rounded up, and **at least 14** (two complete weeks).", "`feasible` = `yes` when at most 42 days are needed."],
    ["`visitors_per_group` = 16 × p × (1 − p) / tác động², với p và tác động ở dạng **số thập phân** (3% = 0,03), làm tròn **lên**.", "`days_needed` = số ngày để **cả hai** nhóm đủ người, làm tròn lên, và **ít nhất 14** (đủ hai tuần).", "`feasible` = `yes` khi cần tối đa 42 ngày."],
    [("experiment", "Experiment", "Thử nghiệm"), ("visitors_per_group", "Visitors per group", "Số khách mỗi nhóm"), ("days_needed", "Duration in days", "Thời lượng tính bằng ngày"), ("feasible", "yes or no", "yes hoặc no")],
    "`experiment` A → Z", "`experiment` A → Z", _25,
    [("one_group", "Fills only one of the two groups", "Chỉ tính đủ người cho một trong hai nhóm", R(_25, ("2 * n /", "n /"))),
     ("no_minimum", "Allows tests of a few days, which miss the weekend", "Cho phép thử nghiệm vài ngày, bỏ lỡ cuối tuần", R(_25, ('np.maximum(np.ceil(2 * n / d["visitors_per_day"]), 14)', 'np.ceil(2 * n / d["visitors_per_day"])')))],
    ["Convert percent to fractions first.", "`np.ceil` rounds up, `np.maximum` sets the minimum."], ["Đổi phần trăm sang số thập phân trước.", "`np.ceil` làm tròn lên, `np.maximum` đặt mức tối thiểu."])


def m26(rng, t):
    rows = []
    for c in range(1, ri(rng, 26, 40)):
        n = ri(rng, 1, 9)
        rows += [(c, day("2026-06-30", -ri(rng, 0, 300)), ri(rng, 10, 90) * 10000) for _ in range(n)]
    return {"orders": DF(mix(rng, rows), "customer_id", "order_date", "amount")}


_26 = """
    def solve(orders):
        end = pd.Timestamp("2026-06-30")
        c = orders.groupby("customer_id").agg(last=("order_date", "max"), frequency=("amount", "size"), monetary=("amount", "sum")).reset_index()
        c["recency_days"] = (end - c["last"]).dt.days
        def score(s):
            return np.ceil(s.rank(method="first") / len(s) * 5).astype(int)
        c = c.sort_values("customer_id")
        c["r"] = 6 - score(c["recency_days"])
        c["f"] = score(c["frequency"])
        c["m"] = score(c["monetary"])
        c["rfm"] = c["r"].astype(str) + c["f"].astype(str) + c["m"].astype(str)
        return c[["customer_id", "recency_days", "frequency", "monetary", "rfm"]]
"""
P26 = P("python-026-rfm-scores", "mkt-retention-crm", "RFM Scores from 1 to 5", "Điểm RFM từ 1 đến 5", "medium", ["rfm", "rank"], MIRA,
    "The CRM tool expects a three-digit code per customer. 555 is the best customer of the shop, 111 is almost lost.", "Công cụ CRM cần một mã ba chữ số cho mỗi khách. 555 là khách tốt nhất của shop, 111 là khách gần như đã mất.",
    [T("orders", ("customer_id", INT, "Customer", "Khách hàng"), ("order_date", DAY, "Order date, up to 2026-06-30", "Ngày đặt, đến 2026-06-30"), ("amount", INT, "Order value (VND)", "Giá trị đơn (VND)"))], m26,
    ["`recency_days` = days from the last order to 2026-06-30.", "For each value: rank the customers ascending, ties in the order of `customer_id` (`method=\"first\"`). Score = rank / number of customers × 5, rounded up.", "Frequency and monetary: high value = 5. Recency is **reversed**: few days = 5 (6 − score).", "`rfm` = the three digits as text."],
    ["`recency_days` = số ngày từ đơn cuối đến 2026-06-30.", "Với mỗi giá trị: xếp hạng khách tăng dần, bằng nhau thì theo thứ tự `customer_id` (`method=\"first\"`). Điểm = hạng / số khách × 5, làm tròn lên.", "Frequency và monetary: giá trị cao = 5. Recency **đảo ngược**: ít ngày = 5 (6 − điểm).", "`rfm` = ba chữ số ghép lại dạng văn bản."],
    [("customer_id", "Customer", "Khách hàng"), ("recency_days", "Days since the last order", "Số ngày từ đơn cuối"), ("frequency", "Orders", "Số đơn"), ("monetary", "Total amount", "Tổng giá trị"), ("rfm", "Three digits", "Ba chữ số")],
    "`customer_id`", "`customer_id`", _26,
    [("recency_not_reversed", "Gives 5 to the customers who have been silent the longest", "Cho 5 điểm khách im lặng lâu nhất", R(_26, ("6 - score(", "score("))),
     ("average_rank", "Uses average ranks: many customers with equal frequency get the same score and groups become uneven", "Dùng hạng trung bình: nhiều khách bằng nhau nhận cùng điểm, các nhóm không đều", R(_26, ('method="first"', 'method="average"')))],
    ["One row per customer, sorted by `customer_id`.", "Write a small function and use it three times."], ["Mỗi khách một dòng, sắp theo `customer_id`.", "Viết một hàm nhỏ và dùng ba lần."])


def m27(rng, t):
    c, o = [], []
    for k, (ch, cac, rep) in enumerate((("Ads", 160000, .35), ("Friends", 40000, .6), ("Marketplace", 90000, .25))):
        n = ri(rng, 14, 22)
        c.append((ch, cac * n))
        for i in range(n):
            cid = (k + 1) * 100 + i
            m = 1
            o.append((cid, ch, m, ri(rng, 4, 12) * 10000))
            for m in range(2, 13):
                if rng.random() < rep * .6:
                    o.append((cid, ch, m, ri(rng, 4, 12) * 10000))
    return {"channel_cost": DF(c, "channel", "acquisition_cost"), "orders": DF(mix(rng, o), "customer_id", "channel", "month_no", "contribution")}


_27 = """
    def solve(channel_cost, orders):
        g = orders.groupby("channel")
        out = channel_cost.copy().set_index("channel")
        n = g["customer_id"].nunique()
        out["customers"] = n
        out["cac"] = (out["acquisition_cost"] / n).round(0)
        out["ltv_12m"] = (g["contribution"].sum() / n).round(0)
        out["ltv_to_cac"] = (g["contribution"].sum() / out["acquisition_cost"]).round(2)
        first = orders[orders["month_no"] <= 1].groupby("channel")["contribution"].sum()
        out["paid_by_first_order"] = np.where(first.reindex(out.index) >= out["acquisition_cost"], "yes", "no")
        return out.reset_index().sort_values("channel")[["channel", "customers", "cac", "ltv_12m", "ltv_to_cac", "paid_by_first_order"]]
"""
P27 = P("python-027-ltv-to-cac", "mkt-retention-crm", "LTV to CAC by Channel", "LTV trên CAC theo kênh", "medium", ["ltv", "cac"], MIRA,
    "The cheapest customer is not always the best one. Compare what a customer costs with the contribution of the first twelve months.", "Khách rẻ nhất chưa chắc là khách tốt nhất. Hãy so chi phí có được một khách với lãi đóng góp của mười hai tháng đầu.",
    [T("channel_cost", ("channel", TXT, "Channel", "Kênh"), ("acquisition_cost", INT, "Cost of winning all its customers (VND)", "Chi phí để có toàn bộ khách của kênh (VND)")), T("orders", ("customer_id", INT, "Customer; everybody has an order in month 1", "Khách hàng; ai cũng có đơn ở tháng 1"), ("channel", TXT, "Channel of the customer", "Kênh của khách"), ("month_no", INT, "Month after the first purchase, 1 to 12", "Tháng thứ mấy tính từ lần mua đầu, 1 đến 12"), ("contribution", INT, "Contribution of the order (VND)", "Lãi đóng góp của đơn (VND)"))], m27,
    ["`cac` = acquisition cost / **customers**, `ltv_12m` = contribution of all 12 months / customers, 0 decimals.", "`ltv_to_cac` = total contribution / acquisition cost, 2 decimals.", "`paid_by_first_order` = `yes` when the contribution of month 1 alone covers the acquisition cost."],
    ["`cac` = chi phí thu hút / **số khách**, `ltv_12m` = lãi đóng góp cả 12 tháng / số khách, 0 chữ số.", "`ltv_to_cac` = tổng lãi đóng góp / chi phí thu hút, 2 chữ số.", "`paid_by_first_order` = `yes` khi chỉ riêng lãi đóng góp của tháng 1 đã bù được chi phí thu hút."],
    [("channel", "Channel", "Kênh"), ("customers", "Customers", "Số khách"), ("cac", "Cost per customer", "Chi phí mỗi khách"), ("ltv_12m", "12-month value", "Giá trị 12 tháng"), ("ltv_to_cac", "Value / cost", "Giá trị / chi phí"), ("paid_by_first_order", "yes or no", "yes hoặc no")],
    "`channel` A → Z", "`channel` A → Z", _27,
    [("per_order", "Divides by orders instead of customers: CAC and LTV both become too small", "Chia cho số đơn thay vì số khách: CAC và LTV đều quá nhỏ", R(_27, ('g["customer_id"].nunique()', "g.size()"))),
     ("first_month_ltv", "Takes only the first month as the value of the customer", "Chỉ lấy tháng đầu làm giá trị của khách", R(_27, ('(g["contribution"].sum() / n)', '(orders[orders["month_no"] <= 1].groupby("channel")["contribution"].sum() / n)')))],
    ["`nunique` counts customers.", "Work on the index `channel`, then pandas aligns everything."], ["`nunique` đếm số khách.", "Làm việc trên index `channel` để pandas tự khớp dữ liệu."])


# ================================================================= HR
DEP = ["Engineering", "Sales", "Support"]


def m28(rng, t):
    rows = []
    for i in range(1, ri(rng, 40, 56)):
        h = day("2024-06-01", ri(rng, 0, 900))
        if i % 6 == 0:
            h = pd.Timestamp(2026, ri(rng, 1, 6), 1)
        rows.append((i, h, h + pd.Timedelta(days=ri(rng, 30, 700)) if rng.random() < .5 else pd.NaT))
    rows += [(900, pd.Timestamp("2025-01-10"), pd.Timestamp("2026-03-31")), (901, pd.Timestamp("2025-02-10"), pd.Timestamp("2026-04-30")), (902, pd.Timestamp("2026-02-28"), pd.NaT)]
    return {"employees": DF(mix(rng, rows), "employee_id", "hire_date", "leave_date")}


_28 = """
    def solve(employees):
        e = employees
        rows = []
        for start in pd.date_range("2026-01-01", "2026-06-01", freq="MS"):
            end = start + pd.offsets.MonthEnd(1)
            before = start - pd.Timedelta(days=1)
            def present(d):
                return int(((e["hire_date"] <= d) & (e["leave_date"].isna() | (e["leave_date"] > d))).sum())
            joined = int(((e["hire_date"] >= start) & (e["hire_date"] <= end)).sum())
            rows.append((start.strftime("%Y-%m"), present(before), joined, present(before) + joined - present(end), present(end)))
        return pd.DataFrame(rows, columns=["month", "opening", "joined", "left", "closing"])
"""
P28 = P("python-028-headcount-bridge", "hrm-workforce", "The Headcount Bridge, Month by Month", "Headcount bridge theo từng tháng", "medium", ["headcount", "date-range"], ORION,
    "Finance asks why the headcount moved. Build a table for January to June 2026 in which each month closes exactly where the next one opens.", "Phòng tài chính hỏi vì sao headcount thay đổi. Hãy lập bảng tháng 1 đến tháng 6/2026, trong đó số cuối tháng này bằng đúng số đầu tháng sau.",
    [T("employees", ("employee_id", INT, "Employee", "Nhân viên"), ("hire_date", DAY, "First day of work", "Ngày làm việc đầu tiên"), ("leave_date", DAY, "First day of absence, empty = still employed", "Ngày đầu tiên không còn làm, trống = còn làm"))], m28,
    ["Present on a day = hired on or before it, and `leave_date` empty or **later** than the day.", "`opening` = present on the last day of the previous month, `closing` = present on the last day of the month.", "`joined` = hired within the month.", "`left` = opening + joined − closing."],
    ["Có mặt tại một ngày = vào làm từ ngày đó trở về trước, và `leave_date` trống hoặc **sau** ngày đó.", "`opening` = có mặt ngày cuối tháng trước, `closing` = có mặt ngày cuối tháng này.", "`joined` = vào làm trong tháng.", "`left` = opening + joined − closing."],
    [("month", "`YYYY-MM`", "`YYYY-MM`"), ("opening", "Headcount at the start", "Headcount đầu tháng"), ("joined", "Joined", "Vào làm"), ("left", "Left", "Nghỉ việc"), ("closing", "Headcount at the end", "Headcount cuối tháng")],
    "`month` ascending", "`month` tăng dần", _28,
    [("includes_leave_day", "Counts someone on the first day of absence", "Vẫn đếm người vào ngày đầu tiên đã nghỉ", R(_28, ('e["leave_date"] > d', 'e["leave_date"] >= d'))),
     ("todays_staff", "Looks only at people who are still employed today", "Chỉ xét những người hiện còn làm việc", R(_28, ("e = employees", 'e = employees[employees["leave_date"].isna()]')))],
    ["Write one function that counts the staff on a date.", "`pd.offsets.MonthEnd(1)` finds the last day of the month.", "Check: closing = opening of the next month."], ["Viết một hàm đếm nhân sự tại một ngày.", "`pd.offsets.MonthEnd(1)` tìm ngày cuối tháng.", "Kiểm tra: closing = opening của tháng sau."])


def m29(rng, t):
    rows = []
    for i in range(1, ri(rng, 36, 50)):
        h = day("2021-01-01", ri(rng, 0, 1500))
        n = pick(rng, [ri(rng, 20, 180), ri(rng, 183, 360), ri(rng, 370, 1090), ri(rng, 1100, 1700)])
        rows.append((i, h, h + pd.Timedelta(days=n), pick(rng, ["resigned", "resigned", "dismissed"])))
    rows += [(900, pd.Timestamp("2025-01-01"), pd.Timestamp("2025-07-01"), "resigned"), (901, pd.Timestamp("2024-03-01"), pd.Timestamp("2025-03-01"), "resigned")]
    return {"leavers": DF(mix(rng, rows), "employee_id", "hire_date", "leave_date", "reason")}


_29 = """
    def solve(leavers):
        d = leavers[leavers["reason"] == "resigned"].copy()
        h = d["hire_date"]
        half, one, three = h + pd.DateOffset(months=6), h + pd.DateOffset(years=1), h + pd.DateOffset(years=3)
        labels = ["1. under 6 months", "2. 6 to 12 months", "3. 1 to 3 years", "4. 3 years and more"]
        d["tenure"] = np.select([d["leave_date"] < half, d["leave_date"] < one, d["leave_date"] < three], labels[:3], labels[3])
        n = d["tenure"].value_counts().reindex(labels, fill_value=0)
        return pd.DataFrame({"tenure": labels, "leavers": n.to_numpy(), "share_pct": (n / n.sum() * 100).round(1).to_numpy()})
"""
P29 = P("python-029-tenure-of-leavers", "hrm-workforce", "When Do People Resign?", "Nhân viên xin nghỉ vào lúc nào?", "easy", ["tenure", "binning"], ORION,
    "Departures in the first months point to recruitment and onboarding, late ones to missing careers. Sort the resignations by tenure.", "Nghỉ trong những tháng đầu là dấu hiệu của tuyển dụng và hội nhập, nghỉ muộn là dấu hiệu thiếu lộ trình thăng tiến. Hãy phân loại đơn xin nghỉ theo thâm niên.",
    [T("leavers", ("employee_id", INT, "Employee", "Nhân viên"), ("hire_date", DAY, "First day of work", "Ngày làm việc đầu tiên"), ("leave_date", DAY, "First day of absence", "Ngày đầu tiên không còn làm"), ("reason", TXT, "`resigned` or `dismissed`", "`resigned` hoặc `dismissed`"))], m29,
    ["Use `resigned` only.", "Groups by **calendar** time: left before 6 months were complete, before 1 year, before 3 years, later. Exactly 6 months already belongs to the second group.", "Always return the four rows `1. under 6 months`, `2. 6 to 12 months`, `3. 1 to 3 years`, `4. 3 years and more`, with 0 where nobody belongs.", "`share_pct` = share of all resignations, 1 decimal."],
    ["Chỉ dùng `resigned`.", "Chia nhóm theo thời gian **lịch**: nghỉ trước khi đủ 6 tháng, trước 1 năm, trước 3 năm, muộn hơn. Đúng 6 tháng đã thuộc nhóm thứ hai.", "Luôn trả về bốn dòng `1. under 6 months`, `2. 6 to 12 months`, `3. 1 to 3 years`, `4. 3 years and more`, ghi 0 nếu không có ai.", "`share_pct` = tỷ trọng trong tổng số đơn xin nghỉ, 1 chữ số."],
    [("tenure", "Tenure group", "Nhóm thâm niên"), ("leavers", "Resignations", "Số người xin nghỉ"), ("share_pct", "Share", "Tỷ trọng")],
    "`tenure`", "`tenure`", _29,
    [("dismissed_too", "Mixes in dismissals, which the company decided", "Trộn cả người bị cho nghỉ, vốn do công ty quyết định", R(_29, ('leavers[leavers["reason"] == "resigned"].copy()', "leavers.copy()"))),
     ("exact_border", "Puts someone who left after exactly 6 months or 1 year into the lower group", "Đưa người nghỉ đúng 6 tháng hoặc 1 năm vào nhóm thấp hơn", R(_29, ('d["leave_date"] < half, d["leave_date"] < one', 'd["leave_date"] <= half, d["leave_date"] <= one')))],
    ["`pd.DateOffset(months=6)` adds calendar months.", "`reindex` keeps empty groups."], ["`pd.DateOffset(months=6)` cộng tháng theo lịch.", "`reindex` giữ lại nhóm trống."])


def m30(rng, t):
    rows, i = [], 0
    for s, n, st in (("Agency", 5, .85), ("Job site", 14, .5), ("Referral", 8, .85), ("University", 4, .6)):
        for _ in range(ri(rng, n, n + 5)):
            i += 1
            h = day("2025-07-01", ri(rng, 0, 185))
            if s == "University":
                h = day("2026-02-01", ri(rng, 0, 100))
            elif rng.random() < .25:
                h = day("2026-01-10", ri(rng, 0, 150))
            lv = pd.NaT if rng.random() < st else h + pd.Timedelta(days=ri(rng, 20, 300))
            rows.append((i, s, h, pd.NaT if lv is not pd.NaT and lv > pd.Timestamp("2026-06-30") else lv))
    return {"hires": DF(mix(rng, rows), "employee_id", "source", "start_date", "leave_date"), "source_cost": DF([("Agency", 200 * 10**6), ("Job site", ri(rng, 60, 120) * 10**6), ("Referral", 30 * 10**6), ("University", 20 * 10**6)], "source", "cost")}


_30 = """
    def solve(hires, source_cost):
        report = pd.Timestamp("2026-06-30")
        h = hires.copy()
        six = h["start_date"] + pd.DateOffset(months=6)
        h["judged"] = six <= report
        h["stayed"] = h["judged"] & (h["leave_date"].isna() | (h["leave_date"] >= six))
        g = h.groupby("source").agg(hires=("employee_id", "size"), judged=("judged", "sum"), stayed=("stayed", "sum"))
        out = source_cost.set_index("source").join(g)
        out["stay_rate_pct"] = (out["stayed"] / out["judged"].replace(0, np.nan) * 100).round(1)
        out["cost_per_hire"] = (out["cost"] / out["hires"]).round(0)
        return out.reset_index().sort_values("source")[["source", "hires", "judged", "stayed", "stay_rate_pct", "cost_per_hire"]]
"""
P30 = P("python-030-quality-of-hire", "hrm-recruitment", "Quality of Hire, Judged Fairly", "Chất lượng tuyển dụng, đánh giá công bằng", "medium", ["quality-of-hire", "dates"], ORION,
    "Which source brings people who stay? Someone who joined five weeks ago has neither passed nor failed the six-month test. The report date is 30 June 2026.", "Nguồn nào mang về người gắn bó? Người mới vào năm tuần thì chưa đạt cũng chưa trượt bài kiểm tra sáu tháng. Ngày báo cáo là 30/6/2026.",
    [T("hires", ("employee_id", INT, "Employee", "Nhân viên"), ("source", TXT, "Source", "Nguồn"), ("start_date", DAY, "First day of work", "Ngày làm việc đầu tiên"), ("leave_date", DAY, "First day of absence, empty = still employed", "Ngày đầu tiên không còn làm, trống = còn làm")), T("source_cost", ("source", TXT, "Source", "Nguồn"), ("cost", INT, "Total cost (VND)", "Tổng chi phí (VND)"))], m30,
    ["`judged` = hires who started at least 6 calendar months before 2026-06-30, also those who have already left.", "`stayed` = judged hires who were still employed 6 months after the start.", "`stay_rate_pct` = stayed / judged × 100, 1 decimal; `NaN` when nobody can be judged yet.", "`cost_per_hire` = cost / **all** hires, 0 decimals."],
    ["`judged` = người vào làm ít nhất 6 tháng lịch trước 2026-06-30, kể cả người đã nghỉ.", "`stayed` = người trong nhóm judged vẫn còn làm sau 6 tháng kể từ ngày bắt đầu.", "`stay_rate_pct` = stayed / judged × 100, 1 chữ số; `NaN` khi chưa đánh giá được ai.", "`cost_per_hire` = chi phí / **tất cả** người tuyển được, 0 chữ số."],
    [("source", "Source", "Nguồn"), ("hires", "Hires", "Số người tuyển được"), ("judged", "Can be judged", "Đã đủ thời gian đánh giá"), ("stayed", "Stayed 6 months", "Ở lại đủ 6 tháng"), ("stay_rate_pct", "Stay rate", "Tỷ lệ ở lại"), ("cost_per_hire", "Cost per hire", "Chi phí mỗi người")],
    "`source` A → Z", "`source` A → Z", _30,
    [("everyone_judged", "Judges new hires too: they count as failed", "Đánh giá cả người mới: họ bị tính là không đạt", R(_30, ('h["judged"] = six <= report', 'h["judged"] = True'), ('h["stayed"] = h["judged"] & (h["leave_date"].isna()', 'h["stayed"] = (six <= report) & (h["leave_date"].isna()'))),
     ("still_here_today", "Asks who is still employed today: someone who left after 9 months counts as failed", "Hỏi ai còn làm hôm nay: người nghỉ sau 9 tháng bị tính là không đạt", R(_30, ('(h["leave_date"].isna() | (h["leave_date"] >= six))', 'h["leave_date"].isna()')))],
    ["Calculate the date on which each person completes six months.", "Two boolean columns, then sum them per source."], ["Tính ngày mỗi người làm tròn sáu tháng.", "Hai cột boolean, rồi cộng theo nguồn."])


STG = ["Applied", "Screened", "Interviewed", "Offered", "Accepted"]


def m31(rng, t):
    rows = []
    for a in range(1, ri(rng, 26, 38)):
        at = day("2026-04-01", ri(rng, 0, 50))
        rows.append((a, "Applied", at))
        for s, p, lo, hi in (("Screened", .85, 1, 5), ("Interviewed", .6, 6, 20), ("Offered", .6, 2, 9), ("Accepted", .8, 1, 6)):
            if rng.random() > p:
                break
            at = at + pd.Timedelta(days=ri(rng, lo, hi) + (30 if rng.random() < .12 else 0))
            rows.append((a, s, at))
    return {"stage_log": DF(mix(rng, rows), "application_id", "stage", "reached_on")}


_31 = """
    def solve(stage_log):
        order = ["Applied", "Screened", "Interviewed", "Offered", "Accepted"]
        w = stage_log.pivot(index="application_id", columns="stage", values="reached_on").reindex(columns=order)
        rows = []
        for a, b in zip(order, order[1:]):
            days = (w[b] - w[a]).dt.days.dropna()
            rows.append((f"{a} → {b}", len(days), round(len(days) / w[a].notna().sum() * 100, 1), float(days.median()), int((days > 14).sum())))
        return pd.DataFrame(rows, columns=["step", "candidates", "pass_rate_pct", "median_days", "over_14_days"])
"""
P31 = P("python-031-hiring-stage-times", "hrm-recruitment", "Where Do Candidates Wait?", "Ứng viên phải chờ ở đâu?", "medium", ["funnel", "median", "pivot"], ORION,
    "Good candidates accept other offers while they wait. Find the step of the hiring process that takes the longest.", "Ứng viên giỏi nhận offer nơi khác trong lúc chờ. Hãy tìm bước mất nhiều thời gian nhất trong quy trình tuyển dụng.",
    [T("stage_log", ("application_id", INT, "Application", "Hồ sơ"), ("stage", TXT, "Applied, Screened, Interviewed, Offered or Accepted", "Applied, Screened, Interviewed, Offered hoặc Accepted"), ("reached_on", DAY, "Day the stage was reached (rows are not sorted)", "Ngày đạt tới giai đoạn (dòng chưa sắp xếp)"))], m31,
    ["Four rows, in process order: `Applied → Screened`, `Screened → Interviewed`, `Interviewed → Offered`, `Offered → Accepted`.", "`candidates` = applications that reached the **second** stage. `pass_rate_pct` = candidates / applications that reached the **first** stage of the step × 100, 1 decimal.", "`median_days` = median time between both stages. `over_14_days` = candidates who waited more than 14 days."],
    ["Bốn dòng, theo thứ tự quy trình: `Applied → Screened`, `Screened → Interviewed`, `Interviewed → Offered`, `Offered → Accepted`.", "`candidates` = số hồ sơ đạt tới giai đoạn **thứ hai**. `pass_rate_pct` = candidates / số hồ sơ đạt giai đoạn **đầu** của bước × 100, 1 chữ số.", "`median_days` = trung vị thời gian giữa hai giai đoạn. `over_14_days` = số ứng viên chờ hơn 14 ngày."],
    [("step", "Step", "Bước"), ("candidates", "Candidates who passed", "Số ứng viên qua bước"), ("pass_rate_pct", "Pass rate", "Tỷ lệ qua bước"), ("median_days", "Median days", "Trung vị số ngày"), ("over_14_days", "Waited over 14 days", "Chờ hơn 14 ngày")],
    "process order", "thứ tự quy trình", _31,
    [("rate_of_all", "Divides by all applications, so late steps look terrible", "Chia cho toàn bộ hồ sơ nên bước sau trông rất tệ", R(_31, ("w[a].notna().sum()", "len(w)"))),
     ("average_days", "Uses the average: a few forgotten candidates dominate", "Dùng trung bình: vài ứng viên bị bỏ quên chi phối kết quả", R(_31, ("days.median()", "days.mean()")))],
    ["Pivot to one row per application and one column per stage.", "Subtract neighbouring columns."], ["Pivot về mỗi hồ sơ một dòng, mỗi giai đoạn một cột.", "Trừ các cột kề nhau."])


def m32(rng, t):
    e, i = [], 0
    for lv, base, f, m, g in (("Junior", 20, 16, 5, 0), ("Analyst", 27, 9, 8, .03), ("Senior", 38, 6, 13, .1), ("Lead", 52, 0, 5, 0)):
        for s, n in (("F", f), ("M", m)):
            for _ in range(n + (ri(rng, 0, 3) if n else 0)):
                i += 1
                e.append((i, lv, s, round(base * (1 - (g if s == "F" else 0)) * (.92 + .16 * f01(rng)) * 10) * 100000))
    return {"employees": DF(mix(rng, e), "employee_id", "level", "gender", "salary")}


_32 = """
    def solve(employees):
        e = employees
        avg = e.pivot_table(index="level", columns="gender", values="salary", aggfunc="mean")
        n = e.pivot_table(index="level", columns="gender", values="salary", aggfunc="size", fill_value=0)
        both = (n["F"] > 0) & (n["M"] > 0)
        gap = ((avg["M"] - avg["F"]) / avg["M"] * 100)[both]
        w = n["F"][both]
        men, women = e.loc[e["gender"] == "M", "salary"].mean(), e.loc[e["gender"] == "F", "salary"].mean()
        raw = (men - women) / men * 100
        adj = (gap * w).sum() / w.sum()
        return pd.DataFrame({"metric": ["Unadjusted gap", "Adjusted gap", "Explained by level"], "value_pct": [round(raw, 2), round(adj, 2), round(raw - adj, 2)]})
"""
P32 = P("python-032-adjusted-pay-gap", "hrm-performance-pay", "From the Raw to the Adjusted Pay Gap", "Từ chênh lệch lương thô đến chênh lệch điều chỉnh", "hard", ["pay-gap", "weighted-average"], ORION,
    "The raw pay gap mixes two questions: is equal work paid equally, and who gets the senior jobs? Separate them.", "Chênh lệch lương thô trộn hai câu hỏi: việc như nhau có trả như nhau không, và ai được giữ vị trí senior? Hãy tách chúng ra.",
    [T("employees", ("employee_id", INT, "Employee code", "Mã nhân viên"), ("level", TXT, "Level", "Cấp bậc"), ("gender", TXT, "`F` or `M`", "`F` hoặc `M`"), ("salary", INT, "Monthly salary (VND)", "Lương tháng (VND)"))], m32,
    ["`Unadjusted gap` = (average of all men − average of all women) / average of all men × 100.", "Gap of a level = the same formula inside the level. Leave out levels without women or without men.", "`Adjusted gap` = average of the level gaps, **weighted by the number of women** in the level.", "`Explained by level` = unadjusted − adjusted. Round only at the end, 2 decimals."],
    ["`Unadjusted gap` = (trung bình của mọi nam − trung bình của mọi nữ) / trung bình của mọi nam × 100.", "Chênh lệch của một cấp = cùng công thức trong cấp đó. Bỏ cấp không có nữ hoặc không có nam.", "`Adjusted gap` = trung bình các chênh lệch theo cấp, **trọng số là số nữ** của cấp.", "`Explained by level` = chưa điều chỉnh − đã điều chỉnh. Chỉ làm tròn ở bước cuối, 2 chữ số."],
    [("metric", "Name of the gap", "Tên chỉ số"), ("value_pct", "Value in %", "Giá trị theo %")],
    "the order given above", "thứ tự nêu ở trên", _32,
    [("simple_average", "Gives every level the same weight, also one with very few women", "Cho mọi cấp trọng số như nhau, kể cả cấp rất ít nữ", R(_32, ("(gap * w).sum() / w.sum()", "gap.mean()"))),
     ("women_as_base", "Divides by the salary of women", "Chia cho lương của nữ", R(_32, ('/ avg["M"] * 100', '/ avg["F"] * 100'), ("(men - women) / men", "(men - women) / women")))],
    ["A pivot table for the averages and one for the counts.", "Keep only the levels with both genders.", "The weights are the women, because the question is how much they lose."], ["Một pivot cho trung bình, một pivot cho số lượng.", "Chỉ giữ cấp có cả hai giới.", "Trọng số là số nữ, vì câu hỏi là họ bị thiệt bao nhiêu."])


def m33(rng, t):
    rows, i = [], 0
    for m, mu, sd in (("Manager A", 4.6, .25), ("Manager B", 3.1, .45), ("Manager C", 3.8, .6)):
        for _ in range(ri(rng, 6, 9)):
            i += 1
            rows.append((i, m, round(min(5, max(1, mu + sd * float(rng.normal()))), 1)))
    rows += [(i + 1, "Manager D", 4.0), (i + 2, "Manager D", 4.0)]
    return {"ratings": DF(mix(rng, rows), "employee_id", "manager", "rating")}


_33 = """
    def solve(ratings):
        d = ratings.copy()
        g = d.groupby("manager")["rating"]
        mean, sd = g.transform("mean"), g.transform(lambda s: s.std(ddof=1))
        z = ((d["rating"] - mean) / sd.where(sd > 0)).fillna(0)
        d["manager_avg"] = mean.round(2)
        d["z_score"] = z.round(2)
        d["discuss"] = np.select([z >= 1, z <= -1], ["above team", "below team"], "")
        return d[d["discuss"] != ""].sort_values(["z_score", "employee_id"], ascending=[False, True])[["employee_id", "manager", "rating", "manager_avg", "z_score", "discuss"]]
"""
P33 = P("python-033-rating-calibration", "hrm-performance-pay", "Prepare the Calibration Meeting", "Chuẩn bị buổi họp calibration", "medium", ["calibration", "z-score"], ORION,
    "Manager A is generous, manager B is strict. The bonus must not depend on that. List the employees who stand out **within their own team**.", "Quản lý A chấm rộng tay, quản lý B nghiêm khắc. Tiền thưởng không được phụ thuộc vào điều đó. Hãy liệt kê nhân viên nổi bật **trong chính team của mình**.",
    [T("ratings", ("employee_id", INT, "Employee code", "Mã nhân viên"), ("manager", TXT, "Manager who rated", "Quản lý chấm điểm"), ("rating", NUM, "1.0 to 5.0", "1.0 đến 5.0"))], m33,
    ["`z_score` = (rating − average of the manager) / standard deviation of the manager (sample, `ddof=1`), 2 decimals. 0 when all ratings of a manager are equal.", "Keep employees whose unrounded z-score is at least 1 or at most −1.", "`discuss` = `above team` or `below team`."],
    ["`z_score` = (điểm − trung bình của quản lý) / độ lệch chuẩn của quản lý (mẫu, `ddof=1`), 2 chữ số. Bằng 0 khi quản lý cho mọi người cùng điểm.", "Giữ nhân viên có z-score chưa làm tròn từ 1 trở lên hoặc từ −1 trở xuống.", "`discuss` = `above team` hoặc `below team`."],
    [("employee_id", "Employee code", "Mã nhân viên"), ("manager", "Manager", "Quản lý"), ("rating", "Rating", "Điểm"), ("manager_avg", "Average of the manager", "Trung bình của quản lý"), ("z_score", "Distance from the team", "Độ lệch so với team"), ("discuss", "above team or below team", "above team hoặc below team")],
    "`z_score` descending, then `employee_id`", "`z_score` giảm dần, rồi `employee_id`", _33,
    [("company_scale", "Compares with the whole company: everyone under the strict manager looks weak", "So với toàn công ty: ai thuộc quản lý nghiêm khắc cũng trông yếu", R(_33, ('g.transform("mean"), g.transform(lambda s: s.std(ddof=1))', 'pd.Series(d["rating"].mean(), index=d.index), pd.Series(d["rating"].std(), index=d.index)'))),
     ("only_below", "Lists only the weak ones and forgets the strong employees of the strict manager", "Chỉ liệt kê người yếu, quên người giỏi của quản lý nghiêm khắc", R(_33, ('d[d["discuss"] != ""]', 'd[d["discuss"] == "below team"]')))],
    ["`transform` writes the team value to every row.", "Protect the division when the standard deviation is 0."], ["`transform` ghi giá trị của team vào từng dòng.", "Bảo vệ phép chia khi độ lệch chuẩn bằng 0."])


def m34(rng, t):
    rows, sizes = [], []
    for tm, n0, n1, a, b in (("Backend", 22, 20, 1, 1), ("Design", 9, 3, 0, 0), ("Sales", 28, 26, 0, -1), ("Support", 24, 11, -1, 0)):
        sizes.append((tm, pick(rng, [28, 30, 32])))
        for y, n, md in ((2025, n0, a), (2026, n1, b)):
            rows += [(y, tm, pick(rng, {1: [6, 8, 9, 9, 10], 0: [4, 7, 8, 9, 10], -1: [2, 5, 6, 7, 9]}[md])) for _ in range(n + (ri(rng, -1, 1) if n > 5 else 0))]
    return {"answers": DF(mix(rng, rows), "year", "team", "score"), "teams": DF(sizes, "team", "employees")}


_34 = """
    def solve(answers, teams):
        a = answers.copy()
        a["v"] = np.select([a["score"] >= 9, a["score"] <= 6], [100.0, -100.0], 0.0)
        g = a.groupby(["team", "year"])["v"].agg(["mean", "size"]).unstack("year")
        enps = g["mean"].where(g["size"] >= 5)
        out = teams.set_index("team")
        out["enps_2025"] = enps[2025].round(1)
        out["enps_2026"] = enps[2026].round(1)
        out["change"] = (enps[2026] - enps[2025]).round(1)
        rate = g["size"][2026] / out["employees"] * 100
        out["response_2026_pct"] = rate.round(1)
        out["note"] = np.select([enps[2026].reindex(out.index).isna(), rate < 50], ["hidden, fewer than 5 answers", "low response, compare with care"], "")
        return out.reset_index().sort_values("team")[["team", "enps_2025", "enps_2026", "change", "response_2026_pct", "note"]]
"""
P34 = P("python-034-enps-trend", "hrm-engagement-attrition", "eNPS Trend with Honest Notes", "Xu hướng eNPS kèm ghi chú trung thực", "easy", ["enps", "unstack"], ORION,
    "The management compares two surveys. Some scores must stay hidden, and one of them only looks better because half of the team did not answer.", "Ban lãnh đạo so sánh hai đợt khảo sát. Có điểm phải giữ kín, và có điểm chỉ trông khá hơn vì một nửa team không trả lời.",
    [T("answers", ("year", INT, "2025 or 2026", "2025 hoặc 2026"), ("team", TXT, "Team", "Team"), ("score", INT, "0 to 10", "0 đến 10")), T("teams", ("team", TXT, "Team", "Team"), ("employees", INT, "Employees in 2026", "Số nhân viên năm 2026"))], m34,
    ["eNPS = % of scores 9–10 minus % of scores 0–6, 1 decimal. `NaN` when a team has fewer than 5 answers in that year.", "`change` = 2026 − 2025 from the unrounded values, 1 decimal.", "`response_2026_pct` = answers in 2026 / employees × 100, 1 decimal.", "`note`: `hidden, fewer than 5 answers` when the score of 2026 is hidden; otherwise `low response, compare with care` below 50%; otherwise empty text."],
    ["eNPS = % điểm 9–10 trừ % điểm 0–6, 1 chữ số. `NaN` khi team có dưới 5 câu trả lời trong năm đó.", "`change` = 2026 − 2025 từ giá trị chưa làm tròn, 1 chữ số.", "`response_2026_pct` = số câu trả lời năm 2026 / số nhân viên × 100, 1 chữ số.", "`note`: `hidden, fewer than 5 answers` khi điểm 2026 bị ẩn; nếu không, `low response, compare with care` khi dưới 50%; còn lại để chuỗi rỗng."],
    [("team", "Team", "Team"), ("enps_2025", "eNPS 2025", "eNPS 2025"), ("enps_2026", "eNPS 2026", "eNPS 2026"), ("change", "Change", "Thay đổi"), ("response_2026_pct", "Response rate", "Tỷ lệ phản hồi"), ("note", "Note or empty text", "Ghi chú hoặc chuỗi rỗng")],
    "`team` A → Z", "`team` A → Z", _34,
    [("no_minimum", "Publishes the score of three people", "Công bố điểm của ba người", R(_34, ('.where(g["size"] >= 5)', ""))),
     ("sevens_are_detractors", "Counts 7 and 8 as detractors", "Tính điểm 7 và 8 là detractors", R(_34, ('a["score"] <= 6', 'a["score"] <= 8')))],
    ["Turn each answer into +100, 0 or −100: the mean is the eNPS.", "`where` hides small groups."], ["Đổi mỗi câu trả lời thành +100, 0 hoặc −100: trung bình chính là eNPS.", "`where` ẩn nhóm nhỏ."])


def m35(rng, t):
    rows = []
    for i in range(1, ri(rng, 170, 230)):
        cr, yp, mc = round(.7 + .55 * f01(rng), 2), ri(rng, 0, 5), pick(rng, [0, 0, 0, 1, 2])
        p = .08 + (.2 if cr < .85 else 0) + (.1 if yp >= 3 else 0) + (.02 if mc == 2 else 0)
        rows.append((i, cr, yp, mc, int(rng.random() < p)))
    return {"employees": DF(rows, "employee_id", "compa_ratio", "years_since_promotion", "manager_changes", "left_within_12m")}


_35 = """
    def solve(employees):
        e = employees
        factors = {"Compa-ratio below 0.85": e["compa_ratio"] < 0.85, "Manager changed twice or more": e["manager_changes"] >= 2, "No promotion for 3 years": e["years_since_promotion"] >= 3}
        rows = []
        for name, yes in factors.items():
            a, b = e.loc[yes, "left_within_12m"], e.loc[~yes, "left_within_12m"]
            rows.append((name, len(a), round(a.mean() * 100, 1), round(b.mean() * 100, 1), round(a.mean() / b.mean(), 2)))
        return pd.DataFrame(rows, columns=["factor", "employees", "rate_with_pct", "rate_without_pct", "times_higher"]).sort_values("times_higher", ascending=False)
"""
P35 = P("python-035-attrition-factors", "hrm-engagement-attrition", "Which Groups Leave More Often?", "Nhóm nào nghỉ việc nhiều hơn?", "medium", ["attrition", "relative-risk"], ORION,
    "HR wants to know where to act first. Compare groups, never individuals: how often do people with a factor leave, and how often those without it?", "HR muốn biết nên hành động ở đâu trước. Hãy so các nhóm, đừng xét từng cá nhân: người có yếu tố đó nghỉ bao nhiêu, và người không có thì sao?",
    [T("employees", ("employee_id", INT, "Employee code", "Mã nhân viên"), ("compa_ratio", NUM, "Salary / midpoint", "Lương / midpoint"), ("years_since_promotion", INT, "Full years since the last promotion", "Số năm tròn từ lần thăng cấp cuối"), ("manager_changes", INT, "Changes of manager in the year", "Số lần đổi quản lý trong năm"), ("left_within_12m", INT, "1 = left within 12 months", "1 = nghỉ trong 12 tháng"))], m35,
    ["Three factors: `Compa-ratio below 0.85`, `No promotion for 3 years` (3 or more), `Manager changed twice or more`.", "`employees` = people **with** the factor.", "`rate_with_pct` and `rate_without_pct` = share who left in each of the two groups, 1 decimal.", "`times_higher` = rate with / rate without, from the unrounded rates, 2 decimals."],
    ["Ba yếu tố: `Compa-ratio below 0.85`, `No promotion for 3 years` (từ 3 năm), `Manager changed twice or more`.", "`employees` = số người **có** yếu tố đó.", "`rate_with_pct` và `rate_without_pct` = tỷ lệ nghỉ ở mỗi nhóm, 1 chữ số.", "`times_higher` = tỷ lệ có / tỷ lệ không có, từ tỷ lệ chưa làm tròn, 2 chữ số."],
    [("factor", "Factor", "Yếu tố"), ("employees", "People with the factor", "Số người có yếu tố"), ("rate_with_pct", "Rate with", "Tỷ lệ khi có"), ("rate_without_pct", "Rate without", "Tỷ lệ khi không có"), ("times_higher", "How many times higher", "Cao gấp mấy lần")],
    "`times_higher` descending", "`times_higher` giảm dần", _35,
    [("share_of_leavers", "Asks how many leavers have the factor, which only shows how common it is", "Hỏi bao nhiêu người nghỉ có yếu tố đó, thực ra chỉ cho biết nó phổ biến đến đâu", R(_35, ("round(a.mean() * 100, 1)", 'round(a.sum() / e["left_within_12m"].sum() * 100, 1)'))),
     ("against_everybody", "Compares with all employees, who include the group itself", "So với toàn bộ nhân viên, vốn đã gồm chính nhóm đó", R(_35, ('e.loc[~yes, "left_within_12m"]', 'e["left_within_12m"]')))],
    ["A boolean mask per factor; `~mask` is the comparison group.", "The mean of a 0/1 column is a rate.", "A higher rate is a connection, not yet a cause."], ["Mỗi yếu tố một mặt nạ boolean; `~mask` là nhóm so sánh.", "Trung bình của cột 0/1 là tỷ lệ.", "Tỷ lệ cao hơn là mối liên hệ, chưa phải nguyên nhân."])


# ================================================================= Manufacturing
def m36(rng, t):
    rows = []
    for ln, cy, av, pf, q in (("Line 1", 1.0, .78, .95, .97), ("Line 2", .5, .94, .70, .98), ("Line 3", 2.0, .92, .93, .86)):
        for d in range(ri(rng, 4, 7)):
            run = int(450 * av * (.96 + .06 * f01(rng)))
            tot = int(run / cy * pf * (.96 + .05 * f01(rng)))
            rows.append((day("2026-06-01", d), ln, 450, run, cy, tot, int(tot * q)))
    return {"shifts": DF(mix(rng, rows), "shift_date", "line", "planned_min", "run_min", "ideal_cycle_min", "total_units", "good_units")}


_36 = """
    def solve(shifts):
        s = shifts.copy()
        s["possible"] = s["planned_min"] / s["ideal_cycle_min"]
        s["down"] = (s["planned_min"] - s["run_min"]) / s["ideal_cycle_min"]
        s["speed"] = s["run_min"] / s["ideal_cycle_min"] - s["total_units"]
        s["quality"] = s["total_units"] - s["good_units"]
        g = s.groupby("line")[["possible", "down", "speed", "quality", "good_units"]].sum()
        g["oee_pct"] = (g["good_units"] / g["possible"] * 100).round(1)
        g["biggest_loss"] = g[["down", "speed", "quality"]].idxmax(axis=1).map({"down": "Downtime", "speed": "Speed", "quality": "Quality"})
        g = g.rename(columns={"down": "lost_downtime", "speed": "lost_speed", "quality": "lost_quality"}).round({"possible": 0, "lost_downtime": 0, "lost_speed": 0})
        return g.reset_index().sort_values("line")[["line", "possible", "lost_downtime", "lost_speed", "lost_quality", "oee_pct", "biggest_loss"]]
"""
P36 = P("python-036-oee-loss-in-units", "mfg-production-oee", "OEE Losses in Units", "Tổn thất OEE đổi ra số sản phẩm", "medium", ["oee", "loss-analysis"], KOVA,
    "The supervisor does not think in percentages. Translate the losses of each line into parts that were never made or had to be thrown away.", "Trưởng ca không quen nghĩ bằng phần trăm. Hãy đổi tổn thất của từng chuyền thành số chi tiết không được làm ra hoặc phải bỏ đi.",
    [T("shifts", ("shift_date", DAY, "Date", "Ngày"), ("line", TXT, "Line", "Chuyền"), ("planned_min", INT, "Planned minutes", "Số phút kế hoạch"), ("run_min", INT, "Minutes running", "Số phút chạy"), ("ideal_cycle_min", NUM, "Ideal minutes per unit", "Số phút lý tưởng mỗi sản phẩm"), ("total_units", INT, "Units made", "Số sản phẩm làm ra"), ("good_units", INT, "Good units", "Số sản phẩm đạt"))], m36,
    ["Sum over the shifts of a line: `possible` = planned / ideal cycle; `lost_downtime` = (planned − run) / ideal cycle; `lost_speed` = run / ideal cycle − total units; `lost_quality` = total − good. 0 decimals.", "Check: possible − the three losses = good units.", "`oee_pct` = good units / possible × 100, 1 decimal. `biggest_loss` = `Downtime`, `Speed` or `Quality`."],
    ["Cộng qua các ca của chuyền: `possible` = kế hoạch / cycle lý tưởng; `lost_downtime` = (kế hoạch − chạy) / cycle lý tưởng; `lost_speed` = chạy / cycle lý tưởng − tổng sản phẩm; `lost_quality` = tổng − đạt. 0 chữ số.", "Kiểm tra: possible − ba tổn thất = sản phẩm đạt.", "`oee_pct` = sản phẩm đạt / possible × 100, 1 chữ số. `biggest_loss` = `Downtime`, `Speed` hoặc `Quality`."],
    [("line", "Line", "Chuyền"), ("possible", "Units possible", "Số có thể làm"), ("lost_downtime", "Lost to downtime", "Mất do dừng máy"), ("lost_speed", "Lost to speed", "Mất do tốc độ"), ("lost_quality", "Lost to quality", "Mất do chất lượng"), ("oee_pct", "OEE", "OEE"), ("biggest_loss", "Biggest loss", "Tổn thất lớn nhất")],
    "`line` A → Z", "`line` A → Z", _36,
    [("minutes_as_units", "Treats lost minutes as lost units, whatever the cycle time", "Coi số phút mất là số sản phẩm mất, bất kể cycle time", R(_36, ('(s["planned_min"] - s["run_min"]) / s["ideal_cycle_min"]', '(s["planned_min"] - s["run_min"])'))),
     ("speed_from_planned", "Compares the output with the planned time, so downtime is counted twice", "So sản lượng với thời gian kế hoạch nên dừng máy bị tính hai lần", R(_36, ('s["run_min"] / s["ideal_cycle_min"] - s["total_units"]', 's["planned_min"] / s["ideal_cycle_min"] - s["total_units"]')))],
    ["Calculate the losses per shift, then sum.", "`idxmax(axis=1)` returns the column with the largest value."], ["Tính tổn thất từng ca rồi cộng lại.", "`idxmax(axis=1)` trả về cột có giá trị lớn nhất."])


def m37(rng, t):
    rows = []
    for m in ("M1", "M2", "M3"):
        at = pd.Timestamp("2026-06-01 06:00") + pd.Timedelta(seconds=ri(rng, 0, 50))
        for _ in range(ri(rng, 45, 60)):
            rows.append((m, at))
            u = f01(rng)
            at += pd.Timedelta(seconds=ri(rng, 55, 70) if u < .8 else ri(rng, 130, 290) if u < .95 else ri(rng, 320, 1500))
        rows.append((m, at))
        rows.append((m, at + pd.Timedelta(seconds=120)))
        rows.append((m, at + pd.Timedelta(seconds=420)))
    return {"unit_log": DF(mix(rng, rows), "machine", "finished_at")}


_37 = """
    def solve(unit_log):
        d = unit_log.sort_values(["machine", "finished_at"])
        gap = d.groupby("machine")["finished_at"].diff().dt.total_seconds()
        d["short"] = (gap > 120) & (gap <= 300)
        d["long"] = gap > 300
        d["short_s"] = (gap - 60).where(d["short"], 0)
        d["long_s"] = (gap - 60).where(d["long"], 0)
        g = d.groupby("machine").agg(units=("short", "size"), short_stops=("short", "sum"), short_min=("short_s", "sum"), long_stops=("long", "sum"), long_min=("long_s", "sum"))
        g[["short_min", "long_min"]] = (g[["short_min", "long_min"]] / 60).round(1)
        return g.reset_index().sort_values("machine")
"""
P37 = P("python-037-hidden-short-stops", "mfg-production-oee", "Find the Short Stops Nobody Writes Down", "Tìm những lần dừng ngắn không ai ghi lại", "hard", ["sensor-log", "diff"], KOVA,
    "Operators record only long breakdowns. The machine log knows better: it stores the second in which every unit was finished. The ideal cycle is 60 seconds.", "Công nhân chỉ ghi lại những lần hỏng dài. Log của máy biết nhiều hơn: nó lưu từng giây mỗi sản phẩm hoàn thành. Cycle time lý tưởng là 60 giây.",
    [T("unit_log", ("machine", TXT, "Machine", "Máy"), ("finished_at", TS, "Time a unit was finished (rows are not sorted)", "Thời điểm hoàn thành một sản phẩm (dòng chưa sắp xếp)"))], m37,
    ["Gap = time between two finished units **of the same machine**.", "Short stop: gap above 120 and up to 300 seconds. Long stop: gap above 300 seconds.", "Lost time of a stop = gap − 60 seconds. `short_min` and `long_min` = lost time in minutes, 1 decimal.", "`units` = number of log rows."],
    ["Gap = thời gian giữa hai sản phẩm hoàn thành **của cùng một máy**.", "Dừng ngắn: gap trên 120 đến 300 giây. Dừng dài: gap trên 300 giây.", "Thời gian mất của một lần dừng = gap − 60 giây. `short_min` và `long_min` = thời gian mất tính bằng phút, 1 chữ số.", "`units` = số dòng log."],
    [("machine", "Machine", "Máy"), ("units", "Units", "Số sản phẩm"), ("short_stops", "Short stops", "Số lần dừng ngắn"), ("short_min", "Minutes lost to them", "Số phút mất vì dừng ngắn"), ("long_stops", "Long stops", "Số lần dừng dài"), ("long_min", "Minutes lost to them", "Số phút mất vì dừng dài")],
    "`machine` A → Z", "`machine` A → Z", _37,
    [("across_machines", "Calculates the gap without separating the machines", "Tính gap mà không tách từng máy", R(_37, ('unit_log.sort_values(["machine", "finished_at"])', 'unit_log.sort_values("finished_at")'), ('d.groupby("machine")["finished_at"].diff()', 'd["finished_at"].diff()'))),
     ("whole_gap", "Counts the normal cycle as lost time too", "Tính cả chu kỳ bình thường là thời gian mất", R(_37, ("(gap - 60)", "gap"))),
     ("border_120", "Takes a gap of exactly 120 seconds as a stop", "Coi gap đúng 120 giây là một lần dừng", R(_37, ("gap > 120", "gap >= 120")))],
    ["Sort, then `diff` inside each machine.", "The first unit of a machine has no gap.", "`where` keeps the lost time only for stops."], ["Sắp xếp rồi `diff` trong từng máy.", "Sản phẩm đầu của mỗi máy không có gap.", "`where` chỉ giữ thời gian mất ở các lần dừng."])


def m38(rng, t):
    v = [50 + .2 * float(rng.normal()) for _ in range(20)] + [50 + .15 * float(rng.normal()) for _ in range(5)] + [50.12 + .1 * abs(float(rng.normal())) for _ in range(ri(rng, 9, 12))] + [50 + .15 * float(rng.normal()) for _ in range(5)]
    v[22] = 50 + pick(rng, [-1, 1]) * (1.0 + .3 * f01(rng))
    return {"samples": DF(mix(rng, [(i + 1, round(x, 2)) for i, x in enumerate(v)]), "sample_no", "length_mm")}


_38 = """
    def solve(samples):
        d = samples.sort_values("sample_no").copy()
        ref = d.loc[d["sample_no"] <= 20, "length_mm"]
        mean, sd = ref.mean(), ref.std(ddof=1)
        d["low"], d["high"] = round(mean - 3 * sd, 3), round(mean + 3 * sd, 3)
        out = (d["length_mm"] - mean).abs() > 3 * sd
        side = np.sign(d["length_mm"] - mean)
        run = side.groupby((side != side.shift()).cumsum()).cumcount() + 1
        d["run_length"] = run
        d["signal"] = np.select([out, (run >= 8) & (side != 0)], ["outside limits", "shift"], "")
        return d[(d["signal"] != "") & (d["sample_no"] > 20)][["sample_no", "length_mm", "low", "high", "run_length", "signal"]]
"""
P38 = P("python-038-control-chart-signals", "mfg-quality-spc", "Control Chart: Signal or Noise?", "Control chart: tín hiệu hay nhiễu?", "hard", ["spc", "control-chart"], KOVA,
    "The saw cuts tubes of about 50 mm. Samples 1 to 20 come from a period known to be stable. Which later samples need a reaction?", "Máy cưa cắt ống dài khoảng 50 mm. Mẫu 1 đến 20 thuộc giai đoạn đã biết là ổn định. Những mẫu nào sau đó cần xử lý?",
    [T("samples", ("sample_no", INT, "Number in order of time (rows are not sorted)", "Số thứ tự theo thời gian (dòng chưa sắp xếp)"), ("length_mm", NUM, "Measured length", "Chiều dài đo được"))], m38,
    ["Mean and standard deviation (`ddof=1`) from samples **1 to 20 only**. `low` and `high` = mean ∓ 3 standard deviations, 3 decimals.", "`run_length` = how many samples in a row, up to this one, lie on the same side of the mean (count from sample 1).", "`signal`: `outside limits` when the length is outside the unrounded limits; otherwise `shift` when `run_length` is at least 8.", "Return only samples after number 20 that have a signal."],
    ["Trung bình và độ lệch chuẩn (`ddof=1`) **chỉ** tính từ mẫu 1 đến 20. `low` và `high` = trung bình ∓ 3 độ lệch chuẩn, 3 chữ số.", "`run_length` = số mẫu liên tiếp, tính đến mẫu này, nằm cùng một phía của trung bình (đếm từ mẫu 1).", "`signal`: `outside limits` khi chiều dài nằm ngoài giới hạn chưa làm tròn; nếu không, `shift` khi `run_length` từ 8 trở lên.", "Chỉ trả về các mẫu sau số 20 có tín hiệu."],
    [("sample_no", "Sample", "Mẫu"), ("length_mm", "Length", "Chiều dài"), ("low", "Lower limit", "Giới hạn dưới"), ("high", "Upper limit", "Giới hạn trên"), ("run_length", "Samples on one side", "Số mẫu cùng phía"), ("signal", "outside limits or shift", "outside limits hoặc shift")],
    "`sample_no`", "`sample_no`", _38,
    [("limits_from_all", "Calculates the limits with the bad samples, so they widen and hide the problem", "Tính giới hạn gồm cả mẫu xấu nên giới hạn giãn ra và che mất vấn đề", R(_38, ('d.loc[d["sample_no"] <= 20, "length_mm"]', 'd["length_mm"]'))),
     ("no_run_rule", "Looks only for outliers and misses the slow shift", "Chỉ tìm ngoại lai, bỏ sót sự dịch chuyển từ từ", R(_38, ("(run >= 8) & (side != 0)", "run >= 999")))],
    ["Sort by `sample_no` first.", "A new run starts where the side changes: `(side != side.shift()).cumsum()`.", "`cumcount() + 1` counts inside the run."], ["Sắp xếp theo `sample_no` trước.", "Một chuỗi mới bắt đầu khi đổi phía: `(side != side.shift()).cumsum()`.", "`cumcount() + 1` đếm trong từng chuỗi."])


def m39(rng, t):
    rows = []
    for m, mu, sd in (("Lathe 1", 20.0, .1), ("Lathe 2", 20.32, .09), ("Lathe 3", 20.0, .22), ("Lathe 4", 19.75, .1)):
        rows += [(m, round(mu + sd * float(rng.normal()), 3)) for _ in range(ri(rng, 15, 22))]
    return {"measurements": DF(mix(rng, rows), "machine", "diameter_mm"), "spec": DF([("Axle", 19.4, 20.6)], "part", "lower_spec", "upper_spec")}


_39 = """
    def solve(measurements, spec):
        lo, hi = spec["lower_spec"].iloc[0], spec["upper_spec"].iloc[0]
        g = measurements.groupby("machine")["diameter_mm"].agg(["mean", "std"])
        cp = (hi - lo) / (6 * g["std"])
        cpk = np.minimum(hi - g["mean"], g["mean"] - lo) / (3 * g["std"])
        g["cp"], g["cpk"] = cp.round(2), cpk.round(2)
        g["advice"] = np.select([cpk >= 1.33, cp >= 1.33], ["Capable", "Centre the process"], "Reduce the variation")
        g["mean"], g["std"] = g["mean"].round(3), g["std"].round(3)
        return g.reset_index().sort_values("machine")[["machine", "mean", "std", "cp", "cpk", "advice"]]
"""
P39 = P("python-039-process-capability", "mfg-quality-spc", "Centre It or Replace It?", "Chỉnh tâm hay thay máy?", "medium", ["cpk", "capability"], KOVA,
    "Four lathes turn the same axle. Some are precise but badly adjusted, one simply varies too much. The first costs ten minutes, the second a new machine.", "Bốn máy tiện làm cùng một loại trục. Có máy chính xác nhưng chỉnh lệch, có máy đơn giản là dao động quá nhiều. Trường hợp đầu tốn mười phút, trường hợp sau tốn một máy mới.",
    [T("measurements", ("machine", TXT, "Machine", "Máy"), ("diameter_mm", NUM, "Diameter", "Đường kính")), T("spec", ("part", TXT, "Part", "Chi tiết"), ("lower_spec", NUM, "Lower specification limit", "Giới hạn dưới theo yêu cầu"), ("upper_spec", NUM, "Upper specification limit", "Giới hạn trên theo yêu cầu"))], m39,
    ["`cp` = (upper − lower) / (6 × standard deviation), `cpk` = the **smaller** distance from the mean to a limit / (3 × standard deviation). Sample standard deviation (`ddof=1`).", "`advice`: `cpk` ≥ 1.33 → `Capable`; otherwise `cp` ≥ 1.33 → `Centre the process`; otherwise `Reduce the variation`. Decide with unrounded values.", "`mean` and `std` with 3 decimals, `cp` and `cpk` with 2."],
    ["`cp` = (trên − dưới) / (6 × độ lệch chuẩn), `cpk` = khoảng cách **nhỏ hơn** từ trung bình đến một giới hạn / (3 × độ lệch chuẩn). Độ lệch chuẩn mẫu (`ddof=1`).", "`advice`: `cpk` ≥ 1,33 → `Capable`; nếu không, `cp` ≥ 1,33 → `Centre the process`; còn lại `Reduce the variation`. Kết luận bằng giá trị chưa làm tròn.", "`mean` và `std` 3 chữ số, `cp` và `cpk` 2 chữ số."],
    [("machine", "Machine", "Máy"), ("mean", "Mean", "Trung bình"), ("std", "Standard deviation", "Độ lệch chuẩn"), ("cp", "Potential capability", "Năng lực tiềm năng"), ("cpk", "Real capability", "Năng lực thực tế"), ("advice", "What to do", "Việc cần làm")],
    "`machine` A → Z", "`machine` A → Z", _39,
    [("upper_side_only", "Checks the upper limit only: a machine that runs too thin looks perfect", "Chỉ xét giới hạn trên: máy tiện quá nhỏ trông hoàn hảo", R(_39, ('np.minimum(hi - g["mean"], g["mean"] - lo)', '(hi - g["mean"])'))),
     ("cp_only", "Decides with Cp and ignores that the process is not centred", "Kết luận bằng Cp, bỏ qua việc quy trình bị lệch tâm", R(_39, ("[cpk >= 1.33, cp >= 1.33]", "[cp >= 1.33, cpk >= 1.33]")))],
    ["Group once for mean and standard deviation.", "Cp asks: is the spread small enough? Cpk asks: and is it in the right place?"], ["Nhóm một lần để lấy trung bình và độ lệch chuẩn.", "Cp hỏi: độ dao động đủ nhỏ chưa? Cpk hỏi thêm: có đúng chỗ không?"])


def m40(rng, t):
    s = []
    for p in ("Basket", "Fork", "Frame"):
        for k, n in enumerate(("Cut", "Weld", "Paint")[: 3 if p != "Basket" else 2], 1):
            st = ri(rng, 400, 900)
            s.append((p, k, n, st, int(st * (.86 + .13 * f01(rng)))))
    return {"steps": DF(mix(rng, s), "product", "step_no", "step", "started", "good"), "orders": DF([(p, ri(rng, 10, 90) * 10) for p in ("Basket", "Fork", "Frame")], "product", "units_needed")}


_40 = """
    def solve(steps, orders):
        s = steps.sort_values(["product", "step_no"]).copy()
        s["y"] = s["good"] / s["started"]
        total = s.groupby("product")["y"].prod()
        worst = s.loc[s.groupby("product")["y"].idxmin()].set_index("product")["step"]
        o = orders.set_index("product")
        o["total_yield_pct"] = (total * 100).round(2)
        o["units_to_start"] = np.ceil((o["units_needed"] / total).round(6)).astype(int)
        o["expected_scrap"] = o["units_to_start"] - o["units_needed"]
        o["weakest_step"] = worst
        return o.reset_index().sort_values("product")
"""
P40 = P("python-040-units-to-start", "mfg-cost-yield", "How Many Units Do We Have to Start?", "Phải bắt đầu bao nhiêu sản phẩm?", "easy", ["yield", "prod"], KOVA,
    "The customer wants good units, and every step loses a few. Use last month's yield to plan the start quantity.", "Khách cần sản phẩm đạt, mà công đoạn nào cũng hao một ít. Hãy dùng yield tháng trước để lên số lượng bắt đầu.",
    [T("steps", ("product", TXT, "Product", "Sản phẩm"), ("step_no", INT, "Order of the step", "Thứ tự công đoạn"), ("step", TXT, "Step", "Công đoạn"), ("started", INT, "Units started last month", "Số bắt đầu tháng trước"), ("good", INT, "Good units last month", "Số đạt tháng trước")), T("orders", ("product", TXT, "Product", "Sản phẩm"), ("units_needed", INT, "Good units needed", "Số sản phẩm đạt cần có"))], m40,
    ["Yield of a step = good / started. `total_yield_pct` = **product** of the step yields × 100, 2 decimals.", "`units_to_start` = units needed / total yield (unrounded), rounded **up**.", "`expected_scrap` = units to start − units needed. `weakest_step` = step with the lowest yield."],
    ["Yield của một công đoạn = đạt / bắt đầu. `total_yield_pct` = **tích** yield các công đoạn × 100, 2 chữ số.", "`units_to_start` = số cần / yield tổng (chưa làm tròn), làm tròn **lên**.", "`expected_scrap` = số bắt đầu − số cần. `weakest_step` = công đoạn có yield thấp nhất."],
    [("product", "Product", "Sản phẩm"), ("units_needed", "Good units needed", "Số đạt cần có"), ("total_yield_pct", "Yield over all steps", "Yield qua mọi công đoạn"), ("units_to_start", "Units to start", "Số lượng bắt đầu"), ("expected_scrap", "Expected scrap", "Phế phẩm dự kiến"), ("weakest_step", "Weakest step", "Công đoạn yếu nhất")],
    "`product` A → Z", "`product` A → Z", _40,
    [("adds_percentage", "Adds the scrap rate instead of dividing by the yield: too few units", "Cộng thêm tỷ lệ phế phẩm thay vì chia cho yield: thiếu sản phẩm", R(_40, ('(o["units_needed"] / total)', '(o["units_needed"] * (2 - total))'))),
     ("average_yield", "Averages the step yields instead of multiplying them", "Lấy trung bình yield thay vì nhân", R(_40, ('["y"].prod()', '["y"].mean()')))],
    ["`groupby(…).prod()` multiplies the yields.", "`np.ceil` rounds up: half a frame does not exist."], ["`groupby(…).prod()` nhân các yield.", "`np.ceil` làm tròn lên: không có nửa khung xe."])


def m41(rng, t):
    st = [("Cut", 1, 270, 30), ("Weld", 2, ri(rng, 10, 30), ri(rng, 80, 120)), ("Paint", 3, ri(rng, 25, 45), ri(rng, 70, 110)), ("Assembly", 4, ri(rng, 300, 500), ri(rng, 60, 90))]
    n = {"Cut": ri(rng, 40, 70), "Weld": ri(rng, 20, 40), "Paint": ri(rng, 12, 26), "Assembly": ri(rng, 3, 9)}
    sc = [(s, pick(rng, ["dent", "wrong size", "bad weld", "scratch"])) for s, k in n.items() for _ in range(k)]
    return {"stations": DF([(a, b, c * 1000, d * 1000) for a, b, c, d in mix(rng, st)], "station", "step_no", "material_cost", "work_cost"), "scrapped": DF([(i + 1, *r) for i, r in enumerate(mix(rng, sc))], "frame_id", "station", "reason")}


_41 = """
    def solve(stations, scrapped):
        s = stations.sort_values("step_no").copy()
        s["cost_per_frame"] = (s["material_cost"] + s["work_cost"]).cumsum()
        n = scrapped["station"].value_counts()
        s["frames"] = s["station"].map(n).fillna(0).astype(int)
        s["scrap_cost"] = s["frames"] * s["cost_per_frame"]
        s["cost_share_pct"] = (s["scrap_cost"] / s["scrap_cost"].sum() * 100).round(1)
        return s[["station", "frames", "cost_per_frame", "scrap_cost", "cost_share_pct"]]
"""
P41 = P("python-041-cost-of-scrap", "mfg-cost-yield", "The Later the Scrap, the Higher the Cost", "Phế phẩm càng muộn càng đắt", "medium", ["scrap", "cumsum"], KOVA,
    "Cutting has the most scrap. Does it also cost the most? A frame that is thrown away after painting has already used material and work of every earlier station.", "Khâu cắt có nhiều phế phẩm nhất. Nó có tốn nhiều tiền nhất không? Một khung bị bỏ sau khi sơn đã dùng nguyên liệu và công của mọi trạm trước đó.",
    [T("stations", ("station", TXT, "Station", "Trạm"), ("step_no", INT, "Order (rows are not sorted)", "Thứ tự (dòng chưa sắp xếp)"), ("material_cost", INT, "Material added per frame (VND)", "Nguyên liệu thêm vào mỗi khung (VND)"), ("work_cost", INT, "Work added per frame (VND)", "Công thêm vào mỗi khung (VND)")), T("scrapped", ("frame_id", INT, "Scrapped frame", "Khung bị loại"), ("station", TXT, "Station after which it was thrown away", "Trạm mà sau đó khung bị bỏ"), ("reason", TXT, "Reason", "Lý do"))], m41,
    ["`cost_per_frame` = material + work of this station **and all earlier ones**.", "`scrap_cost` = frames × `cost_per_frame`.", "`cost_share_pct` = share of the total scrap cost, 1 decimal."],
    ["`cost_per_frame` = nguyên liệu + công của trạm này **và mọi trạm trước đó**.", "`scrap_cost` = số khung × `cost_per_frame`.", "`cost_share_pct` = tỷ trọng trong tổng chi phí phế phẩm, 1 chữ số."],
    [("station", "Station", "Trạm"), ("frames", "Frames scrapped", "Số khung bị loại"), ("cost_per_frame", "Money already spent per frame", "Tiền đã chi cho mỗi khung"), ("scrap_cost", "Cost of the scrap", "Chi phí phế phẩm"), ("cost_share_pct", "Share of the cost", "Tỷ trọng chi phí")],
    "order of the stations", "thứ tự các trạm", _41,
    [("own_station_only", "Counts only the cost added by the station itself", "Chỉ tính chi phí do chính trạm đó thêm vào", R(_41, (".cumsum()", ""))),
     ("material_only", "Forgets the work that went into the frame", "Quên phần công đã bỏ vào khung", R(_41, ('(s["material_cost"] + s["work_cost"])', '(s["material_cost"] + 0 * s["work_cost"])'))),
     ("unsorted_cumsum", "Accumulates in the order of the file, not of the process", "Cộng dồn theo thứ tự trong file, không theo quy trình", R(_41, ('stations.sort_values("step_no").copy()', "stations.copy()"), ("        return s[", '        s = s.sort_values("step_no")\n        return s[')))],
    ["Sort by `step_no`, then `cumsum`.", "`map` with `value_counts` brings the number of frames."], ["Sắp theo `step_no` rồi `cumsum`.", "`map` với `value_counts` mang về số khung."])


def m42(rng, t):
    rows, dem = [], []
    for ln in ("City", "Kids", "Mountain"):
        cyc = {s: ri(rng, 50, 80) for s in ("Weld", "Paint", "Assemble", "Inspect")}
        cyc[pick(rng, list(cyc))] = ri(rng, 95, 125)
        for s, c in cyc.items():
            n = 2 if s == "Assemble" else 1
            rows.append((ln, s, c * n, n))
        dem.append((ln, 450, ri(rng, 220, 420)))
    return {"stations": DF(mix(rng, rows), "line", "station", "cycle_s", "workplaces"), "demand": DF(dem, "line", "available_min", "units_per_day")}


_42 = """
    def solve(stations, demand):
        s = stations.copy()
        s["effective"] = s["cycle_s"] / s["workplaces"]
        b = s.sort_values(["effective", "station"], ascending=[False, True]).drop_duplicates("line").set_index("line")
        d = demand.set_index("line")
        sec = d["available_min"] * 60
        d["takt_s"] = (sec / d["units_per_day"]).round(1)
        d["bottleneck"] = b["station"]
        d["capacity"] = np.floor((sec / b["effective"]).round(6)).astype(int)
        d["missing_units"] = (d["units_per_day"] - d["capacity"]).clip(lower=0)
        return d.reset_index().sort_values("line")[["line", "takt_s", "bottleneck", "capacity", "missing_units"]]
"""
P42 = P("python-042-bottleneck-and-takt", "mfg-maintenance-planning", "Takt, Bottleneck and Missing Units", "Takt, bottleneck và số xe còn thiếu", "medium", ["bottleneck", "takt-time"], KOVA,
    "Can each line deliver what the customers order per day? Some stations have two workplaces that work in parallel.", "Mỗi chuyền có giao đủ số khách đặt mỗi ngày không? Một số trạm có hai vị trí làm việc song song.",
    [T("stations", ("line", TXT, "Line", "Chuyền"), ("station", TXT, "Station", "Trạm"), ("cycle_s", INT, "Seconds per unit at one workplace", "Số giây mỗi sản phẩm tại một vị trí"), ("workplaces", INT, "Parallel workplaces", "Số vị trí song song")), T("demand", ("line", TXT, "Line", "Chuyền"), ("available_min", INT, "Working minutes per day", "Số phút làm việc mỗi ngày"), ("units_per_day", INT, "Units ordered per day", "Số sản phẩm khách đặt mỗi ngày"))], m42,
    ["`takt_s` = available seconds / units ordered, 1 decimal.", "Effective cycle of a station = `cycle_s` / `workplaces`. `bottleneck` = station with the longest effective cycle (equal: alphabetically first).", "`capacity` = available seconds / effective cycle of the bottleneck, rounded **down**.", "`missing_units` = units ordered − capacity, at least 0."],
    ["`takt_s` = số giây có sẵn / số sản phẩm được đặt, 1 chữ số.", "Cycle hiệu dụng của trạm = `cycle_s` / `workplaces`. `bottleneck` = trạm có cycle hiệu dụng dài nhất (bằng nhau: đứng trước theo bảng chữ cái).", "`capacity` = số giây có sẵn / cycle hiệu dụng của bottleneck, làm tròn **xuống**.", "`missing_units` = số được đặt − capacity, tối thiểu 0."],
    [("line", "Line", "Chuyền"), ("takt_s", "Takt time in seconds", "Takt time tính bằng giây"), ("bottleneck", "Bottleneck", "Bottleneck"), ("capacity", "Units possible per day", "Số sản phẩm làm được mỗi ngày"), ("missing_units", "Units missing per day", "Số còn thiếu mỗi ngày")],
    "`line` A → Z", "`line` A → Z", _42,
    [("ignores_parallel", "Ignores the parallel workplaces and blames the wrong station", "Bỏ qua vị trí song song nên đổ lỗi nhầm trạm", R(_42, ('s["cycle_s"] / s["workplaces"]', 's["cycle_s"] * 1.0'))),
     ("average_cycle", "Calculates the capacity with the average of the stations", "Tính công suất bằng trung bình các trạm", R(_42, ('sec / b["effective"]', 'sec / s.groupby("line")["effective"].mean()')))],
    ["Divide by the workplaces first.", "Sort and `drop_duplicates(\"line\")` to keep the slowest station.", "Takt comes from the customer, cycle time from the station."], ["Chia cho số vị trí trước.", "Sắp xếp và `drop_duplicates(\"line\")` để giữ trạm chậm nhất.", "Takt đến từ khách, cycle time đến từ trạm."])


def m43(rng, t):
    m = [(f"M{i:02d}", pick(rng, [250, 400, 500]), ri(rng, 6, 20)) for i in range(1, ri(rng, 9, 13))]
    s = []
    for n, iv, h in m:
        r = pick(rng, [.4, .85, .95, 1.0, 1.3])
        s += [(n, pd.Timestamp("2026-06-30") - pd.Timedelta(days=int(iv * r / h) + 100), "service"), (n, pd.Timestamp("2026-06-30") - pd.Timedelta(days=int(iv * r / h)), "service")]
        if rng.random() < .5:
            s.append((n, pd.Timestamp("2026-06-28"), "repair"))
    return {"machines": DF(mix(rng, m), "machine", "interval_hours", "hours_per_day"), "jobs": DF(mix(rng, s), "machine", "job_date", "kind")}


_43 = """
    def solve(machines, jobs):
        today = pd.Timestamp("2026-06-30")
        last = jobs[jobs["kind"] == "service"].groupby("machine")["job_date"].max()
        d = machines.copy()
        d["last_service"] = d["machine"].map(last)
        d["hours_since"] = (today - d["last_service"]).dt.days * d["hours_per_day"]
        d["used_pct"] = (d["hours_since"] / d["interval_hours"] * 100).round(1)
        d["status"] = np.select([d["hours_since"] >= d["interval_hours"], d["hours_since"] >= 0.8 * d["interval_hours"]], ["Overdue", "Plan now"], "OK")
        return d.sort_values(["used_pct", "machine"], ascending=[False, True])[["machine", "last_service", "hours_since", "used_pct", "status"]]
"""
P43 = P("python-043-maintenance-due", "mfg-maintenance-planning", "Which Machine Needs Service First?", "Máy nào cần bảo trì trước?", "easy", ["preventive-maintenance", "dates"], KOVA,
    "Preventive maintenance follows running hours, not the calendar. Make the list for the maintenance team as of 30 June 2026.", "Bảo trì phòng ngừa đi theo giờ chạy, không theo lịch. Hãy lập danh sách cho đội bảo trì tính tới 30/6/2026.",
    [T("machines", ("machine", TXT, "Machine", "Máy"), ("interval_hours", INT, "Running hours allowed between two services", "Số giờ chạy cho phép giữa hai lần bảo trì"), ("hours_per_day", INT, "Running hours per day", "Số giờ chạy mỗi ngày")), T("jobs", ("machine", TXT, "Machine", "Máy"), ("job_date", DAY, "Date", "Ngày"), ("kind", TXT, "`service` or `repair`", "`service` hoặc `repair`"))], m43,
    ["`last_service` = latest job of the kind `service`. A repair does not replace a service.", "`hours_since` = days from `last_service` to 2026-06-30 × `hours_per_day`. `used_pct` = hours / interval × 100, 1 decimal.", "`status`: hours at or above the interval → `Overdue`; at or above 80% → `Plan now`; otherwise `OK`."],
    ["`last_service` = công việc `service` gần nhất. Sửa chữa không thay thế cho bảo trì.", "`hours_since` = số ngày từ `last_service` đến 2026-06-30 × `hours_per_day`. `used_pct` = số giờ / chu kỳ × 100, 1 chữ số.", "`status`: số giờ bằng hoặc vượt chu kỳ → `Overdue`; từ 80% → `Plan now`; còn lại `OK`."],
    [("machine", "Machine", "Máy"), ("last_service", "Last service", "Lần bảo trì gần nhất"), ("hours_since", "Running hours since", "Số giờ chạy từ đó"), ("used_pct", "Share of the interval", "Tỷ lệ chu kỳ đã dùng"), ("status", "Overdue, Plan now or OK", "Overdue, Plan now hoặc OK")],
    "`used_pct` descending, then `machine`", "`used_pct` giảm dần, rồi `machine`", _43,
    [("repair_resets", "Lets a repair reset the counter, so overdue machines look fine", "Để lần sửa chữa đặt lại bộ đếm nên máy quá hạn trông vẫn ổn", R(_43, ('jobs[jobs["kind"] == "service"]', "jobs"))),
     ("calendar_days", "Compares days with an interval in hours", "So số ngày với chu kỳ tính bằng giờ", R(_43, ('.dt.days * d["hours_per_day"]', ".dt.days")))],
    ["Filter the kind, then take the latest date per machine.", "Convert days to running hours before comparing."], ["Lọc loại công việc rồi lấy ngày gần nhất của mỗi máy.", "Đổi ngày sang giờ chạy trước khi so sánh."])

PY_PROBLEMS_3 = [P20, P21, P23, P22, P25, P24, P26, P27, P29, P28, P31, P30, P33, P32, P34, P35, P36, P37, P39, P38, P40, P41, P43, P42]
