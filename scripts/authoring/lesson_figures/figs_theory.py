# scripts/authoring/lesson_figures/figs_theory.py
"""Illustrations for the theory courses: Data Foundations, Data Visualization, Critical Thinking, KPI Metrics,
Data Storytelling."""

from __future__ import annotations

from kit import (ACCENT, ACCENT_SOFT, BRAND, BRAND_DARK, BRAND_SOFT, GREEN, GREEN_SOFT, INK, LINE, MUTED, RED, RED_SOFT, W, arrow,
                 bars, box, circle, compare, cycle, flow, footnote, funnel, line, linechart, matrix, path, pyramid, rect, stack, svg, text,
                 title, tree)
from svg import table

GREY_BAR = "#d6d1d4"


# ================================================================== Data Foundations
def dikw() -> str:
    b = title("From data to action: each level adds meaning")
    b.append(pyramid(220, 64, [("Action", "restart the voucher for new users"), ("Insight", "repeat rate fell after the voucher ended"),
                               ("Information", "repeat rate: 32% → 24%"), ("Data", "order_id, customer_id, date, amount")], h=46, top_w=150, step=70))
    b.append(text(470, 92, "Decision", 12, MUTED, "middle", 700))
    b.append(text(470, 142, "Why it happened", 12, MUTED, "middle", 700))
    b.append(text(470, 192, "Summarised, in context", 12, MUTED, "middle", 700))
    b.append(text(470, 242, "Raw facts", 12, MUTED, "middle", 700))
    b.append(footnote("An analyst's job is to climb the pyramid: a table of numbers is not yet an answer.", 290))
    return svg(W, 308, b, "Data, information, insight, action")


def maturity() -> str:
    b = title("Five stages of data maturity")
    stages = [("1. Ad hoc", "personal Excel files"), ("2. Reporting", "regular reports"), ("3. Centralised", "warehouse, one truth"),
              ("4. Analytical", "explain why, A/B tests"), ("5. Data-driven", "data in every decision")]
    tones = ["red", "accent", "brand", "brand", "green"]
    for i, ((hd, bd), tone) in enumerate(zip(stages, tones)):
        x = 24 + i * 120
        y = 200 - i * 30
        b.append(box(x, y, 112, 68 + i * 30, hd, bd, tone, head_size=12, body_size=10.5))
    b.append(footnote("Not every company needs stage 5; a wrong 'active user' definition hurts more as the company grows.", 296))
    return svg(W, 314, b, "Data maturity ladder")


def five_roles() -> str:
    b = title("Five data roles and the question each one answers")
    roles = [("Data Analyst", "What happened, why,\nwhat should we do?", "brand"), ("Business Analyst", "What does the\nbusiness need?", "accent"),
             ("BI Developer", "Reliable self-service\nnumbers for all", "green"), ("Data Engineer", "Data from sources to\nwarehouse, on time", "grey"),
             ("Data Scientist", "What will happen?\nAutomate decisions", "red")]
    for i, (hd, bd, tone) in enumerate(roles):
        x = 24 + i * 120
        b.append(box(x, 70, 112, 110, hd, bd, tone, head_size=12, body_size=10.5))
    b.append(arrow(40, 206, 600, 206))
    b.append(text(40, 226, "closer to the business", 11, MUTED))
    b.append(text(600, 226, "closer to engineering / modelling", 11, MUTED, "end"))
    b.append(footnote("Titles overlap between companies: read the job description for the main question and the tools.", 262))
    return svg(W, 280, b, "The five data roles")


def structure_types() -> str:
    b = title("Data by structure")
    items = [("Structured", "rows & columns,\nfixed schema", "orders table,\nExcel sheet", "green"),
             ("Semi-structured", "tags / keys,\nflexible schema", "JSON from an API,\nlogs", "accent"),
             ("Unstructured", "no predefined\nmodel", "reviews, images,\ncall recordings", "red")]
    for i, (hd, bd, ex, tone) in enumerate(items):
        x = 24 + i * 202
        b.append(box(x, 70, 190, 84, hd, bd, tone))
        b.append(text(x + 95, 178, "e.g. " + ex.split("\n")[0], 11.5, INK, "middle"))
        b.append(text(x + 95, 194, ex.split("\n")[1], 11.5, INK, "middle"))
    b.append(footnote("Analysts mostly query structured data; semi-structured data is flattened first, unstructured data needs extra processing.", 236))
    return svg(W, 262, b, "Structured, semi-structured and unstructured data")


def noir() -> str:
    b = title("Four levels of measurement: what you can do with each")
    rows = [["Nominal", "city, channel", "=, count, mode"], ["Ordinal", "rating 1–5, tier", "+ order, median"],
            ["Interval", "temperature °C", "+ differences, mean"], ["Ratio", "revenue, age", "+ ratios (twice as much)"]]
    b.append(table(60, 66, ["level", "example", "allowed operations"], rows, [110, 170, 240], rowh=32,
                   fills={(0, 0): "#f5f3f4", (1, 0): ACCENT_SOFT, (2, 0): BRAND_SOFT, (3, 0): GREEN_SOFT}, bold_cols=(0,)))
    b.append(footnote("Averaging an ordinal scale (satisfaction 1–5) is common but hides the distribution: also show the % per level.", 252))
    return svg(W, 270, b, "Nominal, ordinal, interval and ratio scales")


def six_steps() -> str:
    b = title("Six steps from question to action (a loop, not a line)")
    b.append(cycle(["Ask", "Prepare", "Process", "Analyze", "Share", "Act"], 200, 170, 90, size=12.5))
    b.append(text(420, 96, "Most analyses fail at step 1:", 12.5, INK, weight=700))
    b.append(text(420, 116, "a vague question gets a vague answer.", 12, MUTED))
    b.append(text(420, 152, "Going back is normal:", 12.5, INK, weight=700))
    b.append(text(420, 172, "analysis often reveals a data issue", 12, MUTED))
    b.append(text(420, 190, "(back to Process) or a better question", 12, MUTED))
    b.append(text(420, 208, "(back to Ask).", 12, MUTED))
    return svg(W, 300, b, "The six-step analysis process")


def analytics_types() -> str:
    b = title("Four types of analytics: more value, more difficulty")
    pts = [("Descriptive", "What happened?", 100, 220), ("Diagnostic", "Why did it happen?", 240, 175), ("Predictive", "What will happen?", 380, 130),
           ("Prescriptive", "What should we do?", 520, 85)]
    b.append(arrow(60, 260, 610, 260))
    b.append(arrow(60, 260, 60, 60))
    b.append(text(600, 280, "difficulty", 11, MUTED, "end"))
    b.append(f'<g transform="translate(46,160) rotate(-90)">{text(0, 0, "value", 11, MUTED, "middle")}</g>')
    tones = ["grey", "brand", "accent", "green"]
    for (hd, q, x, y), tone in zip(pts, tones):
        b.append(box(x - 62, y - 26, 124, 52, hd, q, tone, head_size=12.5, body_size=11))
    b.append(footnote("Most analyst work is descriptive + diagnostic done well; prediction is useless if the description is wrong.", 314))
    return svg(W, 340, b, "Descriptive, diagnostic, predictive and prescriptive analytics")


def oltp_olap() -> str:
    b = title("OLTP runs the business, OLAP analyses it")
    b.append(compare(("OLTP (app database)", ["Many small reads / writes", "Current state: one order now", "Normalised, many tables",
                                               "Users: the app, customers"]),
                     ("OLAP (warehouse)", ["Few big scans and aggregations", "History: every order ever", "Denormalised, star schema",
                                          "Users: analysts, dashboards"]), 66, tones=("accent", "brand"), marks=("•", "•")))
    b.append(footnote("Never run heavy analysis on the production database: query the warehouse copy.", 250))
    return svg(W, 268, b, "OLTP vs OLAP")


def data_stack() -> str:
    b = title("The full picture: from source systems to decisions")
    b.append(flow([("Sources", "app DB, CRM,\nads, files"), ("Pipelines", "ETL / ELT\n(scheduled)"), ("Warehouse", "BigQuery,\nSnowflake…"),
                   ("Models", "clean tables,\nmetrics"), ("BI tools", "dashboards,\nreports"), ("Decisions", "people act")], 74, 90,
                  ["grey", "accent", "brand", "brand", "green", "green"], gap=18))
    b.append(text(W / 2, 198, "Data Engineer  ←───────→  Analytics / BI  ←───────→  Data Analyst & business", 11.5, MUTED, "middle"))
    b.append(footnote("When a dashboard number looks wrong, walk this chain backwards to find where it broke.", 236))
    return svg(W, 254, b, "A modern data stack")


def keys() -> str:
    b = title("Primary key identifies a row; foreign key points to another table")
    b.append(text(24, 70, "customers", 12, MUTED, weight=700, mono=True))
    b.append(table(24, 78, ["customer_id (PK)", "name", "city"], [["C01", "An", "HN"], ["C02", "Binh", "HCM"]], [120, 70, 60], rowh=28, mono_cols=(0,),
                   fills={(None, 0): ACCENT_SOFT, (0, 0): ACCENT_SOFT, (1, 0): ACCENT_SOFT}))
    b.append(text(330, 70, "orders", 12, MUTED, weight=700, mono=True))
    b.append(table(330, 78, ["order_id (PK)", "customer_id (FK)", "amount"], [["O1", "C01", "120"], ["O2", "C01", "80"], ["O3", "C02", "200"]], [100, 120, 70],
                   rowh=28, mono_cols=(0, 1, 2), fills={(None, 1): BRAND_SOFT, (0, 1): BRAND_SOFT, (1, 1): BRAND_SOFT, (2, 1): BRAND_SOFT}))
    b.append(text(24, 210, "One customer → many orders (1 : N). The foreign key lives on the 'many' side.", 12, INK))
    b.append(footnote("A primary key is unique and never NULL. Joining on the wrong key duplicates or loses rows.", 250))
    return svg(W, 268, b, "Primary and foreign keys")


def star_schema() -> str:
    b = title("Star schema: one fact table in the middle, dimensions around it")
    b.append(box(230, 120, 180, 70, "fact_orders", "order_id, date_id, customer_id,\nproduct_id, amount, qty", "brand", body_size=10.5))
    dims = [(50, 70, "dim_date", "date, month, weekday"), (430, 70, "dim_customer", "city, segment"), (50, 210, "dim_product", "category, brand"),
            (430, 210, "dim_store", "region, type")]
    for x, y, hd, bd in dims:
        b.insert(1, line(x + 80, y + 27, 320, 155, stroke=LINE, sw=1.6))
        b.append(box(x, y, 160, 54, hd, bd, "accent", body_size=10.5))
    b.append(box(230, 120, 180, 70, "fact_orders", "order_id, date_id, customer_id,\nproduct_id, amount, qty", "brand", body_size=10.5))
    b.append(footnote("Facts = events with numbers (one row per order line). Dimensions = descriptions you filter and group by.", 296))
    return svg(W, 314, b, "A star schema")


def quality_dims() -> str:
    b = title("Six dimensions of data quality")
    dims = [("Completeness", "20% of customers have no city"), ("Accuracy", "birth year 1890"), ("Consistency", "'HCMC' vs 'TP.HCM'"),
            ("Timeliness", "dashboard 2 days late"), ("Validity", "email without '@'"), ("Uniqueness", "order loaded twice")]
    tones = ["brand", "accent", "green", "brand", "accent", "green"]
    for i, ((hd, bd), tone) in enumerate(zip(dims, tones)):
        x = 24 + (i % 3) * 202
        y = 70 + (i // 3) * 92
        b.append(box(x, y, 190, 78, hd, bd, tone))
    b.append(footnote("Name the dimension when you report: 'validity issue: 312 orders delivered before they were placed'.", 276))
    return svg(W, 294, b, "The six data quality dimensions")


# ================================================================== Data Visualization
def three_principles() -> str:
    b = title("Three principles of a good chart")
    items = [("Accurate", "bars start at zero, labelled axes,\nnothing cut to exaggerate", "green"),
             ("Helpful", "message title, highlights,\nbenchmarks, annotations", "brand"),
             ("Scalable", "readable on a phone; details\nin tooltip or appendix", "accent")]
    for i, (hd, bd, tone) in enumerate(items):
        b.append(box(24 + i * 202, 70, 190, 96, hd, bd, tone, head_size=14))
    b.append(footnote("If a chart fails 'accurate', the other two do not matter.", 200))
    return svg(W, 218, b, "Accurate, helpful, scalable")


def truncated_axis() -> str:
    b = title("Same data, two stories: a cut y-axis exaggerates the change")
    vals = [96, 98, 101]
    labels = ["Q1", "Q2", "Q3"]
    b.append(text(160, 74, "y-axis starts at 95 ✗", 12, RED, "middle", 700))
    # truncated
    x0, y0, w, h = 60, 90, 200, 150
    for i, v in enumerate(vals):
        bh = h * (v - 95) / 7
        b.append(rect(x0 + 20 + i * 64, y0 + h - bh, 40, bh, fill=RED, stroke="none", rx=3))
        b.append(text(x0 + 40 + i * 64, y0 + h + 16, labels[i], 11.5, INK, "middle"))
    b.append(line(x0, y0 + h, x0 + w, y0 + h, stroke=LINE))
    b.append(text(480, 74, "y-axis starts at 0 ✓", 12, GREEN, "middle", 700))
    b.append(bars(380, 90, 200, 150, labels, vals, color=GREEN))
    b.append(footnote("Bars must start at zero (their length is the value). Lines may zoom in, but say so and label the axis.", 290))
    return svg(W, 322, b, "Truncated vs zero-based axis")


def chart_families() -> str:
    b = title("Eight chart families: start from the question")
    fam = [("Comparison", "bar, column"), ("Over time", "line, area"), ("Proportions", "pie, treemap"), ("Parts-to-whole", "stacked, waterfall"),
           ("Correlation", "scatter, heatmap"), ("Distribution", "histogram, box"), ("Flow", "funnel, Sankey"), ("Connections", "network")]
    tones = ["brand", "accent", "green", "grey"]
    for i, (hd, bd) in enumerate(fam):
        x = 24 + (i % 4) * 151
        y = 70 + (i // 4) * 84
        b.append(box(x, y, 141, 72, hd, bd, tones[i % 4]))
    b.append(footnote("Ask 'what do I want the reader to compare?' first; the chart type follows.", 270))
    return svg(W, 288, b, "The eight chart families")


def decision_path() -> str:
    b = title("A short decision path for the four classic charts")
    b.append(tree("What is the message?", [("Change over time", ["Line chart"]), ("Compare categories", ["Bar chart (sorted)"]),
                                             ("Share of a total", ["Stacked bar / pie (≤ 5 parts)"]), ("Relationship", ["Scatter plot"])], 66))
    b.append(footnote("Default to a sorted bar chart when in doubt; avoid 3D and dual axes.", 222))
    return svg(W, 240, b, "Choosing between line, bar, share and scatter charts")


def colour_uses() -> str:
    b = title("Four jobs colour can do")
    x0 = 24
    # categories
    b.append(text(x0 + 70, 72, "Distinguish categories", 12, INK, "middle", 700))
    for i, c in enumerate([BRAND, ACCENT, GREEN]):
        b.append(rect(x0 + 20 + i * 36, 156 - (70 - i * 15), 28, 70 - i * 15, fill=c, stroke="none", rx=3))
    # quantity
    x1 = 174
    b.append(text(x1 + 70, 72, "Show quantity", 12, INK, "middle", 700))
    for i in range(5):
        b.append(rect(x1 + 10 + i * 26, 92, 24, 50, fill=BRAND, stroke="none", rx=3, opacity=round(0.2 + i * 0.2, 2)))
    # highlight
    x2 = 330
    b.append(text(x2 + 70, 72, "Highlight one thing", 12, INK, "middle", 700))
    for i, hgt in enumerate([60, 48, 30, 54]):
        b.append(rect(x2 + 14 + i * 30, 156 - hgt, 22, hgt, fill=RED if i == 2 else GREY_BAR, stroke="none", rx=3))
    # meaning
    x3 = 486
    b.append(text(x3 + 66, 72, "Carry meaning", 12, INK, "middle", 700))
    for i, (c, t) in enumerate([(GREEN, "above target"), (ACCENT, "watch"), (RED, "below target")]):
        b.append(circle(x3 + 20, 96 + i * 24, 7, fill=c))
        b.append(text(x3 + 34, 100 + i * 24, t, 11.5, INK))
    b.append(footnote("Rule of thumb: grey by default, one accent colour for the point you are making.", 200))
    return svg(W, 218, b, "Four uses of colour in charts")


def makeover() -> str:
    b = title("A quick makeover: remove, then emphasise")
    b.append(text(160, 236, "before", 12, MUTED, "middle", 700))
    cols = [BRAND, ACCENT, GREEN, RED, "#3a6fb0", "#7c5cbf"]
    for i, hgt in enumerate([60, 90, 45, 110, 70, 80]):
        b.append(rect(46 + i * 38, 210 - hgt, 28, hgt, fill=cols[i], stroke="#333", rx=0, sw=1))
    for k in range(5):
        b.append(line(40, 210 - k * 28, 280, 210 - k * 28, stroke="#bbb", sw=1))
    b.append(text(464, 236, "after", 12, MUTED, "middle", 700))
    b.append(text(344, 78, "April sales doubled after the campaign", 13, INK, weight=700))
    for i, hgt in enumerate([60, 90, 45, 110, 70, 80]):
        b.append(rect(350 + i * 38, 210 - hgt, 28, hgt, fill=BRAND if i == 3 else GREY_BAR, stroke="none", rx=3))
    b.append(text(350 + 3 * 38 + 14, 210 - 110 - 8, "110", 11.5, BRAND_DARK, "middle", 700))
    b.append(line(344, 210, 584, 210, stroke=LINE))
    b.append(footnote("Remove gridlines, borders and rainbow colours; add a message title and one highlight.", 264))
    return svg(W, 282, b, "Chart makeover before and after")


def type_hierarchy() -> str:
    b = title("A clear text hierarchy on a chart")
    b.append(rect(40, 62, 560, 200, fill="#fff", stroke=LINE, rx=10))
    b.append(text(60, 92, "App orders overtook web in May", 17, INK, weight=700))
    b.append(text(60, 112, "Orders per month, thousands, Jan–Jun 2026", 12, MUTED))
    b.append(linechart(70, 128, 330, 100, [([20, 22, 25, 29, 34, 38], BRAND, "App"), ([30, 31, 30, 31, 30, 29], GREY_BAR, "Web")],
                       ["Jan", "Feb", "Mar", "Apr", "May", "Jun"], vmin=15, vmax=40))
    b.append(text(60, 256, "Source: Orders DB", 10.5, MUTED))
    labels = [(92, "1  message title (largest)"), (112, "2  what & unit & period"), (190, "3  direct labels, no legend"), (256, "4  source (smallest)")]
    for y, s in labels:
        b.append(text(612, y, s, 10.5, BRAND_DARK, "end", 700))
    return svg(W, 280, b, "Text hierarchy on a chart")


def annotation() -> str:
    b = title("Annotations explain the spikes the reader will ask about")
    b.append(linechart(60, 80, 480, 150, [([40, 42, 41, 70, 48, 46, 47, 49], BRAND, "")], ["W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8"], vmin=30,
                       vmax=75))
    b.append(path("M240,100 C260,80 300,74 330,74", stroke=MUTED, sw=1.2))
    b.append(text(336, 78, "W4: 11.11 flash sale", 12, INK, weight=700))
    b.append(text(336, 94, "+70% for 3 days, then back to normal", 11.5, MUTED))
    b.append(footnote("Write the annotation on the chart, next to the point, in plain words.", 272))
    return svg(W, 290, b, "Annotating an event on a line chart")


def slide_anatomy() -> str:
    b = title("Anatomy of an analysis slide")
    b.append(rect(40, 62, 400, 230, fill="#fff", stroke=LINE, rx=8))
    b.append(text(56, 84, "Sale performance", 11, BRAND, weight=700))
    b.append(text(56, 106, "Revenue +18% MoM, driven by app users", 15, INK, weight=700))
    b.append(rect(56, 120, 230, 130, fill="#faf8fb", stroke=LINE, rx=6))
    b.append(text(64, 136, "Revenue by channel, bn VND", 10, MUTED))
    for i, hgt in enumerate([40, 52, 60, 88]):
        b.append(rect(80 + i * 46, 240 - hgt, 30, hgt, fill=BRAND if i == 3 else GREY_BAR, stroke="none", rx=3))
    for i, s in enumerate(["• App +32% vs +5% web", "• Benchmark: market +6%", "• Next: push app-only", "  voucher in July"]):
        b.append(text(300, 140 + i * 18, s, 10.5, INK))
    b.append(text(56, 270, "Jan–Jun 2026 · Source: Orders DB · Appendix A2", 9.5, MUTED))
    parts = [(84, "1 Topic"), (106, "2 Tagline = conclusion"), (140, "3 Supporting ideas"), (190, "4–5 Chart + title"),
             (270, "6–8 Period, source, appendix")]
    for y, s in parts:
        b.append(line(442, y - 4, 456, y - 4, stroke=MUTED, sw=1))
        b.append(text(460, y, s, 11, BRAND_DARK, weight=700))
    return svg(W, 310, b, "The parts of an analysis slide")


def f_layout() -> str:
    b = title("F-layout: the eye reads top-left first, then across, then down")
    b.append(rect(80, 62, 480, 230, fill="#fff", stroke=LINE, rx=8))
    b.append(rect(100, 80, 440, 26, fill=BRAND_SOFT, stroke="none", rx=4))
    b.append(rect(100, 118, 300, 18, fill=ACCENT_SOFT, stroke="none", rx=4))
    b.append(rect(100, 148, 200, 120, fill="#f5f3f4", stroke="none", rx=4))
    b.append(rect(320, 148, 220, 120, fill="#f5f3f4", stroke="none", rx=4))
    b.append(path("M104,94 L530,94 M104,128 L390,128 M110,140 L110,272", stroke=RED, sw=3, opacity=None))
    b.append(text(540, 98, "1", 13, RED, weight=700))
    b.append(text(398, 132, "2", 13, RED, weight=700))
    b.append(text(116, 284, "3", 13, RED, weight=700))
    b.append(footnote("Put the tagline on line 1, the key number at the start of line 2, the main chart on the left.", 312))
    return svg(W, 330, b, "F-shaped reading pattern on a slide")


def ppi() -> str:
    b = title("PPI: open with Position → Problem → Impact")
    b.append(flow([("Position", "Revenue in August:\n40B"), ("Problem", "Only 80% of\nthe KPI"), ("Impact", "YTD gap 25B: we miss\nthe annual target")], 74, 96,
                  ["grey", "red", "accent"]))
    b.append(text(W / 2, 206, "→ then the core slides: why it happened and what we propose.", 12.5, INK, "middle", 700))
    b.append(footnote("Busy executives decide in the first minute whether to listen: give them the stakes first.", 240))
    return svg(W, 258, b, "Position, problem, impact")


def core_complement() -> str:
    b = title("Core slides tell the story; complement slides back it up")
    b.append(stack(24, 70, 290, [("Core: PPI opening", "1 slide", "brand"), ("Core: 3 key findings", "1 each", "brand"),
                                  ("Core: recommendation + ask", "1 slide", "green")], h=44)[0])
    b.append(stack(330, 70, 286, [("Appendix: methodology", "", "grey"), ("Appendix: data definitions", "", "grey"),
                                   ("Appendix: detailed breakdowns", "", "grey")], h=44)[0])
    b.append(footnote("Rule: if someone asks 'how did you get this number?', the answer lives in the appendix, not on the core slide.", 252))
    return svg(W, 270, b, "Core vs complement slides")


# ================================================================== Critical Thinking
def ct_steps() -> str:
    b = title("Six steps to apply critical thinking")
    b.append(flow([("Clarify", "purpose"), ("Question", "sources"), ("Identify", "arguments"), ("Analyse", "how they fit"), ("Evaluate", "strengths,\nlimits"),
                   ("Create", "your own\nargument")], 74, 84, ["grey", "accent", "accent", "brand", "brand", "green"], gap=16))
    b.append(footnote("Most mistakes happen at 'Question': a dashboard or a report is a source too, check how it was built.", 192))
    return svg(W, 210, b, "The six steps of critical thinking")


def cer() -> str:
    b = title("Claim – Evidence – Reasoning")
    b.append(box(24, 72, 190, 96, "Claim", "Voucher ending caused\nthe repeat-rate drop", "brand", head_size=14))
    b.append(box(225, 72, 190, 96, "Evidence", "Drop starts the week it\nended; only voucher users", "accent", head_size=14))
    b.append(box(426, 72, 190, 96, "Reasoning", "Same timing + same segment,\nother causes ruled out", "green", head_size=14))
    b.append(arrow(216, 120, 223, 120))
    b.append(arrow(417, 120, 424, 120))
    b.append(footnote("A claim without evidence is an opinion; evidence without reasoning is a coincidence.", 202))
    return svg(W, 220, b, "The claim-evidence-reasoning structure")


def gap() -> str:
    b = title("A problem is a gap between expectation and reality")
    b.append(linechart(60, 80, 420, 150, [([90, 92, 94, 96, 98], "#a8a2a6", "target"), ([90, 91, 89, 86, 84], RED, "actual")],
                       ["Jan", "Feb", "Mar", "Apr", "May"], vmin=80, vmax=100))
    b.append(line(480, 92, 480, 196, stroke=BRAND, sw=2, dash="4 3"))
    b.append(text(492, 140, "gap = 14 pts", 13, BRAND_DARK, weight=700))
    b.append(text(492, 158, "the problem", 11.5, MUTED))
    b.append(footnote("State it with numbers: 'success rate 84% vs 98% target in May' beats 'payments are bad'.", 282))
    return svg(W, 300, b, "Expectation vs reality gap")


def five_whys() -> str:
    b = title("5 WHY: keep asking until you reach a cause you can act on")
    whys = ["Revenue fell 12%", "Fewer orders from new users", "Fewer new users signed up", "Ads were paused for 2 weeks",
            "Budget approval was late (process)"]
    for i, s in enumerate(whys):
        y = 66 + i * 44
        b.append(box(60 + i * 24, y, 360, 34, s, "", "green" if i == 4 else ("red" if i == 0 else "grey"), head_size=12))
        if i:
            b.append(text(46 + i * 24, y + 22, "why?", 11, BRAND_DARK, "end", 700))
    b.append(footnote("Stop when the answer is a cause you can fix and verify with data, not when you reach 5.", 302))
    return svg(W, 320, b, "Five whys chain")


def fishbone() -> str:
    b = title("Fishbone (Ishikawa, 6M): brainstorm causes by category")
    b.append(line(60, 170, 520, 170, stroke=INK, sw=3))
    b.append(box(522, 145, 94, 50, "Late", "deliveries", "red", head_size=12))
    cats = ["Man", "Machine", "Method", "Material", "Measurement", "Mother nature"]
    for i, c in enumerate(cats):
        x = 120 + (i % 3) * 140
        top = i < 3
        y1 = 80 if top else 260
        b.append(line(x, y1, x + 60, 170, stroke=MUTED, sw=1.8))
        b.append(text(x, y1 + (-8 if top else 18), c, 12, BRAND_DARK, "middle", 700))
    b.append(footnote("6M makes sure you do not stop at the first cause; then check each one against data.", 314))
    return svg(W, 332, b, "Fishbone diagram with 6M categories")


def pareto() -> str:
    b = title("Pareto 80/20: a few causes explain most of the problem")
    vals = [420, 260, 110, 70, 50, 40, 30, 20]
    labs = ["late", "wrong", "damaged", "missing", "address", "payment", "app", "other"]
    b.append(bars(40, 76, 520, 170, labs, vals, highlight={0, 1}, color=GREY_BAR, hi_color=BRAND))
    total = sum(vals)
    cum, pts = 0, []
    for i, v in enumerate(vals):
        cum += v
        x = 40 + 520 / 8 * i + 520 / 16
        pts.append((x, 76 + 170 - 170 * cum / total))
    b.append(path("M" + " L".join(f"{a:.1f},{c:.1f}" for a, c in pts), stroke=ACCENT, sw=2.2))
    for a, c in pts:
        b.append(circle(a, c, 3, fill=ACCENT))
    b.append(text(574, pts[1][1] + 4, "68%", 12, "#8a5d06", weight=700))
    b.append(footnote("Complaint reasons, sorted: the top 2 reasons are 68% of complaints. Fix those first.", 290))
    return svg(W, 308, b, "Pareto chart of complaint reasons")


def mece() -> str:
    b = title("MECE: no overlaps, no gaps")
    b.append(text(170, 74, "Not MECE ✗", 13, RED, "middle", 700))
    b.append(circle(140, 160, 60, fill=RED_SOFT, stroke=RED, sw=1.5, opacity=0.8))
    b.append(circle(200, 160, 60, fill=ACCENT_SOFT, stroke=ACCENT, sw=1.5, opacity=0.8))
    b.append(text(120, 164, "young", 12, INK, "middle"))
    b.append(text(220, 164, "students", 12, INK, "middle"))
    b.append(text(170, 246, "overlap + who is missing?", 11.5, MUTED, "middle"))
    b.append(text(470, 74, "MECE ✓", 13, GREEN, "middle", 700))
    for i, (s, t) in enumerate([("< 25", BRAND_SOFT), ("25–40", ACCENT_SOFT), ("> 40", GREEN_SOFT)]):
        b.append(rect(360 + i * 76, 110, 72, 100, fill=t, stroke="none", rx=6))
        b.append(text(396 + i * 76, 164, s, 13, INK, "middle", 700))
    b.append(text(470, 246, "every customer in exactly one group", 11.5, MUTED, "middle"))
    b.append(footnote("Easy MECE splits: a formula (revenue = users × ARPU), a process (funnel steps), or opposites (new vs returning).", 286))
    return svg(W, 304, b, "MECE vs overlapping categories")


def issue_tree() -> str:
    b = title("Issue tree: break the question into MECE branches")
    b.append(tree("Why did recruitment cost rise?", [("More hires", ["Higher turnover", "New team opened"]),
                                                       ("Cost per hire up", ["Agency fees up", "Longer time to hire"]),
                                                       ("Other costs", ["Job ads", "Tools"])], 66))
    b.append(footnote("Each level answers 'why?' (diagnostic) or 'how?' (solution) for the level above.", 286))
    return svg(W, 304, b, "An issue tree")


def impact_effort() -> str:
    b = title("Impact × effort: do the quick wins first")
    b.append(matrix(90, 70, 460, 200, "effort →", "impact →", [("Quick wins", "do now", "green"), ("Big bets", "plan carefully", "brand"),
                                                              ("Fill-ins", "if time allows", "grey"), ("Money pits", "avoid", "red")]))
    b.append(footnote("Estimate both with the team; the matrix is for discussion, not false precision.", 320))
    return svg(W, 338, b, "Impact vs effort matrix")


def weighted_criteria() -> str:
    b = title("Weighted decision criteria")
    rows = [["impact", "40%", "4", "3", "5"], ["cost", "30%", "3", "5", "2"], ["speed", "30%", "5", "4", "2"], ["score", "", "3.9", "3.9", "3.2"]]
    b.append(table(60, 66, ["criterion", "weight", "Option A", "Option B", "Option C"], rows, [110, 80, 110, 110, 110], rowh=32,
                   fills={(3, None): BRAND_SOFT}, bold_cols=(0,)))
    b.append(text(60, 250, "score = Σ weight × rating (1–5). A tie (A = B) means: discuss the trade-off, not average harder.", 12, MUTED))
    b.append(footnote("Agree the weights BEFORE scoring the options, or the weights get bent towards a favourite.", 288))
    return svg(W, 306, b, "Weighted scoring of options")


def guesstimate() -> str:
    b = title("Guesstimate: top-down vs bottom-up")
    b.append(text(170, 74, "Top-down", 13, BRAND_DARK, "middle", 700))
    b.append(stack(40, 86, 260, [("HCMC population", "9M", "grey"), ("× drink coffee daily", "30%", "brand"), ("× buy from a shop", "40%", "brand"),
                                  ("= cups / day", "≈ 1.1M", "green")], h=36)[0])
    b.append(text(470, 74, "Bottom-up", 13, "#8a5d06", "middle", 700))
    b.append(stack(340, 86, 276, [("coffee shops", "≈ 15 000", "grey"), ("× cups / shop / day", "≈ 80", "accent"), ("", "", "white"),
                                   ("= cups / day", "≈ 1.2M", "green")], h=36)[0])
    b.append(footnote("Do both: if they land in the same range (1.1M vs 1.2M) your assumptions are probably reasonable.", 284))
    return svg(W, 302, b, "Top-down and bottom-up estimates")


# ================================================================== KPI Metrics
def metric_kpi_okr() -> str:
    b = title("Metric, KPI, OKR: from 'anything measurable' to 'what we commit to'")
    b.append(rect(40, 66, 560, 200, fill="#f5f3f4", stroke="none", rx=16))
    b.append(text(60, 90, "Metric: anything you can measure consistently", 12.5, INK, weight=700))
    b.append(rect(80, 104, 480, 140, fill=BRAND_SOFT, stroke="none", rx=14))
    b.append(text(100, 128, "KPI: a metric tied to a key goal + owner + target + cadence", 12.5, BRAND_DARK, weight=700))
    b.append(rect(120, 144, 400, 82, fill=GREEN_SOFT, stroke="none", rx=12))
    b.append(text(140, 168, "OKR (a quarter): 1 Objective +", 12.5, "#1d6b42", weight=700))
    b.append(text(140, 188, "2–4 Key Results, often KPIs with a deadline", 12, "#1d6b42"))
    b.append(text(140, 210, "KR: payment success ≥ 98.5% by end of Q3", 11.5, MUTED, mono=True))
    b.append(footnote("Every KPI is a metric; few metrics deserve to be KPIs.", 292))
    return svg(W, 310, b, "Metric, KPI and OKR")


def leading_lagging() -> str:
    b = title("Leading indicators move first; lagging ones confirm later")
    b.append(linechart(60, 80, 390, 150, [([50, 52, 60, 68, 72, 74, 75], ACCENT, "activations (leading)"), ([40, 40, 41, 43, 49, 55, 58], BRAND, "revenue (lagging)")],
                       ["W1", "W2", "W3", "W4", "W5", "W6", "W7"], vmin=35, vmax=80))
    b.append(footnote("Manage with leading indicators (you can still act); report results with lagging ones.", 282))
    return svg(W, 300, b, "Leading vs lagging indicators")


def north_star() -> str:
    b = title("North Star Metric and its input metrics")
    b.append(box(220, 66, 200, 60, "North Star", "weekly successful payments", "brand", head_size=14))
    inputs = [("active users", "accent"), ("payments / user", "accent"), ("success rate", "accent")]
    for i, (s, tone) in enumerate(inputs):
        x = 40 + i * 200
        b.append(box(x, 170, 160, 46, s, "", tone, head_size=12.5))
        b.append(arrow(x + 80, 168, 320, 128))
    b.append(box(220, 248, 200, 40, "guardrail: fraud rate", "", "red", head_size=12))
    b.append(footnote("Teams move the inputs; the guardrail stops 'wins' that hurt the business (more payments but more fraud).", 318))
    return svg(W, 336, b, "North Star, input and guardrail metrics")


def gqm() -> str:
    b = title("Goal → Question → Metric")
    b.append(box(24, 120, 160, 64, "Goal", "make checkout\neasier", "brand", head_size=14))
    qs = ["Do users finish checkout?", "Do they retry payment?", "How long does it take?"]
    ms = ["checkout completion rate", "% payments with a retry", "median checkout time"]
    for i, (q, m) in enumerate(zip(qs, ms)):
        y = 70 + i * 66
        b.append(path(f"M186,152 C210,152 210,{y + 22} 232,{y + 22}", stroke=LINE, sw=1.6))
        b.append(box(234, y, 180, 44, q, "", "accent", head_size=12))
        b.append(arrow(416, y + 22, 444, y + 22))
        b.append(box(446, y, 170, 44, m, "", "green", head_size=12))
    b.append(footnote("Start from the decision and the questions; metrics come last.", 290))
    return svg(W, 308, b, "From goal to questions to metrics")


def seven_steps() -> str:
    b = title("Seven steps from goal to KPI")
    steps = [("1", "goal + owner"), ("2", "user behaviours"), ("3", "10–15 candidates"), ("4", "select 3–5"), ("5", "define precisely"), ("6", "check the data"),
             ("7", "targets + rhythm")]
    for i, (n, s) in enumerate(steps):
        x = 24 + i * 86
        tone = "green" if i == 6 else ("accent" if i in (2, 3) else "brand")
        b.append(box(x, 80, 80, 80, n, s, tone, head_size=18, body_size=10.5))
    b.append(footnote("Step 6 kills many good ideas: a metric you cannot compute reliably is only a wish.", 194))
    return svg(W, 212, b, "Seven steps to define KPIs")


def ecommerce_tree() -> str:
    b = title("E-commerce revenue as a metric tree")
    b.append(tree("Revenue", [("Orders", ["Visitors", "× Conversion rate"]), ("× Average order value", ["Items per order", "× Price per item"])], 70))
    b.append(footnote("Every node is a lever a team can own; a revenue drop is explained by finding which branch moved.", 226))
    return svg(W, 244, b, "Revenue decomposition for e-commerce")


def definition_card() -> str:
    b = title("Anatomy of a metric definition")
    rows = [("Name", "Payment success rate"), ("Formula", "successful payments / payment attempts"), ("Grain", "per day, per payment method"),
            ("Filters", "exclude test accounts, retries within 60s count once"), ("Owner", "Payments team"), ("Source", "dwh.fact_payments")]
    for i, (k, v) in enumerate(rows):
        y = 66 + i * 36
        b.append(rect(24, y, 120, 30, fill=BRAND_SOFT, stroke="none", rx=6))
        b.append(text(36, y + 20, k, 12.5, BRAND_DARK, weight=700))
        b.append(rect(150, y, 466, 30, fill="#fff", stroke=LINE, rx=6))
        b.append(text(162, y + 20, v, 12.5, INK))
    b.append(footnote("Two teams with the same metric name but different filters will report different numbers.", 300))
    return svg(W, 318, b, "A complete metric definition")


def aarrr() -> str:
    b = title("AARRR: the user journey as a funnel")
    b.append(funnel(80, 70, 360, [("Acquisition", 10000), ("Activation", 4000), ("Retention", 1800), ("Revenue", 600), ("Referral", 150)], h=36, gap=8))
    b.append(footnote("Find the step with the biggest drop relative to benchmarks; that is usually the best place to work.", 290))
    return svg(W, 308, b, "AARRR funnel")


def growth_accounting() -> str:
    b = title("Growth accounting: why active users changed")
    labels = ["Apr MAU", "+ new", "+ resurrected", "− churned", "May MAU"]
    vals = [10000, 1800, 600, -1500, 10900]
    x0, base_y, scale = 50, 250, 150 / 11000
    run = 0
    for i, (lb, v) in enumerate(zip(labels, vals)):
        x = x0 + i * 112
        if i in (0, 4):
            h = v * scale
            b.append(rect(x, base_y - h, 70, h, fill=BRAND, stroke="none", rx=3))
            b.append(text(x + 35, base_y - h - 6, f"{v:,}", 11.5, INK, "middle", 700))
            run = v
        else:
            top = run + max(v, 0)
            h = abs(v) * scale
            y = base_y - top * scale
            b.append(rect(x, y, 70, h, fill=GREEN if v > 0 else RED, stroke="none", rx=3))
            b.append(text(x + 35, y - 6, f"{v:+,}", 11.5, INK, "middle", 700))
            run += v
        b.append(text(x + 35, base_y + 16, lb, 11.5, INK, "middle"))
    b.append(line(40, base_y, 600, base_y, stroke=LINE))
    b.append(footnote("Net +900 hides 1,500 churned users: growth can look fine while retention gets worse.", 294))
    return svg(W, 312, b, "Waterfall of new, resurrected and churned users")


def volume_rate() -> str:
    b = title("Decompose a change: volume effect vs rate effect")
    b.append(text(24, 78, "Revenue = orders × AOV", 14, INK, weight=700, mono=True))
    rows = [["orders", "10 000", "9 000", "−10%"], ["AOV (k)", "200", "210", "+5%"], ["revenue (M)", "2 000", "1 890", "−5.5%"]]
    b.append(table(24, 92, ["", "June", "July", "change"], rows, [120, 90, 90, 80], rowh=30, mono_cols=(1, 2, 3), fills={(2, None): BRAND_SOFT}))
    b.append(box(430, 92, 186, 50, "volume effect", "−1000 × 200 = −200M", "red", body_size=11.5))
    b.append(box(430, 150, 186, 50, "rate effect", "+10 × 9000 = +90M", "green", body_size=11.5))
    b.append(text(523, 222, "net −110M ✓", 13, BRAND_DARK, "middle", 700))
    b.append(footnote("Fewer orders cost 200M, higher AOV gave back 90M: the conversation is about orders, not prices.", 258))
    return svg(W, 276, b, "Volume vs rate decomposition")


def simpson() -> str:
    b = title("Mix effect (Simpson's paradox): every segment up, total down")
    rows = [["App", "6.0%", "6.5%", "↑"], ["Web", "2.0%", "2.2%", "↑"], ["Total", "4.4%", "3.8%", "↓"]]
    b.append(table(24, 70, ["segment", "June conv.", "July conv.", ""], rows, [100, 100, 100, 40], rowh=30, mono_cols=(1, 2), fills={(2, None): RED_SOFT}))
    b.append(text(400, 92, "Traffic mix changed:", 12.5, INK, weight=700))
    b.append(text(400, 114, "June: 60% app / 40% web", 12, MUTED, mono=True))
    b.append(text(400, 134, "July: 40% app / 60% web", 12, MUTED, mono=True))
    b.append(text(400, 166, "More traffic from the low-", 12, INK))
    b.append(text(400, 184, "converting channel pulls the", 12, INK))
    b.append(text(400, 202, "total down.", 12, INK))
    b.append(footnote("Before explaining a total, split it by the main segments and check whether the mix moved.", 240))
    return svg(W, 258, b, "Simpson's paradox in conversion rates")


def scorecard() -> str:
    b = title("A KPI scorecard: actual, target, trend, status")
    rows = [["Revenue", "1.86B", "2.00B", "93%", "↗", "Watch"], ["New users", "5 400", "5 000", "108%", "↗", "On track"],
            ["Payment success", "97.1%", "98.5%", "−1.4 pts", "↘", "Off track"], ["NPS", "42", "40", "+2", "→", "On track"]]
    b.append(table(24, 66, ["KPI", "actual", "target", "vs target", "trend", "status"], rows, [130, 90, 90, 90, 60, 132], rowh=32, mono_cols=(1, 2, 3),
                   fills={(0, 5): ACCENT_SOFT, (1, 5): GREEN_SOFT, (2, 5): RED_SOFT, (3, 5): GREEN_SOFT}))
    b.append(footnote("One row per KPI, the same columns every week; the status rules are written down, not decided in the meeting.", 254))
    return svg(W, 272, b, "A KPI scorecard")


def seasonal_targets() -> str:
    b = title("Seasonal monthly targets: split the annual goal by last year's shape")
    share = [6, 6, 7, 7, 8, 8, 8, 8, 8, 9, 12, 13]
    labs = ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]
    b.append(bars(40, 76, 560, 160, labs, share, highlight={10, 11}, fmt="{:g}%"))
    b.append(footnote("A flat target (8.3% each month) makes Q1 look like a failure and Q4 look easy; seasonal weights fix that.", 286))
    return svg(W, 304, b, "Seasonal split of an annual target")


# ================================================================== Data Storytelling
def three_ingredients() -> str:
    b = title("Data + narrative + visuals drive change")
    for cx, cy, c, lab in [(250, 140, BRAND, "Data"), (350, 140, ACCENT, "Narrative"), (300, 220, GREEN, "Visuals")]:
        b.append(circle(cx, cy, 72, fill=c, opacity=0.18, stroke=c, sw=1.5))
        b.append(text(cx + (cx - 300) * 0.45, cy + (cy - 166) * 0.5 + 4, lab, 13, INK, "middle", 700))
    b.append(text(300, 172, "change", 12, BRAND_DARK, "middle", 700))
    b.append(text(470, 110, "data + narrative → explain", 12, MUTED))
    b.append(text(470, 132, "data + visuals → enlighten", 12, MUTED))
    b.append(text(470, 154, "narrative + visuals → engage", 12, MUTED))
    return svg(W, 310, b, "The three ingredients of a data story")


def fact_insight() -> str:
    b = title("A fact says what; an insight says so what")
    b.append(compare(("Fact", ["Repeat rate fell from 32% to 24%.", "App users grew 18%.", "Tickets doubled in week 3."]),
                     ("Insight", ["Repeat rate fell after the voucher ended, mostly among new users: they bought for the discount.",
                                  "App growth came from one campaign; without it, the app is flat.", "Tickets doubled because the new checkout hides the voucher field."]),
                     66, tones=("grey", "green"), marks=("", "→"), size=11.5))
    b.append(footnote("An insight is specific, explains a cause or a consequence, and points to a decision.", 300))
    return svg(W, 318, b, "Fact vs insight")


def scqa() -> str:
    b = title("SCQA: a story structure that fits one minute")
    b.append(flow([("Situation", "Repeat rate was\nstable at 32%"), ("Complication", "Fell to 24% after\nthe voucher ended"), ("Question", "Should we bring\nit back?"),
                   ("Answer", "Yes, for new users\nonly, A/B tested")], 74, 96, ["grey", "red", "accent", "green"]))
    b.append(footnote("Executives often want the Answer first: then tell it as A → S → C (lead with the ending).", 206))
    return svg(W, 224, b, "Situation, complication, question, answer")


def pyramid_principle(heading: str = "Pyramid Principle: the answer on top, grouped reasons below") -> str:
    b = title(heading)
    b.append(box(200, 66, 240, 50, "Bring the voucher back for new users", "", "brand", head_size=12.5))
    reasons = [("New-user repeat fell 12 pts", "accent"), ("Cost per retained user is low", "accent"), ("Test limits the risk", "accent")]
    for i, (s, tone) in enumerate(reasons):
        x = 24 + i * 202
        b.append(box(x, 156, 190, 44, s, "", tone, head_size=12))
        b.append(line(x + 95, 154, 320, 118, stroke=LINE, sw=1.6))
        for j in range(2):
            b.append(rect(x + 10 + j * 92, 222, 82, 30, fill="#f5f3f4", stroke="none", rx=6))
            b.append(text(x + 51 + j * 92, 241, "data point", 10.5, MUTED, "middle"))
            b.append(line(x + 51 + j * 92, 220, x + 95, 202, stroke=LINE, sw=1.2))
    b.append(text(612, 92, "vertical logic ↕", 11, BRAND_DARK, "end", 700))
    b.append(text(612, 270, "horizontal logic ↔", 11, "#8a5d06", "end", 700))
    b.append(footnote("Each level summarises the one below (vertical logic); siblings are MECE (horizontal logic).", 290))
    return svg(W, 308, b, "The Pyramid Principle")


def logic_fig() -> str:
    return pyramid_principle("Vertical logic answers 'why?', horizontal logic groups the reasons")


def so_what() -> str:
    b = title("From observation to action: So what? → Now what?")
    b.append(flow([("What?", "App orders +18%"), ("So what?", "growth came from\none city campaign"), ("Now what?", "roll the campaign to\n2 more cities, test 4 weeks")],
                  74, 96, ["grey", "accent", "green"]))
    b.append(footnote("A recommendation names who does what, by when, and how success will be measured.", 206))
    return svg(W, 224, b, "What, so what, now what")


def declutter() -> str:
    b = title("Declutter: every element must earn its place")
    items = [("3D effects", "remove"), ("Heavy gridlines", "lighten or remove"), ("Legend far away", "label lines directly"), ("Rainbow colours", "grey + 1 accent"),
             ("Many decimals", "round (18%, not 17.9634%)"), ("Generic title", "say the message")]
    for i, (a, c) in enumerate(items):
        y = 66 + i * 34
        b.append(rect(24, y, 230, 26, fill=RED_SOFT, stroke="none", rx=6))
        b.append(text(36, y + 17.5, a, 12, INK))
        b.append(arrow(258, y + 13, 298, y + 13))
        b.append(rect(302, y, 314, 26, fill=GREEN_SOFT, stroke="none", rx=6))
        b.append(text(314, y + 17.5, c, 12, INK))
    b.append(footnote("Clutter adds cognitive load: the reader spends attention on decoding instead of understanding.", 288))
    return svg(W, 306, b, "Decluttering a chart")


def formats() -> str:
    b = title("Choose the format by how the audience will consume it")
    rows = [("Single chart", "one message in chat / email", "brand"), ("Slide deck", "live presentation, drive a decision", "accent"),
            ("Report / memo", "complex reasoning read alone", "green"), ("Dashboard", "recurring monitoring, self-serve", "brand"),
            ("Update message", "weekly KPI status, alerts", "accent")]
    for i, (hd, bd, tone) in enumerate(rows):
        y = 66 + i * 40
        b.append(box(24, y, 170, 32, hd, "", tone, head_size=12.5, rx=8))
        b.append(text(208, y + 21, bd, 12.5, INK))
    b.append(footnote("Same analysis, different packaging: a dashboard is not a story, and a deck is not a monitoring tool.", 286))
    return svg(W, 304, b, "Storytelling formats")


def audience_big_idea() -> str:
    b = title("The big idea: one sentence, your point of view + what's at stake")
    b.append(rect(40, 70, 560, 70, fill=BRAND_SOFT, stroke="none", rx=12))
    b.append(text(W / 2, 100, "\"Restart the voucher for new users only: it brings back", 13, BRAND_DARK, "middle", 700))
    b.append(text(W / 2, 120, "8 pts of repeat rate at a third of the old cost.\"", 13, BRAND_DARK, "middle", 700))
    for i, (hd, bd, tone) in enumerate([("Who", "CRM manager, decides budget", "grey"), ("Point of view", "restart, but targeted", "accent"),
                                        ("Stakes", "+8 pts repeat, 1/3 cost", "green")]):
        b.append(box(24 + i * 202, 166, 190, 54, hd, bd, tone))
    b.append(footnote("If you cannot say it in one sentence, the analysis is not finished yet.", 252))
    return svg(W, 270, b, "Writing the big idea")


FIGURES = {
    "fnd-data-driven": [
        ("dikw", dikw, "## 1. ", "From data to information, insight and action", "Từ data đến information, insight và hành động"),
        ("maturity", maturity, "## 3. ", "The data maturity ladder", "Các bậc trưởng thành dữ liệu"),
    ],
    "fnd-data-roles": [("five-roles", five_roles, "## 1. ", "The five data roles", "Năm vai trò trong ngành dữ liệu")],
    "fnd-data-types": [
        ("by-structure", structure_types, "## 1. ", "Structured, semi-structured and unstructured data", "Dữ liệu có cấu trúc, bán cấu trúc và phi cấu trúc"),
        ("levels-of-measurement", noir, "## 3. ", "The four levels of measurement", "Bốn thang đo"),
    ],
    "fnd-analysis-process": [
        ("six-steps", six_steps, "## 1. ", "The six-step analysis process", "Quy trình phân tích sáu bước"),
        ("analytics-types", analytics_types, "## 2. ", "Four types of analytics", "Bốn loại phân tích"),
    ],
    "fnd-data-systems": [
        ("oltp-vs-olap", oltp_olap, "## 2. ", "OLTP vs OLAP", "OLTP và OLAP"),
        ("data-stack", data_stack, "## 5. ", "From source systems to decisions", "Từ hệ thống nguồn đến quyết định"),
    ],
    "fnd-tables-and-keys": [
        ("primary-foreign-keys", keys, "## 2. ", "Primary and foreign keys", "Primary key và foreign key"),
        ("star-schema", star_schema, "## 3. ", "A star schema with fact and dimension tables", "Star schema với bảng fact và dimension"),
    ],
    "fnd-data-quality": [("quality-dimensions", quality_dims, "## 1. ", "The six dimensions of data quality", "Sáu chiều chất lượng dữ liệu")],
    "viz-principles": [
        ("three-principles", three_principles, "## 3. ", "Accurate, helpful, scalable", "Chính xác, hữu ích, linh hoạt"),
        ("truncated-axis", truncated_axis, "## 4. ", "A truncated axis exaggerates the change", "Trục bị cắt phóng đại thay đổi"),
    ],
    "viz-chart-selection": [
        ("chart-families", chart_families, "## 1. ", "The eight chart families", "Tám nhóm biểu đồ"),
        ("decision-path", decision_path, "## 3. ", "A short decision path for choosing a chart", "Lối đi ngắn để chọn biểu đồ"),
    ],
    "viz-shape-color": [
        ("colour-uses", colour_uses, "## 3. ", "Four uses of colour", "Bốn cách dùng màu"),
        ("makeover", makeover, "## 5. ", "A chart makeover", "Làm mới một biểu đồ"),
    ],
    "viz-text-axes-annotation": [
        ("text-hierarchy", type_hierarchy, "## 2. ", "A clear text hierarchy on a chart", "Cấp bậc chữ rõ ràng trên biểu đồ"),
        ("annotation", annotation, "## 5. ", "Annotating an event", "Chú thích một sự kiện"),
    ],
    "viz-slide-anatomy": [("slide-anatomy", slide_anatomy, "## 1. ", "The parts of an analysis slide", "Các phần của một slide phân tích")],
    "viz-slide-format": [("f-layout", f_layout, "## 2. ", "The F-layout reading pattern", "Thứ tự đọc theo F-layout")],
    "viz-deck-structure": [
        ("core-vs-complement", core_complement, "## 3. ", "Core vs complement slides", "Core slides và complement slides"),
        ("ppi", ppi, "## 4. ", "Position, problem, impact", "Position, problem, impact"),
    ],
    "ct-critical-thinking": [("six-steps", ct_steps, "## 3. ", "Six steps of critical thinking", "Sáu bước tư duy phản biện")],
    "ct-arguments-bias": [("claim-evidence-reasoning", cer, "## 1. ", "Claim, evidence, reasoning", "Claim, evidence, reasoning")],
    "ct-define-problem": [("expectation-gap", gap, "## 2. ", "The expectation–reality gap", "Khoảng cách kỳ vọng – thực tế")],
    "ct-root-cause": [
        ("five-whys", five_whys, "## 2. ", "A 5 WHY chain", "Chuỗi 5WHY"),
        ("fishbone", fishbone, "## 3. ", "Fishbone diagram with 6M", "Biểu đồ xương cá với 6M"),
        ("pareto", pareto, "## 4. ", "Pareto chart of complaint reasons", "Biểu đồ Pareto các lý do khiếu nại"),
    ],
    "ct-mece-hypothesis": [("mece", mece, "## 2. ", "MECE vs overlapping groups", "MECE và các nhóm chồng lấn")],
    "ct-issue-tree": [("issue-tree", issue_tree, "## 3. ", "An issue tree", "Một issue tree")],
    "ct-prioritization": [
        ("impact-effort", impact_effort, "## 1. ", "Impact × effort matrix", "Ma trận impact × effort"),
        ("weighted-criteria", weighted_criteria, "## 3. ", "Weighted decision criteria", "Tiêu chí quyết định có trọng số"),
    ],
    "ct-guesstimate": [("top-down-bottom-up", guesstimate, "## 1. ", "Top-down and bottom-up estimates", "Ước lượng top-down và bottom-up")],
    "kpi-metric-kpi-okr": [
        ("metric-kpi-okr", metric_kpi_okr, "## 1. ", "Metric, KPI and OKR", "Metric, KPI và OKR"),
        ("leading-lagging", leading_lagging, "## 5. ", "Leading vs lagging indicators", "Chỉ số leading và lagging"),
    ],
    "kpi-metric-frameworks": [("north-star", north_star, "## 1. ", "North Star, input and guardrail metrics", "North Star, input metric và guardrail metric")],
    "kpi-goals-to-metrics": [
        ("goal-question-metric", gqm, "## 2. ", "Goal → question → metric", "Goal → question → metric"),
        ("seven-steps", seven_steps, "## 4. ", "Seven steps from goal to KPI", "Bảy bước từ mục tiêu đến KPI"),
    ],
    "kpi-business-models": [("ecommerce-tree", ecommerce_tree, "## 1. ", "E-commerce revenue as a metric tree", "Doanh thu e-commerce dưới dạng metric tree")],
    "kpi-metric-definitions": [("definition-card", definition_card, "## 1. ", "A complete metric definition", "Một định nghĩa metric đầy đủ")],
    "kpi-product-growth": [
        ("aarrr", aarrr, "## 1. ", "The AARRR funnel", "Phễu AARRR"),
        ("growth-accounting", growth_accounting, "## 5. ", "Growth accounting waterfall", "Biểu đồ thác nước growth accounting"),
    ],
    "kpi-variance-analysis": [
        ("volume-rate", volume_rate, "## 3. ", "Volume vs rate decomposition", "Phân rã khối lượng và tỷ lệ"),
        ("simpson", simpson, "## 4. ", "Mix effect (Simpson's paradox)", "Mix effect (nghịch lý Simpson)"),
    ],
    "kpi-targets-monitoring": [
        ("seasonal-targets", seasonal_targets, "## 2. ", "Seasonal monthly targets", "Target theo tháng có tính mùa vụ"),
        ("scorecard", scorecard, "## 5. ", "A KPI scorecard", "Một KPI scorecard"),
    ],
    "story-what-is-storytelling": [
        ("three-ingredients", three_ingredients, "## 1. ", "The three ingredients of a data story", "Ba thành phần của một câu chuyện dữ liệu"),
        ("fact-vs-insight", fact_insight, "## 2. ", "Fact vs insight", "Fact và insight"),
    ],
    "story-audience-big-idea": [("big-idea", audience_big_idea, "## 2. ", "Writing the big idea", "Viết big idea")],
    "story-structure": [
        ("scqa", scqa, "## 2. ", "Situation, complication, question, answer", "Situation, complication, question, answer"),
        ("pyramid-principle", pyramid_principle, "## 3. ", "The Pyramid Principle", "Pyramid Principle"),
    ],
    "story-narrative-techniques": [("horizontal-vertical-logic", logic_fig, "## 2. ", "Vertical and horizontal logic", "Vertical logic và horizontal logic")],
    "story-insight-to-action": [("so-what-now-what", so_what, "## 1. ", "What, so what, now what", "What, so what, now what")],
    "story-visual-storytelling": [("declutter", declutter, "## 2. ", "Decluttering a chart", "Loại bỏ rối mắt trên biểu đồ")],
    "story-formats-delivery": [("formats", formats, "## 1. ", "Choosing the storytelling format", "Chọn hình thức kể chuyện")],
}
