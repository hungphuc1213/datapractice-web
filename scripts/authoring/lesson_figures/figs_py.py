# scripts/authoring/lesson_figures/figs_py.py
"""Illustrations for the Python Beginner and Python Intermediate lessons."""

from __future__ import annotations

from kit import (ACCENT, ACCENT_SOFT, BRAND, BRAND_DARK, BRAND_SOFT, GREEN, GREEN_SOFT, INK, LINE, MUTED, RED, RED_SOFT, W,
                 arrow, box, code, compare, flow, footnote, label_arrow, line, path, rect, svg, text, title, tree)
from svg import table


def cells(x, y, values: list[str], w=46, h=36, tone_fill=None, mono=True, size=13) -> str:
    out = []
    for i, v in enumerate(values):
        f = (tone_fill or {}).get(i, "#f5f3f4")
        out.append(rect(x + i * (w + 4), y, w, h, fill=f, stroke="none", rx=6))
        out.append(text(x + i * (w + 4) + w / 2, y + h / 2 + 5, v, size, INK, "middle", 700, mono=mono))
    return "".join(out)


# ================================================================== Python Beginner
def variables() -> str:
    b = title("A variable is a name pointing at a value")
    items = [("price", "45000", "int"), ("name", "'Latte'", "str"), ("in_stock", "True", "bool"), ("rating", "4.7", "float")]
    for i, (n, v, tp) in enumerate(items):
        y = 70 + i * 46
        b.append(rect(60, y, 120, 34, fill=BRAND_SOFT, stroke="none", rx=8))
        b.append(text(120, y + 22, n, 13, BRAND_DARK, "middle", 700, mono=True))
        b.append(arrow(184, y + 17, 250, y + 17))
        b.append(rect(254, y, 140, 34, fill="#fff", stroke=LINE, rx=8))
        b.append(text(324, y + 22, v, 13, INK, "middle", 600, mono=True))
        b.append(text(410, y + 22, f"type → {tp}", 12, MUTED, mono=True))
    b.append(footnote("price = price * 1.1 does not change 45000: it makes a new value and moves the name to it.", 274))
    return svg(W, 292, b, "Variables as names for values")


def division() -> str:
    b = title("Three kinds of division: 17 / 5,  17 // 5,  17 % 5")
    for i, (op, res, note, tone) in enumerate([("17 / 5", "3.4", "true division → float", "brand"),
                                                ("17 // 5", "3", "floor division → whole groups", "accent"),
                                                ("17 % 5", "2", "remainder (modulo)", "green")]):
        x = 24 + i * 202
        b.append(box(x, 70, 190, 70, op + "  →  " + res, note, tone, head_size=15))
    for k in range(17):
        grp = k // 5
        x = 60 + k * 31
        f = [BRAND_SOFT, ACCENT_SOFT, GREEN_SOFT, RED_SOFT][grp]
        b.append(rect(x, 176, 26, 26, fill=f, stroke="none", rx=13))
    for g in range(3):
        b.append(text(60 + g * 155 + 75, 222, f"box {g + 1}", 11, MUTED, "middle"))
    b.append(text(60 + 15 * 31 + 25, 222, "left over: 2", 11, RED, "middle", 700))
    b.append(footnote("17 cups packed 5 per box: 3 full boxes (//) and 2 cups left (%). Use round(x, 2) only when you show the result.", 262))
    return svg(W, 280, b, "Division, floor division and remainder")


def slicing() -> str:
    b = title("Indexes start at 0; a slice [start:stop] stops BEFORE stop")
    s = "PawPantry"
    hi = {i: BRAND_SOFT for i in range(0, 3)}
    hi.update({i: ACCENT_SOFT for i in range(6, 9)})
    b.append(cells(90, 96, list(s), w=46, tone_fill=hi))
    for i in range(len(s)):
        b.append(text(90 + i * 50 + 23, 86, str(i), 11, MUTED, "middle", 700, mono=True))
        b.append(text(90 + i * 50 + 23, 152, str(i - len(s)), 11, MUTED, "middle", mono=True))
    b.append(text(70, 86, "index", 11, MUTED, "end"))
    b.append(text(70, 152, "negative", 11, MUTED, "end"))
    b.append(text(150, 190, "s[0:3] → 'Paw'", 13, BRAND_DARK, "middle", 700, mono=True))
    b.append(text(450, 190, "s[-3:] → 'try'", 13, "#8a5d06", "middle", 700, mono=True))
    b.append(text(W / 2, 222, "s[::-1] → 'yrtnaPwaP'      len(s) → 9      s[9] → IndexError", 12, INK, "middle", mono=True))
    b.append(footnote("Slices never raise errors when they run past the end; single indexes do.", 256))
    return svg(W, 274, b, "String indexes and slices")


def fstring() -> str:
    b = title("f-strings put values (and their format) inside text")
    b.append(text(W / 2, 84, 'f"{name}: {price:,.0f} VND ({share:.1%})"', 16, INK, "middle", 700, mono=True))
    for x, hd, bd, tone in [(170, "{name}", "the value as is", "brand"), (310, "{price:,.0f}", "thousands, 0 decimals", "accent"),
                            (466, "{share:.1%}", "× 100, 1 decimal, %", "green")]:
        b.append(box(x - 74, 112, 148, 50, hd, bd, tone, head_size=12.5))
    b.append(text(W / 2, 200, "→  Latte: 45,000 VND (12.5%)", 15, GREEN, "middle", 700, mono=True))
    b.append(footnote("Format only when you display. Keep numbers as numbers while you calculate.", 238))
    return svg(W, 256, b, "Anatomy of an f-string")


def if_elif() -> str:
    b = title("if / elif / else: Python checks top to bottom and stops at the first True")
    c, h = code(24, 64, 290, ["def shipping_fee(total):", "    if total >= 500000:", "        return 0", "    elif total >= 200000:",
                               "        return 15000", "    else:", "        return 30000"], hl={1, 3, 5}, size=12)
    b.append(c)
    for i, (cond, res, tone) in enumerate([("total ≥ 500k", "0", "green"), ("total ≥ 200k", "15 000", "accent"), ("otherwise", "30 000", "red")]):
        y = 72 + i * 52
        b.append(box(350, y, 140, 38, cond, "", "grey", head_size=12))
        b.append(arrow(492, y + 19, 530, y + 19))
        b.append(box(534, y + 2, 82, 34, res, "", tone, head_size=12.5))
    b.append(footnote("total = 600000 matches the first test, so the elif is never checked. Put the strictest condition first.", 64 + h + 30))
    return svg(W, 64 + h + 48, b, "if / elif / else flow")


def boundaries() -> str:
    b = title("Boundaries: >= includes the edge, > does not")
    x0, x1 = 60, 580

    def X(v):
        return x0 + (x1 - x0) * (v - 150) / 400

    b.append(line(x0, 120, x1, 120, stroke=MUTED, sw=1.5))
    for v in (200, 300, 400, 500):
        b.append(line(X(v), 114, X(v), 126, stroke=MUTED, sw=1.2))
        b.append(text(X(v), 144, f"{v}k", 11.5, MUTED, "middle", mono=True))
    b.append(rect(X(200), 100, X(500) - X(200), 10, fill=ACCENT_SOFT, stroke="none", rx=4))
    b.append(text((X(200) + X(500)) / 2, 94, "200k ≤ total < 500k  →  15 000", 12, "#8a5d06", "middle", 700, mono=True))
    from svg import circle
    b.append(circle(X(200), 105, 6, fill=ACCENT))
    b.append(circle(X(500), 105, 6, fill="#fff", stroke=ACCENT, sw=2))
    b.append(text(X(200), 178, "filled = included (>=)", 11.5, MUTED, "middle"))
    b.append(text(X(500), 178, "empty = excluded (<)", 11.5, MUTED, "middle"))
    b.append(footnote("Test the exact edge values (199999, 200000, 499999, 500000): most wrong answers are off by one at a boundary.", 220))
    return svg(W, 238, b, "Inclusive and exclusive boundaries")


def accumulator() -> str:
    b = title("The accumulator pattern: start empty, update once per item")
    c, _ = code(24, 64, 250, ["total = 0", "for x in [120, 80, 200]:", "    total = total + x", "print(total)  # 400"], hl={2})
    b.append(c)
    b.append(table(310, 66, ["step", "x", "total before", "total after"], [["start", "–", "–", "0"], ["1", "120", "0", "120"], ["2", "80", "120", "200"],
                                                                           ["3", "200", "200", "400"]], [56, 50, 96, 96], rowh=28, mono_cols=(1, 2, 3),
                   fills={(3, 3): GREEN_SOFT}))
    b.append(footnote("The same shape counts (+1), finds a max (keep the bigger one) or builds a list (.append). Initialise BEFORE the loop.", 230))
    return svg(W, 250, b, "Tracing an accumulator loop")


def while_loop() -> str:
    b = title("while repeats as long as the condition is True")
    b.append(box(40, 76, 170, 50, "saved = 0, months = 0", "", "grey", head_size=12))
    b.append(arrow(212, 101, 250, 101))
    b.append(box(254, 76, 150, 50, "saved < goal ?", "", "accent", head_size=13))
    b.append(arrow(406, 101, 450, 101))
    b.append(text(428, 93, "False", 11, RED, "middle", 700))
    b.append(box(454, 76, 150, 50, "return months", "", "green", head_size=12.5))
    b.append(arrow(329, 128, 329, 160))
    b.append(text(340, 148, "True", 11, GREEN, "start", 700))
    b.append(box(244, 162, 170, 56, "saved += monthly", "months += 1", "brand", head_size=12.5))
    b.append(path("M244,190 C190,190 190,101 250,101", stroke=MUTED, sw=1.5))
    b.append(footnote("Something in the body must move the condition towards False, or the loop never ends.", 254))
    return svg(W, 272, b, "A while loop as a flowchart")


def list_index() -> str:
    b = title("A list is an ordered row of values")
    vals = ["120", "80", "200", "95", "310"]
    b.append(cells(120, 92, vals, w=70, tone_fill={2: ACCENT_SOFT}))
    for i in range(5):
        b.append(text(120 + i * 74 + 35, 82, str(i), 11, MUTED, "middle", 700, mono=True))
    b.append(text(100, 115, "sales", 13, BRAND_DARK, "end", 700, mono=True))
    rows = [("sales[2]", "200"), ("sales[-1]", "310"), ("sales[1:3]", "[80, 200]"), ("len(sales)", "5"), ("sales.append(50)", "adds at the end")]
    for i, (e, r) in enumerate(rows):
        y = 160 + i * 22
        b.append(text(150, y, e, 12.5, BRAND_DARK, weight=700, mono=True))
        b.append(text(330, y, "→ " + r, 12.5, INK, mono=True))
    b.append(footnote("Methods like .append() and .sort() change the list in place and return None.", 288))
    return svg(W, 306, b, "List indexes and common operations")


def alias_copy() -> str:
    b = title("b = a makes a second name, not a second list")
    b.append(text(150, 76, "b = a", 13, RED, "middle", 700, mono=True))
    b.append(rect(60, 140, 180, 36, fill=RED_SOFT, stroke="none", rx=8))
    b.append(text(150, 163, "[1, 2, 3, 99]", 13, INK, "middle", 600, mono=True))
    for n, x in (("a", 100), ("b", 200)):
        b.append(text(x, 104, n, 13, BRAND_DARK, "middle", 700, mono=True))
        b.append(arrow(x, 110, x - (x - 150) * 0.4, 136))
    b.append(text(150, 204, "b.append(99) also changes a", 12, MUTED, "middle"))
    b.append(text(470, 76, "b = a.copy()", 13, GREEN, "middle", 700, mono=True))
    b.append(rect(360, 140, 100, 36, fill=GREEN_SOFT, stroke="none", rx=8))
    b.append(text(410, 163, "[1, 2, 3]", 12.5, INK, "middle", 600, mono=True))
    b.append(rect(480, 140, 120, 36, fill=GREEN_SOFT, stroke="none", rx=8))
    b.append(text(540, 163, "[1, 2, 3, 99]", 12.5, INK, "middle", 600, mono=True))
    b.append(text(410, 104, "a", 13, BRAND_DARK, "middle", 700, mono=True))
    b.append(arrow(410, 110, 410, 136))
    b.append(text(540, 104, "b", 13, BRAND_DARK, "middle", 700, mono=True))
    b.append(arrow(540, 110, 540, 136))
    b.append(text(480, 204, "two lists: a stays [1, 2, 3]", 12, MUTED, "middle"))
    b.append(footnote("Functions that receive a list get the same object: copy it (list(x), x[:]) before changing it.", 246))
    return svg(W, 264, b, "Aliasing vs copying a list")


def dict_pairs() -> str:
    b = title("A dict maps keys to values: look up by name, not by position")
    pairs = [("'latte'", "45000"), ("'mocha'", "55000"), ("'tea'", "30000")]
    for i, (k, v) in enumerate(pairs):
        y = 72 + i * 44
        b.append(rect(80, y, 130, 34, fill=BRAND_SOFT, stroke="none", rx=8))
        b.append(text(145, y + 22, k, 13, BRAND_DARK, "middle", 700, mono=True))
        b.append(arrow(214, y + 17, 262, y + 17))
        b.append(rect(266, y, 110, 34, fill="#fff", stroke=LINE, rx=8))
        b.append(text(321, y + 22, v, 13, INK, "middle", 600, mono=True))
    for i, (e, r) in enumerate([("prices['mocha']", "55000"), ("prices.get('cake', 0)", "0  (no KeyError)"), ("prices['cake'] = 62000", "add / update"),
                                 ("'tea' in prices", "True")]):
        y = 82 + i * 36
        b.append(text(400, y, e, 12, BRAND_DARK, weight=700, mono=True))
        b.append(text(400, y + 15, "→ " + r, 11, MUTED, mono=True))
    b.append(footnote("Keys are unique: assigning to an existing key replaces its value.", 236))
    return svg(W, 254, b, "Dictionary keys and values")


def counting() -> str:
    b = title("Counting with a dict: one pass, +1 per item")
    items = ["HN", "HCM", "HN", "DN", "HCM", "HN"]
    b.append(cells(24, 88, items, w=52, tone_fill={i: {"HN": BRAND_SOFT, "HCM": ACCENT_SOFT, "DN": GREEN_SOFT}[v] for i, v in enumerate(items)}, size=12))
    b.append(arrow(370, 106, 410, 106))
    b.append(table(420, 70, ["key", "count"], [["'HN'", "3"], ["'HCM'", "2"], ["'DN'", "1"]], [90, 70], rowh=28, mono_cols=(0, 1)))
    c, _ = code(24, 150, 340, ["counts = {}", "for city in cities:", "    counts[city] = counts.get(city, 0) + 1"], hl={2}, size=12)
    b.append(c)
    b.append(footnote("Grouping is the same idea with lists: groups.setdefault(key, []).append(item).", 252))
    return svg(W, 270, b, "Counting items with a dictionary")


def fn_anatomy() -> str:
    b = title("Anatomy of a function")
    c, h = code(24, 66, 360, ["def net_price(price, discount=0.0):", '    """Price after discount, rounded."""', "    net = price * (1 - discount)",
                               "    return round(net)", "", "net_price(50000, 0.1)   # → 45000"], hl={0, 3}, size=12.5, lh=22)
    b.append(c)
    notes = [(84, "name + parameters", "brand"), (106, "docstring: what it does", "grey"), (128, "body uses the parameters", "grey"),
             (150, "return sends the result back", "green"), (194, "call with arguments", "accent")]
    for y, s, tone in notes:
        b.append(line(388, y, 410, y, stroke=MUTED, sw=1))
        b.append(box(414, y - 10, 202, 20, s, "", tone, head_size=11, rx=5))
    b.append(footnote("discount=0.0 is a default: net_price(50000) works too. Graders call your function, so return, don't print.", 66 + h + 28))
    return svg(W, 66 + h + 46, b, "The parts of a Python function")


def return_print() -> str:
    b = title("return gives a value back; print only shows text")
    b.append(compare(("print(total)", ["Shows 400 on the screen", "The function returns None", "result = f(...) → result is None",
                                        "The grader sees nothing to compare"]),
                     ("return total", ["Nothing is shown", "The caller receives 400", "result = f(...) → result is 400",
                                       "Can be reused: f(a) + f(b)"]), 66))
    b.append(footnote("Use print while debugging, then make the function return the answer.", 250))
    return svg(W, 268, b, "return vs print")


def case_method() -> str:
    b = title("A method for any data question")
    b.append(flow([("1. Read", "rows, fields,\nedge cases"), ("2. Clean", "trim, types,\nbad values"), ("3. Compute", "filter, group,\naggregate"),
                   ("4. Check", "by hand on\n3–5 rows"), ("5. Return", "the exact\nshape asked")], 72, 90, ["grey", "accent", "brand", "green", "green"]))
    b.append(footnote("Most wrong answers come from step 1 (misread the question) or step 2 (one dirty value), not from the loop.", 198))
    return svg(W, 216, b, "Five steps to solve a case question")


def denominator() -> str:
    b = title("A rate is only as right as its denominator")
    b.append(table(24, 66, ["order", "status"], [["#1", "delivered"], ["#2", "cancelled"], ["#3", "delivered"], ["#4", "returned"], ["#5", "pending"]],
                   [70, 110], rowh=26, fills={(1, 1): RED_SOFT, (3, 1): ACCENT_SOFT, (4, 1): "#f5f3f4"}))
    b.append(box(240, 70, 376, 52, "cancel rate = 1 / 5 = 20%", "all orders placed", "brand", head_size=13))
    b.append(box(240, 132, 376, 52, "return rate = 1 / 2 = 50%", "only delivered orders can be returned", "accent", head_size=13))
    b.append(text(240, 210, "pending orders: leave them out of finished-order rates.", 12, MUTED))
    b.append(footnote("Say the denominator in words before you code it: 'returned out of delivered'.", 248))
    return svg(W, 266, b, "Choosing the denominator of a rate")


# ================================================================== Python Intermediate
def comprehension() -> str:
    b = title("A list comprehension is a loop written as one expression")
    c1, _ = code(150, 62, 340, ["result = []", "for p in prices:", "    if p > 50000:", "        result.append(p * 1.1)"], size=12)
    b.append(c1)
    b.append(text(W / 2, 180, "=", 20, MUTED, "middle", 700))
    b.append(text(W / 2, 210, "[ p * 1.1   for p in prices   if p > 50000 ]", 14, INK, "middle", 700, mono=True))
    b.append(box(142, 224, 100, 28, "expression", "", "green", head_size=11.5, rx=6))
    b.append(box(276, 224, 110, 28, "loop (for)", "", "brand", head_size=11.5, rx=6))
    b.append(box(412, 224, 110, 28, "filter (if)", "", "accent", head_size=11.5, rx=6))
    b.append(footnote("Dict / set versions: {k: v for k, v in pairs}  and  {x for x in items}. Keep it to one idea per line.", 284))
    return svg(W, 302, b, "Loop vs list comprehension")


def zip_fig() -> str:
    b = title("zip walks two lists in step")
    b.append(cells(80, 76, ["'Latte'", "'Mocha'", "'Tea'"], w=110, size=12))
    b.append(cells(80, 152, ["45000", "55000", "30000"], w=110, size=12))
    for i in range(3):
        x = 80 + i * 114 + 55
        b.append(line(x, 114, x, 150, stroke=BRAND, sw=1.6))
    b.append(text(60, 99, "names", 12, MUTED, "end", mono=True))
    b.append(text(60, 175, "prices", 12, MUTED, "end", mono=True))
    b.append(text(W / 2, 222, "dict(zip(names, prices)) → {'Latte': 45000, 'Mocha': 55000, 'Tea': 30000}", 12, BRAND_DARK, "middle", 700, mono=True))
    b.append(footnote("zip stops at the shorter list. Need the position too? for i, (n, p) in enumerate(zip(names, prices)).", 256))
    return svg(W, 274, b, "Pairing two lists with zip")


def mutable_default() -> str:
    b = title("The mutable default trap: the default list is created once")
    c, _ = code(24, 66, 300, ["def add(item, bag=[]):", "    bag.append(item)", "    return bag", "", "add('a')  # ['a']", "add('b')  # ['a', 'b'] ✗"],
                hl={0, 5}, size=12)
    b.append(c)
    c2, _ = code(340, 66, 276, ["def add(item, bag=None):", "    if bag is None:", "        bag = []", "    bag.append(item)", "    return bag"], hl={0, 1, 2},
                 size=12, head="fix")
    b.append(c2)
    b.append(footnote("Defaults are evaluated when def runs, not at each call. Use None for lists, dicts and sets.", 230))
    return svg(W, 248, b, "Mutable default argument trap and its fix")


def closure() -> str:
    b = title("A closure: a function that remembers values from where it was made")
    c, _ = code(24, 66, 320, ["def make_discount(pct):", "    def apply(price):", "        return price * (1 - pct)", "    return apply", "",
                               "ten = make_discount(0.10)", "ten(50000)   # 45000"], hl={2, 5}, size=12)
    b.append(c)
    b.append(box(380, 80, 236, 56, "make_discount(0.10)", "returns a new function", "brand"))
    b.append(arrow(498, 138, 498, 160))
    b.append(box(380, 164, 236, 56, "apply  +  pct = 0.10", "remembered (closed over)", "green"))
    b.append(footnote("Handy to build families of similar functions (one per discount, tax rate, threshold) without classes.", 252))
    return svg(W, 270, b, "How a closure keeps its outer variables")


def try_except() -> str:
    b = title("try / except / else / finally")
    steps = [("try:", "risky code\n(int(text))", "brand"), ("except ValueError:", "only this error\nhandled", "red"), ("else:", "runs if NO error", "green"),
             ("finally:", "always runs\n(cleanup)", "grey")]
    b.append(box(24, 76, 150, 70, *steps[0]))
    b.append(box(246, 70, 180, 54, *steps[1]))
    b.append(box(246, 134, 180, 54, *steps[2]))
    b.append(box(498, 102, 118, 70, *steps[3]))
    b.append(label_arrow(176, 100, 244, 94, "error", "red"))
    b.append(label_arrow(176, 124, 244, 160, "no error", "green", above=False))
    b.append(arrow(428, 98, 496, 128))
    b.append(arrow(428, 160, 496, 146))
    b.append(footnote("Catch the specific exception you expect. A bare except also hides typos and real bugs.", 230))
    return svg(W, 248, b, "Control flow of try / except / else / finally")


def validate_rows() -> str:
    b = title("Validating rows: keep the good ones, report the bad ones")
    rows = [["1", "45000", "ok"], ["2", "abc", "ValueError"], ["3", "-5", "negative"], ["4", "55000", "ok"]]
    b.append(table(24, 66, ["row", "price", "check"], rows, [50, 90, 110], rowh=28, mono_cols=(1,),
                   fills={(0, 2): GREEN_SOFT, (1, 2): RED_SOFT, (2, 2): RED_SOFT, (3, 2): GREEN_SOFT}))
    b.append(arrow(282, 110, 330, 92))
    b.append(arrow(282, 130, 330, 166))
    b.append(box(334, 70, 282, 44, "clean = [45000, 55000]", "", "green", head_size=12.5))
    b.append(box(334, 142, 282, 58, "errors = [(2, 'not a number'),", "(3, 'negative')]", "red", head_size=12, body_size=12))
    b.append(footnote("One bad row should not stop the whole file: catch per row, record why, continue.", 238))
    return svg(W, 256, b, "Splitting valid and invalid rows")


def datetime_fig() -> str:
    b = title("Text → datetime → text")
    b.append(box(24, 80, 156, 56, "'03/12/2026 14:05'", "text from a file", "red", head_size=12))
    b.append(box(250, 80, 140, 56, "datetime(2026,", "12, 3, 14, 5)", "brand", head_size=12, body_size=12))
    b.append(box(460, 80, 156, 56, "'2026-12'", "month label", "green", head_size=12.5))
    b.append(label_arrow(184, 108, 246, 108, "strptime", "brand"))
    b.append(label_arrow(394, 108, 456, 108, "strftime", "green"))
    b.append(text(W / 2, 176, "datetime.strptime(s, '%d/%m/%Y %H:%M')        d.strftime('%Y-%m')", 12, BRAND_DARK, "middle", 700, mono=True))
    b.append(text(W / 2, 204, "%d day · %m month · %Y 4-digit year · %H hour · %M minute (capital M!)", 12, MUTED, "middle"))
    b.append(footnote("Compare and subtract datetimes, never the strings: '10/01' < '9/30' is True as text.", 238))
    return svg(W, 256, b, "Parsing and formatting dates")


def regex_fig() -> str:
    b = title("Reading a regular expression piece by piece")
    b.append(text(W / 2, 84, r"^ORD-(\d{4})-([A-Z]{2,3})$", 18, INK, "middle", 700, mono=True))
    parts = [("^ … $", "whole string", "grey"), (r"ORD-", "literal text", "brand"), (r"(\d{4})", "group 1: 4 digits", "accent"),
             (r"([A-Z]{2,3})", "group 2: 2–3 capitals", "green")]
    for i, (hd, bd, tone) in enumerate(parts):
        b.append(box(24 + i * 151, 110, 141, 52, hd, bd, tone, head_size=12.5))
    b.append(text(W / 2, 200, "re.fullmatch(p, 'ORD-2026-HCM').groups() → ('2026', 'HCM')", 12.5, BRAND_DARK, "middle", 700, mono=True))
    b.append(footnote("Write patterns as raw strings r'...' so \\d stays a digit class. Test with a few good AND bad examples.", 236))
    return svg(W, 254, b, "Parts of a regular expression")


def counter_fig() -> str:
    b = title("Counter and defaultdict save the 'if key not in dict' dance")
    c1, _ = code(24, 66, 290, ["from collections import Counter", "Counter(cities).most_common(2)", "# [('HN', 3), ('HCM', 2)]"], hl={1}, size=11.5)
    b.append(c1)
    c2, _ = code(330, 66, 286, ["from collections import defaultdict", "by_city = defaultdict(list)", "for o in orders:",
                                 "    by_city[o['city']].append(o)"], hl={1, 3}, size=11.5)
    b.append(c2)
    b.append(footnote("Counter for counts, defaultdict(list) for groups, defaultdict(float) for sums.", 196))
    return svg(W, 214, b, "Counter and defaultdict")


def heap_fig() -> str:
    b = title("Top N without sorting everything: heapq.nlargest")
    vals = [120, 980, 45, 760, 300, 650, 15, 410]
    b.append(cells(24, 80, [str(v) for v in vals], w=64, tone_fill={1: GREEN_SOFT, 3: GREEN_SOFT, 5: GREEN_SOFT}, size=12))
    b.append(text(W / 2, 156, "heapq.nlargest(3, sales) → [980, 760, 650]", 13.5, BRAND_DARK, "middle", 700, mono=True))
    b.append(text(W / 2, 182, "heapq.nlargest(3, rows, key=lambda r: r['revenue'])", 12.5, INK, "middle", mono=True))
    b.append(footnote("sorted(...)[:3] is fine for small lists; nlargest keeps only N items in memory while it scans.", 220))
    return svg(W, 238, b, "Picking the top N values")


def flatten_json() -> str:
    b = title("Flattening nested JSON into columns")
    c, _ = code(24, 66, 260, ["{", '  "id": 7,', '  "customer": {', '    "name": "An",', '    "city": "HN"', "  },", '  "total": 120000', "}"], size=11.5, lh=17)
    b.append(c)
    b.append(arrow(290, 136, 316, 136))
    b.append(table(322, 112, ["id", "customer.name", "customer.city", "total"], [["7", "An", "HN", "120000"]], [32, 100, 96, 66], rowh=28, size=11,
                   mono_cols=(0, 3)))
    b.append(text(322, 196, "row['customer']['city']", 11.5, BRAND_DARK, mono=True, weight=700))
    b.append(footnote("Join parent and child keys with a dot; use .get(...) for fields that may be missing.", 236))
    return svg(W, 254, b, "Turning nested JSON into a flat row")


def explode() -> str:
    b = title("Exploding a list field: one row per item")
    b.append(table(24, 76, ["order", "items"], [["#1", "['latte', 'cake']"], ["#2", "['tea']"]], [60, 150], rowh=30, mono_cols=(1,)))
    b.append(arrow(250, 106, 296, 106))
    b.append(table(306, 62, ["order", "item"], [["#1", "latte"], ["#1", "cake"], ["#2", "tea"]], [70, 90], rowh=30, mono_cols=(1,),
                   fills={(0, None): BRAND_SOFT, (1, None): BRAND_SOFT}))
    b.append(text(24, 200, "[{'order': o['id'], 'item': it} for o in orders for it in o['items']]", 11.5, BRAND_DARK, mono=True))
    b.append(footnote("After exploding, counts are per item, not per order: count distinct orders when you need orders.", 236))
    return svg(W, 254, b, "Exploding list values into rows")


def class_objects() -> str:
    b = title("A class is a blueprint; objects are the things built from it")
    c, _ = code(24, 66, 300, ["class Wallet:", "    def __init__(self, owner):", "        self.owner = owner", "        self.balance = 0",
                               "    def top_up(self, amount):", "        if amount <= 0:", "            raise ValueError", "        self.balance += amount"],
                hl={0}, size=11.5, lh=18)
    b.append(c)
    for i, (o, bal) in enumerate([("Wallet('An')", "balance 150 000"), ("Wallet('Binh')", "balance 0")]):
        y = 80 + i * 80
        b.append(box(400, y, 216, 58, o, bal, "brand" if i == 0 else "accent"))
        b.append(arrow(326, 120, 398, y + 29))
    b.append(footnote("Each object has its own attributes; methods keep the rules (no negative top-ups) in one place.", 254))
    return svg(W, 272, b, "A class and two objects")


def inheritance() -> str:
    b = title("Inheritance: a subclass reuses and extends its parent")
    b.append(box(220, 66, 200, 54, "Account", "balance, deposit()", "brand"))
    for i, (hd, bd) in enumerate([("SavingsAccount", "+ add_interest()"), ("CreditAccount", "+ limit, overrides withdraw()")]):
        x = 60 + i * 300
        b.append(box(x, 170, 220, 54, hd, bd, "accent"))
        b.append(arrow(x + 110, 168, 320, 122))
    b.append(footnote("Use super().__init__(...) to run the parent's setup. Prefer a small hierarchy; most data code needs none.", 260))
    return svg(W, 278, b, "Inheritance between classes")


def vectorize() -> str:
    b = title("Vectorization: one operation on the whole array")
    b.append(compare(("Python loop", ["for i in range(n):", "    out[i] = qty[i] * price[i]", "one element at a time", "slow for 1M rows"]),
                     ("NumPy", ["out = qty * price", "", "element-wise, in C", "often 50–100× faster"]), 66, marks=("", ""), size=12))
    b.append(footnote("Arrays must have compatible shapes; a single number is broadcast to every element (price * 1.1).", 236))
    return svg(W, 266, b, "Loop vs vectorized NumPy")


def axes_fig() -> str:
    b = title("axis=0 goes down the rows, axis=1 goes across the columns")
    data = [["10", "20", "30"], ["40", "50", "60"]]
    for i, r in enumerate(data):
        b.append(cells(200, 90 + i * 42, r, w=60, size=13))
    b.append(arrow(185, 84, 185, 172, stroke=BRAND))
    b.append(text(178, 132, "axis=0", 12, BRAND_DARK, "end", 700, mono=True))
    b.append(arrow(200, 186, 384, 186, stroke=ACCENT))
    b.append(text(292, 204, "axis=1", 12, "#8a5d06", "middle", 700, mono=True))
    b.append(text(420, 104, "a.sum(axis=0) → [50, 70, 90]", 12.5, BRAND_DARK, weight=700, mono=True))
    b.append(text(420, 128, "one value per column", 11.5, MUTED))
    b.append(text(420, 160, "a.sum(axis=1) → [60, 150]", 12.5, "#8a5d06", weight=700, mono=True))
    b.append(text(420, 184, "one value per row", 11.5, MUTED))
    b.append(footnote("The axis you name is the one that disappears in the result.", 242))
    return svg(W, 260, b, "NumPy axis 0 vs axis 1")


FIGURES = {
    "pyb-basics": [
        ("variables", variables, "## 1. ", "Variables are names pointing at values", "Biến là tên trỏ tới giá trị"),
        ("division", division, "## 3. ", "Division, floor division and remainder", "Phép chia, chia lấy nguyên và chia lấy dư"),
    ],
    "pyb-strings": [
        ("index-slice", slicing, "## 1. ", "String indexes and slices", "Chỉ số và cắt chuỗi"),
        ("f-string", fstring, "## 3. ", "Anatomy of an f-string", "Cấu tạo của một f-string"),
    ],
    "pyb-conditions": [
        ("if-elif-else", if_elif, "## 2. ", "if / elif / else checks top to bottom", "if / elif / else kiểm tra từ trên xuống"),
        ("boundaries", boundaries, "## 3. ", "Inclusive and exclusive boundaries", "Biên bao gồm và không bao gồm"),
    ],
    "pyb-loops": [
        ("accumulator", accumulator, "## 2. ", "Tracing an accumulator loop", "Lần theo vòng lặp tích lũy"),
        ("while-loop", while_loop, "## 4. ", "A while loop as a flowchart", "Vòng lặp while dưới dạng lưu đồ"),
    ],
    "pyb-lists": [
        ("list-index", list_index, "## 1. ", "List indexes and common operations", "Chỉ số list và các thao tác thường dùng"),
        ("alias-copy", alias_copy, "## 5. ", "Aliasing vs copying a list", "Bí danh và bản sao của list"),
    ],
    "pyb-dicts": [
        ("dict-pairs", dict_pairs, "## 1. ", "Dictionary keys and values", "Khóa và giá trị của dictionary"),
        ("counting", counting, "## 3. ", "Counting items with a dictionary", "Đếm phần tử bằng dictionary"),
    ],
    "pyb-functions": [
        ("function-anatomy", fn_anatomy, "## 1. ", "The parts of a function", "Các phần của một hàm"),
        ("return-vs-print", return_print, "## 2. ", "return vs print", "return và print"),
    ],
    "pyb-case-orders": [
        ("case-method", case_method, "## 2. ", "Five steps to solve a case question", "Năm bước giải một câu hỏi case"),
        ("denominator", denominator, "## 6. ", "Choosing the denominator of a rate", "Chọn mẫu số cho một tỷ lệ"),
    ],
    "pyi-comprehensions": [
        ("comprehension", comprehension, "## 1. ", "Loop vs list comprehension", "Vòng lặp và list comprehension"),
        ("zip", zip_fig, "## 3. ", "Pairing two lists with zip", "Ghép hai list bằng zip"),
    ],
    "pyi-functions": [
        ("mutable-default", mutable_default, "## 2. ", "The mutable default trap and its fix", "Bẫy giá trị mặc định khả biến và cách sửa"),
        ("closure", closure, "## 4. ", "How a closure keeps outer variables", "Closure giữ biến bên ngoài như thế nào"),
    ],
    "pyi-errors": [
        ("try-except-flow", try_except, "## 1. ", "Control flow of try / except / else / finally", "Luồng chạy của try / except / else / finally"),
        ("validate-rows", validate_rows, "## 6. ", "Splitting valid and invalid rows", "Tách dòng hợp lệ và không hợp lệ"),
    ],
    "pyi-datetime-regex": [
        ("text-datetime-text", datetime_fig, "## 1. ", "Parsing and formatting dates", "Đọc và định dạng ngày tháng"),
        ("regex-parts", regex_fig, "## 5. ", "Parts of a regular expression", "Các phần của một biểu thức chính quy"),
    ],
    "pyi-collections": [
        ("counter-defaultdict", counter_fig, "## 1. ", "Counter and defaultdict", "Counter và defaultdict"),
        ("heapq-top-n", heap_fig, "## 3. ", "Picking the top N values", "Lấy N giá trị lớn nhất"),
    ],
    "pyi-files": [
        ("flatten-json", flatten_json, "## 4. ", "Turning nested JSON into a flat row", "Làm phẳng JSON lồng nhau"),
        ("explode-lists", explode, "## 5. ", "Exploding list values into rows", "Tách list thành nhiều dòng"),
    ],
    "pyi-oop": [
        ("class-objects", class_objects, "## 1. ", "A class and its objects", "Class và các đối tượng"),
        ("inheritance", inheritance, "## 5. ", "Inheritance between classes", "Kế thừa giữa các class"),
    ],
    "pyi-numpy-pipeline": [
        ("vectorization", vectorize, "## 2. ", "Loop vs vectorized NumPy", "Vòng lặp và NumPy vector hóa"),
        ("axes", axes_fig, "## 5. ", "NumPy axis 0 vs axis 1", "Trục 0 và trục 1 trong NumPy"),
    ],
}
