# scripts/authoring/lesson_figures/figs_sql.py
"""Illustrations for the SQL for Data Analysis lessons."""

from __future__ import annotations

from kit import (ACCENT, ACCENT_SOFT, BRAND, BRAND_50, BRAND_DARK, BRAND_SOFT, GREEN, GREEN_SOFT, INK, LINE, MUTED, RED,
                 RED_SOFT, W, arrow, box, circle, code, compare, flow, footnote, path, pill, rect, svg, text, title)
from svg import table


def where_filter() -> str:
    b = title("WHERE keeps only the rows where the condition is TRUE")
    rows = [["Latte", "Coffee", "45000"], ["Green tea", "Tea", "30000"], ["Mocha", "Coffee", "55000"], ["Cookie", "Bakery", "25000"]]
    keep = [r[1] == "Coffee" for r in rows]
    b.append(table(24, 66, ["name", "category", "price"], rows, [96, 82, 70], rowh=28, mono_cols=(2,),
                   fills={(i, None): (GREEN_SOFT if k else RED_SOFT) for i, k in enumerate(keep)}))
    b.append(arrow(282, 136, 330, 136))
    b.append(text(306, 124, "WHERE", 11, BRAND_DARK, "middle", 700, mono=True))
    b.append(table(340, 94, ["name", "category", "price"], [r for r, k in zip(rows, keep) if k], [96, 82, 70], rowh=28, mono_cols=(2,),
                   fills={(0, None): GREEN_SOFT, (1, None): GREEN_SOFT}))
    b.append(text(W / 2, 236, "SELECT name, category, price FROM products WHERE category = 'Coffee';", 12.5, BRAND_DARK, "middle", 700, mono=True))
    b.append(footnote("Rows where the condition is FALSE or NULL are dropped. Text values go in single quotes.", 258))
    return svg(W, 276, b, "WHERE filters rows before anything is shown")


def logical_order() -> str:
    b = title("You write SELECT first, but the database runs it fifth")
    written = ["SELECT", "FROM", "WHERE", "GROUP BY", "HAVING", "ORDER BY", "LIMIT"]
    run = ["FROM", "WHERE", "GROUP BY", "HAVING", "SELECT", "ORDER BY", "LIMIT"]
    cw = (W - 48 - 6 * 8) / 7
    for row, (lab, seq, y) in enumerate([("written order", written, 88), ("logical (run) order", run, 178)]):
        b.append(text(24, y - 14, lab, 12, MUTED, weight=700))
        for i, k in enumerate(seq):
            x = 24 + i * (cw + 8)
            tone = (BRAND_SOFT, BRAND_DARK) if k == "SELECT" else (ACCENT_SOFT, "#8a5d06") if k in ("WHERE", "HAVING") else ("#f5f3f4", INK)
            b.append(rect(x, y, cw, 36, fill=tone[0], stroke="none", rx=8))
            b.append(text(x + cw / 2, y + 23, k, 11.5, tone[1], "middle", 700, mono=True))
            if row == 1:
                b.append(text(x + cw / 2, y + 54, str(i + 1), 11, MUTED, "middle", 700))
    sx_w = 24 + 0 * (cw + 8) + cw / 2
    sx_r = 24 + 4 * (cw + 8) + cw / 2
    b.append(path(f"M{sx_w:.1f},126 C{sx_w:.1f},152 {sx_r:.1f},150 {sx_r:.1f},174", stroke=BRAND, sw=1.8, dash="4 3"))
    b.append(footnote("So a column alias made in SELECT cannot be used in WHERE (it does not exist yet), but it can be used in ORDER BY.", 262))
    return svg(W, 284, b, "Written order vs logical execution order of a SQL query")


def group_by() -> str:
    b = title("GROUP BY collapses the rows of each group into one row")
    rows = [["HN", "120"], ["HCM", "200"], ["HN", "80"], ["DN", "60"], ["HCM", "150"]]
    col = {"HN": BRAND_SOFT, "HCM": ACCENT_SOFT, "DN": GREEN_SOFT}
    b.append(table(40, 66, ["city", "amount"], rows, [80, 90], rowh=28, mono_cols=(1,), fills={(i, None): col[r[0]] for i, r in enumerate(rows)}))
    b.append(arrow(226, 150, 290, 150))
    b.append(text(258, 138, "GROUP BY city", 11, BRAND_DARK, "middle", 700, mono=True))
    out = [["HCM", "350", "2"], ["HN", "200", "2"], ["DN", "60", "1"]]
    b.append(table(306, 94, ["city", "SUM(amount)", "COUNT(*)"], out, [70, 110, 90], rowh=28, mono_cols=(1, 2),
                   fills={(i, 0): col[r[0]] for i, r in enumerate(out)}))
    b.append(footnote("Every column in SELECT must be either in GROUP BY or inside an aggregate (SUM, COUNT, AVG, MIN, MAX).", 258))
    return svg(W, 276, b, "GROUP BY: one output row per group with aggregates")


def where_having() -> str:
    b = title("WHERE filters rows, HAVING filters groups")
    b.append(flow([("FROM orders", "all rows"), ("WHERE", "status = 'paid'\n(row by row)"), ("GROUP BY", "customer_id"),
                   ("HAVING", "SUM(amount) > 1M\n(group by group)"), ("SELECT", "result")], 72, 86,
                  ["grey", "accent", "brand", "accent", "green"]))
    c, _ = code(84, 186, 472, ["SELECT customer_id, SUM(amount) AS spent", "FROM orders", "WHERE status = 'paid'",
                                 "GROUP BY customer_id", "HAVING SUM(amount) > 1000000;"], hl={2, 4})
    b.append(c)
    b.append(footnote("Filter in WHERE whenever you can: fewer rows reach GROUP BY. Only conditions on aggregates belong in HAVING.", 330))
    return svg(W, 348, b, "WHERE runs before grouping, HAVING after")


def _join_panel(x, y, kind: str) -> str:
    out = []
    cl, cr = x + 62, x + 104
    a = 0.85
    if kind == "inner":
        out.append(circle(cl, y, 36, fill="#fff", stroke=BRAND, sw=1.6))
        out.append(circle(cr, y, 36, fill="#fff", stroke=ACCENT, sw=1.6))
        mx = (cl + cr) / 2
        out.append(path(f"M{mx:.1f},{y - 29.2:.1f} A36,36 0 0,1 {mx:.1f},{y + 29.2:.1f} A36,36 0 0,1 {mx:.1f},{y - 29.2:.1f} Z",
                        stroke="none", fill=BRAND_SOFT, sw=0))
        out.append(circle(cl, y, 36, fill="none", stroke=BRAND, sw=1.6))
        out.append(circle(cr, y, 36, fill="none", stroke=ACCENT, sw=1.6))
    elif kind == "left":
        out.append(circle(cl, y, 36, fill=BRAND_SOFT, stroke=BRAND, sw=1.6))
        out.append(circle(cr, y, 36, fill="none", stroke=ACCENT, sw=1.6))
    else:  # anti
        out.append(circle(cl, y, 36, fill=BRAND_SOFT, stroke=BRAND, sw=1.6))
        out.append(circle(cr, y, 36, fill="#fff", stroke=ACCENT, sw=1.6))
    out.append(text(cl - 20, y + 4, "A", 13, BRAND_DARK, "middle", 700))
    out.append(text(cr + 20, y + 4, "B", 13, "#8a5d06", "middle", 700))
    _ = a
    return "".join(out)


def join_types() -> str:
    b = title("Which rows does each join keep?", "A = customers (left), B = orders (right)")
    panels = [("inner", "INNER JOIN", "only customers with orders", "A JOIN B ON ..."),
              ("left", "LEFT JOIN", "every customer; NULLs when no order", "A LEFT JOIN B ON ..."),
              ("anti", "Anti-join", "customers with NO order", "... WHERE b.id IS NULL")]
    for i, (k, hd, sub, sql) in enumerate(panels):
        x = 24 + i * 202
        b.append(rect(x, 70, 190, 196, fill="#fff", stroke=LINE, rx=12))
        b.append(_join_panel(x + 12, 132, k))
        b.append(text(x + 95, 196, hd, 13, INK, "middle", 700))
        b.append(text(x + 95, 214, sub, 11, MUTED, "middle"))
        b.append(text(x + 95, 244, sql, 10.5, BRAND_DARK, "middle", 600, mono=True))
    b.append(footnote("Shaded = rows in the result. RIGHT JOIN is LEFT JOIN with the tables swapped; FULL OUTER keeps both sides.", 290))
    return svg(W, 308, b, "INNER, LEFT and anti-join compared")


def fan_out() -> str:
    b = title("Fan-out: joining one-to-many multiplies the left rows")
    b.append(table(24, 70, ["order_id", "amount"], [["101", "300000"]], [74, 80], rowh=28, mono_cols=(0, 1)))
    b.append(table(24, 140, ["order_id", "payment"], [["101", "card"], ["101", "voucher"], ["101", "points"]], [74, 80], rowh=28, mono_cols=(0,)))
    b.append(arrow(188, 128, 236, 128))
    b.append(text(212, 116, "JOIN", 11, BRAND_DARK, "middle", 700, mono=True))
    joined = [["101", "300000", "card"], ["101", "300000", "voucher"], ["101", "300000", "points"]]
    b.append(table(244, 86, ["order_id", "amount", "payment"], joined, [70, 76, 76], rowh=28, mono_cols=(0, 1),
                   fills={(i, 1): RED_SOFT for i in range(3)}))
    b.append(text(554, 136, "SUM(amount)", 12, RED, "middle", 700, mono=True))
    b.append(text(554, 156, "= 900000 ✗", 13, RED, "middle", 700, mono=True))
    b.append(text(554, 182, "real: 300000", 11, MUTED, "middle"))
    b.append(footnote("Fix: aggregate the many side first (one row per order_id) in a CTE / subquery, then join.", 268))
    return svg(W, 286, b, "Fan-out triples the revenue after a one-to-many join")


def cte_pipeline() -> str:
    b = title("A CTE names each step, like a recipe read top to bottom")
    c, h = code(24, 64, 300, ["WITH paid AS (", "  SELECT * FROM orders", "  WHERE status = 'paid'", "), monthly AS (",
                               "  SELECT DATE_TRUNC('month', ordered_at) m,", "         SUM(amount) revenue", "  FROM paid GROUP BY 1", ")",
                               "SELECT m, revenue,", "  revenue - LAG(revenue) OVER (ORDER BY m)", "FROM monthly;"], hl={0, 3, 8}, size=10.5, lh=17)
    b.append(c)
    steps = [("paid", "filter rows", "accent"), ("monthly", "one row per month", "brand"), ("final SELECT", "change vs last month", "green")]
    for i, (hd, bd, tone) in enumerate(steps):
        y = 74 + i * 76
        b.append(box(372, y, 244, 56, hd, bd, tone))
        if i < 2:
            b.append(arrow(494, y + 58, 494, y + 74))
    b.append(footnote("Each CTE can read the ones defined above it. Name them by what they contain, not tmp1 / tmp2.", 64 + h + 26))
    return svg(W, 64 + h + 44, b, "A query built from named CTE steps")


def top_n() -> str:
    b = title("Top-N per group: number the rows inside each group, keep rank ≤ N")
    rows = [["Coffee", "Latte", "980", "1"], ["Coffee", "Mocha", "760", "2"], ["Coffee", "Black", "410", "3"],
            ["Tea", "Peach tea", "650", "1"], ["Tea", "Matcha", "640", "2"], ["Tea", "Oolong", "300", "3"]]
    fills = {}
    for i, r in enumerate(rows):
        fills[(i, None)] = GREEN_SOFT if r[3] in ("1", "2") else "#fafafa"
    b.append(table(24, 66, ["category", "item", "sold", "rn"], rows, [90, 104, 64, 50], rowh=28, mono_cols=(2, 3), fills=fills))
    b.append(text(340, 92, "ROW_NUMBER() OVER (", 12, BRAND_DARK, mono=True, weight=700))
    b.append(text(356, 112, "PARTITION BY category", 12, BRAND_DARK, mono=True))
    b.append(text(356, 132, "ORDER BY sold DESC", 12, BRAND_DARK, mono=True))
    b.append(text(340, 152, ") AS rn", 12, BRAND_DARK, mono=True, weight=700))
    b.append(text(340, 186, "... WHERE rn <= 2", 12, GREEN, mono=True, weight=700))
    b.append(text(340, 212, "rn restarts at 1 in each category.", 12, MUTED))
    b.append(text(340, 230, "Use RANK() if ties should share a place.", 12, MUTED))
    b.append(footnote("Window functions cannot go in WHERE directly: compute rn in a CTE, then filter it outside.", 282))
    return svg(W, 300, b, "Top 2 items per category with ROW_NUMBER")


def window_vs_group() -> str:
    b = title("GROUP BY returns one row per group; a window keeps every row")
    rows = [["HN", "120"], ["HN", "80"], ["HCM", "200"], ["HCM", "150"]]
    b.append(table(24, 76, ["city", "amount"], [["HN", "200"], ["HCM", "350"]], [70, 80], rowh=28, mono_cols=(1,)))
    b.append(text(24, 66, "SUM(amount) ... GROUP BY city", 11, MUTED, mono=True))
    wrows = [r + ([str(200)] if r[0] == "HN" else [str(350)]) + [f"{int(r[1]) / (200 if r[0] == 'HN' else 350):.0%}"] for r in rows]
    b.append(table(256, 76, ["city", "amount", "city_total", "share"], wrows, [62, 74, 92, 64], rowh=28, mono_cols=(1, 2, 3),
                   fills={(i, 2): BRAND_SOFT for i in range(4)}))
    b.append(text(256, 66, "SUM(amount) OVER (PARTITION BY city)", 11, BRAND_DARK, mono=True, weight=700))
    b.append(footnote("Windows let a row see its group (totals, ranks, previous row) without losing the detail.", 248))
    return svg(W, 266, b, "Aggregation vs window function")


def ranking_ties() -> str:
    b = title("ROW_NUMBER vs RANK vs DENSE_RANK when scores tie")
    rows = [["An", "95", "1", "1", "1"], ["Binh", "90", "2", "2", "2"], ["Chi", "90", "3", "2", "2"], ["Dung", "85", "4", "4", "3"]]
    b.append(table(70, 70, ["learner", "score", "ROW_NUMBER", "RANK", "DENSE_RANK"], rows, [90, 70, 110, 80, 110], rowh=30, mono_cols=(1, 2, 3, 4),
                   fills={(1, 1): ACCENT_SOFT, (2, 1): ACCENT_SOFT, (3, 3): RED_SOFT, (3, 4): GREEN_SOFT}))
    b.append(footnote("ROW_NUMBER: always unique (ties broken arbitrarily unless ORDER BY decides). RANK: ties share, then skips (4). DENSE_RANK: ties share, no gap (3).", 250))
    return svg(W, 286, b, "Three ranking functions on tied values")


def map_variants() -> str:
    b = title("Map spelling variants to one clean value")
    raw = [" HCM", "Ho Chi Minh", "tp.hcm", "Hồ Chí Minh ", "HN", "ha noi"]
    for i, r in enumerate(raw):
        y = 72 + i * 32
        b.append(rect(24, y, 150, 24, fill=RED_SOFT if i < 4 else ACCENT_SOFT, stroke="none", rx=6))
        b.append(text(36, y + 16.5, repr(r), 11.5, INK, mono=True))
        tgt_y = 120 if i < 4 else 232
        b.append(path(f"M178,{y + 12} C230,{y + 12} 250,{tgt_y} 300,{tgt_y}", stroke=LINE, sw=1.4))
    b.append(box(304, 100, 150, 40, "Ho Chi Minh City", "", "green"))
    b.append(box(304, 212, 150, 40, "Hanoi", "", "green"))
    c, _ = code(470, 72, 150, ["CASE", " WHEN key IN", "  ('hcm','ho chi","   minh','tp.hcm')", " THEN 'Ho Chi", "   Minh City'", " ...", "END"], size=10, lh=16)
    b.append(c)
    b.append(footnote("Normalise first (TRIM, LOWER, remove accents), then map the normalised key with CASE or a mapping table.", 290))
    return svg(W, 322, b, "Cleaning city name variants")


def clean_pipeline() -> str:
    b = title("A cleaning pipeline: one CTE per rule, raw data never edited")
    b.append(flow([("raw", "as received"), ("trimmed", "TRIM, LOWER"), ("typed", "text → numbers,\ndates"), ("deduped", "ROW_NUMBER\n= 1"),
                   ("clean", "ready to\nanalyse")], 76, 84, ["red", "accent", "accent", "brand", "green"]))
    for i, (n, lab) in enumerate([("1 240", "rows"), ("1 240", "rows"), ("1 228", "12 bad dates → NULL"), ("1 190", "38 duplicates removed"), ("1 190", "rows")]):
        x = 24 + i * ((W - 48 - 4 * 26) / 5 + 26) + (W - 48 - 4 * 26) / 10
        b.append(text(x, 186, n, 13, INK, "middle", 700, mono=True))
        b.append(text(x, 204, lab, 10.5, MUTED, "middle"))
    b.append(footnote("Count rows after every step: an unexpected drop or jump tells you which rule is wrong.", 242))
    return svg(W, 260, b, "Data cleaning as a chain of CTEs")


def cohort_heatmap() -> str:
    b = title("Cohort retention: rows = signup month, columns = months since signup")
    cohorts = ["Jan", "Feb", "Mar", "Apr", "May"]
    data = [[100, 46, 34, 29, 26], [100, 50, 38, 31], [100, 42, 31], [100, 55], [100]]
    x0, y0, cw, ch = 110, 84, 86, 30
    for j in range(5):
        b.append(text(x0 + j * cw + cw / 2, y0 - 10, f"M{j}", 12, MUTED, "middle", 700))
    for i, (c, row) in enumerate(zip(cohorts, data)):
        y = y0 + i * (ch + 4)
        b.append(text(x0 - 12, y + 20, c, 12, INK, "end", 700))
        for j, v in enumerate(row):
            op = 0.18 + 0.82 * v / 100
            b.append(rect(x0 + j * cw + 2, y, cw - 4, ch, fill=BRAND, stroke="none", rx=5, opacity=round(op, 2)))
            b.append(text(x0 + j * cw + cw / 2, y + 20, f"{v}%", 12, "#fff" if v > 60 else INK, "middle", 700))
    b.append(footnote("Read across a row to see one cohort age; read down a column to compare cohorts at the same age (Apr M1 = 55% is the best).", 270))
    return svg(W, 300, b, "A cohort retention triangle")


def rfm() -> str:
    b = title("RFM: score each customer 1–5 on three axes, then name the segments")
    for i, (k, desc, tone) in enumerate([("R", "Recency: days since last order (fewer = better)", "brand"),
                                          ("F", "Frequency: number of orders", "accent"), ("M", "Monetary: total spent", "green")]):
        b.append(box(24, 68 + i * 58, 54, 48, k, "", tone, head_size=20))
        b.append(text(92, 98 + i * 58, desc, 12.5, INK))
    segs = [("Champions", "R5 F5 M5", "green"), ("Loyal", "R3-4 F4-5", "brand"), ("At risk", "R1-2 F4-5", "red"), ("New", "R5 F1", "accent")]
    for i, (hd, bd, tone) in enumerate(segs):
        x = 24 + i * 151
        b.append(box(x, 270, 141, 54, hd, bd, tone))
    b.append(text(24, 258, "Segments → actions", 12, MUTED, weight=700))
    b.append(footnote("Scores come from NTILE(5) over each metric; the segment rules are business choices, not math.", 350))
    return svg(W, 368, b, "RFM scoring and segments")


FIGURES = {
    "intro-to-sql": [
        ("where-filter", where_filter, "## 4. ", "WHERE keeps the rows where the condition is true", "WHERE giữ các dòng thỏa điều kiện"),
        ("logical-order", logical_order, "## 7. ", "Written order vs logical order of a query", "Thứ tự viết và thứ tự thực thi logic của query"),
    ],
    "aggregate-and-built-in-functions": [
        ("group-by", group_by, "## 2. ", "GROUP BY collapses each group into one row", "GROUP BY gom mỗi nhóm thành một dòng"),
        ("where-vs-having", where_having, "## 3. ", "WHERE filters rows, HAVING filters groups", "WHERE lọc dòng, HAVING lọc nhóm"),
    ],
    "joins-and-unions": [
        ("join-types", join_types, "## 1. ", "Rows kept by INNER JOIN, LEFT JOIN and an anti-join", "Các dòng được giữ bởi INNER JOIN, LEFT JOIN và anti-join"),
        ("fan-out", fan_out, "## 5. ", "Fan-out multiplies rows after a one-to-many join", "Fan-out nhân bản dòng sau join một-nhiều"),
    ],
    "subqueries-and-ctes": [
        ("cte-pipeline", cte_pipeline, "## 5. ", "A query built from named CTE steps", "Query được xây từ các bước CTE có tên"),
        ("top-n-per-group", top_n, "## 7. ", "Top-N per group with ROW_NUMBER", "Top-N mỗi nhóm với ROW_NUMBER"),
    ],
    "window-functions": [
        ("window-vs-group-by", window_vs_group, "## 1. ", "GROUP BY collapses rows, a window keeps them", "GROUP BY gom dòng, window giữ nguyên dòng"),
        ("ranking-ties", ranking_ties, "## 3. ", "ROW_NUMBER, RANK and DENSE_RANK on ties", "ROW_NUMBER, RANK và DENSE_RANK khi bằng điểm"),
    ],
    "data-cleaning": [
        ("map-variants", map_variants, "## 3. ", "Mapping spelling variants to one value", "Gom các biến thể chính tả về một giá trị"),
        ("cleaning-pipeline", clean_pipeline, "## 8. ", "A cleaning pipeline built from CTEs", "Pipeline làm sạch xây bằng CTE"),
    ],
    "cohort-and-rfm-analysis": [
        ("cohort-triangle", cohort_heatmap, ("## Part A", "## Phần A"), "A cohort retention triangle", "Tam giác retention theo cohort"),
        ("rfm-segments", rfm, ("## Part B", "## Phần B"), "RFM scores and segments", "Điểm RFM và các phân khúc"),
    ],
}
