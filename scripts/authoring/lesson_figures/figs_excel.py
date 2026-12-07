# scripts/authoring/lesson_figures/figs_excel.py
"""Illustrations for the Excel for Data Analysis lessons (spreadsheet grids drawn in SVG)."""

from __future__ import annotations

from kit import (ACCENT, ACCENT_SOFT, BRAND, BRAND_DARK, BRAND_SOFT, GREEN, GREEN_SOFT, INK, LINE, MUTED, RED, RED_SOFT, W,
                 arrow, box, compare, footnote, line, path, rect, svg, text, title)

XL_GREEN = "#1f7a4d"
SEL = "#e6f2ea"


def sheet(x, y, cols: list[str], rows: list[list[str]], colw: list[int] | int = 80, rowh=26, fills: dict | None = None,
          mono_cols=(), first_row=1, selected: tuple[int, int] | None = None, spill: tuple[int, int, int, int] | None = None) -> str:
    """Mini worksheet: column letters, row numbers, cells. fills[(r, c)] = colour; spill = (r0, c0, r1, c1) dashed blue box."""
    fills = fills or {}
    widths = colw if isinstance(colw, list) else [colw] * len(cols)
    out = []
    rn = 34
    total = rn + sum(widths)
    out.append(rect(x, y, total, rowh * (len(rows) + 1), fill="#fff", stroke=LINE, rx=4))
    out.append(rect(x, y, total, rowh, fill="#f3f2f1", stroke="none", rx=4))
    out.append(rect(x, y, rn, rowh * (len(rows) + 1), fill="#f3f2f1", stroke="none", rx=4))
    cx = x + rn
    for j, c in enumerate(cols):
        out.append(text(cx + widths[j] / 2, y + rowh * 0.68, c, 11.5, MUTED, "middle", 600))
        cx += widths[j]
    for i, r in enumerate(rows):
        cy = y + rowh * (i + 1)
        out.append(text(x + rn / 2, cy + rowh * 0.68, str(first_row + i), 11.5, MUTED, "middle", 600))
        cx = x + rn
        for j, v in enumerate(r):
            f = fills.get((i, j))
            if f:
                out.append(rect(cx + 1, cy + 1, widths[j] - 2, rowh - 2, fill=f, stroke="none", rx=2))
            num = v.replace(".", "").replace(",", "").replace("%", "").replace("-", "").isdigit()
            mono = j in mono_cols or v.startswith("=")
            anchor = "end" if num and not v.startswith("=") else "start"
            tx = cx + widths[j] - 6 if anchor == "end" else cx + 6
            out.append(text(tx, cy + rowh * 0.68, v, 11 if mono else 11.5, INK, anchor, 400, mono=mono))
            cx += widths[j]
    for i in range(len(rows) + 1):
        out.append(line(x, y + rowh * (i + 1), x + total, y + rowh * (i + 1), stroke=LINE, sw=0.8))
    cx = x + rn
    for wdt in widths:
        out.append(line(cx, y, cx, y + rowh * (len(rows) + 1), stroke=LINE, sw=0.8))
        cx += wdt
    if selected:
        r, c = selected
        sx = x + rn + sum(widths[:c])
        out.append(rect(sx, y + rowh * (r + 1), widths[c], rowh, fill="none", stroke=XL_GREEN, rx=0, sw=2))
    if spill:
        r0, c0, r1, c1 = spill
        sx = x + rn + sum(widths[:c0])
        out.append(rect(sx + 1, y + rowh * (r0 + 1) + 1, sum(widths[c0:c1 + 1]) - 2, rowh * (r1 - r0 + 1) - 2, fill="none", stroke="#2f6fd6", rx=0,
                        sw=1.6, dash="5 3"))
    return "".join(out)


def fbar(x, y, w, ref: str, formula: str) -> str:
    return (rect(x, y, w, 26, fill="#fff", stroke=LINE, rx=4) + text(x + 10, y + 17.5, ref, 11.5, MUTED, weight=700)
            + line(x + 52, y + 5, x + 52, y + 21, stroke=LINE) + text(x + 60, y + 17.5, "fx", 11.5, MUTED, italic=True)
            + text(x + 84, y + 17.5, formula, 12, INK, mono=True))


# ------------------------------------------------------------------ essentials
def references() -> str:
    b = title("Copying a formula down: relative refs move, $-anchored refs stay")
    b.append(fbar(24, 60, 592, "C3", "=B3*$E$1"))
    rows = [["item", "price", "with VAT", "", "VAT"], ["Latte", "45000", "=B2*$E$1", "", "1.08"], ["Mocha", "55000", "=B3*$E$1", "", ""],
            ["Tea", "30000", "=B4*$E$1", "", ""]]
    rows[0][4] = "VAT"
    data = [["item", "price", "with VAT", "", "1.08"], ["Latte", "45000", "=B2*$E$1", "", ""], ["Mocha", "55000", "=B3*$E$1", "", ""],
            ["Tea", "30000", "=B4*$E$1", "", ""]]
    fills = {(1, 1): BRAND_SOFT, (2, 1): BRAND_SOFT, (3, 1): BRAND_SOFT, (0, 4): ACCENT_SOFT}
    b.append(sheet(24, 104, ["A", "B", "C", "D", "E"], data, [80, 76, 110, 30, 70], fills=fills, selected=(2, 2)))
    b.append(text(450, 132, "B2 → B3 → B4", 12, BRAND_DARK, weight=700, mono=True))
    b.append(text(450, 150, "relative: follows the row", 11.5, MUTED))
    b.append(text(450, 184, "$E$1 → $E$1 → $E$1", 12, "#8a5d06", weight=700, mono=True))
    b.append(text(450, 202, "absolute: always the VAT cell", 11.5, MUTED))
    b.append(footnote("F4 cycles A1 → $A$1 → A$1 → $A1. Mixed refs ($A1, A$1) lock only the column or only the row.", 262))
    return svg(W, 280, b, "Relative and absolute references when copying a formula")


def error_values() -> str:
    b = title("Excel error values and what usually causes them")
    rows = [("#DIV/0!", "dividing by 0 or an empty cell", "=IF(B2=0,\"\",A2/B2)"), ("#N/A", "lookup value not found", "IFNA(XLOOKUP(...), \"not found\")"),
            ("#VALUE!", "text where a number is expected", "check for '1,200' typed as text"), ("#REF!", "a referenced cell was deleted", "undo / rebuild the reference"),
            ("#NAME?", "misspelled function or name", "=SUMIFFS(...) instead of SUMIFS")]
    for i, (e, cause, fix) in enumerate(rows):
        y = 66 + i * 42
        b.append(rect(24, y, 96, 32, fill=RED_SOFT, stroke="none", rx=6))
        b.append(text(72, y + 21, e, 12.5, RED, "middle", 700, mono=True))
        b.append(text(136, y + 21, cause, 12.5, INK))
        b.append(text(616, y + 21, fix, 11, MUTED, "end", mono=True))
    b.append(footnote("Fix the cause first; wrap with IFERROR / IFNA only for errors you expect (a missing key).", 290))
    return svg(W, 308, b, "Common Excel error values")


# ------------------------------------------------------------------ conditional logic
def nested_if() -> str:
    b = title("Nested IF / IFS is a ladder: the first true test wins")
    steps = [("score >= 90 ?", "\"A\""), ("score >= 75 ?", "\"B\""), ("score >= 50 ?", "\"C\"")]
    for i, (cond, res) in enumerate(steps):
        y = 66 + i * 58
        b.append(box(150, y, 180, 38, cond, "", "accent", head_size=12.5))
        b.append(arrow(332, y + 19, 392, y + 19))
        b.append(text(362, y + 13, "TRUE", 10.5, GREEN, "middle", 700))
        b.append(box(396, y + 2, 80, 34, res, "", "green", head_size=13))
        b.append(arrow(240, y + 40, 240, y + 56))
        b.append(text(250, y + 52, "FALSE", 10.5, RED, "start", 700))
    b.append(box(200, 66 + 3 * 58, 80, 34, "\"F\"", "", "red", head_size=13))
    b.append(text(W / 2, 300, '=IFS(B2>=90,"A", B2>=75,"B", B2>=50,"C", TRUE,"F")', 12, BRAND_DARK, "middle", 700, mono=True))
    b.append(footnote("Order matters: test the highest band first. IFS needs a final TRUE for 'everything else'.", 324))
    return svg(W, 342, b, "A nested IF as a decision ladder")


def iferror_ifna() -> str:
    b = title("IFNA catches only 'not found'; IFERROR hides every error")
    b.append(compare(("IFERROR(XLOOKUP(...), 0)", ["#N/A (missing key) → 0", "#REF! (broken range) → 0 too", "#VALUE! (wrong type) → 0 too",
                                                    "Real bugs disappear silently"]),
                     ("IFNA(XLOOKUP(...), \"not found\")", ["#N/A (missing key) → \"not found\"", "#REF! still shows → you notice",
                                                            "#VALUE! still shows → you fix it", "Only the expected case is handled"]), 66))
    b.append(footnote("Prefer IFNA (or XLOOKUP's own if_not_found argument) for lookups.", 252))
    return svg(W, 270, b, "IFERROR vs IFNA")


# ------------------------------------------------------------------ conditional aggregation
def sumifs_anatomy() -> str:
    b = title("SUMIFS: what to add, then (range, criterion) pairs")
    b.append(text(W / 2, 74, "=SUMIFS(D:D,  B:B, \"HCM\",  C:C, \">=\"&F1)", 15, INK, "middle", 700, mono=True))
    parts = [(118, "sum_range", "D: amounts", "brand"), (320, "range1, criterion1", "B = \"HCM\"", "accent"),
             (522, "range2, criterion2", "C ≥ F1", "green")]
    for x, hd, bd, tone in parts:
        b.append(box(x - 94, 100, 188, 50, hd, bd, tone, head_size=12))
    data = [["date", "city", "date", "amount"], ["01/03", "HCM", "01/03", "120"], ["02/03", "HN", "02/03", "80"], ["05/03", "HCM", "05/03", "200"]]
    data = [["order", "city", "date", "amount"], ["#1", "HCM", "01/03", "120"], ["#2", "HN", "02/03", "80"], ["#3", "HCM", "05/03", "200"]]
    fills = {(1, 1): ACCENT_SOFT, (3, 1): ACCENT_SOFT, (1, 2): GREEN_SOFT, (3, 2): GREEN_SOFT, (1, 3): BRAND_SOFT, (3, 3): BRAND_SOFT}
    b.append(sheet(120, 178, ["A", "B", "C", "D"], data, [70, 80, 80, 80], fills=fills))
    b.append(text(500, 236, "→ 320", 16, BRAND_DARK, "middle", 700, mono=True))
    b.append(footnote("All conditions must be true (AND). Criteria with operators are text: \">=\"&F1, \"<>\"&\"\".", 334))
    return svg(W, 352, b, "Anatomy of SUMIFS")


def report_layout() -> str:
    b = title("Report layout: labels in the margins, one formula filled across")
    data = [["", "Coffee", "Tea", "Bakery"], ["HCM", "=SUMIFS($D:$D,$B:$B,$A2,$C:$C,B$1)", "", ""], ["HN", "", "", ""], ["DN", "", "", ""]]
    fills = {(0, 1): ACCENT_SOFT, (0, 2): ACCENT_SOFT, (0, 3): ACCENT_SOFT, (1, 0): BRAND_SOFT, (2, 0): BRAND_SOFT, (3, 0): BRAND_SOFT}
    for r in range(1, 4):
        for c in range(1, 4):
            if (r, c) != (1, 1):
                fills[(r, c)] = "#f4fbf6"
    b.append(sheet(24, 70, ["A", "B", "C", "D"], [[c if c != "=SUMIFS($D:$D,$B:$B,$A2,$C:$C,B$1)" else "" for c in r] for r in data],
                   [70, 120, 120, 120], fills=fills, selected=(1, 1), rowh=30))
    b.append(text(24, 248, "B2:", 12, MUTED, weight=700))
    b.append(text(54, 248, "=SUMIFS(amount, city, $A2, category, B$1)", 12.5, BRAND_DARK, weight=700, mono=True))
    b.append(text(24, 272, "$A2 keeps the label column, B$1 keeps the header row → copy to every cell of the table.", 12, MUTED))
    b.append(footnote("One formula, no hard-coded \"HCM\" or \"Coffee\": when a label changes, the numbers follow.", 306))
    return svg(W, 324, b, "A cross-tab report built from one formula")


# ------------------------------------------------------------------ lookup
def xlookup() -> str:
    b = title("XLOOKUP: find the key in one column, return the same row from another")
    data = [["sku", "name", "price"], ["C01", "Latte", "45000"], ["C02", "Mocha", "55000"], ["T01", "Peach tea", "39000"]]
    fills = {(2, 0): ACCENT_SOFT, (2, 2): GREEN_SOFT}
    b.append(sheet(24, 70, ["A", "B", "C"], data, [80, 110, 90], fills=fills, rowh=30))
    b.append(box(400, 76, 216, 40, "lookup_value: \"C02\"", "", "brand", head_size=12))
    b.append(box(400, 128, 216, 40, "lookup_array: A:A", "", "accent", head_size=12))
    b.append(box(400, 180, 216, 40, "return_array: C:C → 55000", "", "green", head_size=12))
    b.append(text(W / 2, 252, '=XLOOKUP("C02", A:A, C:C, "not found")', 13, BRAND_DARK, "middle", 700, mono=True))
    b.append(footnote("Unlike VLOOKUP, the return column can be left of the key and inserting a column does not break it.", 278))
    return svg(W, 310, b, "How XLOOKUP finds a value")


def tiers() -> str:
    b = title("Approximate match: find the band a value falls into")
    edges = [0, 1_000_000, 5_000_000, 20_000_000]
    names = ["Member", "Silver", "Gold", "Diamond"]
    tones = ["#f5f3f4", BRAND_SOFT, ACCENT_SOFT, GREEN_SOFT]
    x0, x1 = 40, 600
    for i in range(4):
        a = x0 + (x1 - x0) * i / 4
        c = x0 + (x1 - x0) * (i + 1) / 4
        b.append(rect(a, 92, c - a - 4, 40, fill=tones[i], stroke="none", rx=6))
        b.append(text((a + c) / 2, 117, names[i], 13, INK, "middle", 700))
        b.append(text(a, 150, f"{edges[i]:,}", 11, MUTED, mono=True))
    vx = x0 + (x1 - x0) * (2 + 0.35) / 4
    b.append(arrow(vx, 70, vx, 90, stroke=RED))
    b.append(text(vx, 64, "7,300,000", 12, RED, "middle", 700, mono=True))
    b.append(text(W / 2, 196, "=XLOOKUP(B2, tiers[min_spend], tiers[tier], , -1)", 13, BRAND_DARK, "middle", 700, mono=True))
    b.append(text(W / 2, 218, "match_mode -1 = exact match or the next smaller value → Gold", 12, MUTED, "middle"))
    b.append(footnote("Keep the table sorted by the lower bound and start it at 0 so every value finds a band.", 256))
    return svg(W, 274, b, "Approximate match for tier tables")


# ------------------------------------------------------------------ text
def text_clean() -> str:
    b = title("Clean text before you compare or count it")
    rows = [("'  le VAN  an '", "TRIM", "'le VAN an'"), ("'le VAN an'", "PROPER", "'Le Van An'"), ("'ORD-2026-HCM-001'", "TEXTBEFORE / AFTER", "'HCM'"),
            ("' 1.200.000 '", "VALUE(SUBSTITUTE(...))", "1200000")]
    for i, (a, fn, c) in enumerate(rows):
        y = 70 + i * 50
        b.append(rect(24, y, 190, 34, fill=RED_SOFT, stroke="none", rx=6))
        b.append(text(36, y + 22, a, 12, INK, mono=True))
        b.append(arrow(220, y + 17, 262, y + 17))
        b.append(box(266, y, 170, 34, fn, "", "brand", head_size=11.5, rx=6))
        b.append(arrow(440, y + 17, 482, y + 17))
        b.append(rect(486, y, 130, 34, fill=GREEN_SOFT, stroke="none", rx=6))
        b.append(text(498, y + 22, c, 12, INK, mono=True))
    b.append(footnote("TRIM removes extra spaces but not non-breaking ones (CHAR(160)): SUBSTITUTE them first.", 290))
    return svg(W, 308, b, "Text cleaning functions before and after")


def delimiters() -> str:
    b = title("Split by a delimiter instead of counting characters")
    s = "ORD-2026-HCM-001"
    xs = 120
    for i, ch in enumerate(s):
        x = xs + i * 25
        tone = ACCENT_SOFT if ch == "-" else "#f5f3f4"
        b.append(rect(x, 76, 23, 30, fill=tone, stroke="none", rx=4))
        b.append(text(x + 11.5, 96, ch, 13, INK, "middle", 700, mono=True))
    b.append(text(xs - 12, 96, "A2", 12, MUTED, "end", 700))
    out = [('=TEXTBEFORE(A2, "-")', "ORD"), ('=TEXTAFTER(A2, "-", -1)', "001"), ('=TEXTSPLIT(A2, "-")', "ORD | 2026 | HCM | 001"),
           ('=MID(A2, 10, 3)', "HCM  (breaks if the year has 5 digits)")]
    for i, (f, r) in enumerate(out):
        y = 140 + i * 30
        b.append(text(40, y, f, 12.5, BRAND_DARK, weight=700, mono=True))
        b.append(text(330, y, "→ " + r, 12.5, RED if i == 3 else INK, mono=i < 3))
    b.append(footnote("Delimiter-based functions keep working when the parts change length; MID / LEFT need fixed positions.", 282))
    return svg(W, 300, b, "Extracting parts of a code with delimiters")


# ------------------------------------------------------------------ dates
def date_serial() -> str:
    b = title("A date is a number: days counted from 1 Jan 1900")
    days = [("01/03/2026", "46082"), ("02/03/2026", "46083"), ("31/03/2026", "46112")]
    for i, (d, n) in enumerate(days):
        x = 60 + i * 190
        b.append(box(x, 74, 150, 56, d, n, "brand"))
    b.append(arrow(212, 102, 248, 102))
    b.append(arrow(402, 102, 438, 102))
    b.append(text(230, 94, "+1", 11, MUTED, "middle", 700))
    b.append(text(420, 94, "+29", 11, MUTED, "middle", 700))
    for i, (f, r) in enumerate([("=B2-A2", "days between two dates"), ("=A2+30", "30 days later"), ("=TEXT(A2, \"yyyy-mm\")", "label for a month"),
                                 ("=WEEKDAY(A2, 2)", "1 = Monday … 7 = Sunday")]):
        y = 168 + i * 26
        b.append(text(60, y, f, 12.5, BRAND_DARK, weight=700, mono=True))
        b.append(text(300, y, r, 12.5, INK))
    b.append(footnote("A 'date' that is left-aligned is text, not a number: convert it with DATEVALUE or DATE(...) before calculating.", 290))
    return svg(W, 308, b, "Dates are serial numbers")


def month_steps() -> str:
    b = title("EOMONTH and EDATE move by whole months")
    months = ["Jan", "Feb", "Mar", "Apr", "May"]
    x0 = 60
    for i, m in enumerate(months):
        x = x0 + i * 110
        b.append(rect(x, 92, 100, 36, fill="#f5f3f4", stroke="none", rx=6))
        b.append(text(x + 50, 115, m, 12.5, INK, "middle", 700))
    b.append(text(x0 + 110 + 50, 84, "start: 15/02", 11, MUTED, "middle"))
    b.append(path(f"M{x0 + 160},130 C{x0 + 160},170 {x0 + 380},170 {x0 + 380},130", stroke=BRAND, sw=1.8))
    b.append(text(x0 + 270, 178, "EDATE(A2, 2) → 15/04", 12, BRAND_DARK, "middle", 700, mono=True))
    b.append(text(W / 2, 214, "EOMONTH(A2, 0) → 28/02  (last day of the same month)", 12.5, "#8a5d06", "middle", 700, mono=True))
    b.append(text(W / 2, 238, "First day of the month: =EOMONTH(A2, -1) + 1", 12.5, INK, "middle", 700, mono=True))
    b.append(footnote("Month windows in SUMIFS: \">=\"&EOMONTH(F1,-1)+1 and \"<=\"&EOMONTH(F1,0).", 272))
    return svg(W, 290, b, "Month ends and month steps")


# ------------------------------------------------------------------ dynamic arrays
def spill() -> str:
    b = title("One formula, many results: the array spills into the cells below")
    b.append(fbar(24, 60, 592, "F2", '=FILTER(A2:C7, C2:C7 > 50000)'))
    data = [["item", "cat", "price", "", "", "item", "price"], ["Latte", "Coffee", "45000", "", "", "Mocha", "55000"],
            ["Mocha", "Coffee", "55000", "", "", "Cake", "62000"], ["Tea", "Tea", "30000", "", "", "Combo", "89000"],
            ["Cake", "Bakery", "62000", "", "", "", ""], ["Combo", "Set", "89000", "", "", "", ""]]
    data = [[r[0], r[1], r[2], "", r[5], r[6]] for r in data]
    b.append(sheet(24, 100, ["A", "B", "C", "D", "F", "G"], data, [80, 76, 80, 24, 90, 80], selected=(1, 4), spill=(1, 4, 3, 5),
                   fills={(1, 4): "#eaf1fc"}))
    b.append(text(24, 302, "Only F2 holds a formula; F2:G4 is the spill range (blue dashes). Refer to it as F2#.", 12, MUTED))
    b.append(text(24, 322, "#SPILL! = something is in the way: clear the cells below.", 12, RED))
    return svg(W, 340, b, "A dynamic array formula spilling results")


def growing_report() -> str:
    b = title("A report that grows by itself: UNIQUE for the labels, # to follow them")
    data = [["city", "revenue"], ["HCM", "=SUMIFS(D:D,B:B,A2#)"], ["HN", ""], ["DN", ""], ["CT", ""]]
    data = [["=UNIQUE(B2:B500)", "=SUMIFS(D:D, B:B, A2#)"], ["HCM", "1 240 000"], ["HN", "860 000"], ["DN", "410 000"], ["CT", "95 000"]]
    b.append(sheet(24, 70, ["A", "B"], data, [160, 190], spill=(0, 0, 4, 0), fills={(4, 0): GREEN_SOFT, (4, 1): GREEN_SOFT}, rowh=30))
    b.append(text(520, 110, "New city in the data?", 12.5, INK, "middle", 700))
    b.append(text(520, 130, "UNIQUE adds a row,", 12, MUTED, "middle"))
    b.append(text(520, 148, "A2# grows with it,", 12, MUTED, "middle"))
    b.append(text(520, 166, "SUMIFS spills one more value.", 12, MUTED, "middle"))
    b.append(text(520, 220, "=SORTBY(A2#, B2#, -1)", 12, BRAND_DARK, "middle", 700, mono=True))
    b.append(text(520, 238, "→ biggest city first", 11.5, MUTED, "middle"))
    b.append(footnote("No copying formulas down and no gaps to fix when the data changes.", 266))
    return svg(W, 284, b, "A self-extending report with UNIQUE and spill references")


# ------------------------------------------------------------------ KPI reporting
def ratio_of_totals() -> str:
    b = title("Average of ratios ≠ ratio of totals")
    data = [["store", "orders", "visits", "conv."], ["A", "5", "10", "50%"], ["B", "90", "1000", "9%"]]
    b.append(sheet(24, 70, ["A", "B", "C", "D"], data, [70, 80, 80, 80], rowh=30))
    b.append(box(400, 72, 216, 56, "AVERAGE(D2:D3) = 29.5%", "two stores weigh the same ✗", "red", head_size=12.5))
    b.append(box(400, 142, 216, 56, "SUM(orders)/SUM(visits)", "95 / 1010 = 9.4% ✓", "green", head_size=12.5))
    b.append(footnote("Add up the numerator and the denominator first, then divide. The same goes for AOV, margins and averages per user.", 240))
    return svg(W, 270, b, "Ratio of totals vs average of ratios")


def thresholds() -> str:
    b = title("Status rules turn a number into an action")
    data = [["KPI", "actual", "target", "% of target", "status"], ["Revenue", "1.86B", "2.00B", "93%", "Watch"], ["New users", "5 400", "5 000", "108%", "On track"],
            ["Refund rate", "4.1%", "3.0%", "137%", "Off track"]]
    fills = {(1, 4): ACCENT_SOFT, (2, 4): GREEN_SOFT, (3, 4): RED_SOFT}
    b.append(sheet(24, 70, ["A", "B", "C", "D", "E"], data, [100, 80, 80, 100, 100], fills=fills, rowh=30))
    b.append(text(24, 246, '=IFS(D2>=1, "On track", D2>=0.9, "Watch", TRUE, "Off track")', 12, BRAND_DARK, weight=700, mono=True))
    b.append(text(24, 268, "Lower-is-better KPIs (refund rate, cost) need the comparison flipped.", 12, MUTED))
    b.append(footnote("Write the thresholds in cells, not inside the formula, so the business can change them.", 300))
    return svg(W, 318, b, "KPI status thresholds")


FIGURES = {
    "excel-essentials": [
        ("references", references, "## 3. ", "Relative and absolute references when copying", "Tham chiếu tương đối và tuyệt đối khi sao chép"),
        ("error-values", error_values, "## 6. ", "Common error values and their causes", "Các giá trị lỗi thường gặp và nguyên nhân"),
    ],
    "excel-conditional-logic": [
        ("nested-if-ladder", nested_if, "## 2. ", "Nested IF as a decision ladder", "IF lồng nhau như một bậc thang quyết định"),
        ("iferror-vs-ifna", iferror_ifna, "## 6. ", "IFERROR vs IFNA", "IFERROR và IFNA"),
    ],
    "excel-conditional-aggregation": [
        ("sumifs-anatomy", sumifs_anatomy, "## 1. ", "Anatomy of SUMIFS", "Cấu tạo của SUMIFS"),
        ("report-layout", report_layout, "## 3. ", "A cross-tab report from one formula", "Báo cáo dạng bảng chéo từ một công thức"),
    ],
    "excel-lookup-and-reference": [
        ("xlookup", xlookup, "## 2. ", "How XLOOKUP finds a value", "XLOOKUP tìm giá trị như thế nào"),
        ("approximate-tiers", tiers, "## 4. ", "Approximate match for tier tables", "Khớp gần đúng cho bảng bậc thang"),
    ],
    "excel-text-functions-data-cleaning": [
        ("text-cleaning", text_clean, "## 1. ", "Text cleaning functions before and after", "Các hàm làm sạch chuỗi: trước và sau"),
        ("delimiters", delimiters, "## 3. ", "Extracting parts with delimiters", "Trích các phần bằng dấu phân cách"),
    ],
    "excel-date-time-analysis": [
        ("date-serial", date_serial, "## 1. ", "Dates are serial numbers", "Ngày tháng là số"),
        ("month-steps", month_steps, "## 3. ", "Month ends and month steps", "Cuối tháng và bước nhảy tháng"),
    ],
    "excel-dynamic-arrays": [
        ("spill", spill, "## 1. ", "A dynamic array formula spilling", "Công thức mảng động tràn kết quả"),
        ("growing-report", growing_report, "## 4. ", "A report that extends itself", "Báo cáo tự mở rộng"),
    ],
    "excel-kpi-reporting-case-studies": [
        ("ratio-of-totals", ratio_of_totals, "## 2. ", "Ratio of totals vs average of ratios", "Tỷ lệ của tổng và trung bình các tỷ lệ"),
        ("status-thresholds", thresholds, "## 4. ", "KPI status thresholds", "Ngưỡng trạng thái KPI"),
    ],
}
