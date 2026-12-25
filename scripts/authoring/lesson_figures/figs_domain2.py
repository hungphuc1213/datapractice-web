# scripts/authoring/lesson_figures/figs_domain2.py
"""Illustrations and case exhibits of the courses mkt-*, hrm-* and mfg-*."""

from __future__ import annotations

from figs_domain import _t
from kit import BRAND, GREEN, INK, MUTED, RED, W, bars, box, compare, flow, footnote, linechart, svg, text, title
from svg import ACCENT, BRAND_SOFT, GRID, LINE, RED_SOFT, circle, line, rect


def _steps(rows: list[tuple[str, str, str, bool]], y: float = 72, h: int = 32, gap: int = 7) -> tuple[str, float]:
    """Funnel as shrinking bars: (label, number, rate from the previous step, weak step?). The width is not to scale."""
    out = []
    n = len(rows)
    for i, (lb, v, rate, weak) in enumerate(rows):
        yy = y + i * (h + gap)
        w = 330 - i * (210 / (n - 1))
        out.append(text(150, yy + h / 2 + 4.5, lb, 12.5, INK, "end", 600))
        out.append(rect(164, yy, w, h, fill=RED if weak else BRAND, stroke="none", rx=6))
        out.append(text(164 + w / 2, yy + h / 2 + 4.5, v, 12.5, "#fff", "middle", 700))
        if rate:
            out.append(text(164 + w + 12, yy + h / 2 + 4.5, rate, 12, RED if weak else MUTED, weight=700 if weak else 400))
    return "".join(out), y + n * (h + gap)


def mkt_funnel() -> str:
    s, y = _steps([("Impressions", "500,000", "", False), ("Clicks", "5,000", "1.0%", False), ("Product page", "4,000", "80%", False), ("Cart", "800", "20%", False), ("Order", "100", "12.5% (last month 25%)", True)])
    return svg(W, int(y + 34), [*title("Find the step that got worse", "One campaign, one month. Bars are not to scale."), s, footnote("The ad did not change. The loss sits in the checkout.", y + 16)], "Marketing funnel with the weak step")


def models() -> str:
    b = title("One sale of 600,000 VND, three rules")
    for i, c in enumerate(("Video", "Search", "E-mail")):
        b.append(box(150 + i * 160, 50, 130, 34, c, "", "brand", head_size=12.5))
    for r, (m, v) in enumerate((("Last click", (0, 0, 600)), ("First click", (600, 0, 0)), ("Linear", (200, 200, 200)))):
        y = 104 + r * 44
        b.append(text(132, y + 19, m, 12.5, INK, "end", 700))
        for i, x in enumerate(v):
            b.append(rect(150 + i * 160, y, 130, 30, fill="#f5f3f4", stroke="none", rx=6))
            if x:
                b.append(rect(150 + i * 160, y, 130 * x / 600, 30, fill=ACCENT, stroke="none", rx=6))
            b.append(text(215 + i * 160, y + 20, f"{x},000" if x else "0", 12, INK, "middle", 700))
    b.append(footnote("Each row adds up to 600,000. Only the rule changes, not the customer.", 254))
    return svg(W, 272, b, "Last click, first click and linear")


def holdout() -> str:
    b = title("The holdout shows what happens without the campaign")
    b.append(bars(60, 62, 300, 150, ["Got the e-mail", "Holdout"], [2.4, 2.0], {0}, "{:g}%"))
    b.append(box(390, 84, 226, 96, "Effect: 0.4 points", "2.0% would have bought anyway. Only the difference belongs to the campaign.", "green"))
    b.append(footnote("Draw the holdout at random, before the first message is sent.", 256))
    return svg(W, 274, b, "Exposed group against holdout")


def intervals() -> str:
    b = title("Read the interval, not only the winner", "Difference between B and A in percentage points, 95% interval")
    x0, k = 300, 110
    for v in (-1, 0, 1, 2):
        b.append(line(x0 + v * k, 72, x0 + v * k, 212, stroke=INK if v == 0 else GRID, sw=1.6 if v == 0 else 1))
        b.append(text(x0 + v * k, 230, f"{v:+d}" if v else "0", 11.5, MUTED, "middle"))
    for i, (n, lo, hi, c, r) in enumerate((("Test 1", 0.4, 1.6, GREEN, "B is better"), ("Test 2", -0.3, 0.9, "#b57a10", "Not proven"), ("Test 3", -1.2, -0.3, RED, "B is worse"))):
        y = 94 + i * 44
        b.append(text(36, y + 4, n, 12.5, INK, weight=700))
        b.append(line(x0 + lo * k, y, x0 + hi * k, y, stroke=c, sw=5))
        b.append(circle(x0 + (lo + hi) / 2 * k, y, 6, fill=c))
        b.append(text(536, y + 4, r, 12.5, c, weight=700))
    b.append(footnote("An interval that contains 0 leaves both directions open.", 256))
    return svg(W, 274, b, "Three confidence intervals")


def retention() -> str:
    b = title("Compare cohorts at the same age", "Customers who bought again, % of the cohort")
    b.append(linechart(90, 80, 380, 140, [([30, 22, 19], BRAND, "January"), ([31, 23], ACCENT, ""), ([18], RED, "March: 18%")], ["M1", "M2", "M3"], vmin=10, vmax=35))
    b.append(text(280, 134, "February", 11.5, "#8a5d06", weight=700))
    b.append(text(82, 105, "30 / 31%", 11.5, INK, "end", 700))
    b.append(footnote("At M1, March lies 13 points below February: the voucher brought another kind of customer.", 266))
    return svg(W, 284, b, "Retention curves of three cohorts")


def headcount() -> str:
    b = title("Headcount is a snapshot", "Who counts on 31 March?")
    b.append(line(420, 66, 420, 212, stroke=RED, sw=2, dash="5 4"))
    b.append(text(420, 228, "31 March", 12, RED, "middle", 700))
    for i, (n, a, z, ok) in enumerate((("Hoa", 150, 560, True), ("Khoa", 220, 420, False), ("Lam", 440, 560, False), ("Mai", 180, 500, True))):
        y = 74 + i * 34
        b.append(text(36, y + 14, n, 12.5, INK, weight=700))
        b.append(rect(a, y, z - a, 20, fill=GREEN if ok else "#cfc7d2", stroke="none", rx=5))
        b.append(text(580, y + 14, "yes" if ok else "no", 12.5, GREEN if ok else MUTED, weight=700))
    b.append(footnote("Mai left in May and still counts in March. A query on leave_date IS NULL misses this case.", 256))
    return svg(W, 274, b, "Headcount on a given date")


def hiring() -> str:
    s, y = _steps([("Applied", "400", "", False), ("Screened", "120", "30%", False), ("Interviewed", "40", "33%", False), ("Offer", "10", "25%", False), ("Hired", "8", "80% offer acceptance", False)])
    return svg(W, int(y + 34), [*title("The hiring funnel", "Bars are not to scale."), s, footnote("Only at the last step does the candidate decide.", y + 16)], "Hiring funnel")


def clocks() -> str:
    b = title("One position, two clocks")
    for x, d, t in ((60, "1 March", "Position opened"), (300, "20 March", "Candidate applied"), (570, "10 April", "Offer accepted")):
        b.append(circle(x + 10, 92, 8, fill=BRAND))
        b.append(text(x + 10, 70, d, 12, INK, "middle", 700))
        b.append(text(x + 10, 118, t, 11.5, MUTED, "middle"))
    b.append(line(78, 92, 302, 92, stroke=LINE, sw=3))
    b.append(line(318, 92, 572, 92, stroke=LINE, sw=3))
    b.append(rect(70, 140, 510, 30, fill=BRAND, stroke="none", rx=6))
    b.append(text(325, 160, "Time to fill: 40 days", 12.5, "#fff", "middle", 700))
    b.append(rect(310, 180, 270, 30, fill=ACCENT, stroke="none", rx=6))
    b.append(text(445, 200, "Time to hire: 21 days", 12.5, "#fff", "middle", 700))
    return svg(W, 234, b, "Time to fill and time to hire")


def salary_range() -> str:
    b = title("Same salary, opposite situations", "Both earn 27 million")
    for i, (n, lo, hi) in enumerate((("Analyst", 20, 30), ("Senior", 28, 42))):
        y = 84 + i * 62
        X = lambda v: 130 + (v - 18) * 19.5  # noqa: E731
        b.append(text(112, y + 18, n, 12.5, INK, "end", 700))
        b.append(rect(X(lo), y, X(hi) - X(lo), 26, fill=BRAND_SOFT, stroke="none", rx=6))
        b.append(line(X((lo + hi) / 2), y - 4, X((lo + hi) / 2), y + 30, stroke=BRAND, sw=2))
        b.append(text(X(lo), y + 44, str(lo), 11, MUTED, "middle"))
        b.append(text(X((lo + hi) / 2), y + 44, f"{(lo + hi) // 2}", 11, BRAND, "middle", 700))
        b.append(text(X(hi), y + 44, str(hi), 11, MUTED, "middle"))
        b.append(circle(X(27), y + 13, 8, fill=GREEN if i == 0 else RED))
        b.append(text(X(hi) + 14 if i == 0 else X(hi) - 6, y + 17, "compa-ratio 1.08" if i == 0 else "0.77", 12, GREEN if i == 0 else RED, "start" if i == 0 else "end", 700))
    b.append(footnote("Line = midpoint of the range. Dot = salary. The senior is paid below the minimum.", 222))
    return svg(W, 240, b, "Salary ranges and compa-ratio")


def pay_gap() -> str:
    b = title("25% overall, 0% within each level", "Average salary in million VND")
    b.append(box(24, 74, 186, 84, "Junior", "80 women: 20\n40 men: 20", "white"))
    b.append(box(226, 74, 186, 84, "Senior", "20 women: 40\n60 men: 40", "white"))
    b.append(box(428, 74, 188, 84, "All levels", "women: 24\nmen: 32", "red"))
    b.append(text(117, 182, "gap 0%", 13, GREEN, "middle", 700))
    b.append(text(319, 182, "gap 0%", 13, GREEN, "middle", 700))
    b.append(text(522, 182, "gap 25%", 13, RED, "middle", 700))
    b.append(footnote("Equal work is paid equally. But only 20 of 80 seniors are women: look at promotion.", 212))
    return svg(W, 230, b, "Unadjusted and adjusted pay gap")


def enps() -> str:
    b = title("From answers to eNPS", "100 answers")
    x = 40
    for n, lb, sub, c, ink in ((20, "Detractors", "0 to 6", RED, "#fff"), (35, "Passives", "7 and 8", "#d9d2dc", INK), (45, "Promoters", "9 and 10", GREEN, "#fff")):
        w = 560 * n / 100
        b.append(rect(x + 1, 74, w - 2, 44, fill=c, stroke="none", rx=5))
        b.append(text(x + w / 2, 101, f"{n}%", 14, ink, "middle", 700))
        b.append(text(x + w / 2, 138, lb, 12, INK, "middle", 700))
        b.append(text(x + w / 2, 155, sub, 11.5, MUTED, "middle"))
        x += w
    b.append(box(200, 176, 240, 40, "eNPS = 45 − 20 = +25", "", "brand"))
    return svg(W, 236, b, "Promoters, passives and detractors")


def subtraction() -> str:
    b = title("One hidden team is not hidden")
    b.append(flow([("Department", "20 answers\naverage 7.0"), ("Team A", "17 answers\naverage 7.4"), ("The hidden three", "average 4.7")], 58, 84, ["brand", "brand", "red"], gap=54))
    b.append(text(223, 82, "−", 20, MUTED, "middle", 700))
    b.append(text(434, 82, "=", 20, MUTED, "middle", 700))
    b.append(footnote("(20 × 7.0 − 17 × 7.4) / 3 = 4.7. Hide a second group, or merge the small one.", 176))
    return svg(W, 194, b, "Finding a hidden value by subtraction")


def oee() -> str:
    b = title("Where 450 possible frames went", "One shift, ideal cycle 1 minute")
    for i, (lb, v, loss, n) in enumerate((("Planned time", 450, 0, ""), ("Run time", 405, 45, "−45 downtime"), ("Units made", 360, 45, "−45 speed"), ("Good units", 342, 18, "−18 quality"))):
        y = 72 + i * 40
        k = 380 / 450
        b.append(text(136, y + 20, lb, 12.5, INK, "end", 600))
        b.append(rect(150, y, v * k, 30, fill=GREEN if i == 3 else BRAND, stroke="none", rx=5))
        b.append(text(150 + v * k / 2, y + 20, str(v), 12.5, "#fff", "middle", 700))
        if loss:
            b.append(rect(150 + v * k + 1, y, loss * k, 30, fill=RED_SOFT, stroke="none", rx=4))
            b.append(text(540, y + 20, n, 12, RED, weight=700))
    b.append(footnote("OEE = 342 / 450 = 76%. Speed costs as much as the breakdown, but nobody sees it.", 254))
    return svg(W, 272, b, "OEE losses in units")


def pareto() -> str:
    b = title("Three defects, 83% of the cases", "Cases per month and cumulative share")
    lab, v = ["Scratches", "Loose bolt", "Crooked wheel", "Wrong label", "Other"], [90, 46, 30, 20, 14]
    b.append(bars(50, 78, 500, 140, lab, v, {0, 1, 2}))
    pts = []
    run = 0
    for i, x in enumerate(v):
        run += x
        pts.append((50 + 100 * i + 50, 218 - 140 * run / 200))
        b.append(circle(*pts[-1], 3.5, fill=INK))
        if i:
            b.append(line(*pts[-2], *pts[-1], stroke=INK, sw=1.6))
        if i > 1:
            b.append(text(pts[-1][0], pts[-1][1] - 9, f"{run / 2:.0f}%", 11.5, INK, "middle", 700))
    return svg(W, 252, b, "Pareto chart of defects")


def control() -> str:
    b = title("Control chart: when do you react?", "Tube length in mm, mean 50.0")
    vals = [50.1, 49.9, 50.2, 49.8, 50.0, 50.3, 49.9, 50.7, 50.0, 49.9, 50.1, 50.2, 50.1, 50.3, 50.2, 50.1, 50.2, 50.1]
    y = lambda v: 148 - (v - 50) * 92  # noqa: E731
    b.append(rect(60, y(50.6), 480, y(49.4) - y(50.6), fill="#f4faf6", stroke="none", rx=0))
    for v, t, c in ((50.6, "50.6", RED), (50.0, "50.0", MUTED), (49.4, "49.4", RED)):
        b.append(line(60, y(v), 540, y(v), stroke=c, sw=1.3, dash="5 4"))
        b.append(text(550, y(v) + 4, t, 11.5, c, weight=700))
    P = [(74 + i * 26.5, y(v)) for i, v in enumerate(vals)]
    b += [line(*p, *q, stroke=BRAND, sw=1.8) for p, q in zip(P, P[1:], strict=False)]
    b += [circle(*p, 6 if i == 7 else 4, fill=RED if i == 7 else ACCENT if i >= 10 else BRAND) for i, p in enumerate(P)]
    b.append(text(P[7][0], P[7][1] - 11, "outside: stop", 11.5, RED, "middle", 700))
    b.append(text(P[14][0], y(50.3) - 36 + 22, "8 on one side: shifted", 11.5, "#8a5d06", "middle", 700))
    b.append(footnote("Everything else is normal variation. Leave the machine alone.", 232))
    return svg(W, 250, b, "Control chart with two kinds of signal")


def bom() -> str:
    b = title("Multiply through the levels", "Spokes for 500 bicycles")
    b.append(flow([("500", "bicycles"), ("1,000", "wheels"), ("32,000", "spokes")], 72, 66, ["brand", "accent", "green"], gap=92))
    b.append(text(199, 96, "× 2", 14, INK, "middle", 700))
    b.append(text(441, 96, "× 32", 14, INK, "middle", 700))
    b.append(footnote("With a yield of 98%: 32,000 / 0.98 = 32,654 spokes.", 170))
    return svg(W, 188, b, "BOM explosion over two levels")


def variance() -> str:
    b = title("Who made the aluminium expensive?", "1,000 frames, million VND")
    k, y0 = 3.0, 226
    for i, (lb, lo, hi, c) in enumerate((("Standard cost", 240, 270, BRAND), ("Price", 270, 286, RED), ("Usage", 286, 304, RED), ("Actual cost", 240, 304, INK))):
        x = 60 + i * 134
        b.append(rect(x, y0 - (hi - 240) * k * 0.75, 96, (hi - lo) * k * 0.75, fill=c, stroke="none", rx=4))
        b.append(text(x + 48, y0 - (hi - 240) * k * 0.75 - 7, f"{hi}" if i in (0, 3) else f"+{hi - lo}", 12.5, INK, "middle", 700))
        b.append(text(x + 48, y0 + 18, lb, 12, INK, "middle"))
    b.append(line(40, y0, 600, y0, stroke=LINE))
    b.append(footnote("16 from the price (purchasing) + 18 from the usage (production) = 34. The axis starts at 240.", 268))
    return svg(W, 286, b, "Price and usage variance")


def bottleneck() -> str:
    b = title("The slowest station decides", "Seconds per bicycle at each station")
    v = [70, 85, 110, 60]
    b.append(bars(60, 76, 460, 140, ["Welding", "Painting", "Assembly", "Inspection"], v, {2}, ""))
    b += [text(60 + 115 * i + 57.5, 206, f"{x} s", 12.5, "#fff", "middle", 700) for i, x in enumerate(v)]
    ty = 216 - 140 * 90 / (110 * 1.12)
    b.append(line(60, ty, 530, ty, stroke=RED, sw=1.6, dash="6 4"))
    b.append(text(538, ty + 4, "Takt 90 s", 12, RED, weight=700))
    b.append(footnote("Capacity = 27,000 s / 110 s = 245 bicycles. A second paint cabin changes nothing.", 262))
    return svg(W, 280, b, "Cycle times against the takt time")


def attainment() -> str:
    b = title("200 of 200 units, and still only 75%")
    b.append(compare(("City: plan 100", ["Made 150, only 100 count", "50 units nobody ordered"]), ("Mountain: plan 100", ["Made 50, all 50 count", "50 customers are waiting"]), 52, tones=("accent", "red"), marks=("", "")))
    b.append(footnote("Schedule attainment = (100 + 50) / 200 = 75%.", 178))
    return svg(W, 196, b, "Schedule attainment per product")


EXHIBITS_2 = {
    "mkt-channels-funnel": ("case-campaigns", lambda: _t("Campaign report, June", ["Campaign", "Spend", "Clicks", "Orders", "Revenue"], [["Video", "60 m", "60,000", "300", "120 m"], ["Search", "40 m", "10,000", "400", "160 m"], ["Influencer", "50 m", "20,000", "200", "110 m"]], [120, 90, 100, 90, 110], sub="Million VND")),
    "mkt-attribution": ("case-journeys", lambda: _t("Three orders and their contacts", ["Order", "Contacts in order of time", "Amount"], [["A", "Video → Search → E-mail", "600"], ["B", "Search", "200"], ["C", "Video → E-mail", "400"]], [90, 260, 110], sub="Thousand VND")),
    "mkt-experiments": ("case-abtest", lambda: _t("Product page test, 14 days", ["Version", "Visitors", "Orders", "Conversion", "Refund rate"], [["A", "10,000", "400", "4.0%", "3.0%"], ["B", "10,000", "460", "4.6%", "6.5%"]], [100, 100, 90, 110, 120])),
    "mkt-retention-crm": ("case-cohorts", lambda: _t("Cohort retention, as of 30 April", ["Cohort", "Customers", "M1", "M2", "M3"], [["January", "1,000", "32%", "24%", "20%"], ["February", "1,200", "31%", "23%", ""], ["March", "2,500", "18%", "", ""]], [120, 120, 90, 90, 90])),
    "hrm-workforce": ("case-departments", lambda: _t("Workforce report, one year", ["Department", "1 January", "31 December", "Resigned", "Other departures"], [["Sales", "100", "100", "15", "5"], ["Tech", "200", "220", "14", "7"], ["Support", "50", "30", "12", "8"]], [120, 100, 120, 100, 140])),
    "hrm-recruitment": ("case-sources", lambda: _t("Recruitment by source, one year", ["Source", "Applicants", "Interviews", "Hires", "Cost", "Stayed 6 months"], [["Job board", "600", "60", "6", "90 m", "3"], ["Referral", "50", "20", "5", "25 m", "5"], ["Agency", "40", "24", "4", "200 m", "4"]], [100, 95, 95, 75, 80, 135], sub="Million VND")),
    "hrm-performance-pay": ("case-pay", lambda: _t("Average salary (number of people)", ["Level", "Women", "Men"], [["Junior", "20 m (60)", "20 m (20)"], ["Senior", "36 m (20)", "40 m (60)"]], [130, 150, 150], sub="Million VND per month")),
    "hrm-engagement-attrition": ("case-survey", lambda: _t("Survey result by team", ["Team", "Employees", "Answers", "Promoters", "Detractors"], [["Sales", "60", "50", "25", "10"], ["Tech", "80", "40", "10", "16"], ["Legal", "6", "4", "2", "1"]], [110, 110, 100, 110, 110])),
    "mfg-production-oee": ("case-lines", lambda: _t("Shift record, ideal cycle 1 minute", ["Line", "Planned min", "Run min", "Units", "Good units"], [["A", "480", "432", "400", "380"], ["B", "480", "360", "350", "343"], ["C", "480", "456", "300", "297"]], [80, 120, 110, 100, 120])),
    "mfg-quality-spc": ("case-defects", lambda: _t("Defects on 1,000 bicycles", ["Defect", "Cases", "Cost per case"], [["Scratches", "120", "20,000"], ["Wrong label", "40", "10,000"], ["Weld crack", "30", "300,000"], ["Loose bolt", "10", "50,000"]], [160, 110, 150], sub="VND")),
    "mfg-cost-yield": ("case-variance", lambda: _t("Material report, June", ["Material", "Standard kg", "Actual kg", "Standard price", "Actual price"], [["Aluminium", "3,000", "3,200", "90", "90"], ["Paint", "500", "480", "40", "50"], ["Tubes", "2,000", "2,000", "30", "27"]], [110, 110, 105, 120, 110], sub="Prices in thousand VND per kg")),
    "mfg-maintenance-planning": ("case-machines", lambda: _t("Machine report, one month", ["Machine", "Run hours", "Failures", "Repair hours"], [["Press", "400", "8", "8"], ["Welder", "400", "2", "40"], ["Paint", "400", "4", "12"]], [120, 120, 110, 130])),
}

FIGURES = {
    "mkt-channels-funnel": [("funnel", mkt_funnel, "## 1. ", "Marketing funnel with the weak step", "Phễu marketing và bước yếu")],
    "mkt-attribution": [("models", models, "## 1. ", "Three attribution models for one sale", "Ba mô hình attribution cho một đơn"), ("holdout", holdout, "## 4. ", "Exposed group against holdout", "Nhóm nhận e-mail và nhóm holdout")],
    "mkt-experiments": [("intervals", intervals, "## 4. ", "Three confidence intervals", "Ba khoảng tin cậy")],
    "mkt-retention-crm": [("retention", retention, "## 2. ", "Retention curves of three cohorts", "Đường retention của ba cohort")],
    "hrm-workforce": [("snapshot", headcount, "## 1. ", "Headcount on a given date", "Headcount tại một ngày")],
    "hrm-recruitment": [("funnel", hiring, "## 1. ", "Hiring funnel", "Phễu tuyển dụng"), ("clocks", clocks, "## 2. ", "Time to fill and time to hire", "Time to fill và time to hire")],
    "hrm-performance-pay": [("range", salary_range, "## 1. ", "Salary ranges and compa-ratio", "Khung lương và compa-ratio"), ("gap", pay_gap, "## 2. ", "Unadjusted and adjusted pay gap", "Chênh lệch lương trước và sau điều chỉnh")],
    "hrm-engagement-attrition": [("enps", enps, "## 1. ", "Promoters, passives and detractors", "Promoters, passives và detractors"), ("subtraction", subtraction, "## 4. ", "Finding a hidden value by subtraction", "Tìm giá trị bị ẩn bằng phép trừ")],
    "mfg-production-oee": [("losses", oee, "## 1. ", "OEE losses in units", "Tổn thất OEE theo số sản phẩm")],
    "mfg-quality-spc": [("pareto", pareto, "## 1. ", "Pareto chart of defects", "Biểu đồ Pareto các loại lỗi"), ("control", control, "## 3. ", "Control chart with two kinds of signal", "Control chart với hai loại tín hiệu")],
    "mfg-cost-yield": [("bom", bom, "## 1. ", "BOM explosion over two levels", "Bung BOM qua hai cấp"), ("variance", variance, "## 3. ", "Price and usage variance", "Price variance và usage variance")],
    "mfg-maintenance-planning": [("bottleneck", bottleneck, "## 3. ", "Cycle times against the takt time", "Cycle time so với takt time"), ("attainment", attainment, "## 4. ", "Schedule attainment per product", "Schedule attainment theo từng sản phẩm")],
}
