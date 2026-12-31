# scripts/authoring/lesson_figures/svg.py
"""Tiny SVG toolkit for lesson illustrations (brand palette, white card, no external fonts or scripts).

Every figure is a self-contained SVG with its own white background, so it stays readable in dark mode.
"""

from __future__ import annotations

from html import escape

BRAND = "#a85c97"
BRAND_DARK = "#7e3e70"
BRAND_SOFT = "#f2e2ee"
BRAND_50 = "#f9f2f7"
ACCENT = "#d99a1e"  # contrast colour (highlights, the "other" series)
ACCENT_SOFT = "#fbefd6"
GREEN = "#2e9d63"
GREEN_SOFT = "#dff2e7"
RED = "#c8483a"
RED_SOFT = "#f8e1de"
INK = "#2a2a30"
MUTED = "#78716c"
LINE = "#e7e2e6"
GRID = "#f1edf0"
SANS = "ui-sans-serif, system-ui, -apple-system, 'Segoe UI', Roboto, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


# Vietnamese versions: build.py sets LANG["code"] = "vi" and every label goes through tr(). Labels without an entry
# (numbers, table and metric names) stay as they are; MISSING collects them so that build.py --missing can list them.
LANG = {"code": "en"}
VI: dict[str, str] = {}
MISSING: set[str] = set()


class Raw(str):
    """A label that is never translated: data values and names of the product."""


def tr(s: object) -> str:
    if isinstance(s, Raw):
        return str(s)
    s = str(s)
    if LANG["code"] != "vi":
        return s
    if s in VI:
        return VI[s]
    if any(c.isalpha() for c in s):
        MISSING.add(s)
    return s


def esc(s: object) -> str:
    return escape(str(s), quote=True)


def text(x, y, s, size=13, fill=INK, anchor="start", weight=400, mono=False, italic=False) -> str:
    fam = MONO if mono else SANS
    st = ' font-style="italic"' if italic else ""
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-size="{size}" fill="{fill}" '
        f'text-anchor="{anchor}" font-weight="{weight}"{st}>{esc(tr(s))}</text>'
    )


def rect(x, y, w, h, fill="#fff", stroke=LINE, rx=6, sw=1, dash=None, opacity=None) -> str:
    d = f' stroke-dasharray="{dash}"' if dash else ""
    o = f' fill-opacity="{opacity}"' if opacity is not None else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"{o} stroke="{stroke}" stroke-width="{sw}"{d}/>'


def line(x1, y1, x2, y2, stroke=MUTED, sw=1.5, dash=None, arrow=False) -> str:
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = ' marker-end="url(#arrow)"' if arrow else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}"{d}{m}/>'


def path(d, stroke=BRAND, sw=2, fill="none", opacity=None, dash=None) -> str:
    o = f' fill-opacity="{opacity}"' if opacity is not None else ""
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" stroke="{stroke}" stroke-width="{sw}" fill="{fill}"{o}{da} stroke-linejoin="round"/>'


def circle(cx, cy, r, fill=BRAND, stroke="none", sw=1, opacity=None) -> str:
    o = f' fill-opacity="{opacity}"' if opacity is not None else ""
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}"{o} stroke="{stroke}" stroke-width="{sw}"/>'


def arrow(x1, y1, x2, y2, stroke=MUTED, sw=1.6) -> str:
    return line(x1, y1, x2, y2, stroke=stroke, sw=sw, arrow=True)


def pill(x, y, s, fill=BRAND_SOFT, color=BRAND_DARK, size=12, pad=8, anchor="middle", mono=False) -> str:
    s = tr(s)
    w = len(s) * size * (0.62 if mono else 0.56) + 2 * pad
    x0 = x - w / 2 if anchor == "middle" else x
    return rect(x0, y - size - 3, w, size + 10, fill=fill, stroke="none", rx=(size + 10) / 2) + text(
        x0 + w / 2, y + 1, s, size=size, fill=color, anchor="middle", weight=600, mono=mono
    )


def table(x, y, header, rows, colw, rowh=24, head_fill=BRAND_50, fills=None, mono_cols=(), size=12, bold_cols=()) -> str:
    """Small data table. fills: {(row_index, col_index or None): colour} (row None = header)."""
    fills = fills or {}
    out = []
    widths = colw if isinstance(colw, list | tuple) else [colw] * len(header)
    total = sum(widths)
    out.append(rect(x, y, total, rowh * (len(rows) + 1), fill="#fff", stroke=LINE, rx=6))
    cx = x
    for j, h in enumerate(header):
        f = fills.get((None, j), head_fill)
        out.append(rect(cx + 0.5, y + 0.5, widths[j] - 1, rowh - 1, fill=f, stroke="none", rx=4))
        out.append(text(cx + widths[j] / 2, y + rowh * 0.66, h, size=size, anchor="middle", weight=700, fill=INK, mono=j in mono_cols))
        cx += widths[j]
    for i, r in enumerate(rows):
        cy = y + rowh * (i + 1)
        cx = x
        rowfill = fills.get((i, None))
        for j, v in enumerate(r):
            f = fills.get((i, j), rowfill)
            if f:
                out.append(rect(cx + 0.5, cy + 0.5, widths[j] - 1, rowh - 1, fill=f, stroke="none", rx=3))
            out.append(text(cx + widths[j] / 2, cy + rowh * 0.66, v, size=size, anchor="middle", mono=j in mono_cols,
                            weight=700 if j in bold_cols else 400))
            cx += widths[j]
        out.append(line(x, cy, x + total, cy, stroke=LINE, sw=1))
    cx = x
    for wdt in widths[:-1]:
        cx += wdt
        out.append(line(cx, y, cx, y + rowh * (len(rows) + 1), stroke=LINE, sw=1))
    return "".join(out)


def svg(w: int, h: int, body: list[str] | str, title: str) -> str:
    title = tr(title)
    body = "".join(body) if isinstance(body, list) else body
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(title)}">'
        f"<title>{esc(title)}</title>"
        '<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{MUTED}"/></marker></defs>'
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="#ffffff" stroke="{LINE}"/>'
        f"{body}</svg>\n"
    )


def poly(points, stroke=BRAND, sw=2.2, fill="none", opacity=None, close=False) -> str:
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in points) + (" Z" if close else "")
    return path(d, stroke=stroke, sw=sw, fill=fill, opacity=opacity)
