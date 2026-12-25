# scripts/authoring/lesson_figures/kit.py
"""Reusable diagram blocks on top of svg.py (flows, comparisons, matrices, trees, charts, code cards, git graphs).

Every block returns SVG fragments; a figure function assembles them into svg(640, h, ...). Text is wrapped with a
rough width estimate (sans 0.55 em, mono 0.62 em per character), good enough for these short labels.
"""

from __future__ import annotations

from svg import (ACCENT, ACCENT_SOFT, BRAND, BRAND_50, BRAND_DARK, BRAND_SOFT, GREEN, GREEN_SOFT, GRID, INK, LINE,
                 MUTED, RED, RED_SOFT, arrow, circle, line, path, pill, rect, svg, text, tr)

W = 640
TONES = {
    "brand": (BRAND_SOFT, BRAND_DARK, BRAND),
    "accent": (ACCENT_SOFT, "#8a5d06", ACCENT),
    "green": (GREEN_SOFT, "#1d6b42", GREEN),
    "red": (RED_SOFT, "#8f2f25", RED),
    "grey": ("#f5f3f4", INK, MUTED),
    "white": ("#ffffff", INK, LINE),
}


def wrap(s: str, width_px: float, size: float = 12, mono: bool = False) -> list[str]:
    per = size * (0.62 if mono else 0.51)
    maxc = max(4, int(width_px / per))
    out: list[str] = []
    for para in tr(s).split("\n"):
        cur = ""
        for w in para.split(" "):
            if cur and len(cur) + 1 + len(w) > maxc:
                out.append(cur)
                cur = w
            else:
                cur = f"{cur} {w}" if cur else w
        out.append(cur)
    return out


def mtext(x, y, s, width, size=12, fill=INK, anchor="middle", weight=400, mono=False, lh=None) -> tuple[str, float]:
    """Multi-line text; returns (svg, height used)."""
    lh = lh or size * 1.35
    lines = wrap(s, width, size, mono)
    return "".join(text(x, y + i * lh, ln, size, fill, anchor, weight, mono) for i, ln in enumerate(lines)), lh * len(lines)


def title(s: str, sub: str | None = None) -> list[str]:
    b = [text(24, 34, s, 15, weight=700)]
    if sub:
        b.append(text(24, 54, sub, 12, MUTED))
    return b


def footnote(s: str, y: float) -> str:
    return mtext(W / 2, y, s, W - 60, 12, MUTED)[0]


def box(x, y, w, h, head: str, body: str = "", tone="brand", mono_body=False, head_size=13, body_size=11.5, rx=10) -> str:
    fill, ink, stroke = TONES[tone]
    out = [rect(x, y, w, h, fill=fill, stroke=stroke if tone in ("white", "grey") else "none", rx=rx)]
    lines_h = mtext(0, 0, head, w - 16, head_size)[1]
    body_h = mtext(0, 0, body, w - 16, body_size, mono=mono_body)[1] if body else 0
    top = y + (h - lines_h - body_h - (4 if body else 0)) / 2 + head_size * 0.95
    out.append(mtext(x + w / 2, top, head, w - 16, head_size, ink, weight=700)[0])
    if body:
        out.append(mtext(x + w / 2, top + lines_h + 4, body, w - 16, body_size, MUTED if tone != "white" else MUTED, mono=mono_body)[0])
    return "".join(out)


def flow(steps: list[tuple[str, str]], y: float, h: float = 74, tones: list[str] | None = None, x0=24, x1=W - 24, gap=26) -> str:
    """Horizontal chain of boxes joined by arrows. steps = [(head, body), ...]."""
    n = len(steps)
    w = (x1 - x0 - gap * (n - 1)) / n
    out = []
    for i, (hd, bd) in enumerate(steps):
        x = x0 + i * (w + gap)
        out.append(box(x, y, w, h, hd, bd, (tones or ["brand"] * n)[i]))
        if i < n - 1:
            out.append(arrow(x + w + 3, y + h / 2, x + w + gap - 3, y + h / 2))
    return "".join(out)


def cycle(steps: list[str], cx: float, cy: float, r: float, tone="brand", size=12) -> str:
    import math

    n = len(steps)
    out = [circle(cx, cy, r, fill="none", stroke=LINE, sw=2)]
    fill, ink, stroke = TONES[tone]
    for i, s in enumerate(steps):
        a = -math.pi / 2 + 2 * math.pi * i / n
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        out.append(circle(x, y, 13, fill=stroke))
        out.append(text(x, y + 4.5, str(i + 1), 12, "#fff", "middle", 700))
        lx = x + (22 if math.cos(a) > 0.2 else -22 if math.cos(a) < -0.2 else 0)
        ly = y + (26 if math.sin(a) > 0.6 else -20 if math.sin(a) < -0.6 else 4)
        anchor = "start" if math.cos(a) > 0.2 else "end" if math.cos(a) < -0.2 else "middle"
        out.append(text(lx, ly, s, size, ink, anchor, 600))
    return "".join(out)


def compare(left: tuple[str, list[str]], right: tuple[str, list[str]], y: float, tones=("red", "green"), marks=("✗", "✓"), h=None, size=12) -> str:
    """Two columns side by side (bad vs good, A vs B)."""
    out = []
    colw = (W - 48 - 20) / 2

    def col_h(items):
        return sum(max(26, mtext(0, 0, it, colw - 46, size)[1] + 8) for it in items)

    hh = h or 44 + max(col_h(left[1]), col_h(right[1]))
    for k, (hd, items) in enumerate((left, right)):
        x = 24 + k * (colw + 20)
        fill, ink, stroke = TONES[tones[k]]
        out.append(rect(x, y, colw, hh, fill="#fff", stroke=stroke, rx=10))
        out.append(rect(x, y, colw, 34, fill=fill, stroke="none", rx=10))
        out.append(rect(x, y + 20, colw, 14, fill=fill, stroke="none", rx=0))
        out.append(text(x + 14, y + 22, hd, 13, ink, weight=700))
        yy = y + 56
        for it in items:
            mark = marks[k]
            if mark:
                out.append(text(x + 16, yy, mark, 12, stroke, weight=700))
            t, used = mtext(x + (32 if mark else 16), yy, it, colw - 46, size, INK, "start")
            out.append(t)
            yy += max(26, used + 8)
    return "".join(out)


def matrix(x, y, w, h, xlabel: str, ylabel: str, quads: list[tuple[str, str, str]]) -> str:
    """2x2 matrix; quads in order top-left, top-right, bottom-left, bottom-right: (head, body, tone)."""
    out = []
    cw, ch = w / 2, h / 2
    for i, (hd, bd, tone) in enumerate(quads):
        qx = x + (i % 2) * cw
        qy = y + (i // 2) * ch
        out.append(box(qx + 3, qy + 3, cw - 6, ch - 6, hd, bd, tone))
    out.append(arrow(x - 12, y + h, x - 12, y - 6))
    out.append(arrow(x, y + h + 12, x + w + 6, y + h + 12))
    out.append(text(x + w / 2, y + h + 30, xlabel, 12, MUTED, "middle", 600))
    out.append(f'<g transform="translate({x - 22:.1f},{y + h / 2:.1f}) rotate(-90)">{text(0, 0, ylabel, 12, MUTED, "middle", 600)}</g>')
    return "".join(out)


def tree(root: str, children: list[tuple[str, list[str]]], y: float, root_tone="brand", child_tone="accent", leaf_tone="grey",
         height=None) -> str:
    """Left-to-right tree: root -> children -> leaves."""
    out = []
    leaves_total = sum(max(1, len(c[1])) for c in children)
    hh = height or max(60, leaves_total * 34)
    rx, rw = 24, 132
    cx, cw = 196, 160
    lx, lw = 392, 224
    rh = 56
    out.append(box(rx, y + hh / 2 - rh / 2, rw, rh, root, "", root_tone))
    cur = y
    for head, leaves in children:
        n = max(1, len(leaves))
        span = n * 34
        cyc = cur + span / 2
        out.append(path(f"M{rx + rw},{y + hh / 2:.1f} C{rx + rw + 30},{y + hh / 2:.1f} {cx - 30},{cyc:.1f} {cx},{cyc:.1f}", stroke=LINE, sw=1.6))
        out.append(box(cx, cyc - 15, cw, 30, head, "", child_tone, head_size=12, rx=8))
        for j, lf in enumerate(leaves):
            ly = cur + j * 34 + 17
            out.append(path(f"M{cx + cw},{cyc:.1f} C{cx + cw + 18},{cyc:.1f} {lx - 18},{ly:.1f} {lx},{ly:.1f}", stroke=LINE, sw=1.3))
            out.append(rect(lx, ly - 13, lw, 26, fill=TONES[leaf_tone][0], stroke="none", rx=6))
            out.append(text(lx + 10, ly + 4, lf, 11.5, INK))
        cur += span
    return "".join(out)


def bars(x, y, w, h, labels: list[str], values: list[float], highlight: set[int] | None = None, fmt="{:g}", color=BRAND,
         hi_color=ACCENT, horizontal=False, label_w=110) -> str:
    out = []
    vmax = max(values) * 1.12 if values else 1
    highlight = highlight or set()
    n = len(values)
    if horizontal:
        bh = h / n
        for i, (lb, v) in enumerate(zip(labels, values)):
            by = y + i * bh + bh * 0.18
            bw = (w - label_w - 50) * v / vmax
            out.append(text(x + label_w - 8, by + bh * 0.42, lb, 12, INK, "end"))
            out.append(rect(x + label_w, by, max(bw, 1), bh * 0.64, fill=hi_color if i in highlight else color, stroke="none", rx=3))
            out.append(text(x + label_w + bw + 6, by + bh * 0.44, fmt.format(v), 11.5, MUTED))
        return "".join(out)
    bw = w / n
    out.append(line(x, y + h, x + w, y + h, stroke=LINE, sw=1.2))
    for i, (lb, v) in enumerate(zip(labels, values)):
        bh_ = h * v / vmax
        bx = x + i * bw + bw * 0.18
        out.append(rect(bx, y + h - bh_, bw * 0.64, bh_, fill=hi_color if i in highlight else color, stroke="none", rx=3))
        out.append(text(bx + bw * 0.32, y + h - bh_ - 6, fmt.format(v), 11, MUTED, "middle"))
        out.append(text(bx + bw * 0.32, y + h + 16, lb, 11.5, INK, "middle"))
    return "".join(out)


def linechart(x, y, w, h, series: list[tuple[list[float], str, str]], xlabels: list[str] | None = None, vmin=None, vmax=None,
              dots=True) -> str:
    """series = [(values, colour, label)]."""
    out = []
    allv = [v for s in series for v in s[0] if v is not None]
    lo = min(allv) if vmin is None else vmin
    hi = max(allv) if vmax is None else vmax
    hi = hi if hi > lo else lo + 1
    n = max(len(s[0]) for s in series)
    for k in range(4):
        gy = y + h * k / 3
        out.append(line(x, gy, x + w, gy, stroke=GRID, sw=1))
    out.append(line(x, y + h, x + w, y + h, stroke=LINE, sw=1.2))

    def P(i, v):
        return x + w * i / max(1, n - 1), y + h - h * (v - lo) / (hi - lo)

    for vals, col, lab in series:
        pts = [P(i, v) for i, v in enumerate(vals) if v is not None]
        out.append(path("M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts), stroke=col, sw=2.4))
        if dots:
            out += [circle(a, b, 3.2, fill=col) for a, b in pts]
        if lab:
            a, b = pts[-1]
            out.append(text(a + 8, b + 4, lab, 11.5, col, weight=700))
    if xlabels:
        for i, lb in enumerate(xlabels):
            a, _ = P(i, lo)
            out.append(text(a, y + h + 16, lb, 11, MUTED, "middle"))
    return "".join(out)


def code(x, y, w, lines: list[str], hl: set[int] | None = None, size=12, head: str | None = None, dark=False, lh=19) -> tuple[str, float]:
    """Code card; hl = highlighted line indexes. Returns (svg, height)."""
    hl = hl or set()
    top = 30 if head else 12
    h = top + lh * len(lines) + 10
    bg, fg, hb = ("#211d26", "#efeaf3", "#3b3044") if dark else ("#faf8fb", INK, BRAND_SOFT)
    out = [rect(x, y, w, h, fill=bg, stroke=LINE if not dark else "none", rx=10)]
    if head:
        out.append(text(x + 14, y + 20, head, 11, MUTED if not dark else "#b9aec4", weight=700))
    for i, ln in enumerate(lines):
        ly = y + top + i * lh
        if i in hl:
            out.append(rect(x + 6, ly + 2, w - 12, lh, fill=hb, stroke="none", rx=4))
        lead = len(ln) - len(ln.lstrip(" "))  # indentation as an x offset (renderers collapse leading spaces)
        out.append(text(x + 14 + lead * size * 0.6, ly + lh * 0.78, ln.strip(" "), size, fg, mono=True))
    return "".join(out), h


def commit(x, y, label: str = "", tone="brand", r=11, sub: str | None = None) -> str:
    _, ink, stroke = TONES[tone]
    out = [circle(x, y, r, fill=stroke)]
    if label:
        out.append(text(x, y + 4, label, 10.5, "#fff", "middle", 700, mono=True))
    if sub:
        out.append(text(x, y + r + 15, sub, 11, MUTED, "middle"))
    return "".join(out)


def ref(x, y, s, tone="accent", anchor="middle") -> str:
    fill, ink, _ = TONES[tone]
    return pill(x, y, s, fill=fill, color=ink, size=11, mono=True, anchor=anchor)


def label_arrow(x1, y1, x2, y2, s, tone="grey", above=True) -> str:
    _, ink, stroke = TONES[tone]
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    return arrow(x1, y1, x2, y2, stroke=stroke) + text(mx, my + (-8 if above else 16), s, 11, ink if tone != "grey" else MUTED, "middle", 600)


def stack(x, y, w, items: list[tuple[str, str, str]], h=40, gap=8) -> tuple[str, float]:
    """Vertical list of boxes [(head, body, tone)] (layers, pyramid levels, checklists)."""
    out = []
    for i, (hd, bd, tone) in enumerate(items):
        fill, ink, stroke = TONES[tone]
        yy = y + i * (h + gap)
        out.append(rect(x, yy, w, h, fill=fill, stroke="none", rx=8))
        out.append(text(x + 14, yy + h / 2 + 4.5, hd, 12.5, ink, weight=700))
        if bd:
            out.append(text(x + w - 14, yy + h / 2 + 4.5, bd, 11.5, MUTED, "end"))
    return "".join(out), len(items) * (h + gap) - gap


def pyramid(cx, y, levels: list[tuple[str, str]], h=46, top_w=160, step=90) -> str:
    out = []
    tones = ["brand", "accent", "green", "grey", "white"]
    for i, (hd, bd) in enumerate(levels):
        w0 = top_w + step * i
        w1 = top_w + step * (i + 1)
        yy = y + i * (h + 4)
        fill, ink, _ = TONES[tones[i % len(tones)]]
        d = f"M{cx - w0 / 2:.1f},{yy:.1f} L{cx + w0 / 2:.1f},{yy:.1f} L{cx + w1 / 2:.1f},{yy + h:.1f} L{cx - w1 / 2:.1f},{yy + h:.1f} Z"
        out.append(path(d, stroke="none", sw=0, fill=fill))
        out.append(text(cx, yy + h / 2 - (1 if bd else -4), hd, 12.5, ink, "middle", 700))
        if bd:
            out.append(text(cx, yy + h / 2 + 14, bd, 11, MUTED, "middle"))
    return "".join(out)


def funnel(x, y, w, stages: list[tuple[str, float]], h=34, gap=6, tone="brand") -> str:
    out = []
    vmax = stages[0][1]
    fill, ink, stroke = TONES[tone]
    for i, (lb, v) in enumerate(stages):
        bw = w * v / vmax
        yy = y + i * (h + gap)
        out.append(rect(x + (w - bw) / 2, yy, bw, h, fill=stroke if i == 0 else fill, stroke="none", rx=6, opacity=None))
        col = "#fff" if i == 0 else ink
        out.append(text(x + w / 2, yy + h / 2 + 4.5, f"{tr(lb)} · {v:g}", 12.5, col, "middle", 700))
        if i:
            pct = 100 * v / stages[i - 1][1]
            out.append(text(x + w + 10, yy + h / 2 + 4, f"{pct:.0f}% " + tr("of previous"), 11, MUTED))
    return "".join(out)


__all__ = [
    "ACCENT", "ACCENT_SOFT", "BRAND", "BRAND_50", "BRAND_DARK", "BRAND_SOFT", "GREEN", "GREEN_SOFT", "GRID", "INK", "LINE",
    "MUTED", "RED", "RED_SOFT", "W", "arrow", "bars", "box", "circle", "code", "commit", "compare", "cycle", "flow", "footnote",
    "funnel", "label_arrow", "line", "linechart", "matrix", "mtext", "path", "pill", "pyramid", "rect", "ref", "stack", "svg",
    "text", "title", "tr", "tree", "wrap",
]
