# scripts/authoring/lesson_figures/figs_pbii.py
"""Illustrations of Intermediate Power BI (topics pbii-*). Every number comes from the exercise data (urbancart2.py)."""

from __future__ import annotations

from kit import BRAND, GREEN, INK, MUTED, RED, W, box, footnote, svg, text, title
from svg import ACCENT, ACCENT_SOFT, BRAND_SOFT, GREEN_SOFT, LINE, RED_SOFT, Raw, arrow, circle, line, poly, rect, table


def unpivot() -> str:
    b = title("Twelve columns become two", "Target in million VND, only January to March shown")
    b.append(table(24, 96, ["region", "jan", "feb", "mar"], [[Raw("Central"), "34", "22", "14"], [Raw("North"), "39", "28", "33"]], [82, 54, 54, 54], fills={(None, 1): ACCENT_SOFT, (None, 2): ACCENT_SOFT, (None, 3): ACCENT_SOFT}))
    b.append(arrow(280, 132, 350, 132))
    b.append(text(315, 118, "Unpivot", 12, BRAND, "middle", 700))
    rows = [["Central", "jan", "34"], ["Central", "feb", "22"], ["Central", "mar", "14"], ["North", "jan", "39"], ["North", "feb", "28"], ["North", "mar", "33"]]
    rows = [[Raw(r[0]), *r[1:]] for r in rows]
    b.append(table(362, 72, ["region", "Attribute", Raw("Value")], rows, [84, 88, 80], fills={(None, 1): ACCENT_SOFT, (None, 2): GREEN_SOFT}))
    b.append(footnote("The header text moves into Attribute, the numbers move into Value.", 270))
    return svg(W, 288, b, "Unpivot turns month columns into rows")


def group_first() -> str:
    b = title("Order UC100047, refunded in two payments", "It was sold once, for 357,000")
    b.append(text(24, 86, "Merge straight away", 13, RED, weight=700))
    b.append(table(24, 96, ["order_id", "refund_amount", "sales_amount"], [["UC100047", "143,000", "357,000"], ["UC100047", "214,000", "357,000"]], [92, 110, 100], fills={(0, 2): RED_SOFT, (1, 2): RED_SOFT}))
    b.append(text(350, 126, "Sales add up to 714,000", 13, RED, weight=700))
    b.append(text(350, 146, "The order counts twice", 12, MUTED))
    b.append(line(24, 190, W - 24, 190, stroke=LINE))
    b.append(text(24, 218, "Group By first, then merge", 13, GREEN, weight=700))
    b.append(table(24, 228, ["order_id", "refunded", "sales_amount"], [["UC100047", "357,000", "357,000"]], [92, 110, 100], fills={(0, 1): GREEN_SOFT, (0, 2): GREEN_SOFT}))
    b.append(text(350, 246, "Sales add up to 357,000", 13, GREEN, weight=700))
    b.append(text(350, 266, "One order, one row", 12, MUTED))
    return svg(W, 298, b, "Group before you merge")


def two_facts() -> str:
    b = title("Two fact tables, one shared dimension", "The arrows show where filters travel")
    b.append(box(40, 84, 170, 66, "fact_orders", "one row per order", "accent"))
    b.append(box(430, 84, 170, 66, "fact_target", "one row per month and region", "accent"))
    b.append(box(235, 192, 170, 60, "dim_date", "one row per day", "brand"))
    b.append(box(40, 192, 150, 60, "dim_customer", "holds region", "brand"))
    b.append(arrow(262, 190, 190, 154))
    b.append(arrow(378, 190, 450, 154))
    b.append(arrow(100, 190, 100, 154))
    b.append(line(190, 240, 235, 268, stroke=RED, dash="5 4"))
    b.append(line(235, 268, 500, 268, stroke=RED, dash="5 4"))
    b.append(line(500, 268, 540, 154, stroke=RED, dash="5 4", arrow=True))
    b.append(text(368, 288, "no relationship: pass region with TREATAS", 12, RED, "middle", 600))
    return svg(W, 308, b, "Two fact tables that share dim_date")


def bridge() -> str:
    b = title("A bridge between customers and tags", "Relationships filter from the one side (1) to the many side (*)")
    for x, w, h, s, t in ((24, 124, "fact_orders", "orders", "accent"), (184, 124, "dim_customer", "600 customers", "brand"), (344, 136, "bridge_customer_tag", "606 pairs", "accent"), (516, 100, "dim_tag", "4 tags", "brand")):
        b.append(box(x, 92, w, 64, h, s, t, head_size=12))
    b.append(arrow(181, 124, 151, 124))
    b.append(arrow(311, 124, 341, 124))
    b.append(arrow(513, 124, 483, 124))
    for x, s in ((154, "*"), (176, "1"), (314, "1"), (337, "*"), (486, "*"), (508, "1")):
        b.append(text(x, 105, s, 12, INK, "middle", 700))
    b.append(circle(326, 124, 13, fill="none", stroke=RED, sw=2))
    b.append(line(326, 139, 326, 172, stroke=RED))
    b.append(text(326, 190, "The filter from dim_tag stops here", 13, RED, "middle", 700))
    b.append(footnote("Putting the bridge table inside CALCULATE carries the filter on to dim_customer and fact_orders.", 222))
    return svg(W, 250, b, "The filter stops at the bridge table")


def cost_history() -> str:
    b = title("Which cost belongs to this order?", "Wireless Earbuds (P001), unit cost in VND")
    x0, x1 = 40, 600
    for a, c, cost, note, fill in ((x0, 240, "645,000", "until 30 Oct 2024", BRAND_SOFT), (240, 400, "759,000", "until 29 Jun 2025", ACCENT_SOFT), (400, x1, "883,000", "since 30 Jun 2025", GREEN_SOFT)):
        b.append(rect(a + 2, 112, c - a - 4, 54, fill=fill, stroke="none", rx=8))
        b.append(text((a + c) / 2, 136, cost, 15, INK, "middle", 700))
        b.append(text((a + c) / 2, 155, note, 11.5, MUTED, "middle"))
    b.append(line(88, 84, 88, 112, stroke=RED, arrow=True))
    b.append(text(96, 88, "Order of 16 Feb 2024", 12, RED, weight=700))
    b.append(text(40, 200, "Cost at order: 645,000", 13, GREEN, weight=700))
    b.append(text(330, 200, "Current cost: 883,000", 13, RED, weight=700))
    b.append(text(40, 220, "Margin on 1,290,000: 50.0%", 12, MUTED))
    b.append(text(330, 220, "Margin on 1,290,000: 31.6%", 12, MUTED))
    return svg(W, 242, b, "Three versions of one product cost")


def transition() -> str:
    b = title("What does each month see?", "Beauty, 2025. AVERAGEX goes through the months one by one")
    rows = [["1", "260,234,000", "14,155,500"], ["2", "260,234,000", "19,786,500"], ["3", "260,234,000", "27,142,000"], ["…", "260,234,000", "…"], ["12", "260,234,000", "28,563,000"]]
    b.append(table(80, 74, ["month", "SUM ( sales_amount )", "[Revenue]"], rows, [80, 210, 190], fills={**{(i, 1): RED_SOFT for i in range(5)}, **{(i, 2): GREEN_SOFT for i in range(5)}}))
    b.append(text(265, 242, "the whole year, every time", 12, RED, "middle", 700))
    b.append(text(465, 242, "only this month", 12, GREEN, "middle", 700))
    b.append(footnote("A measure is wrapped in CALCULATE, which turns the current row into a filter. A plain SUM is not.", 268))
    return svg(W, 298, b, "Context transition: a measure sees the current row")


def bonus_total() -> str:
    b = title("Where does the wrong total come from?", "Bonus: 2% of the revenue above 100 million, in million VND")
    cats = [("Beauty", "231.1", "2.62"), ("Electronics", "566.7", "9.33"), ("Fashion", "250.4", "3.01"), ("Home & Kitchen", "267.6", "3.35"), ("Sports", "211.9", "2.24")]
    b.append(table(24, 74, ["category", Raw("Revenue"), "Bonus"], [list(c) for c in cats] + [[Raw("Total"), "1,527.8", "?"]], [126, 84, 74], fills={(5, None): BRAND_SOFT}))
    b.append(rect(336, 74, 280, 74, fill=RED_SOFT, stroke="none", rx=10))
    b.append(text(350, 97, "Without SUMX: 28.56", 13.5, RED, weight=700))
    b.append(text(350, 117, "(1,527.8 − 100) × 2%", 12.5, INK))
    b.append(text(350, 136, "The threshold is subtracted once", 12, MUTED))
    b.append(rect(336, 162, 280, 74, fill=GREEN_SOFT, stroke="none", rx=10))
    b.append(text(350, 185, "With SUMX: 20.56", 13.5, GREEN, weight=700))
    b.append(text(350, 205, "2.62 + 9.33 + 3.01 + 3.35 + 2.24", 12.5, INK))
    b.append(text(350, 224, "The threshold is subtracted five times", 12, MUTED))
    b.append(line(24, 256, 616, 256, stroke=LINE))
    b.append(text(W / 2, 278, "The gap is 4 × 100 million × 2% = 8 million", 13, ACCENT, "middle", 700))
    return svg(W, 298, b, "Two ways to calculate the total of a bonus")


# ---------------------------------------------------------------------------------------------- topics 4-7
PARETO = [7.2, 13.3, 17.6, 21.8, 25.4, 28.3, 31.2, 33.8, 36.3, 38.7, 41.1, 43.3, 45.4, 47.5, 49.5, 51.5, 53.5, 55.4, 57.2, 59.0, 60.6, 62.2, 63.8, 65.3, 66.8, 68.1, 69.4, 70.7, 72.0, 73.2, 74.4, 75.6, 76.8, 78.0, 79.1, 80.1, 81.2, 82.3, 83.3, 84.3, 85.3, 86.3, 87.2, 88.2, 89.1, 90.0, 90.9, 91.8, 92.7, 93.5, 94.2, 95.0, 95.7, 96.5, 97.1, 97.8, 98.4, 99.0, 99.5, 100.0]  # cumulative % of revenue 2025, 60 products


def pareto() -> str:
    b = title("How many products make 80% of the revenue?", "UrbanCart 2025, 60 products sorted by revenue")
    x0, x1, y0, y1 = 64, 600, 262, 82
    px = lambda i: x0 + (x1 - x0) * i / 60  # noqa: E731
    py = lambda v: y0 - (y0 - y1) * v / 100  # noqa: E731
    for a, c, fill, name, n, col in ((0, 35, GREEN_SOFT, "A", "35 products", GREEN), (35, 52, ACCENT_SOFT, "B", "17", ACCENT), (52, 60, RED_SOFT, "C", "8", RED)):
        b.append(rect(px(a), y1, px(c) - px(a), y0 - y1, fill=fill, stroke="none", rx=0))
        b.append(text(px((a + c) / 2), y0 - 30, name, 20, col, "middle", 700))
        b.append(text(px((a + c) / 2), y0 - 12, n, 12, INK, "middle"))
    for v in (0, 80, 95):
        b.append(line(x0, py(v), x1, py(v), stroke=MUTED, sw=1, dash=None if v == 0 else "4 4"))
        b.append(text(x0 - 8, py(v) + 4, f"{v}%", 12, INK, "end"))
    b.append(poly([(px(0), py(0))] + [(px(i + 1), py(v)) for i, v in enumerate(PARETO)], stroke=BRAND, sw=2.6))
    b.append(circle(px(35), py(PARETO[34]), 4.5))
    b.append(text(px(35), y0 + 18, "35", 12, INK, "middle", 700))
    b.append(text(px(52), y0 + 18, "52", 12, INK, "middle", 700))
    b.append(text(px(60), y0 + 18, "60", 12, INK, "middle", 700))
    b.append(footnote("Each step to the right adds the next product.", 304))
    return svg(W, 322, b, "Cumulative revenue of 60 products")


def kept_lost() -> str:
    b = title("Two lists of customers", "Customers with a Completed order in each year")
    b.append(circle(255, 170, 88, fill=ACCENT, opacity=0.22, stroke=ACCENT, sw=1.5))
    b.append(circle(365, 170, 94, fill=BRAND, opacity=0.2, stroke=BRAND, sw=1.5))
    b.append(text(212, 78, "2024: 400", 13, ACCENT, "middle", 700))
    b.append(text(412, 72, "2025: 443", 13, BRAND, "middle", 700))
    b.append(text(218, 178, "59", 24, RED, "middle", 700))
    b.append(text(307, 178, "341", 24, GREEN, "middle", 700))
    b.append(text(402, 178, "102", 24, BRAND, "middle", 700))
    b.append(text(150, 150, "Lost", 14, RED, "end", 700))
    b.append(text(150, 170, Raw("EXCEPT ( 2024, 2025 )"), 11.5, MUTED, "end"))
    b.append(text(307, 198, "Kept", 14, GREEN, "middle", 700))
    b.append(text(474, 150, "Not in 2024", 14, BRAND, weight=700))
    b.append(text(474, 170, Raw("EXCEPT ( 2025, 2024 )"), 11.5, MUTED))
    b.append(text(307, 284, Raw("INTERSECT ( 2024, 2025 )"), 11.5, MUTED, "middle"))
    b.append(line(307, 270, 307, 208, stroke=MUTED, sw=1, dash="3 3"))
    return svg(W, 304, b, "The customer lists of two years")


def window() -> str:
    b = title("The window moves with the row", "Monthly revenue in million VND")
    months = [("10/25", 116.9), ("11/25", 210.3), ("12/25", 156.5), ("1/26", 120.9), ("2/26", 77.1)]
    for i, (m, v) in enumerate(months):
        x = 36 + i * 76
        b.append(rect(x + 14, 178 - v * 0.42, 46, v * 0.42, fill=BRAND_SOFT, stroke="none", rx=4))
        b.append(text(x + 37, 172 - v * 0.42, f"{v}", 12, INK, "middle", 700))
        b.append(text(x + 37, 196, m, 12, MUTED, "middle"))
    for j, (row, avg, col, soft) in enumerate((("12/25", "161.2", GREEN, GREEN_SOFT), ("1/26", "162.6", ACCENT, ACCENT_SOFT), ("2/26", "118.2", BRAND, BRAND_SOFT))):
        y = 212 + j * 28
        b.append(rect(36 + j * 76 + 4, y, 3 * 76 - 8, 20, fill=soft, stroke=col, rx=10))
        b.append(text(36 + j * 76 + 114, y + 14, "3 months", 11.5, INK, "middle"))
        b.append(text(452, y + 15, row, 13, INK, weight=700))
        b.append(text(604, y + 15, avg, 14, col, "end", 700))
    b.append(text(452, 196, "Row", 12, MUTED))
    b.append(text(604, 196, "3-month average", 12, MUTED, "end"))
    b.append(footnote("January 2026 also uses November and December 2025.", 318))
    return svg(W, 336, b, "A three-month window sliding over the turn of the year")


def fair() -> str:
    b = title("Same revenue, two very different messages", "Revenue in million VND, Completed orders")
    for y, a, av, c, cv, res, col in ((84, "Jan–Jun 2026", 619.3, "Full year 2025", 1527.8, "−59.5%", RED), (186, "Jan–Jun 2026", 619.3, "Jan–Jun 2025", 695.2, "−10.9%", GREEN)):
        for k, (name, v, fill) in enumerate(((a, av, BRAND), (c, cv, "#cbb9c6"))):
            yy = y + k * 34
            b.append(text(128, yy + 17, name, 12.5, INK, "end"))
            b.append(rect(138, yy, v * 0.155, 24, fill=fill, stroke="none", rx=4))
            b.append(text(146 + v * 0.155, yy + 17, f"{v:,.1f}", 12.5, INK, weight=700))
        b.append(text(612, y + 36, res, 22, col, "end", 700))
    b.append(line(24, 168, W - 24, 168, stroke=LINE))
    b.append(text(612, 142, "six months against twelve", 12, MUTED, "end"))
    b.append(text(612, 244, "six months against six", 12, MUTED, "end"))
    return svg(W, 278, b, "Two ways to compare 2026 with 2025")


def stock() -> str:
    b = title("How much stock is there at the end of the quarter?", "Units on hand, all categories, first quarter of 2026")
    for i, (d, v) in enumerate((("30 Jan", 5115), ("27 Feb", 4929), ("31 Mar", 5159))):
        x = 36 + i * 100
        h = v * 0.022
        last = i == 2
        b.append(rect(x, 210 - h, 76, h, fill=GREEN_SOFT if last else BRAND_SOFT, stroke=GREEN if last else LINE, rx=4))
        b.append(text(x + 38, 202 - h, f"{v:,}", 13, GREEN if last else INK, "middle", 700))
        b.append(text(x + 38, 228, d, 12, MUTED, "middle"))
    b.append(rect(362, 84, 254, 60, fill=RED_SOFT, stroke="none", rx=10))
    b.append(text(376, 107, "SUM: 15,203", 14, RED, weight=700))
    b.append(text(376, 128, "The same goods counted three times", 12, INK))
    b.append(rect(362, 158, 254, 60, fill=GREEN_SOFT, stroke="none", rx=10))
    b.append(text(376, 181, "LASTNONBLANK: 5,159", 14, GREEN, weight=700))
    b.append(text(376, 202, "The last count of the quarter", 12, INK))
    return svg(W, 250, b, "Stock in the first quarter of 2026")


def selected_metric() -> str:
    b = title("From the slicer to the chart", "metric_list has no relationship with any other table")
    b.append(rect(24, 84, 176, 118, fill="#fff", stroke=LINE, rx=10))
    b.append(text(38, 106, "Slicer", 12, MUTED, weight=700))
    for i, m in enumerate(("Revenue", "Orders", "Average Order Value")):
        y = 130 + i * 25
        b.append(circle(46, y - 4, 6, fill=BRAND if i == 1 else "#fff", stroke=BRAND if i == 1 else MUTED, sw=1.4))
        b.append(text(60, y, Raw(m), 12.5, INK, weight=700 if i == 1 else 400))
    b.append(arrow(204, 143, 238, 143))
    b.append(rect(244, 84, 176, 118, fill=ACCENT_SOFT, stroke="none", rx=10))
    b.append(text(332, 116, "SELECTEDVALUE", 13, INK, "middle", 700))
    b.append(text(332, 136, "reads “Orders”", 12, MUTED, "middle"))
    b.append(text(332, 166, "SWITCH", 13, INK, "middle", 700))
    b.append(text(332, 186, "returns [Orders]", 12, MUTED, "middle"))
    b.append(arrow(424, 143, 458, 143))
    b.append(rect(464, 84, 152, 118, fill="#fff", stroke=LINE, rx=10))
    b.append(text(478, 106, "Chart", 12, MUTED, weight=700))
    for i, h in enumerate((34, 28, 40, 46, 38, 60)):
        b.append(rect(480 + i * 21, 188 - h, 15, h, fill=BRAND, stroke="none", rx=2))
    b.append(footnote("Nothing selected, or several values: SELECTEDVALUE returns its second argument.", 228))
    return svg(W, 248, b, "How the choice in the slicer reaches the chart")


def cardinality() -> str:
    b = title("What makes a column heavy?", "fact_orders: 3,659 rows, number of different values per column")
    for i, (c, v) in enumerate((("order_id", 3659), ("order_date", 893), ("sales_amount", 672), ("customer_id", 555), ("unit_price", 45), ("status", 3))):
        y = 82 + i * 30
        col = RED if i == 0 else BRAND
        b.append(text(132, y + 15, Raw(c), 12.5, INK, "end", mono=True))
        b.append(rect(142, y, max(v * 0.115, 2), 20, fill=col, stroke="none", rx=3))
        b.append(text(150 + max(v * 0.115, 2), y + 15, f"{v:,}", 12.5, INK, weight=700))
    b.append(footnote("order_id never repeats, so it hardly compresses. status takes almost no space.", 284))
    return svg(W, 304, b, "Number of different values in each column")


def rls() -> str:
    b = title("Which rows reach this person?", "The rule runs again for everyone who opens the report")
    b.append(rect(24, 84, 156, 74, fill=BRAND_SOFT, stroke="none", rx=10))
    b.append(text(102, 108, "Signed in", 12, MUTED, "middle", 700))
    b.append(text(102, 132, Raw("quang.le@…"), 14, INK, "middle", 700))
    b.append(arrow(184, 121, 214, 121))
    b.append(table(220, 84, ["email", "region"], [[Raw("lan.pham"), Raw("North")], [Raw("quang.le"), Raw("North")], [Raw("quang.le"), Raw("South")], [Raw("thu.ho"), Raw("South")]], [84, 64], fills={(1, None): GREEN_SOFT, (2, None): GREEN_SOFT}))
    b.append(text(294, 224, Raw("user_access"), 12, MUTED, "middle", 600))
    b.append(arrow(372, 121, 402, 121))
    b.append(box(408, 84, 208, 60, "dim_customer", "North and South only", "accent"))
    b.append(arrow(512, 148, 512, 172))
    b.append(box(408, 176, 208, 60, "fact_orders", "72.4% of the revenue in 2025", "accent"))
    b.append(footnote("Not listed in user_access? Then no row passes, and the report is empty.", 262))
    return svg(W, 282, b, "In dynamic RLS the filter travels from the e-mail to the orders")


def board_page() -> str:
    b = title("One page, four questions", "The reader moves from top to bottom")
    b.append(rect(24, 72, 592, 58, fill=BRAND_SOFT, stroke="none", rx=10))
    b.append(circle(48, 101, 12, fill=BRAND, stroke="none"))
    b.append(text(48, 106, "1", 13, "#fff", "middle", 700))
    b.append(text(72, 97, "Did we reach the target?", 13.5, INK, weight=700))
    b.append(text(72, 116, "99.9% of target, revenue down 10.9%", 12, MUTED))
    for x, n, q, a in ((24, "2", "Why did revenue fall?", "Too many customers left"), (326, "3", "Should we buy more goods?", "Stock for 27 months")):
        b.append(rect(x, 142, 290, 92, fill="#fff", stroke=LINE, rx=10))
        b.append(circle(x + 24, 166, 12, fill=BRAND, stroke="none"))
        b.append(text(x + 24, 171, n, 13, "#fff", "middle", 700))
        b.append(text(x + 46, 171, q, 13, INK, weight=700))
        b.append(text(x + 46, 191, a, 12, MUTED))
        for i, h in enumerate((10, 24, 18, 6) if n == "2" else (14, 24, 9, 13)):
            b.append(rect(x + 48 + i * 30, 226 - h, 20, h, fill="#cbb9c6", stroke="none", rx=2))
    b.append(rect(24, 246, 592, 58, fill=GREEN_SOFT, stroke="none", rx=10))
    b.append(circle(48, 275, 12, fill=GREEN, stroke="none"))
    b.append(text(48, 280, "4", 13, "#fff", "middle", 700))
    b.append(text(72, 271, "What do we do now?", 13.5, INK, weight=700))
    b.append(text(72, 290, "Central: win back customers and find new ones", 12, MUTED))
    return svg(W, 322, b, "The page layout: each block answers one question")


def bridge_change() -> str:
    b = title("Where did 75.9 million go?", "Revenue in million VND, January to June")
    base, k = 236, 0.2
    y = lambda v: base - v * k  # noqa: E731
    bars = (("2025", 0, 695.2, "#cbb9c6", "695.2"), ("Lost", 287.2, 695.2, RED, "−408.0"), ("Gained", 287.2, 608.4, GREEN, "+321.2"),
            ("Kept", 608.4, 619.3, GREEN, "+10.9"), ("2026", 0, 619.3, BRAND, "619.3"))
    ends = (695.2, 287.2, 608.4, 619.3)
    for i, (name, lo, hi, fill, label) in enumerate(bars):
        x = 44 + i * 114
        b.append(rect(x, y(hi), 74, max(3, (hi - lo) * k), fill=fill, stroke="none", rx=3))
        b.append(text(x + 37, y(hi) - 8, label, 13, INK, "middle", 700))
        b.append(text(x + 37, base + 20, name, 12.5, INK, "middle", 600))
        if i < 4:
            b.append(line(x + 74, y(ends[i]), x + 114, y(ends[i]), stroke=MUTED, dash="3 3"))
    b.append(line(24, base, W - 24, base, stroke=LINE))
    b.append(text(195, base + 37, "177 customers", 11.5, MUTED, "middle"))
    b.append(text(309, base + 37, "133 customers", 11.5, MUTED, "middle"))
    b.append(text(423, base + 37, "148 customers", 11.5, MUTED, "middle"))
    return svg(W, 292, b, "From 695.2 million down to 619.3 million")


def cover() -> str:
    b = title("How many months will the stock last?", "Last stock count divided by average monthly units sold, July 2025 to June 2026")
    for i, (name, v) in enumerate((("Electronics", 40.6), ("Sports", 29.8), ("Beauty", 27.0), ("Home & Kitchen", 26.2), ("Fashion", 15.8))):
        yy = 90 + i * 32
        b.append(text(138, yy + 16, Raw(name), 12.5, INK, "end"))
        b.append(rect(148, yy, v * 10, 22, fill=BRAND if v > 24 else "#cbb9c6", stroke="none", rx=4))
        b.append(text(156 + v * 10, yy + 16, f"{v:.1f}", 12.5, INK, weight=700))
    b.append(line(268, 76, 268, 250, stroke=MUTED, dash="4 3"))
    b.append(line(388, 76, 388, 250, stroke=MUTED, dash="4 3"))
    b.append(text(268, 266, "12 months", 11.5, MUTED, "middle"))
    b.append(text(388, 266, "24 months", 11.5, MUTED, "middle"))
    return svg(W, 282, b, "Months of cover per category")


# topic -> [(file, function, (heading en, heading vi), alt en, alt vi)]; the lessons already hold the links
FIGURES = {
    "pbii-power-query": [
        ("unpivot", unpivot, "## 1", "Unpivot turns month columns into rows", "Unpivot chuyển các cột tháng thành dòng"),
        ("group-first", group_first, "## 3", "Group before you merge", "Group By trước khi merge"),
    ],
    "pbii-data-modeling": [
        ("two-facts", two_facts, "## 1", "Two fact tables that share dim_date", "Hai bảng fact dùng chung dim_date"),
        ("bridge", bridge, "## 3", "The filter stops at the bridge table", "Bộ lọc dừng lại ở bảng bridge"),
        ("cost-history", cost_history, "## 4", "Three versions of one product cost", "Ba mức giá vốn của một sản phẩm"),
    ],
    "pbii-context-transition": [
        ("transition", transition, "## 2", "A measure sees the current row", "Measure nhìn thấy dòng hiện tại"),
        ("bonus-total", bonus_total, "## 3", "Two ways to calculate the total of a bonus", "Hai cách tính dòng tổng của tiền thưởng"),
    ],
    "pbii-customer-product": [
        ("pareto", pareto, "## 3", "Cumulative revenue of 60 products", "Đường cộng dồn của 60 sản phẩm"),
        ("kept-lost", kept_lost, "## 4", "The customer lists of two years", "Danh sách khách của hai năm"),
    ],
    "pbii-time-intelligence": [
        ("window", window, "## 2", "A three-month window sliding over the turn of the year", "Cửa sổ ba tháng trượt qua cuối năm"),
        ("fair", fair, "## 4", "Two ways to compare 2026 with 2025", "Hai cách so năm 2026 với năm 2025"),
        ("stock", stock, "## 5", "Stock in the first quarter of 2026", "Tồn kho quý 1 năm 2026"),
    ],
    "pbii-interactive-reports": [
        ("selected-metric", selected_metric, "## 1", "How the choice in the slicer reaches the chart", "Lựa chọn trên slicer đi tới biểu đồ thế nào"),
    ],
    "pbii-performance-security": [
        ("cardinality", cardinality, "## 2", "Number of different values in each column", "Số giá trị khác nhau trong mỗi cột"),
        ("rls", rls, "## 4", "In dynamic RLS the filter travels from the e-mail to the orders", "Bộ lọc của RLS động đi từ e-mail tới đơn hàng"),
    ],
    "pbii-capstone": [
        ("board-page", board_page, "## 1", "The page layout: each block answers one question", "Bố cục trang báo cáo, mỗi khối trả lời một câu hỏi"),
        ("bridge", bridge_change, "## 3", "From 695.2 million down to 619.3 million", "Từ 695,2 triệu xuống 619,3 triệu"),
        ("cover", cover, "## 4", "Months of cover per category", "Số tháng bán hết của từng ngành hàng"),
    ],
}

LABELS = {
    "Twelve columns become two": "Mười hai cột thu lại còn hai",
    "Target in million VND, only January to March shown": "Chỉ tiêu tính bằng triệu đồng, hình chỉ vẽ tháng 1 đến tháng 3",
    "The header text moves into Attribute, the numbers move into Value.": "Tên cột chuyển vào Attribute, con số chuyển vào Value.",
    "Unpivot turns month columns into rows": "Unpivot chuyển các cột tháng thành dòng",
    "Order UC100047, refunded in two payments": "Đơn UC100047 được hoàn tiền hai lần",
    "It was sold once, for 357,000": "Đơn chỉ bán một lần, giá 357,000",
    "Merge straight away": "Merge ngay",
    "Sales add up to 714,000": "Doanh số cộng lại thành 714,000",
    "The order counts twice": "Một đơn bị tính hai lần",
    "Group By first, then merge": "Group By trước, merge sau",
    "Sales add up to 357,000": "Doanh số cộng lại đúng 357,000",
    "One order, one row": "Một đơn, một dòng",
    "Group before you merge": "Group By trước khi merge",
    "Two fact tables, one shared dimension": "Hai bảng fact, một dimension chung",
    "The arrows show where filters travel": "Mũi tên là hướng đi của bộ lọc",
    "one row per order": "mỗi đơn một dòng",
    "one row per month and region": "mỗi tháng, mỗi vùng một dòng",
    "one row per day": "mỗi ngày một dòng",
    "holds region": "có cột region",
    "no relationship: pass region with TREATAS": "không có quan hệ: truyền region bằng TREATAS",
    "Two fact tables that share dim_date": "Hai bảng fact dùng chung dim_date",
    "A bridge between customers and tags": "Bảng bridge nối khách hàng với nhãn",
    "Relationships filter from the one side (1) to the many side (*)": "Quan hệ lọc từ phía một (1) sang phía nhiều (*)",
    "orders": "các đơn hàng",
    "600 customers": "600 khách",
    "606 pairs": "606 cặp",
    "4 tags": "4 nhãn",
    "The filter from dim_tag stops here": "Bộ lọc từ dim_tag dừng ở đây",
    "Putting the bridge table inside CALCULATE carries the filter on to dim_customer and fact_orders.": "Đặt bảng bridge vào CALCULATE thì bộ lọc đi tiếp sang dim_customer và fact_orders.",
    "The filter stops at the bridge table": "Bộ lọc dừng lại ở bảng bridge",
    "Which cost belongs to this order?": "Đơn này phải tính theo giá vốn nào?",
    "Wireless Earbuds (P001), unit cost in VND": "Wireless Earbuds (P001), giá vốn một sản phẩm, tính bằng đồng",
    "until 30 Oct 2024": "đến 30/10/2024",
    "until 29 Jun 2025": "đến 29/6/2025",
    "since 30 Jun 2025": "từ 30/6/2025",
    "Order of 16 Feb 2024": "Đơn ngày 16/2/2024",
    "Cost at order: 645,000": "Giá vốn lúc đặt: 645,000",
    "Current cost: 883,000": "Giá vốn hiện tại: 883,000",
    "Margin on 1,290,000: 50.0%": "Biên lợi nhuận trên 1,290,000: 50.0%",
    "Margin on 1,290,000: 31.6%": "Biên lợi nhuận trên 1,290,000: 31.6%",
    "Three versions of one product cost": "Ba mức giá vốn của một sản phẩm",
    "What does each month see?": "Mỗi tháng nhìn thấy gì?",
    "Beauty, 2025. AVERAGEX goes through the months one by one": "Beauty, năm 2025. AVERAGEX đi qua từng tháng",
    "the whole year, every time": "lần nào cũng là cả năm",
    "only this month": "chỉ tháng đang xét",
    "A measure is wrapped in CALCULATE, which turns the current row into a filter. A plain SUM is not.": "Measure được bọc sẵn trong CALCULATE nên dòng hiện tại trở thành bộ lọc. SUM viết trực tiếp thì không.",
    "Context transition: a measure sees the current row": "Context transition: measure nhìn thấy dòng hiện tại",
    "Where does the wrong total come from?": "Dòng tổng sai từ đâu ra?",
    "Bonus: 2% of the revenue above 100 million, in million VND": "Thưởng 2% phần doanh thu vượt 100 triệu, đơn vị triệu đồng",
    "Without SUMX: 28.56": "Không có SUMX: 28.56",
    "The threshold is subtracted once": "Mức 100 triệu chỉ được trừ một lần",
    "With SUMX: 20.56": "Có SUMX: 20.56",
    "The threshold is subtracted five times": "Mức 100 triệu được trừ năm lần",
    "The gap is 4 × 100 million × 2% = 8 million": "Chênh lệch: 4 × 100 triệu × 2% = 8 triệu",
    "Two ways to calculate the total of a bonus": "Hai cách tính dòng tổng của tiền thưởng",
    "How many products make 80% of the revenue?": "Bao nhiêu sản phẩm tạo ra 80% doanh thu?",
    "UrbanCart 2025, 60 products sorted by revenue": "UrbanCart năm 2025, 60 sản phẩm xếp theo doanh thu",
    "35 products": "35 sản phẩm",
    "Each step to the right adds the next product.": "Mỗi bước sang phải cộng thêm một sản phẩm.",
    "Cumulative revenue of 60 products": "Đường cộng dồn của 60 sản phẩm",
    "Two lists of customers": "Hai danh sách khách hàng",
    "Customers with a Completed order in each year": "Khách có đơn Completed trong từng năm",
    "2024: 400": "2024: 400",
    "2025: 443": "2025: 443",
    "Lost": "Rời đi",
    "Kept": "Ở lại",
    "Not in 2024": "Không mua năm 2024",
    "The customer lists of two years": "Danh sách khách của hai năm",
    "The window moves with the row": "Cửa sổ di chuyển theo từng dòng",
    "Monthly revenue in million VND": "Doanh thu từng tháng, đơn vị triệu đồng",
    "3 months": "3 tháng",
    "Row": "Dòng",
    "3-month average": "Trung bình 3 tháng",
    "January 2026 also uses November and December 2025.": "Tháng 1/2026 lấy cả tháng 11 và tháng 12/2025.",
    "A three-month window sliding over the turn of the year": "Cửa sổ ba tháng trượt qua cuối năm",
    "Same revenue, two very different messages": "Cùng một doanh thu, hai thông điệp trái ngược",
    "Revenue in million VND, Completed orders": "Doanh thu tính bằng triệu đồng, đơn Completed",
    "Jan–Jun 2026": "Tháng 1–6/2026",
    "Jan–Jun 2025": "Tháng 1–6/2025",
    "Full year 2025": "Cả năm 2025",
    "six months against twelve": "sáu tháng so với mười hai tháng",
    "six months against six": "sáu tháng so với sáu tháng",
    "Two ways to compare 2026 with 2025": "Hai cách so năm 2026 với năm 2025",
    "How much stock is there at the end of the quarter?": "Cuối quý còn bao nhiêu hàng trong kho?",
    "Units on hand, all categories, first quarter of 2026": "Số sản phẩm tồn, mọi ngành hàng, quý 1 năm 2026",
    "30 Jan": "30/1",
    "27 Feb": "27/2",
    "31 Mar": "31/3",
    "The same goods counted three times": "Cùng một lô hàng bị đếm ba lần",
    "The last count of the quarter": "Lần đếm cuối cùng của quý",
    "Stock in the first quarter of 2026": "Tồn kho quý 1 năm 2026",
    "From the slicer to the chart": "Từ slicer tới biểu đồ",
    "metric_list has no relationship with any other table": "metric_list không nối với bảng nào khác",
    "Chart": "Biểu đồ",
    "reads “Orders”": "đọc được “Orders”",
    "returns [Orders]": "trả về [Orders]",
    "Nothing selected, or several values: SELECTEDVALUE returns its second argument.": "Chưa chọn gì hoặc chọn nhiều giá trị: SELECTEDVALUE trả về đối số thứ hai.",
    "How the choice in the slicer reaches the chart": "Lựa chọn trên slicer đi tới biểu đồ thế nào",
    "What makes a column heavy?": "Điều gì làm một cột nặng?",
    "fact_orders: 3,659 rows, number of different values per column": "fact_orders có 3,659 dòng, hình cho thấy số giá trị khác nhau của mỗi cột",
    "order_id never repeats, so it hardly compresses. status takes almost no space.": "order_id không bao giờ lặp nên gần như không nén được. status chỉ có ba giá trị nên rất nhẹ.",
    "Number of different values in each column": "Số giá trị khác nhau trong mỗi cột",
    "Which rows reach this person?": "Người này nhận được những dòng nào?",
    "The rule runs again for everyone who opens the report": "Quy tắc chạy lại cho từng người mở báo cáo",
    "Signed in": "Đang đăng nhập",
    "North and South only": "chỉ North và South",
    "72.4% of the revenue in 2025": "72.4% doanh thu năm 2025",
    "Not listed in user_access? Then no row passes, and the report is empty.": "Không có tên trong user_access thì không dòng nào lọt qua, báo cáo sẽ trống.",
    "In dynamic RLS the filter travels from the e-mail to the orders": "Bộ lọc của RLS động đi từ e-mail tới đơn hàng",
    "One page, four questions": "Một trang, bốn câu hỏi",
    "The reader moves from top to bottom": "Người đọc đi từ trên xuống dưới",
    "Did we reach the target?": "Có đạt chỉ tiêu không?",
    "99.9% of target, revenue down 10.9%": "Đạt 99.9% chỉ tiêu, doanh thu giảm 10.9%",
    "Why did revenue fall?": "Vì sao doanh thu giảm?",
    "Too many customers left": "Quá nhiều khách rời đi",
    "Should we buy more goods?": "Có nên nhập thêm hàng?",
    "Stock for 27 months": "Hàng đủ bán 27 tháng",
    "What do we do now?": "Vậy nên làm gì?",
    "Central: win back customers and find new ones": "Central: kéo khách cũ quay lại và tìm khách mới",
    "The page layout: each block answers one question": "Bố cục trang báo cáo, mỗi khối trả lời một câu hỏi",
    "Where did 75.9 million go?": "75.9 triệu đã đi đâu?",
    "Revenue in million VND, January to June": "Doanh thu tháng 1 đến tháng 6, đơn vị triệu đồng",
    "177 customers": "177 khách",
    "133 customers": "133 khách",
    "148 customers": "148 khách",
    "From 695.2 million down to 619.3 million": "Từ 695.2 triệu xuống 619.3 triệu",
    "How many months will the stock last?": "Hàng trong kho bán được bao nhiêu tháng?",
    "Last stock count divided by average monthly units sold, July 2025 to June 2026": "Lần đếm cuối chia cho số lượng bán trung bình mỗi tháng, từ tháng 7/2025 đến tháng 6/2026",
    "12 months": "12 tháng",
    "24 months": "24 tháng",
    "Months of cover per category": "Số tháng bán hết của từng ngành hàng",
    "Gained": "Thêm vào",
}
