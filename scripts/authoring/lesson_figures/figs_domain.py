# scripts/authoring/lesson_figures/figs_domain.py
"""Illustrations for the domain knowledge courses (ecm-*, bnk-*, scm-*) and the exhibits of their case quizzes."""

from __future__ import annotations

from kit import BRAND, GREEN, INK, MUTED, RED, W, bars, box, compare, flow, footnote, funnel, linechart, matrix, svg, text, title
from svg import LANG, BRAND_SOFT, GREEN_SOFT, RED_SOFT, line, rect, table


def _t(heading: str, header: list[str], rows: list[list[str]], colw: list[int], fills=None, sub: str | None = None, note: str = "") -> str:
    b = title(heading, sub)
    top = 72 if sub else 54
    b.append(table((W - sum(colw)) / 2, top, header, rows, colw, rowh=28, fills=fills, size=12.5))
    h = top + 28 * (len(rows) + 1) + 18
    if note:
        b.append(footnote(note, h + 8))
        h += 26
    return svg(W, h, b, heading)


def waterfall() -> str:
    b = title("From GMV to contribution margin", "Lumo Mart, one month, billion VND")
    steps = [("GMV", 0, 100, INK), ("Cancelled", 82, 100, RED), ("Vouchers", 76, 82, RED), ("Refunds", 68, 76, RED), ("Net revenue", 0, 68, BRAND), ("Goods", 24, 68, RED), ("Ship + fee", 17, 24, RED), ("Marketing", 9, 17, RED), ("Contribution", 0, 9, GREEN)]
    y0, h = 248, 156
    for i, (lb, lo, hi, col) in enumerate(steps):
        x = 24 + i * 66
        b.append(rect(x + 6, y0 - h * hi / 100, 50, h * (hi - lo) / 100, fill=col, stroke="none", rx=3))
        b.append(text(x + 31, y0 - h * hi / 100 - 6, f"{hi - lo if lo else hi}" if lo == 0 else f"−{hi - lo}", 11.5, INK, "middle", 700))
        b.append(text(x + 31, y0 + 17, lb, 10.5, MUTED, "middle"))
    b.append(line(24, y0, W - 24, y0))
    b.append(footnote("100 of GMV leaves 9 to pay for people, rent and profit.", 288))
    return svg(W, 306, b, "Waterfall from GMV to contribution margin")


def baseline() -> str:
    b = title("What the promotion really added", "Units per day")
    b.append(linechart(50, 78, 450, 150, [([100, 102, 99, 101, 180, 195, 170, 66, 70, 78], BRAND, "Sales"), ([100, 102, 99, 101, 101, 101, 101, 101, 101, 101], MUTED, "Baseline")], [f"D{i}" for i in range(1, 11)], vmin=40, vmax=210))
    b.append(footnote("The dip from day 8 is demand pulled forward: subtract it from the gain.", 272))
    return svg(W, 290, b, "Sales against the baseline")


def stock_matrix() -> str:
    b = title("Sell-through and cover tell you what to do")
    b.append(matrix(70, 52, 520, 180, "Weeks of cover", "Sell-through", [("Reorder now", "sells fast, little stock left", "red"), ("Healthy", "sells fast, well stocked", "green"), ("Check the range", "sells slowly, little stock", "grey"), ("Mark down", "sells slowly, too much stock", "accent")]))
    return svg(W, 280, b, "Four stock situations")


def maturity() -> str:
    b = title("June has not finished its 30 days", "Return rate by delivery month, as seen on 30 June")
    b.append(bars(60, 84, 500, 140, ["Mar", "Apr", "May", "Jun"], [11.8, 12.1, 12.4, 4.9], {3}, "{:g}%"))
    b.append(footnote("Compare only cohorts whose return window is closed.", 268))
    return svg(W, 286, b, "Immature cohorts look better than they are")


def bank_model() -> str:
    b = title("Where a bank's income comes from")
    b.append(flow([("Depositors", "receive 3.4%"), ("Bank", "keeps the difference"), ("Borrowers", "pay 9.1%")], 58, 78, ["grey", "brand", "accent"], gap=60))
    b.append(box(24, 164, 286, 58, "Net interest income", "interest received − interest paid", "green"))
    b.append(box(330, 164, 286, 58, "Fee income", "cards, transfers, insurance", "green"))
    b.append(footnote("Credit losses and operating costs are paid out of these two streams.", 250))
    return svg(W, 268, b, "Interest margin and fees")


def dpd_buckets() -> str:
    b = title("Days past due: the road to a bad loan")
    b.append(flow([("Current", "0 days"), ("Early", "1 to 30"), ("Watch", "31 to 90"), ("NPL", "over 90")], 58, 78, ["green", "accent", "accent", "red"]))
    b.append(footnote("Roll rate: share of a bucket that moves to the next one in a month.", 168))
    return svg(W, 188, b, "From current to non-performing")


def payment_funnel() -> str:
    b = title("A payment can fail at every step")
    b.append(funnel(100, 54, 380, [("Attempts", 1000), ("Passed the risk check", 960), ("Approved by the bank", 870), ("Settled", 861)]))
    b.append(footnote("Success rate = 861 / 1,000 = 86.1%. Each loss has a different owner.", 240))
    return svg(W, 258, b, "Payment funnel")


def el_parts() -> str:
    b = title("Expected loss has three parts")
    for i, (h, d, tone) in enumerate([("PD", "How likely is default?\n4%", "accent"), ("LGD", "What share is lost?\n45%", "red"), ("EAD", "How much is owed then?\n200 million", "brand")]):
        b.append(box(24 + i * 152, 58, 130, 92, h, d, tone))
        b.append(text(24 + i * 152 + 141, 110, "×" if i < 2 else "=", 20, MUTED, "middle", 700))
    b.append(box(490, 58, 126, 92, "EL", "3.6 million", "green"))
    b.append(footnote("The loan price must cover the expected loss, the cost of funds and the cost of service.", 180))
    return svg(W, 200, b, "PD times LGD times EAD")


def lead_legs() -> str:
    b = title("Lead time is a chain", "Median days per leg")
    b.append(flow([("Order", "confirmed"), ("Warehouse", "1.2 days"), ("Line haul", "1.0 day"), ("Last mile", "0.8 day"), ("Door", "delivered")], 74, 74, ["grey", "accent", "brand", "brand", "green"], gap=20))
    b.append(footnote("The longest leg here is waiting in the warehouse, not driving.", 180))
    return svg(W, 200, b, "Legs of the lead time")


def reorder() -> str:
    b = title("Reorder point protects the lead time")
    b.append(linechart(60, 62, 430, 170, [([300, 240, 180, 120, 300, 240, 180, 120, 300, 240], BRAND, "Stock"), ([180] * 10, "#b57a10", "Reorder point"), ([60] * 10, RED, "Safety stock")], [f"D{i}" for i in range(1, 11)], vmin=0, vmax=310, dots=False))
    b.append(footnote("Order when stock reaches 180. The delivery arrives two days later, before the buffer is used.", 276))
    return svg(W, 294, b, "Stock level, reorder point and safety stock")


def bias_wape() -> str:
    b = title("Same error, different problem", "Forecast minus actual, six months")
    b.append(compare(("Planner A: +10 +12 +8 +11 +9 +10", ["Always too high: bias +10%", "WAPE 10%", "Fix: lower the level"]), ("Planner B: +10 −12 +8 −11 +9 −4", ["Ups and downs cancel: bias 0%", "WAPE 9%", "Fix: a better model or more buffer"]), 72, tones=("red", "accent"), marks=("", "")))
    return svg(W, 216, b, "Bias against random error")


def cost_iceberg() -> str:
    b = title("Three routes with the same cost", "Route cost 900,000 VND, 30 stops")
    b.append(bars(20, 70, 560, 130, ["95% first attempt", "80% first attempt", "60% first attempt"], [31600, 37500, 50000], {2}, "{:,.0f}", horizontal=True, label_w=130))
    b.append(footnote("Cost per successful delivery (VND) = route cost / parcels really delivered.", 232))
    return svg(W, 252, b, "Failed attempts raise the cost per delivery")


R, G, S = RED_SOFT, GREEN_SOFT, BRAND_SOFT
EXHIBITS = {
    "ecm-business-model": ("case-channels", lambda: _t("Channel report, May", ["Channel", "GMV", "Net revenue", "Contribution"], [["App", "50 bn", "36 bn", "4.0 bn"], ["Website", "30 bn", "24 bn", "3.6 bn"], ["Social", "40 bn", "18 bn", "−0.9 bn"]], [130, 130, 130, 130])),
    "ecm-promotion-basket": ("case-promo", lambda: _t("Weekend promotion: coffee", ["", "Normal weekend", "Promotion"], [["Price", "100,000", "80,000"], ["Cost of one pack", "60,000", "60,000"], ["Packs sold", "500", "900"], ["Banner cost", "0", "2,000,000"]], [160, 150, 150], sub="VND")),
    "ecm-assortment-inventory": ("case-stock", lambda: _t("Stock report, last 4 weeks", ["Product", "Units sold", "Closing stock"], [["Rice cooker", "400", "100"], ["Air fryer", "200", "300"], ["Blender", "20", "480"], ["Toaster", "0", "150"]], [160, 130, 140])),
    "ecm-returns-sellers": ("case-returns", lambda: _t("Fashion returns by reason", ["Reason", "Share of returns", "Last year"], [["Wrong size", "48%", "31%"], ["Not as described", "22%", "24%"], ["Damaged", "18%", "27%"], ["Changed my mind", "12%", "18%"]], [180, 140, 120])),
    "bnk-business-model": ("case-bank", lambda: _t("Two banks, one year", ["", "Bank North", "Bank South"], [["Asset yield", "9.0%", "8.0%"], ["Cost of funds", "5.6%", "3.4%"], ["CASA ratio", "14%", "38%"], ["NIM", "3.5%", "4.7%"]], [160, 140, 140])),
    "bnk-credit-risk": ("case-vintage", lambda: _t("Ever 30+ days past due, by vintage", ["Vintage", "MOB 3", "MOB 6", "MOB 9"], [["Q1", "1.2%", "2.4%", "3.1%"], ["Q2", "1.3%", "2.6%", ""], ["Q3", "2.9%", "", ""]], [120, 110, 110, 110])),
    "bnk-payments-fraud": ("case-declines", lambda: _t("Payment attempts by week", ["Week", "Attempts", "Success rate", "Bank timeouts"], [["1", "100,000", "92%", "1%"], ["2", "102,000", "91%", "2%"], ["3", "101,000", "83%", "10%"]], [90, 130, 130, 140])),
    "bnk-lending-scorecard": ("case-bands", lambda: _t("Scorecard monitoring", ["Score band", "Approval rate", "Bad rate"], [["700+", "92%", "1.0%"], ["650-699", "78%", "2.1%"], ["600-649", "51%", "6.8%"], ["550-599", "22%", "6.5%"]], [150, 140, 130])),
    "scm-order-to-delivery": ("case-regions", lambda: _t("Delivery performance", ["Region", "Average days", "P50", "P90"], [["North", "3.0", "3", "4"], ["Central", "3.1", "2", "8"], ["South", "2.4", "2", "3"]], [130, 130, 90, 90])),
    "scm-inventory-planning": ("case-reorder", lambda: _t("Product card: instant noodles", ["Item", "Value"], [["Average demand per day", "50 boxes"], ["Lead time", "4 days"], ["Safety stock", "60 boxes"], ["On hand", "210 boxes"], ["On order", "0"]], [240, 150])),
    "scm-demand-forecast": ("case-forecast", lambda: _t("Forecast review, six months", ["Product", "WAPE", "Bias", "Naive WAPE"], [["Rice", "12%", "+1%", "19%"], ["Oil", "18%", "+17%", "20%"], ["Gift box", "64%", "−3%", "41%"]], [130, 100, 100, 130])),
    "scm-transport-cod": ("case-hubs", lambda: _t("Hub comparison, one week", ["Hub", "Route cost", "Stops", "Delivered"], [["A", "60 m", "2,000", "1,500"], ["B", "54 m", "2,000", "1,200"], ["C", "45 m", "1,250", "1,125"]], [90, 130, 110, 120], sub="Million VND")),
}

FIGURES = {
    "ecm-business-model": [("waterfall", waterfall, "## 1. ", "From GMV to contribution margin", "Từ GMV đến contribution margin")],
    "ecm-promotion-basket": [("baseline", baseline, "## 1. ", "Sales against the baseline", "Doanh số so với baseline")],
    "ecm-assortment-inventory": [("stock-matrix", stock_matrix, "## 2. ", "Sell-through and weeks of cover", "Sell-through và số tuần tồn")],
    "ecm-returns-sellers": [("maturity", maturity, "## 1. ", "The latest month is not mature", "Tháng mới nhất chưa chín")],
    "bnk-business-model": [("bank-model", bank_model, "## 1. ", "Interest margin and fee income", "Chênh lệch lãi suất và thu nhập phí")],
    "bnk-credit-risk": [("dpd-buckets", dpd_buckets, "## 1. ", "Days past due buckets", "Các nhóm ngày quá hạn")],
    "bnk-payments-fraud": [("payment-funnel", payment_funnel, "## 1. ", "Payment funnel", "Phễu thanh toán")],
    "bnk-lending-scorecard": [("el-parts", el_parts, "## 3. ", "PD × LGD × EAD", "PD × LGD × EAD")],
    "scm-order-to-delivery": [("lead-legs", lead_legs, "## 2. ", "Legs of the lead time", "Các chặng của lead time")],
    "scm-inventory-planning": [("reorder", reorder, "## 2. ", "Reorder point and safety stock", "Reorder point và safety stock")],
    "scm-demand-forecast": [("bias-wape", bias_wape, "## 2. ", "Bias against random error", "Bias và sai số ngẫu nhiên")],
    "scm-transport-cod": [("cost-per-delivery", cost_iceberg, "## 1. ", "Cost per successful delivery", "Chi phí mỗi đơn giao thành công")],
}


def write_exhibits(root, exhibits=None) -> None:
    """Pictures of the case quizzes, not linked from the lessons: <topic>/case-*.svg and case-*.vi.svg."""
    for topic, (name, fn) in (exhibits or EXHIBITS).items():
        out = root / "apps/web/public/lessons" / topic
        out.mkdir(parents=True, exist_ok=True)
        for code, ext in (("en", ".svg"), ("vi", ".vi.svg")):
            LANG["code"] = code
            (out / f"{name}{ext}").write_text(fn(), encoding="utf-8", newline="\n")
        LANG["code"] = "en"
