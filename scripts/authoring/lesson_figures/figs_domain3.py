# scripts/authoring/lesson_figures/figs_domain3.py
"""Illustrations and case exhibits of the courses sas-* and hlc-*."""

from __future__ import annotations

from figs_domain import _t
from figs_domain2 import _steps
from kit import BRAND, GREEN, INK, MUTED, RED, W, bars, box, flow, footnote, linechart, svg, text, title
from svg import ACCENT, BRAND_SOFT, GRID, LINE, RED_SOFT, circle, line, rect


def bridge() -> str:
    b = title("From 500 to 550 million", "MRR of one month, million VND")
    y0, k = 236, 0.95  # the axis starts at 440
    steps = [("Opening", 440, 500, BRAND, "500"), ("New", 500, 560, GREEN, "+60"), ("Reactivation", 560, 565, GREEN, "+5"), ("Expansion", 565, 600, GREEN, "+35"), ("Contraction", 590, 600, RED, "−10"), ("Churn", 550, 590, RED, "−40"), ("Closing", 440, 550, BRAND, "550")]
    for i, (lb, lo, hi, col, v) in enumerate(steps):
        x = 28 + i * 84
        b.append(rect(x, y0 - (hi - 440) * k, 66, (hi - lo) * k, fill=col, stroke="none", rx=3))
        b.append(text(x + 33, y0 - (hi - 440) * k - 7, v, 12.5, INK, "middle", 700))
        b.append(text(x + 33, y0 + 18, lb, 11.5, INK, "middle"))
    b.append(line(20, y0, 616, y0, stroke=LINE))
    b.append(footnote("Won 100, lost 50. Quick ratio = 100 / 50 = 2.0. The axis starts at 440.", 278))
    return svg(W, 296, b, "Bridge from opening to closing MRR")


def spread() -> str:
    b = title("One invoice, twelve months of service", "12 million VND, billed on 1 March")
    for i in range(12):
        x = 30 + i * 49
        b.append(rect(x, 168, 41, 30, fill=GREEN if i < 4 else BRAND_SOFT, stroke="none", rx=5))
        b.append(text(x + 20.5, 187, "1", 12.5, "#fff" if i < 4 else INK, "middle", 700))
        b.append(text(x + 20.5, 216, str((i + 2) % 12 + 1), 11.5, MUTED, "middle"))
    b.append(rect(30, 74, 41, 78, fill=ACCENT, stroke="none", rx=5))
    b.append(text(50.5, 117, "12", 14, "#fff", "middle", 700))
    b.append(text(84, 117, "Money received in March", 12.5, INK, weight=700))
    b.append(text(610, 158, "Revenue per month", 12, MUTED, "end"))
    b.append(footnote("At the end of June 4 million are earned (green) and 8 million are still deferred.", 246))
    return svg(W, 264, b, "A yearly invoice spread over the months")


def onboarding() -> str:
    s, y = _steps([("Signed up", "1,000", "", False), ("Created a project", "620", "62%", False), ("Invited a teammate", "280", "45%", True), ("Active in week 4", "95", "34%", False)])
    return svg(W, int(y + 34), [*title("Where do new users stop?", "Users who take each step. Bars are not to scale."), s, footnote("Activated = project created and teammate invited within 7 days: 28% of the sign-ups.", y + 16)], "Onboarding funnel")


def frequency() -> str:
    b = title("What stickiness is possible?", "DAU / MAU when a user comes back…")
    b.append(bars(24, 64, 600, 168, ["every workday", "twice a week", "once a week", "once a month"], [73, 29, 14, 3], None, "{:g}%", horizontal=True, label_w=150))
    b.append(footnote("Nodara has 25%: a typical user comes back a little less than twice a week.", 256))
    return svg(W, 274, b, "Stickiness by frequency of use")


def nrr() -> str:
    b = title("What happened to last year's customers?", "MRR of the customers of June 2025, million VND")
    y0, k = 238, 1.2
    for i, (lb, lo, hi, col, v) in enumerate((("June 2025", 0, 100, BRAND, "100"), ("Churn", 88, 100, RED, "−12"), ("Contraction", 85, 88, RED, "−3"), ("GRR", 0, 85, ACCENT, "85%"), ("Expansion", 85, 107, GREEN, "+22"), ("NRR", 0, 107, BRAND, "107%"))):
        x = 34 + i * 98
        b.append(rect(x, y0 - hi * k, 76, (hi - lo) * k, fill=col, stroke="none", rx=3))
        b.append(text(x + 38, y0 - hi * k - 7, v, 12.5, INK, "middle", 700))
        b.append(text(x + 38, y0 + 18, lb, 12, INK, "middle"))
    b.append(line(24, y0, 616, y0, stroke=LINE))
    b.append(footnote("New customers of the last 12 months are not in this picture.", 280))
    return svg(W, 298, b, "From last year's MRR to GRR and NRR")


def cohort() -> str:
    b = title("Which share still pays?", "% of each cohort, by months since the start")
    data = [("January", (100, 82, 74, 70, 68, 67)), ("February", (100, 80, 72, 69, 66)), ("March", (100, 88, 82, 79)), ("April", (100, 89, 83)), ("May ", (100, 90)), ("June", (100,))]
    for j in range(6):
        b.append(text(170 + j * 76, 82, f"M{j}", 12, MUTED, "middle", 700))
    for i, (n, vals) in enumerate(data):
        y = 92 + i * 30
        b.append(text(118, y + 19, n, 12.5, INK, "end", 700))
        for j in range(6):
            x = 134 + j * 76
            if j < len(vals):
                op = 0.12 + (vals[j] - 60) / 40 * 0.6
                b.append(rect(x, y, 72, 27, fill=BRAND, stroke="none", rx=4, opacity=round(op, 2)))
                b.append(text(x + 36, y + 18, str(vals[j]), 12.5, INK, "middle", 700))
            else:
                b.append(rect(x, y, 72, 27, fill="#fff", stroke=LINE, rx=4, dash="3 3"))
    b.append(rect(208, 89, 76, 153, fill="none", stroke=ACCENT, sw=2, rx=6))
    b.append(footnote("Column M1: from 80 to 82% before March, 88 to 90% after. Dashed cells have not happened yet.", 298))
    return svg(W, 316, b, "Cohort retention table")


def payback() -> str:
    b = title("A customer pays back after ten months", "Cumulative result of one customer, million VND")
    vals = [-8 + 0.8 * m for m in range(0, 16)]
    b.append(linechart(80, 74, 470, 160, [(vals, BRAND, "")], [str(m) if m % 5 == 0 else "" for m in range(16)], vmin=-8, vmax=4, dots=False))
    y = lambda v: 234 - 160 * (v + 8) / 12  # noqa: E731
    b.append(line(80, y(0), 550, y(0), stroke=INK, sw=1.4, dash="5 4"))
    for m, col, t, dy, anchor in ((6, RED, "leaves in month 6: −3.2", 22, "start"), (10, GREEN, "break-even: month 10", -14, "end")):
        px = 80 + 470 * m / 15
        b.append(circle(px, y(-8 + 0.8 * m), 5.5, fill=col))
        b.append(text(px + (10 if anchor == "start" else -8), y(-8 + 0.8 * m) + dy, t, 12, col, anchor, 700))
    for v, t in ((-8, "−8"), (0, "0"), (4, "+4")):
        b.append(text(70, y(v) + 4, t, 11.5, MUTED, "end"))
    b.append(text(560, 250, "months", 11.5, MUTED))
    b.append(footnote("CAC 8 million, gross profit 0.8 million per month.", 278))
    return svg(W, 296, b, "Cumulative result and payback")


def price() -> str:
    b = title("Is the new price really better?", "Difference in revenue per visitor, new price − old price, 95% interval")
    x = lambda v: 230 + (v + 500) * 0.125  # noqa: E731
    for v in (-500, 0, 500, 1000, 1500, 2000, 2500):
        b.append(line(x(v), 76, x(v), 178, stroke=INK if v == 0 else GRID, sw=1.6 if v == 0 else 1))
        b.append(text(x(v), 196, f"{v:+,}" if v else "0", 11, MUTED, "middle"))
    for i, (n, lo, hi, col, note) in enumerate((("10,000 visitors each", -412, 2252, ACCENT, "not clear yet"), ("40,000 visitors each", 254, 1586, GREEN, "better"))):
        y = 100 + i * 50
        b.append(text(30, y + 1, n, 12.5, INK, weight=700))
        b.append(text(30, y + 18, note, 12, "#8a5d06" if i == 0 else GREEN, weight=700))
        b.append(line(x(lo), y, x(hi), y, stroke=col, sw=5))
        b.append(circle(x(920), y, 6.5, fill=col))
    b.append(footnote("The difference is 920 VND both times. Only the amount of data has changed.", 224))
    return svg(W, 242, b, "Two confidence intervals for the same difference")


def leadtime() -> str:
    b = title("Booked long ago, missed more often", "No-show rate by days between booking and visit")
    b.append(bars(60, 74, 520, 150, ["0–1 day", "2–7 days", "8–14 days", "over 14 days"], [6, 12, 19, 29], {3}, "{:g}%"))
    return svg(W, 262, b, "No-show rate by lead time")


def queue() -> str:
    b = title("Enough doctors for the day, not for the morning", "Patients per hour, capacity 12")
    arr, q = [16, 19, 17, 12, 7, 9, 6, 4], [4, 11, 16, 16, 11, 8, 2, 0]
    y0, k = 226, 6.6
    for i, (a, w) in enumerate(zip(arr, q, strict=True)):
        x = 40 + i * 70
        b.append(rect(x, y0 - a * k, 26, a * k, fill=BRAND, stroke="none", rx=3))
        b.append(rect(x + 28, y0 - w * k, 26, max(w * k, 1), fill=ACCENT, stroke="none", rx=3))
        b.append(text(x + 13, y0 - a * k - 5, str(a), 11, MUTED, "middle"))
        b.append(text(x + 41, y0 - w * k - 5, str(w), 11, "#8a5d06", "middle", 700))
        b.append(text(x + 27, y0 + 17, f"{8 + i}:00", 11.5, INK, "middle"))
    b.append(line(34, y0 - 12 * k, 598, y0 - 12 * k, stroke=RED, sw=1.6, dash="6 4"))
    b.append(text(604, y0 - 12 * k + 4, "12", 12, RED, weight=700))
    b.append(line(34, y0, 598, y0, stroke=LINE))
    for x, c, t in ((330, BRAND, "Arrivals"), (440, ACCENT, "Still waiting")):
        b.append(rect(x, 70, 12, 12, fill=c, stroke="none", rx=2))
        b.append(text(x + 18, 80, t, 12, INK))
    b.append(footnote("90 patients arrive and 96 could be treated, but 16 people are waiting at 11:00.", 268))
    return svg(W, 286, b, "Arrivals, capacity and queue by hour")


def clip() -> str:
    b = title("Only the nights in June count")
    x = lambda d: 90 + (d + 6) * 11.6  # day 1 = 1 June  # noqa: E731
    b.append(rect(x(1), 60, x(31) - x(1), 138, fill="#f4faf6", stroke="none", rx=0))
    for d, t in ((1, "1 June"), (31, "1 July")):
        b.append(line(x(d), 60, x(d), 198, stroke=MUTED, sw=1.4, dash="5 4"))
        b.append(text(x(d), 216, t, 11.5, MUTED, "middle"))
    for i, (n, a, z, k) in enumerate((("A", -3, 3, 2), ("B", 10, 14, 4), ("C", 27, 35, 4))):
        y = 76 + i * 40
        b.append(text(44, y + 17, n, 13, INK, "middle", 700))
        b.append(rect(x(a), y, x(z) - x(a), 25, fill="#d9d2da", stroke="none", rx=5))
        lo, hi = max(a, 1), min(z, 31)
        b.append(rect(x(lo), y, x(hi) - x(lo), 25, fill=GREEN, stroke="none", rx=5))
        b.append(text(576, y + 17, f"{k} nights", 12.5, INK, weight=700))
    b.append(footnote("Grey nights belong to May or July. June has 2 + 4 + 4 = 10 patient days.", 244))
    return svg(W, 262, b, "Hospital stays cut to one month")


def occupancy() -> str:
    b = title("The last few percent are expensive", "Waiting for a bed compared with an occupancy of 50% (simple queueing model)")
    rho = [50, 60, 70, 80, 85, 90, 95]
    b.append(bars(50, 76, 540, 156, [f"{r}%" for r in rho], [round(r / (100 - r), 1) for r in rho], {5, 6}, "{:g}×"))
    b.append(footnote("From 90 to 95% the wait more than doubles. Real wards differ, but the shape is the same.", 278))
    return svg(W, 296, b, "Waiting time by occupancy")


def riskmix() -> str:
    b = title("The same yardstick for different patients", "1,000 patients per hospital")
    for i, (n, lo, hi, obs, exp, col) in enumerate((("Hospital A", 400, 600, 45, 52, GREEN), ("Hospital B", 900, 100, 23, 17, RED))):
        y = 84 + i * 84
        b.append(text(30, y + 20, n, 13, INK, weight=700))
        b.append(rect(130, y, 290 * lo / 1000, 32, fill=BRAND_SOFT, stroke="none", rx=5))
        b.append(rect(130 + 290 * lo / 1000, y, 290 * hi / 1000, 32, fill=BRAND, stroke="none", rx=5))
        b.append(text(130 + 145 * lo / 1000, y + 21, str(lo), 12.5, INK, "middle", 700))
        b.append(text(130 + 290 * lo / 1000 + 145 * hi / 1000, y + 21, str(hi), 12.5, "#fff", "middle", 700))
        b.append(text(440, y + 13, f"Expected {exp}, observed {obs}", 12, INK))
        b.append(text(440, y + 32, f"O/E = {obs / exp:.2f}", 13, col, weight=700))
    for x, c, t in ((130, BRAND_SOFT, "Low risk (1%)"), (260, BRAND, "High risk (8%)")):
        b.append(rect(x, 132, 12, 12, fill=c, stroke="none", rx=2))
        b.append(text(x + 18, 142, t, 12, MUTED))
    b.append(footnote("A has the higher mortality (4.5% against 2.3%) and the better result.", 238))
    return svg(W, 256, b, "Expected and observed deaths in two hospitals")


def privacy() -> str:
    b = title("Hiding one cell is not enough", "Patients in one district")
    rows = [("Asthma", "14", "hidden"), ("Diabetes", "22", "22"), ("Epilepsy", "<5", "<5"), ("Hypertension", "30", "30"), ("Total", "69", "69")]
    for k, (hd, x) in enumerate((("One cell hidden", 200), ("Two cells hidden", 420))):
        b.append(rect(x, 70, 190, 30, fill=RED_SOFT if k == 0 else "#dff2e7", stroke="none", rx=6))
        b.append(text(x + 95, 90, hd, 12.5, RED if k == 0 else GREEN, "middle", 700))
    for i, (n, a, c) in enumerate(rows):
        y = 106 + i * 27
        b.append(text(180, y + 17, n, 12.5, INK, "end", 700 if n == "Total" else 400))
        for x, v in ((200, a), (420, c)):
            odd = v in ("<5", "hidden")
            b.append(rect(x, y, 190, 24, fill="#efe9ee" if odd else "#fff", stroke=LINE, rx=4))
            b.append(text(x + 95, y + 17, v, 12.5, INK, "middle", 700 if odd or n == "Total" else 400))
    b.append(text(295, 262, "69 − 14 − 22 − 30 = 3", 12.5, RED, "middle", 700))
    b.append(text(515, 262, "17 for two cells", 12.5, GREEN, "middle", 700))
    return svg(W, 280, b, "Protecting small numbers in a table")


def journey() -> str:
    b = title("Five steps until the money arrives")
    b.append(flow([("Treatment", "day 0"), ("Coding", "day 3"), ("Claim sent", "day 10"), ("Decision", "day 40"), ("Payment", "day 55")], 56, 66, ["brand", "accent", "brand", "accent", "green"], gap=20))
    b.append(box(150, 150, 170, 52, "Wrong code", "made here…", "red"))
    b.append(box(394, 150, 196, 52, "Denied", "…discovered five weeks later", "red"))
    b.append(line(322, 176, 390, 176, stroke=RED, sw=1.8, dash="5 4", arrow=True))
    b.append(footnote("The days are an example. Each insurer has its own deadlines.", 230))
    return svg(W, 248, b, "The journey of a claim")


def ageing() -> str:
    b = title("How old are the unpaid invoices?", "Receivables on 30 June, billion VND")
    b.append(bars(60, 74, 520, 150, ["0–30 days", "31–60 days", "61–90 days", "over 90 days"], [6.0, 3.6, 1.5, 2.4], {3}, "{:.1f}"))
    b.append(footnote("Total 13.5 billion. 2.4 billion (18%) is older than 90 days.", 266))
    return svg(W, 284, b, "Receivables by age")


EXHIBITS_3 = {
    "sas-subscription-revenue": ("case-movements", lambda: _t("MRR movements of two months", ["Month", "Opening", "New", "Expansion", "Contraction", "Churn"], [["May ", "400", "40", "20", "5", "15"], ["June", "440", "90", "10", "10", "60"]], [80, 95, 80, 105, 110, 80], sub="Million VND")),
    "sas-activation-usage": ("case-onboarding", lambda: _t("Onboarding by source, users with a full 7 days", ["Source", "Signed up", "Created a project", "Activated", "Paid"], [["Ads", "800", "400", "120", "24"], ["Search", "300", "210", "120", "24"], ["Referral", "100", "85", "60", "18"]], [110, 100, 140, 100, 80])),
    "sas-retention-churn": ("case-segments", lambda: _t("Customers of June 2025, one year later", ["Segment", "Customers", "Still paying", "MRR 2025", "Churn", "Contraction", "Expansion"], [["Enterprise", "20", "19", "400", "20", "0", "100"], ["Small", "200", "140", "200", "60", "10", "20"]], [95, 85, 95, 85, 65, 95, 85], sub="MRR in million VND")),
    "sas-growth-economics": ("case-growth-channels", lambda: _t("Growth report, one quarter", ["Channel", "Total cost", "New customers", "ARPA", "Monthly churn"], [["Partner", "240 m", "40", "1.0 m", "2%"], ["Search", "200 m", "50", "0.5 m", "4%"], ["Events", "360 m", "30", "2.0 m", "5%"]], [100, 100, 120, 90, 120], sub="VND, gross margin 80% for all")),
    "hlc-patient-access": ("case-clinics", lambda: _t("Appointments on an average day", ["Clinic", "Slots", "Booked", "Cancelled in time", "Came"], [["Eye clinic", "40", "44", "4", "32"], ["Cardiology", "30", "33", "3", "27"], ["Dermatology", "50", "60", "10", "35"]], [120, 80, 90, 140, 80])),
    "hlc-beds-capacity": ("case-wards", lambda: _t("Bed report, June (30 days)", ["Ward", "Beds", "Patient days", "Discharges"], [["Internal medicine", "30", "855", "150"], ["Surgery", "25", "600", "120"], ["Maternity", "20", "330", "110"]], [130, 90, 130, 120])),
    "hlc-quality-safety": ("case-hospitals", lambda: _t("Three hospitals, one year", ["Hospital", "Low-risk patients", "High-risk patients", "Deaths"], [["North", "800", "200", "35"], ["Central", "300", "700", "66"], ["Island", "90", "10", "3"]], [110, 150, 150, 90], sub="Overall mortality: low risk 1%, high risk 10%")),
    "hlc-claims-revenue": ("case-claims", lambda: _t("Claims by insurer, one quarter", ["Insurer", "Sent", "Decided", "Denied", "Decided value", "Denied value"], [["Public fund", "600", "500", "25", "1,000", "50"], ["Alpha Care", "200", "150", "30", "600", "210"], ["Beta Life", "100", "40", "4", "200", "20"]], [110, 70, 85, 80, 115, 110], sub="Value in million VND")),
}

# (name, function, heading before the picture, alt EN, alt VI): the pictures are already linked in the lessons.
FIGURES = {
    "sas-subscription-revenue": [("bridge", bridge, "## ", "From opening MRR to closing MRR", "Từ MRR đầu tháng đến MRR cuối tháng"), ("spread", spread, "## ", "One yearly invoice spread over twelve months", "Một hóa đơn năm chia đều cho mười hai tháng")],
    "sas-activation-usage": [("onboarding", onboarding, "## ", "Where new users stop", "Người dùng mới dừng lại ở bước nào"), ("frequency", frequency, "## ", "A reasonable stickiness depends on the job of the user", "Stickiness hợp lý tùy theo công việc của người dùng")],
    "sas-retention-churn": [("nrr", nrr, "## ", "From last year's 100 million to NRR and GRR", "Từ 100 triệu của năm trước đến NRR và GRR"), ("cohort", cohort, "## ", "Retention table by cohort", "Bảng retention theo cohort")],
    "sas-growth-economics": [("payback", payback, "## ", "A customer pays back after ten months", "Một khách hàng hoàn vốn sau mười tháng"), ("price", price, "## ", "The same difference with two levels of certainty", "Cùng một chênh lệch, hai mức độ chắc chắn")],
    "hlc-patient-access": [("leadtime", leadtime, "## ", "The earlier the booking, the more often it is missed", "Đặt hẹn càng sớm thì càng dễ vắng"), ("queue", queue, "## ", "Arrivals and queue by hour", "Số người đến và hàng đợi theo giờ")],
    "hlc-beds-capacity": [("clip", clip, "## ", "Only the part of the stay in June counts", "Chỉ tính phần nằm viện trong tháng 6"), ("occupancy", occupancy, "## ", "Waiting for a bed grows quickly when a ward is nearly full", "Thời gian chờ giường tăng nhanh khi khoa gần đầy")],
    "hlc-quality-safety": [("riskmix", riskmix, "## ", "Two hospitals with a different mix of patients", "Hai bệnh viện có cơ cấu bệnh nhân khác nhau"), ("privacy", privacy, "## ", "A hidden cell can be calculated from the total", "Ô bị ẩn vẫn tính ngược được từ tổng")],
    "hlc-claims-revenue": [("journey", journey, "## ", "From treatment to payment", "Từ điều trị đến khi nhận được tiền"), ("ageing", ageing, "## ", "Receivables by age", "Khoản phải thu theo tuổi nợ")],
}
