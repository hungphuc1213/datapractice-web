# scripts/authoring/lesson_figures/figs_pandas.py
"""Illustrations for the Python for Data Analysis lessons."""

from __future__ import annotations

from svg import (ACCENT, ACCENT_SOFT, BRAND, BRAND_50, BRAND_DARK, BRAND_SOFT, GREEN, GREEN_SOFT, INK, LINE, MUTED,
                 RED, RED_SOFT, arrow, circle, line, pill, poly, rect, svg, table, text)


# ------------------------------------------------------------------ pandas basics
def df_anatomy() -> str:
    b = [text(24, 30, "Anatomy of a DataFrame", 15, weight=700)]
    hdr = ["", "item", "size", "price", "kcal"]
    rows = [["0", "Latte", "M", "45000", "190"], ["1", "Cold Brew", "L", "52000", "15"],
            ["2", "Matcha", "M", "49000", "240"], ["3", "Espresso", "S", "35000", "5"]]
    fills = {(None, 0): "#fff"}
    for i in range(4):
        fills[(i, 0)] = "#f5f3f4"
        fills[(i, 3)] = ACCENT_SOFT
    fills[(None, 3)] = ACCENT_SOFT
    fills[(1, None)] = BRAND_50
    fills[(1, 3)] = "#f3dcb4"
    b.append(table(40, 74, hdr, rows, [44, 110, 64, 86, 70], rowh=30, fills=fills, mono_cols=(3, 4), size=13))
    # labels
    b.append(arrow(62, 246, 62, 228, stroke=MUTED))
    b.append(text(62, 262, "index", 12, MUTED, "middle", 600))
    b.append(arrow(301, 61, 301, 72, stroke=ACCENT))
    b.append(pill(400, 60, "df['price']  →  a Series", fill=ACCENT_SOFT, color="#8a5d06", mono=True, size=11))
    b.append(arrow(430, 149, 410, 149, stroke=BRAND))
    b.append(text(438, 144, "one row", 12, BRAND_DARK, weight=700))
    b.append(text(438, 160, "df.loc[1]", 12, BRAND_DARK, mono=True))
    b.append(text(438, 196, "df.shape  →  (4, 4)", 12, INK, mono=True))
    b.append(text(438, 216, "df.dtypes  →  type of each column", 12, MUTED, mono=False))
    return svg(640, 280, b, "DataFrame: index, columns, rows and one column as a Series")


def boolean_mask() -> str:
    b = [text(24, 34, "Filtering = keep the rows where the mask is True", 15, weight=700)]
    rows = [["Latte", "45000"], ["Cold Brew", "52000"], ["Matcha", "49000"], ["Espresso", "35000"]]
    b.append(table(30, 60, ["item", "price"], rows, [104, 76], rowh=28, mono_cols=(1,)))
    mask = ["True", "False", "True", "True"]
    mrows = [[m] for m in mask]
    mf = {(i, 0): (GREEN_SOFT if m == "True" else RED_SOFT) for i, m in enumerate(mask)}
    b.append(table(250, 60, ["price < 50000"], mrows, [130], rowh=28, fills=mf, mono_cols=(0,)))
    b.append(arrow(214, 130, 244, 130))
    b.append(arrow(386, 130, 420, 130))
    keep = [rows[i] for i, m in enumerate(mask) if m == "True"]
    b.append(table(426, 74, ["item", "price"], keep, [104, 76], rowh=28, mono_cols=(1,), fills={(i, None): GREEN_SOFT for i in range(3)}))
    b.append(text(320, 228, "df[df['price'] < 50000]", 14, BRAND_DARK, "middle", 700, mono=True))
    b.append(text(320, 250, "combine conditions with & (and), | (or), ~ (not), each wrapped in ( )", 12, MUTED, "middle"))
    return svg(640, 268, b, "A boolean mask selects the rows where the condition is True")


def loc_iloc() -> str:
    b = [text(24, 34, "loc uses labels, iloc uses positions", 15, weight=700)]
    labels = ["a", "b", "c", "d"]
    cols = ["item", "size", "price"]
    for k, (x0, title, rlab, clab, color, soft, code) in enumerate([
        (30, "loc", labels, cols, BRAND, BRAND_SOFT, "df.loc['b':'c', ['item', 'price']]"),
        (340, "iloc", ["0", "1", "2", "3"], ["0", "1", "2"], ACCENT, ACCENT_SOFT, "df.iloc[1:3, [0, 2]]"),
    ]):
        b.append(text(x0, 66, title, 14, color, weight=700, mono=True))
        cw, rh = 70, 26
        for j, c in enumerate(clab):
            b.append(text(x0 + 40 + j * cw + cw / 2, 92, c, 12, MUTED, "middle", 600, mono=True))
        for i, r in enumerate(rlab):
            y = 100 + i * rh
            b.append(text(x0 + 20, y + 18, r, 12, MUTED, "middle", 600, mono=True))
            for j in range(3):
                sel = i in (1, 2) and j in (0, 2)
                b.append(rect(x0 + 40 + j * cw + 2, y + 2, cw - 4, rh - 4, fill=soft if sel else "#fafafa",
                              stroke=color if sel else LINE, rx=4))
        b.append(text(x0 + 145, 226, code, 12, INK, "middle", 600, mono=True))
    b.append(text(320, 254, "loc slices include the end label ('c'); iloc slices exclude the end position (3)", 12, MUTED, "middle"))
    return svg(640, 272, b, "Same selection with loc (labels) and iloc (positions)")


# ------------------------------------------------------------------ column calculations
def np_where() -> str:
    b = [text(24, 34, "np.where(condition, value_if_true, value_if_false)", 15, weight=700, mono=True)]
    rows = [["0"], ["25"], ["70"], ["5"]]
    b.append(table(30, 60, ["delay_min"], rows, [100], rowh=28, mono_cols=(0,)))
    cond = [["False"], ["True"], ["True"], ["False"]]
    b.append(table(190, 60, ["delay_min > 15"], cond, [130], rowh=28, mono_cols=(0,),
                   fills={(1, 0): GREEN_SOFT, (2, 0): GREEN_SOFT, (0, 0): RED_SOFT, (3, 0): RED_SOFT}))
    res = [["On time"], ["Delayed"], ["Delayed"], ["On time"]]
    b.append(table(410, 60, ["status"], res, [120], rowh=28,
                   fills={(1, 0): ACCENT_SOFT, (2, 0): ACCENT_SOFT}))
    b.append(arrow(134, 130, 184, 130))
    b.append(arrow(324, 130, 404, 130))
    b.append(text(364, 120, "True → 'Delayed'", 11, MUTED, "middle"))
    b.append(text(364, 148, "False → 'On time'", 11, MUTED, "middle"))
    b.append(text(320, 226, "np.where(df['delay_min'] > 15, 'Delayed', 'On time')", 13, BRAND_DARK, "middle", 700, mono=True))
    b.append(text(320, 248, "Three or more outcomes? Use np.select(conditions, choices, default=...)", 12, MUTED, "middle"))
    return svg(640, 266, b, "np.where turns a True/False condition into one of two labels")


def cut_vs_qcut() -> str:
    b = [text(24, 34, "pd.cut: equal-width bins   vs   pd.qcut: equal-count bins", 15, weight=700)]
    vals = [150, 300, 420, 600, 760, 900, 1100, 1350, 1600, 1900, 2300, 2700]
    x0, x1, vmax = 50, 600, 2800

    def X(v):
        return x0 + (x1 - x0) * v / vmax

    for k, (y, title, edges, color, soft) in enumerate([
        (90, "pd.cut(km, bins=[0, 700, 1400, 2100, 2800])", [0, 700, 1400, 2100, 2800], BRAND, BRAND_SOFT),
        (196, "pd.qcut(km, q=4)   → 3 values in each bin", [0, 510, 1000, 1750, 2800], ACCENT, ACCENT_SOFT),
    ]):
        b.append(text(x0, y - 22, title, 12, INK, weight=600, mono=True))
        for i in range(4):
            a, c = X(edges[i]), X(edges[i + 1])
            b.append(rect(a, y - 12, c - a, 24, fill=soft if i % 2 == 0 else "#fff", stroke=color, rx=3))
        for v in vals:
            b.append(circle(X(v), y, 4.2, fill=color))
        counts = [sum(edges[i] <= v < edges[i + 1] for v in vals) for i in range(4)]
        for i in range(4):
            b.append(text((X(edges[i]) + X(edges[i + 1])) / 2, y + 30, f"{counts[i]} route" + ("s" if counts[i] != 1 else ""), 11, MUTED, "middle"))
    b.append(text(320, 268, "cut: you choose the edges (business bands).  qcut: pandas picks edges so groups have equal size.", 12, MUTED, "middle"))
    return svg(640, 286, b, "Equal-width bins with cut and equal-count bins with qcut")


# ------------------------------------------------------------------ groupby
def split_apply_combine() -> str:
    b = [text(24, 34, "groupby = split → apply → combine", 15, weight=700)]
    data = [["Fashion", "120"], ["Beauty", "80"], ["Fashion", "60"], ["Home", "200"], ["Beauty", "40"], ["Home", "100"]]
    colors = {"Fashion": BRAND_SOFT, "Beauty": ACCENT_SOFT, "Home": GREEN_SOFT}
    b.append(table(24, 56, ["category", "revenue"], data, [92, 74], rowh=26, mono_cols=(1,),
                   fills={(i, 0): colors[r[0]] for i, r in enumerate(data)}))
    b.append(text(105, 266, "1. split by key", 12, MUTED, "middle", 600))
    groups = [("Fashion", ["120", "60"], "180"), ("Beauty", ["80", "40"], "120"), ("Home", ["200", "100"], "300")]
    y = 56
    for name, vals, tot in groups:
        b.append(arrow(196, 130, 238, y + 26))
        b.append(table(244, y, [name], [[v] for v in vals], [90], rowh=20, fills={(None, 0): colors[name]}, mono_cols=(0,), size=11))
        b.append(arrow(340, y + 30, 380, y + 30))
        b.append(pill(412, y + 34, f"sum = {tot}", fill=colors[name], color=INK, size=11, mono=True))
        y += 66
    b.append(text(330, 266, "2. apply a function to each group", 12, MUTED, "middle", 600))
    b.append(arrow(452, 130, 486, 130))
    b.append(table(492, 82, ["category", "revenue"], [["Beauty", "120"], ["Fashion", "180"], ["Home", "300"]], [80, 64], rowh=26, mono_cols=(1,)))
    b.append(text(560, 266, "3. combine", 12, MUTED, "middle", 600))
    b.append(text(320, 296, "df.groupby('category', as_index=False)['revenue'].sum()", 13, BRAND_DARK, "middle", 700, mono=True))
    return svg(640, 314, b, "Split the rows by category, sum each group, combine into one row per group")


def agg_vs_transform() -> str:
    b = [text(24, 34, "agg returns one row per group, transform keeps every row", 15, weight=700)]
    data = [["S1", "100"], ["S1", "300"], ["S2", "50"], ["S2", "150"]]
    b.append(table(24, 92, ["seller", "amount"], data, [70, 70], rowh=26, mono_cols=(1,)))
    b.append(arrow(170, 120, 264, 84))
    b.append(text(206, 86, ".agg('sum')", 12, BRAND_DARK, "middle", 700, mono=True))
    b.append(table(270, 56, ["seller", "total"], [["S1", "400"], ["S2", "200"]], [70, 64], rowh=26, mono_cols=(1,),
                   fills={(0, 1): BRAND_SOFT, (1, 1): BRAND_SOFT}))
    b.append(text(420, 96, "2 rows: one per seller", 11.5, MUTED))
    b.append(arrow(170, 170, 264, 196))
    b.append(text(214, 238, ".transform('sum')", 12, "#8a5d06", "middle", 700, mono=True))
    b.append(table(270, 150, ["seller", "amount", "seller_total", "share"],
                   [["S1", "100", "400", "25%"], ["S1", "300", "400", "75%"], ["S2", "50", "200", "25%"], ["S2", "150", "200", "75%"]],
                   [64, 70, 100, 64], rowh=24, mono_cols=(1, 2, 3), fills={(i, 2): ACCENT_SOFT for i in range(4)}))
    b.append(text(320, 296, "Use transform when every row needs a group value: share of group, gap vs group average.", 12, MUTED, "middle"))
    return svg(640, 314, b, "agg collapses each group to one row; transform broadcasts the group value back to every row")


# ------------------------------------------------------------------ cleaning
def cleaning_pipeline() -> str:
    b = [text(24, 34, "A cleaning pipeline: one step per problem, in a fixed order", 15, weight=700)]
    steps = [("Inspect", "info()"), ("Duplicates", "drop_duplicates"), ("Missing", "fillna"),
             ("Text", ".str.strip"), ("Types", "to_numeric"), ("Validate", "range checks")]
    x = 24
    for i, (s, c) in enumerate(steps):
        fill = BRAND_SOFT if i % 2 == 0 else ACCENT_SOFT
        b.append(rect(x, 62, 92, 62, fill=fill, stroke="none", rx=10))
        b.append(text(x + 46, 86, f"{i + 1}. {s}", 11.5, INK, "middle", 700))
        b.append(text(x + 46, 106, c, 10, MUTED, "middle", mono=True))
        if i < len(steps) - 1:
            b.append(arrow(x + 94, 93, x + 104, 93))
        x += 102
    b.append(table(40, 148, ["city", "price"], [[" hanoi ", "\"1,200\""], ["HN", "NaN"], ["Hà Nội", "1200"]], [96, 82], rowh=24, mono_cols=(0, 1),
                   fills={(i, None): RED_SOFT for i in range(3)}))
    b.append(arrow(240, 196, 380, 196))
    b.append(text(310, 186, "steps 1-6", 11, MUTED, "middle"))
    b.append(table(400, 160, ["city", "price"], [["Hanoi", "1200.0"]], [96, 82], rowh=24, mono_cols=(1,), fills={(0, None): GREEN_SOFT}))
    b.append(text(489, 228, "one clean, typed row", 11, MUTED, "middle"))
    return svg(640, 260, b, "Cleaning pipeline: inspect, duplicates, missing values, text, types, validation")


def split_explode() -> str:
    b = [text(24, 34, "Multi-value cells: split, then explode", 15, weight=700)]
    b.append(table(30, 74, ["tech", "skills"], [["T1", "electrical; plumbing"], ["T2", "aircon"]], [56, 180], rowh=30, mono_cols=(1,)))
    b.append(arrow(290, 118, 384, 118))
    b.append(text(337, 104, ".str.split('; ')", 11, BRAND_DARK, "middle", 600, mono=True))
    b.append(text(337, 140, ".explode(...)", 11, BRAND_DARK, "middle", 600, mono=True))
    b.append(table(400, 58, ["tech", "skill"], [["T1", "electrical"], ["T1", "plumbing"], ["T2", "aircon"]], [60, 130], rowh=30, mono_cols=(1,),
                   fills={(0, None): BRAND_50, (1, None): BRAND_50}))
    b.append(text(320, 210, "df.assign(skill=df['skills'].str.split('; ')).explode('skill')", 13, BRAND_DARK, "middle", 700, mono=True))
    b.append(text(320, 232, "Now every skill is one row: filter, count or join on it like any other column.", 12, MUTED, "middle"))
    return svg(640, 252, b, "Split a list-like text cell and explode it into one row per value")


# ------------------------------------------------------------------ combining
def join_types() -> str:
    b = [text(24, 34, "merge(how=...): which keys survive", 15, weight=700)]
    kinds = [("inner", (1, 0, 1, 0)), ("left", (1, 1, 1, 0)), ("right", (1, 0, 1, 1)), ("outer", (1, 1, 1, 1))]
    for k, (name, (mid, left, _, right)) in enumerate(kinds):
        cx = 92 + k * 150
        cy = 112
        lf = BRAND_SOFT if left else "#fff"
        rf = BRAND_SOFT if right else "#fff"
        b.append(f'<g><circle cx="{cx - 18}" cy="{cy}" r="38" fill="{lf}" stroke="{BRAND}" stroke-width="1.5"/>'
                 f'<circle cx="{cx + 18}" cy="{cy}" r="38" fill="{rf}" fill-opacity="0.85" stroke="{ACCENT}" stroke-width="1.5"/>'
                 f'<path d="M{cx},{cy - 33} A38,38 0 0,1 {cx},{cy + 33} A38,38 0 0,1 {cx},{cy - 33} Z" fill="{BRAND}" fill-opacity="0.55"/></g>')
        b.append(text(cx, 176, f"how='{name}'", 12, INK, "middle", 700, mono=True))
    b.append(text(74, 70, "left", 11, BRAND_DARK, "middle", 600))
    b.append(text(110, 70, "right", 11, "#8a5d06", "middle", 600))
    notes = ["keys in both tables", "every left row; NaN when no match", "every right row", "every key from either side"]
    for k, n in enumerate(notes):
        b.append(text(92 + k * 150, 196, n, 10.5, MUTED, "middle"))
    b.append(text(320, 234, "sessions.merge(titles, on='title_id', how='left', validate='many_to_one')", 12.5, BRAND_DARK, "middle", 700, mono=True))
    return svg(640, 256, b, "Inner, left, right and outer joins shown as overlapping key sets")


def concat_vs_merge() -> str:
    b = [text(24, 34, "concat stacks tables, merge lines them up on a key", 15, weight=700)]
    b.append(text(30, 64, "pd.concat([mobile, tv])", 12, BRAND_DARK, weight=700, mono=True))
    b.append(table(30, 74, ["user", "minutes"], [["U1", "30"], ["U2", "12"]], [60, 70], rowh=22, fills={(0, None): BRAND_50, (1, None): BRAND_50}, size=11))
    b.append(table(30, 146, ["user", "minutes"], [["U1", "55"], ["U3", "20"]], [60, 70], rowh=22, fills={(0, None): ACCENT_SOFT, (1, None): ACCENT_SOFT}, size=11))
    b.append(arrow(170, 140, 206, 140))
    b.append(table(212, 92, ["user", "minutes"], [["U1", "30"], ["U2", "12"], ["U1", "55"], ["U3", "20"]], [60, 70], rowh=22,
                   fills={(0, None): BRAND_50, (1, None): BRAND_50, (2, None): ACCENT_SOFT, (3, None): ACCENT_SOFT}, size=11))
    b.append(text(277, 222, "more rows, same columns", 11, MUTED, "middle"))
    b.append(line(370, 56, 370, 232, stroke=LINE))
    b.append(text(390, 64, "users.merge(plans, on='user')", 12, BRAND_DARK, weight=700, mono=True))
    b.append(table(390, 74, ["user", "country"], [["U1", "VN"], ["U2", "TH"]], [50, 66], rowh=22, size=11))
    b.append(table(510, 74, ["user", "plan"], [["U2", "Pro"], ["U1", "Basic"]], [50, 66], rowh=22, size=11, fills={(None, 1): ACCENT_SOFT}))
    b.append(arrow(505, 144, 505, 158))
    b.append(table(420, 162, ["user", "country", "plan"], [["U1", "VN", "Basic"], ["U2", "TH", "Pro"]], [50, 66, 66], rowh=22, size=11,
                   fills={(None, 2): ACCENT_SOFT}))
    b.append(text(511, 246, "more columns, matched by key", 11, MUTED, "middle"))
    return svg(640, 262, b, "concat adds rows from tables with the same columns; merge adds columns matched on a key")


# ------------------------------------------------------------------ reshaping
def melt_pivot() -> str:
    b = [text(24, 34, "Wide ↔ long: melt and pivot are opposites", 15, weight=700)]
    b.append(text(30, 62, "wide (one column per aspect)", 12, MUTED, weight=600))
    b.append(table(30, 72, ["member", "trainers", "equipment"], [["M1", "5", "3"], ["M2", "4", "4"]], [70, 76, 86], rowh=26, mono_cols=(1, 2),
                   fills={(None, 1): BRAND_SOFT, (None, 2): ACCENT_SOFT}))
    b.append(arrow(268, 96, 340, 96, stroke=BRAND))
    b.append(text(304, 86, "melt", 12, BRAND_DARK, "middle", 700, mono=True))
    b.append(arrow(340, 140, 268, 140, stroke=ACCENT))
    b.append(text(304, 160, "pivot", 12, "#8a5d06", "middle", 700, mono=True))
    b.append(text(360, 62, "long (one row per member × aspect)", 12, MUTED, weight=600))
    b.append(table(360, 72, ["member", "aspect", "score"],
                   [["M1", "trainers", "5"], ["M1", "equipment", "3"], ["M2", "trainers", "4"], ["M2", "equipment", "4"]],
                   [70, 100, 60], rowh=26, mono_cols=(2,),
                   fills={(0, 1): BRAND_SOFT, (2, 1): BRAND_SOFT, (1, 1): ACCENT_SOFT, (3, 1): ACCENT_SOFT}))
    b.append(text(320, 232, "melt(id_vars='member', var_name='aspect', value_name='score')", 12, BRAND_DARK, "middle", 700, mono=True))
    b.append(text(320, 252, "pivot(index='member', columns='aspect', values='score')", 12, "#8a5d06", "middle", 700, mono=True))
    return svg(640, 272, b, "melt turns columns into rows; pivot turns rows back into columns")


def pivot_table_fig() -> str:
    b = [text(24, 34, "pivot_table = groupby on two keys + spread one key as columns", 15, weight=700)]
    b.append(table(24, 60, ["gym", "class", "visits"],
                   [["D1", "Yoga", "1"], ["D1", "Spin", "1"], ["D1", "Yoga", "1"], ["D2", "Spin", "1"], ["D2", "Spin", "1"]],
                   [52, 62, 56], rowh=26, mono_cols=(2,),
                   fills={(0, 1): BRAND_SOFT, (2, 1): BRAND_SOFT, (1, 1): ACCENT_SOFT, (3, 1): ACCENT_SOFT, (4, 1): ACCENT_SOFT}))
    b.append(arrow(204, 126, 262, 126))
    b.append(text(233, 114, "aggfunc", 11, MUTED, "middle", mono=True))
    b.append(text(233, 144, "='sum'", 11, MUTED, "middle", mono=True))
    b.append(table(268, 86, ["gym", "Spin", "Yoga", "All"], [["D1", "1", "2", "3"], ["D2", "2", "0", "2"], ["All", "3", "2", "5"]],
                   [56, 60, 60, 56], rowh=28, mono_cols=(1, 2, 3),
                   fills={(None, 1): ACCENT_SOFT, (None, 2): BRAND_SOFT, (2, None): "#f5f3f4", (None, 3): "#f5f3f4"}))
    b.append(text(540, 104, "margins=True", 11, MUTED, "start", mono=True))
    b.append(text(540, 120, "adds the totals", 11, MUTED))
    b.append(text(320, 236, "df.pivot_table(index='gym', columns='class', values='visits',", 12, BRAND_DARK, "middle", 700, mono=True))
    b.append(text(320, 254, "aggfunc='sum', fill_value=0, margins=True)", 12, BRAND_DARK, "middle", 700, mono=True))
    return svg(640, 272, b, "pivot_table groups by gym and class and spreads classes as columns, with totals")


# ------------------------------------------------------------------ time series
def resample_fig() -> str:
    b = [text(24, 34, "resample('W'): daily rows → one row per week", 15, weight=700)]
    vals = [42, 55, 38, 61, 70, 82, 47, 52, 66, 58, 73, 90, 95, 60]
    x0, base, w = 40, 190, 26
    for i, v in enumerate(vals):
        color = BRAND if i < 7 else ACCENT
        b.append(rect(x0 + i * (w + 4), base - v * 1.3, w, v * 1.3, fill=color, stroke="none", rx=3, opacity=0.85))
    b.append(line(x0 - 6, base, x0 + 14 * (w + 4), base, stroke=LINE))
    b.append(rect(x0 - 4, 60, 7 * (w + 4), 156, fill="none", stroke=BRAND, rx=8, dash="5 4"))
    b.append(rect(x0 - 4 + 7 * (w + 4), 60, 7 * (w + 4), 156, fill="none", stroke=ACCENT, rx=8, dash="5 4"))
    b.append(text(x0 + 3.5 * (w + 4) - 4, 208, "week 1: sum = 395", 12, BRAND_DARK, "middle", 700))
    b.append(text(x0 + 10.5 * (w + 4) - 4, 208, "week 2: sum = 494", 12, "#8a5d06", "middle", 700))
    b.append(text(512, 96, "set the datetime", 11.5, INK, weight=600))
    b.append(text(512, 112, "column as index first:", 11.5, INK, weight=600))
    b.append(text(512, 136, ".set_index('date')", 11, BRAND_DARK, mono=True))
    b.append(text(512, 152, ".resample('W')", 11, BRAND_DARK, mono=True))
    b.append(text(512, 168, "['kwh'].sum()", 11, BRAND_DARK, mono=True))
    b.append(text(320, 242, "Empty days still get a row (with 0 for sum), unlike groupby on a date column.", 12, MUTED, "middle"))
    return svg(640, 262, b, "Resampling daily energy into weekly totals")


def rolling_fig() -> str:
    b = [text(24, 34, "rolling(3).mean(): a window that slides one day at a time", 15, weight=700)]
    vals = [40, 70, 55, 90, 60, 85, 100]
    x0, w = 50, 70
    for i, v in enumerate(vals):
        b.append(rect(x0 + i * w, 70, w - 8, 34, fill=BRAND_50, stroke=LINE, rx=6))
        b.append(text(x0 + i * w + (w - 8) / 2, 92, v, 13, INK, "middle", 600, mono=True))
        b.append(text(x0 + i * w + (w - 8) / 2, 62, f"day {i + 1}", 10.5, MUTED, "middle"))
    b.append(rect(x0 + 2 * w - 4, 66, 3 * w, 42, fill="none", stroke=ACCENT, sw=2.4, rx=8))
    b.append(text(x0 + 3.5 * w - 8, 128, "window for day 5: (55 + 90 + 60) / 3 = 68.3", 12, "#8a5d06", "middle", 700))
    out = ["NaN", "NaN", "55.0", "71.7", "68.3", "78.3", "81.7"]
    for i, v in enumerate(out):
        fill = "#f5f3f4" if v == "NaN" else ACCENT_SOFT
        b.append(rect(x0 + i * w, 150, w - 8, 30, fill=fill, stroke="none", rx=6))
        b.append(text(x0 + i * w + (w - 8) / 2, 170, v, 12.5, INK if v != "NaN" else MUTED, "middle", 600, mono=True))
    b.append(text(24, 170, "→", 16, MUTED))
    b.append(text(320, 214, "The first 2 days have no full window → NaN. Use min_periods=1 to allow partial windows.", 12, MUTED, "middle"))
    b.append(text(320, 236, "Per station: df.groupby('station')['kwh'].transform(lambda s: s.rolling(3).mean())", 11.5, BRAND_DARK, "middle", 600, mono=True))
    return svg(640, 256, b, "A 3-day rolling mean averages each day with the two days before it")


# ------------------------------------------------------------------ EDA case studies
def cohort_heatmap() -> str:
    b = [text(24, 34, "Cohort retention matrix: read rows left → right", 15, weight=700)]
    cohorts = ["2026-01", "2026-02", "2026-03", "2026-04"]
    data = [[100, 42, 31, 27], [100, 38, 29, None], [100, 45, None, None], [100, None, None, None]]
    x0, y0, cw, rh = 110, 74, 86, 34
    for j in range(4):
        b.append(text(x0 + j * cw + cw / 2, y0 - 10, f"month {j}", 11.5, MUTED, "middle", 600))
    for i, c in enumerate(cohorts):
        b.append(text(x0 - 12, y0 + i * rh + 22, c, 12, INK, "end", 600, mono=True))
        for j, v in enumerate(data[i]):
            if v is None:
                b.append(rect(x0 + j * cw + 2, y0 + i * rh + 2, cw - 4, rh - 4, fill="#fafafa", stroke=LINE, rx=5, dash="3 3"))
                continue
            a = 0.15 + 0.85 * v / 100
            b.append(rect(x0 + j * cw + 2, y0 + i * rh + 2, cw - 4, rh - 4, fill=BRAND, stroke="none", rx=5, opacity=round(a, 2)))
            b.append(text(x0 + j * cw + cw / 2, y0 + i * rh + 22, f"{v}%", 12.5, "#fff" if v > 60 else INK, "middle", 700))
    b.append(text(470, 92, "Each row = users who", 11.5, INK, weight=600))
    b.append(text(470, 108, "started in that month.", 11.5, INK, weight=600))
    b.append(text(470, 132, "Each column = months", 11.5, INK, weight=600))
    b.append(text(470, 148, "since their first order.", 11.5, INK, weight=600))
    b.append(text(470, 172, "Compare a column top", 11.5, MUTED))
    b.append(text(470, 188, "to bottom to see if newer", 11.5, MUTED))
    b.append(text(470, 204, "cohorts retain better.", 11.5, MUTED))
    b.append(text(320, 240, "retention % = active users in month k / users in month 0 of the cohort", 12, MUTED, "middle"))
    return svg(640, 258, b, "Cohort retention matrix: first-order month by months since first order")


def funnel_fig() -> str:
    b = [text(24, 34, "Conversion funnel: count users at each step, then step-to-step rates", 15, weight=700)]
    steps = [("Visit", 10000), ("View product", 6200), ("Add to cart", 1800), ("Checkout", 900), ("Purchase", 720)]
    maxw = 330
    for i, (s, n) in enumerate(steps):
        w = maxw * n / 10000
        y = 58 + i * 38
        b.append(rect(330 - w / 2, y, w, 30, fill=BRAND if i < 4 else ACCENT, stroke="none", rx=6, opacity=1 - i * 0.12))
        b.append(text(30, y + 20, s, 12.5, INK, "start", 600))
        if w > 70:
            b.append(text(330, y + 20, f"{n:,}", 12.5, "#fff", "middle", 700, mono=True))
        else:
            b.append(text(330 + w / 2 + 8, y + 20, f"{n:,}", 12.5, INK, "start", 700, mono=True))
        if i:
            b.append(text(512, y + 20, f"{100 * n / steps[i - 1][1]:.0f}% of previous", 11.5, MUTED))
    b.append(text(320, 266, "Overall conversion = 720 / 10,000 = 7.2%.  Biggest drop: view → cart (29%) → fix that step first.", 12, MUTED, "middle"))
    return svg(640, 284, b, "Website funnel from visit to purchase with step conversion rates")


FIGURES = {
    "pandas-fundamentals": [
        ("df-anatomy", df_anatomy, "## 1. ", "Anatomy of a DataFrame: index, columns, rows and a Series",
         "Cấu trúc một DataFrame: index, cột, dòng và một Series"),
        ("boolean-mask", boolean_mask, "## 3. ", "Filtering rows with a boolean mask", "Lọc dòng bằng boolean mask"),
        ("loc-iloc", loc_iloc, "## 4. ", "loc selects by label, iloc by position", "loc chọn theo nhãn, iloc chọn theo vị trí"),
    ],
    "vectorized-ops-apply-map": [
        ("np-where", np_where, "## 2. ", "np.where turns a condition into one of two values", "np.where biến một điều kiện thành một trong hai giá trị"),
        ("cut-vs-qcut", cut_vs_qcut, "## 5. ", "pd.cut (equal width) vs pd.qcut (equal count)", "pd.cut (khoảng đều) và pd.qcut (số lượng đều)"),
    ],
    "groupby-split-apply-combine": [
        ("split-apply-combine", split_apply_combine, "## 1. ", "groupby: split, apply, combine", "groupby: tách nhóm, tính toán, gộp lại"),
        ("agg-vs-transform", agg_vs_transform, "## 5. ", "agg vs transform", "agg và transform"),
    ],
    "cleaning-and-preparing-data": [
        ("split-explode", split_explode, "## 8. ", "Split a multi-value cell, then explode it into rows", "Tách ô nhiều giá trị rồi explode thành nhiều dòng"),
        ("cleaning-pipeline", cleaning_pipeline, "## 10. ", "A cleaning pipeline, step by step", "Quy trình làm sạch dữ liệu theo từng bước"),
    ],
    "combining-dataframes": [
        ("join-types", join_types, "## 1. ", "Join types: inner, left, right, outer", "Các kiểu join: inner, left, right, outer"),
        ("concat-vs-merge", concat_vs_merge, "## 8. ", "concat stacks rows, merge adds columns", "concat nối thêm dòng, merge ghép thêm cột"),
    ],
    "reshaping-and-pivoting": [
        ("pivot-table", pivot_table_fig, "## 1. ", "pivot_table: long data to a matrix with totals", "pivot_table: từ dữ liệu dạng long sang ma trận có dòng tổng"),
        ("melt-pivot", melt_pivot, "## 3. ", "melt and pivot: wide ↔ long", "melt và pivot: wide ↔ long"),
    ],
    "time-series-with-pandas": [
        ("resample", resample_fig, "## 4. ", "resample: daily rows to weekly totals", "resample: từ dữ liệu ngày sang tổng theo tuần"),
        ("rolling", rolling_fig, "## 6. ", "A 3-day rolling window", "Cửa sổ trượt 3 ngày"),
    ],
    "eda-and-business-case-studies": [
        ("cohort-retention", cohort_heatmap, "## 4. ", "Reading a cohort retention matrix", "Cách đọc ma trận retention theo cohort"),
        ("funnel", funnel_fig, "## 6. ", "A conversion funnel with step rates", "Phễu chuyển đổi và tỷ lệ qua từng bước"),
    ],
}
