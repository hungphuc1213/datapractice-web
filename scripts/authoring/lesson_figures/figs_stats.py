# scripts/authoring/lesson_figures/figs_stats.py
"""Illustrations for the Statistics for Data Analysis lessons."""

from __future__ import annotations

import math

import numpy as np
from svg import (ACCENT, ACCENT_SOFT, BRAND, BRAND_50, BRAND_DARK, BRAND_SOFT, GREEN, GREEN_SOFT, GRID, INK, LINE, MUTED,
                 RED, RED_SOFT, arrow, circle, line, path, pill, poly, rect, svg, table, text)

AMBER_TXT = "#8a5d06"


def _pdf(x, mu, sd):
    return math.exp(-0.5 * ((x - mu) / sd) ** 2) / (sd * math.sqrt(2 * math.pi))


def _curve(fn, x0, x1, X, Y, n=160):
    xs = np.linspace(x0, x1, n)
    return [(X(x), Y(fn(x))) for x in xs]


def _area(fn, a, b, X, Y, base, n=80):
    xs = np.linspace(a, b, n)
    pts = [(X(a), base)] + [(X(x), Y(fn(x))) for x in xs] + [(X(b), base)]
    return pts


def _axis(x0, x1, y, b):
    b.append(line(x0, y, x1, y, stroke="#cfc8cd", sw=1.2))


# ------------------------------------------------------------------ central tendency
def skew_markers() -> str:
    b = [text(24, 34, "Right-skewed data: mode < median < mean", 15, weight=700)]
    counts = [6, 18, 30, 34, 28, 20, 13, 9, 6, 4, 3, 2, 1, 1]
    x0, base, w = 48, 250, 34
    for i, c in enumerate(counts):
        b.append(rect(x0 + i * w, base - c * 4.0, w - 4, c * 4.0, fill=BRAND_SOFT, stroke=BRAND, rx=3, sw=1))
    _axis(x0 - 4, x0 + len(counts) * w, base, b)
    for v, label, color, dy in [(3.43, "mode", GREEN, 0), (4.3, "median", AMBER_TXT, 16), (5.2, "mean", RED, 32)]:
        x = x0 + v * w
        b.append(line(x, 56 + dy, x, base, stroke=color, sw=2, dash="5 4"))
        b.append(text(x + 5, 66 + dy, label, 12.5, color, weight=700))
    b.append(text(x0, 270, "order value (lower → higher)", 11.5, MUTED))
    b.append(text(560, 120, "The long tail of", 12, INK, "middle", 600))
    b.append(text(560, 136, "big orders pulls the", 12, INK, "middle", 600))
    b.append(text(560, 152, "mean to the right.", 12, INK, "middle", 600))
    b.append(text(560, 178, "Report the median", 12, BRAND_DARK, "middle", 700))
    b.append(text(560, 194, "for skewed metrics.", 12, BRAND_DARK, "middle", 700))
    return svg(640, 286, b, "Histogram of a right-skewed metric with mode, median and mean marked")


def weighted_average() -> str:
    b = [text(24, 34, "Average of averages vs weighted average", 15, weight=700)]
    # bars: width proportional to orders, height to AOV
    x, base = 60, 216
    for name, orders, aov, color, soft in [("App", 100, 200, BRAND, BRAND_SOFT), ("Web", 400, 300, ACCENT, ACCENT_SOFT)]:
        w = orders * 0.75
        h = aov * 0.45
        b.append(rect(x, base - h, w, h, fill=soft, stroke=color, rx=4))
        b.append(text(x + w / 2, base - h / 2 + 4, name, 13, INK, "middle", 700))
        b.append(text(x + w / 2, base + 16, f"{orders} orders · AOV {aov}k", 11, MUTED, "middle"))
        x += w + 10
    _axis(52, 450, base, b)
    for v, label, color in [(250, "simple mean of AOVs = 250k", RED), (280, "weighted AOV = 280k", GREEN)]:
        y = base - v * 0.45
        b.append(line(52, y, 450, y, stroke=color, sw=2, dash="6 4"))
        b.append(text(458, y + 4, label, 12, color, weight=700))
    b.append(text(60, 252, "bar width = number of orders (the weight), bar height = AOV", 11.5, MUTED))
    b.append(text(60, 274, "weighted AOV = (100 × 200 + 400 × 300) / 500 = 280k", 12.5, BRAND_DARK, weight=700, mono=True))
    return svg(640, 292, b, "The weighted average gives the bigger channel more weight than a simple mean of averages")


# ------------------------------------------------------------------ dispersion
def sd_compare() -> str:
    b = [text(24, 34, "Same mean, different spread", 15, weight=700)]
    X = lambda v: 60 + (v - 40) * 4.4  # noqa: E731
    Y = lambda d: 220 - d * 2600  # noqa: E731
    b.append(poly(_curve(lambda v: _pdf(v, 100, 8), 40, 160, X, Y), stroke=BRAND, sw=2.4))
    b.append(poly(_curve(lambda v: _pdf(v, 100, 22), 40, 160, X, Y), stroke=ACCENT, sw=2.4))
    _axis(56, 584, 220, b)
    b.append(line(X(100), 56, X(100), 220, stroke=MUTED, dash="4 4"))
    b.append(text(X(100), 240, "mean = 100", 12, INK, "middle", 600))
    b.append(text(X(100) + 52, 92, "Store A: SD = 8", 12.5, BRAND_DARK, weight=700))
    b.append(text(X(100) + 52, 108, "CV = 8%  → stable", 11.5, BRAND_DARK))
    b.append(text(X(132), 176, "Store B: SD = 22", 12.5, AMBER_TXT, weight=700))
    b.append(text(X(132), 192, "CV = 22%  → volatile", 11.5, AMBER_TXT))
    b.append(text(320, 262, "CV = SD / mean: compares spread between metrics or stores of different size", 12, MUTED, "middle"))
    return svg(640, 280, b, "Two distributions with the same mean but different standard deviations")


def boxplot_anatomy() -> str:
    b = [text(24, 34, "Box plot, IQR and Tukey fences", 15, weight=700)]
    X = lambda v: 40 + v * 7.4  # noqa: E731
    q1, med, q3 = 26, 33, 40
    iqr = q3 - q1
    lo_f, hi_f = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    y = 130
    b.append(rect(X(q1), y - 26, X(q3) - X(q1), 52, fill=BRAND_SOFT, stroke=BRAND, rx=4, sw=1.6))
    b.append(line(X(med), y - 26, X(med), y + 26, stroke=BRAND_DARK, sw=2.6))
    b.append(line(X(12), y, X(q1), y, stroke=BRAND, sw=1.6))
    b.append(line(X(q3), y, X(56), y, stroke=BRAND, sw=1.6))
    b.append(line(X(12), y - 12, X(12), y + 12, stroke=BRAND, sw=1.6))
    b.append(line(X(56), y - 12, X(56), y + 12, stroke=BRAND, sw=1.6))
    for v in (66, 71):
        b.append(circle(X(v), y, 5, fill=RED))
    for v, lab in ((lo_f, "Q1 − 1.5·IQR"), (hi_f, "Q3 + 1.5·IQR")):
        b.append(line(X(v), 66, X(v), 196, stroke=RED, dash="5 4"))
        b.append(text(X(v), 214, lab, 11.5, RED, "middle", 700))
    for v, lab in ((q1, "Q1 (25%)"), (med, "median"), (q3, "Q3 (75%)")):
        b.append(text(X(v), 90, lab, 11.5, INK, "middle", 600))
    b.append(line(X(q1), 170, X(q3), 170, stroke=BRAND_DARK, sw=1.2))
    b.append(text((X(q1) + X(q3)) / 2, 186, "IQR = Q3 − Q1", 11.5, BRAND_DARK, "middle", 700))
    b.append(text(X(68), 112, "outliers", 11.5, RED, "middle", 700))
    b.append(text(320, 246, "Whiskers stop at the last value inside the fences; points beyond them are flagged as outliers.", 12, MUTED, "middle"))
    return svg(640, 264, b, "Box plot showing quartiles, IQR, Tukey fences and outliers")


# ------------------------------------------------------------------ distributions
def shapes() -> str:
    b = [text(24, 34, "Three common shapes", 15, weight=700)]
    shapes_ = [("Symmetric", [2, 5, 10, 16, 20, 16, 10, 5, 2], "mean ≈ median"),
               ("Right-skewed", [10, 20, 18, 12, 8, 5, 3, 2, 1], "mean > median"),
               ("Left-skewed", [1, 2, 3, 5, 8, 12, 18, 20, 10], "mean < median")]
    for k, (name, counts, note) in enumerate(shapes_):
        x0 = 36 + k * 200
        for i, c in enumerate(counts):
            b.append(rect(x0 + i * 19, 196 - c * 6, 16, c * 6, fill=[BRAND_SOFT, ACCENT_SOFT, GREEN_SOFT][k],
                          stroke=[BRAND, ACCENT, GREEN][k], rx=2))
        _axis(x0 - 4, x0 + 9 * 19, 196, b)
        b.append(text(x0 + 84, 218, name, 13, INK, "middle", 700))
        b.append(text(x0 + 84, 236, note, 12, MUTED, "middle"))
    b.append(text(320, 264, "Typical in business data: order value, delivery time, income are right-skewed.", 12, MUTED, "middle"))
    return svg(640, 282, b, "Symmetric, right-skewed and left-skewed histograms")


def normal_rule() -> str:
    b = [text(24, 34, "Normal distribution: the 68 – 95 – 99.7 rule", 15, weight=700)]
    X = lambda z: 320 + z * 80  # noqa: E731
    Y = lambda d: 220 - d * 380  # noqa: E731
    f = lambda z: _pdf(z, 0, 1)  # noqa: E731
    b.append(poly(_area(f, -3, 3, X, Y, 220), stroke="none", fill=BRAND, opacity=0.12, close=True))
    b.append(poly(_area(f, -2, 2, X, Y, 220), stroke="none", fill=BRAND, opacity=0.18, close=True))
    b.append(poly(_area(f, -1, 1, X, Y, 220), stroke="none", fill=BRAND, opacity=0.3, close=True))
    b.append(poly(_curve(f, -3.6, 3.6, X, Y), stroke=BRAND_DARK, sw=2.2))
    _axis(X(-3.7), X(3.7), 220, b)
    for z in range(-3, 4):
        lab = "μ" if z == 0 else f"μ{'+' if z > 0 else '−'}{abs(z)}σ"
        b.append(line(X(z), 220, X(z), 226, stroke=MUTED))
        b.append(text(X(z), 242, lab, 11.5, INK, "middle", 600))
    for z, pct, y in [(1, "68%", 140), (2, "95%", 190), (3, "99.7%", 210)]:
        b.append(line(X(-z), y, X(z), y, stroke=BRAND_DARK, sw=1.2))
        b.append(text(X(z) + 6, y + 4, pct, 12, BRAND_DARK, "start", 700))
    b.append(text(320, 268, "P(X > x) = 1 − Φ((x − μ) / σ): z-score first, then the normal table", 12, MUTED, "middle"))
    return svg(640, 286, b, "Normal curve with 68%, 95% and 99.7% of values within 1, 2 and 3 standard deviations")


# ------------------------------------------------------------------ probability
def venn() -> str:
    b = [text(24, 34, "Addition rule: P(A or B) = P(A) + P(B) − P(A and B)", 15, weight=700)]
    b.append(rect(40, 56, 330, 180, fill="#fbfafb", stroke=LINE, rx=10))
    b.append(text(52, 76, "all users this month (sample space)", 11, MUTED))
    b.append(circle(165, 150, 62, fill=BRAND, opacity=0.25, stroke=BRAND, sw=1.6))
    b.append(circle(245, 150, 62, fill=ACCENT, opacity=0.25, stroke=ACCENT, sw=1.6))
    b.append(text(135, 154, "A", 16, BRAND_DARK, "middle", 700))
    b.append(text(278, 154, "B", 16, AMBER_TXT, "middle", 700))
    b.append(text(205, 154, "A∩B", 12, INK, "middle", 700))
    for y, lab, pv, col in [(92, "A = pays by card", "0.30", BRAND_DARK), (114, "B = pays by e-wallet", "0.50", AMBER_TXT), (136, "A and B (both)", "0.10", INK)]:
        b.append(text(392, y, lab, 12, col, weight=600))
        b.append(text(612, y, f"P = {pv}", 12, col, "end", 600, mono=True))
    b.append(text(392, 168, "P(A or B) = 0.30 + 0.50 − 0.10", 12, INK, mono=True))
    b.append(text(392, 186, "= 0.70 use at least one", 12, INK, mono=True, weight=700))
    b.append(text(392, 214, "Subtract the overlap, or it", 11.5, MUTED))
    b.append(text(392, 230, "is counted twice.", 11.5, MUTED))
    return svg(640, 256, b, "Venn diagram of two overlapping events and the addition rule")


def bayes_tree() -> str:
    b = [text(24, 34, "Bayes with natural frequencies: 10,000 transactions", 15, weight=700)]
    b.append(pill(90, 140, "10,000", fill=BRAND_50, color=INK, size=13, mono=True))
    b.append(arrow(130, 132, 210, 84))
    b.append(arrow(130, 146, 210, 196))
    b.append(pill(258, 88, "fraud 100", fill=RED_SOFT, color=RED, size=12, mono=True))
    b.append(text(170, 98, "1%", 11, MUTED, "middle"))
    b.append(pill(258, 200, "normal 9,900", fill=GREEN_SOFT, color=GREEN, size=12, mono=True))
    b.append(text(170, 186, "99%", 11, MUTED, "middle"))
    b.append(arrow(312, 80, 380, 66))
    b.append(arrow(312, 92, 380, 110))
    b.append(arrow(332, 194, 380, 166))
    b.append(arrow(332, 206, 380, 222))
    b.append(text(392, 70, "alert: 95   (95% caught)", 12, RED, weight=700, mono=True))
    b.append(text(392, 114, "no alert: 5", 12, MUTED, mono=True))
    b.append(text(392, 170, "alert: 495   (5% false alarm)", 12, AMBER_TXT, weight=700, mono=True))
    b.append(text(392, 226, "no alert: 9,405", 12, MUTED, mono=True))
    b.append(rect(40, 246, 560, 34, fill=BRAND_50, stroke="none", rx=8))
    b.append(text(320, 268, "P(fraud | alert) = 95 / (95 + 495) ≈ 16%  → most alerts are false alarms", 12.5, BRAND_DARK, "middle", 700))
    return svg(640, 296, b, "Probability tree with natural frequencies for a fraud alert")


# ------------------------------------------------------------------ random variables
def binomial_pmf() -> str:
    b = [text(24, 34, "Binomial(n = 20, p = 0.1): P(at least 3 conversions)", 15, weight=700)]
    n, p = 20, 0.1
    probs = [math.comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(11)]
    x0, base, w = 60, 220, 46
    for k, pr in enumerate(probs):
        hit = k >= 3
        h = pr * 520
        b.append(rect(x0 + k * w, base - h, w - 8, h, fill=ACCENT_SOFT if hit else BRAND_SOFT, stroke=ACCENT if hit else BRAND, rx=3))
        b.append(text(x0 + k * w + (w - 8) / 2, base + 16, k, 11.5, INK, "middle", 600))
        if pr > 0.04:
            b.append(text(x0 + k * w + (w - 8) / 2, base - h - 6, f"{pr:.2f}", 10.5, MUTED, "middle"))
    _axis(x0 - 4, x0 + 11 * w, base, b)
    tail = 1 - sum(probs[:3])
    b.append(text(x0 + 7.5 * w, 100, f"P(X ≥ 3) = {tail:.3f}", 13, AMBER_TXT, "middle", 700))
    b.append(text(x0 + 7.5 * w, 118, "= 1 − P(0) − P(1) − P(2)", 11.5, MUTED, "middle"))
    b.append(text(320, 262, "P(X = k) = C(n, k) · p^k · (1 − p)^(n − k)   ·   mean = n·p = 2", 12.5, BRAND_DARK, "middle", 700, mono=True))
    return svg(640, 280, b, "Binomial probability bars with the tail X ≥ 5 highlighted")


def poisson_pmf() -> str:
    b = [text(24, 34, "Poisson(λ = 4 orders / hour): P(more than 6 orders)", 15, weight=700)]
    lam = 4
    probs = [math.exp(-lam) * lam**k / math.factorial(k) for k in range(13)]
    x0, base, w = 50, 220, 42
    for k, pr in enumerate(probs):
        hit = k > 6
        h = pr * 700
        b.append(rect(x0 + k * w, base - h, w - 6, h, fill=RED_SOFT if hit else BRAND_SOFT, stroke=RED if hit else BRAND, rx=3))
        b.append(text(x0 + k * w + (w - 6) / 2, base + 16, k, 11, INK, "middle", 600))
    _axis(x0 - 4, x0 + 13 * w, base, b)
    cap_x = x0 + 7 * w - 3
    b.append(line(cap_x, 70, cap_x, base, stroke=RED, dash="5 4"))
    b.append(text(cap_x + 6, 82, "staff capacity = 6 orders", 12, RED, weight=700))
    tail = 1 - sum(probs[:7])
    b.append(text(cap_x + 6, 100, f"P(X > 6) = {tail:.3f}", 12.5, RED, weight=700))
    b.append(text(cap_x + 6, 116, "≈ one busy hour in nine", 11.5, MUTED))
    b.append(text(320, 262, "P(X = k) = e^(−λ) · λ^k / k!   ·   mean = variance = λ", 12.5, BRAND_DARK, "middle", 700, mono=True))
    return svg(640, 280, b, "Poisson probability bars with the over-capacity tail highlighted")


# ------------------------------------------------------------------ sampling
def clt() -> str:
    b = [text(24, 34, "Central limit theorem: sample means are close to normal", 15, weight=700)]
    # population (skewed)
    counts = [18, 26, 20, 13, 9, 6, 4, 3, 2, 1]
    for i, c in enumerate(counts):
        b.append(rect(34 + i * 15, 190 - c * 4.4, 12, c * 4.4, fill=BRAND_SOFT, stroke=BRAND, rx=2))
    b.append(text(108, 212, "population: skewed", 12, INK, "middle", 700))
    b.append(text(108, 228, "order values", 11.5, MUTED, "middle"))
    for k, y in enumerate((72, 116, 160)):
        b.append(arrow(196, 130, 254, y))
        b.append(pill(300, y + 4, f"sample {k + 1}: x̄ = {['212k', '247k', '229k'][k]}", fill=ACCENT_SOFT, color=AMBER_TXT, size=11, mono=True))
    b.append(text(300, 196, "… repeat 1,000 times", 11.5, MUTED, "middle"))
    X = lambda v: 430 + (v + 3) * 30  # noqa: E731
    Y = lambda d: 190 - d * 300  # noqa: E731
    xs = np.linspace(-2.6, 2.6, 13)
    for x in xs:
        h = _pdf(x, 0, 1) * 300
        b.append(rect(X(x) - 6, 190 - h, 11, h, fill=GREEN_SOFT, stroke=GREEN, rx=2))
    b.append(poly(_curve(lambda z: _pdf(z, 0, 1), -3, 3, X, Y), stroke=GREEN, sw=2))
    b.append(arrow(380, 130, 418, 130))
    b.append(text(520, 212, "distribution of x̄: normal", 12, INK, "middle", 700))
    b.append(text(520, 228, "centred on μ, width = SE", 11.5, MUTED, "middle"))
    b.append(text(320, 262, "SE = s / √n  → 4× the sample size halves the standard error", 12.5, BRAND_DARK, "middle", 700))
    return svg(640, 280, b, "Means of many samples from a skewed population form a normal distribution")


def ci_coverage() -> str:
    b = [text(24, 34, "What “95% confidence” means", 15, weight=700)]
    rng = np.random.default_rng(7)
    mu, X0 = 250, 230
    X = lambda v: X0 + (v - mu) * 4  # noqa: E731
    b.append(line(X(mu), 52, X(mu), 236, stroke=INK, sw=1.5, dash="5 4"))
    b.append(text(X(mu), 252, "true AOV μ (unknown)", 12, INK, "middle", 700))
    centers = rng.normal(mu, 9, 18)
    centers[11] = mu + 31  # one interval misses
    for i, c in enumerate(centers):
        y = 60 + i * 9.8
        lo, hi = c - 18, c + 18
        miss = not (lo <= mu <= hi)
        color = RED if miss else BRAND
        b.append(line(X(lo), y, X(hi), y, stroke=color, sw=2.4))
        b.append(circle(X(c), y, 3, fill=color))
    b.append(text(452, 96, "Each line = one sample's", 12, INK, weight=600))
    b.append(text(452, 112, "95% CI: x̄ ± 1.96 · SE", 12, INK, weight=600))
    b.append(text(452, 140, "About 95 in 100 intervals", 12, MUTED))
    b.append(text(452, 156, "contain μ; the red one", 12, MUTED))
    b.append(text(452, 172, "does not.", 12, MUTED))
    return svg(640, 268, b, "Confidence intervals from repeated samples; most contain the true mean")


# ------------------------------------------------------------------ hypothesis testing
def p_value() -> str:
    b = [text(24, 34, "p-value: how surprising is the result if H₀ were true?", 15, weight=700)]
    X = lambda z: 300 + z * 75  # noqa: E731
    Y = lambda d: 210 - d * 360  # noqa: E731
    f = lambda z: _pdf(z, 0, 1)  # noqa: E731
    b.append(poly(_area(f, 1.96, 3.8, X, Y, 210), stroke="none", fill=ACCENT, opacity=0.35, close=True))
    b.append(poly(_area(f, -3.8, -1.96, X, Y, 210), stroke="none", fill=ACCENT, opacity=0.35, close=True))
    b.append(poly(_area(f, 2.4, 3.8, X, Y, 210), stroke="none", fill=RED, opacity=0.55, close=True))
    b.append(poly(_curve(f, -3.8, 3.8, X, Y), stroke=BRAND_DARK, sw=2.2))
    _axis(X(-3.9), X(3.9), 210, b)
    b.append(text(X(0), 228, "0", 11.5, INK, "middle"))
    for z in (-1.96, 1.96):
        b.append(line(X(z), 120, X(z), 216, stroke=AMBER_TXT, dash="4 3"))
        b.append(text(X(z), 230, f"{z:+.2f}", 11, AMBER_TXT, "middle", 700))
    b.append(line(X(2.4), 70, X(2.4), 210, stroke=RED, sw=2))
    b.append(text(X(2.4) + 6, 82, "observed t = 2.40", 12.5, RED, weight=700))
    b.append(text(X(2.4) + 6, 100, "p ≈ 0.016 < α = 0.05", 12, RED, weight=600))
    b.append(text(X(2.4) + 6, 116, "→ reject H₀", 12, RED, weight=700))
    b.append(text(X(0), 70, "distribution of t", 12, BRAND_DARK, "middle", 700))
    b.append(text(X(0), 86, "if H₀ is true", 12, BRAND_DARK, "middle", 700))
    b.append(text(320, 260, "Amber = rejection region (α = 5%, two-sided).  Red = p-value: results at least this extreme.", 12, MUTED, "middle"))
    return svg(640, 278, b, "Null distribution with the rejection region and the p-value of an observed statistic")


def error_matrix() -> str:
    b = [text(24, 34, "Type I and type II errors", 15, weight=700)]
    x0, y0, cw, rh = 200, 76, 190, 66
    b.append(text(x0 + cw, 62, "Reality", 12.5, MUTED, "middle", 700))
    b.append(text(x0 + cw / 2, 86 - 14 + 6, "H₀ true (no real effect)", 12, INK, "middle", 600))
    b.append(text(x0 + cw * 1.5, 86 - 14 + 6, "H₀ false (real effect)", 12, INK, "middle", 600))
    cells = [
        [("Type I error (α)", "false positive: launch a", "feature that does nothing", RED_SOFT, RED),
         ("Correct", "power = 1 − β:", "the effect is detected", GREEN_SOFT, GREEN)],
        [("Correct", "no effect,", "no change made", GREEN_SOFT, GREEN),
         ("Type II error (β)", "false negative: miss a", "change that works", ACCENT_SOFT, AMBER_TXT)],
    ]
    rows = ["Reject H₀", "Do not reject H₀"]
    for i, row in enumerate(cells):
        y = y0 + 10 + i * (rh + 8)
        b.append(text(x0 - 14, y + rh / 2 + 4, rows[i], 12.5, INK, "end", 700))
        for j, (t, l1, l2, fill, color) in enumerate(row):
            x = x0 + j * cw
            b.append(rect(x + 3, y, cw - 6, rh, fill=fill, stroke="none", rx=8))
            b.append(text(x + cw / 2, y + 22, t, 13, color, "middle", 700))
            b.append(text(x + cw / 2, y + 40, l1, 11.5, INK, "middle"))
            b.append(text(x + cw / 2, y + 55, l2, 11.5, INK, "middle"))
    b.append(text(80, 140, "Decision", 12.5, MUTED, "middle", 700))
    b.append(text(320, 258, "Lower α → fewer false launches but more missed effects; a bigger sample reduces both.", 12, MUTED, "middle"))
    return svg(640, 276, b, "Two-by-two table of decisions versus reality: type I and type II errors")


# ------------------------------------------------------------------ correlation & regression
def scatter_r() -> str:
    b = [text(24, 34, "Pearson r measures the strength of a straight-line relationship", 15, weight=700)]
    rng = np.random.default_rng(3)
    for k, (r, label) in enumerate([(0.9, "r ≈ +0.9 strong positive"), (0.0, "r ≈ 0 no linear link"), (-0.75, "r ≈ −0.75 negative")]):
        x0 = 40 + k * 200
        b.append(rect(x0, 56, 170, 150, fill="#fbfafb", stroke=LINE, rx=8))
        xs = rng.normal(0, 1, 40)
        ys = r * xs + math.sqrt(max(1 - r * r, 0.0001)) * rng.normal(0, 1, 40)
        for x, y in zip(xs, ys, strict=True):
            px = x0 + 85 + max(-2.4, min(2.4, x)) * 30
            py = 131 - max(-2.2, min(2.2, y)) * 30
            b.append(circle(px, py, 3.4, fill=[BRAND, MUTED, ACCENT][k], opacity=0.8))
        b.append(text(x0 + 85, 226, label, 12, INK, "middle", 700))
    b.append(text(320, 256, "r ranges from −1 to +1.  Always plot first: a curve or one outlier can fool r.", 12, MUTED, "middle"))
    return svg(640, 274, b, "Three scatter plots with strong positive, zero and negative correlation")


def regression_fig() -> str:
    b = [text(24, 34, "Simple linear regression: the line that minimises squared residuals", 15, weight=700)]
    pts = [(10, 52), (15, 58), (20, 75), (25, 70), (30, 88), (35, 95), (40, 98), (45, 115), (50, 118)]
    xs = np.array([p[0] for p in pts], float)
    ys = np.array([p[1] for p in pts], float)
    slope, icpt = np.polyfit(xs, ys, 1)
    X = lambda v: 70 + (v - 5) * 7.4  # noqa: E731
    Y = lambda v: 232 - (v - 40) * 1.9  # noqa: E731
    _axis(60, 450, 232, b)
    b.append(line(60, 232, 60, 56, stroke="#cfc8cd", sw=1.2))
    for x, y in pts:
        yhat = slope * x + icpt
        b.append(line(X(x), Y(y), X(x), Y(yhat), stroke=ACCENT, sw=1.6, dash="3 3"))
        b.append(circle(X(x), Y(y), 4.5, fill=BRAND))
    b.append(line(X(6), Y(slope * 6 + icpt), X(54), Y(slope * 54 + icpt), stroke=BRAND_DARK, sw=2.4))
    b.append(text(255, 252, "marketing budget (million VND)", 11.5, MUTED, "middle"))
    b.append(text(40, 144, "revenue", 11.5, MUTED, "middle"))
    b.append(text(468, 84, f"ŷ = {icpt:.1f} + {slope:.2f}·x", 12, BRAND_DARK, weight=700, mono=True))
    b.append(text(468, 108, "slope: +1 budget", 11.5, INK))
    b.append(text(468, 124, f"→ +{slope:.2f} revenue", 11.5, INK))
    b.append(text(468, 152, "dashed = residual", 11.5, AMBER_TXT, weight=600))
    b.append(text(468, 168, "(actual − predicted)", 11.5, MUTED))
    b.append(text(468, 196, "Only predict inside", 11.5, MUTED))
    b.append(text(468, 212, "the observed x range.", 11.5, MUTED))
    return svg(640, 268, b, "Scatter plot with the least-squares regression line and residuals")


# ------------------------------------------------------------------ A/B testing
def ab_flow() -> str:
    b = [text(24, 34, "The steps of an A/B test", 15, weight=700)]
    b.append(pill(84, 132, "users", fill=BRAND_50, color=INK, size=13))
    b.append(text(84, 160, "random 50/50", 11.5, MUTED, "middle"))
    b.append(arrow(124, 124, 196, 84))
    b.append(arrow(124, 140, 196, 184))
    b.append(rect(200, 60, 150, 50, fill=BRAND_SOFT, stroke="none", rx=10))
    b.append(text(275, 82, "A: control", 13, BRAND_DARK, "middle", 700))
    b.append(text(275, 100, "current checkout", 11, MUTED, "middle"))
    b.append(rect(200, 160, 150, 50, fill=ACCENT_SOFT, stroke="none", rx=10))
    b.append(text(275, 182, "B: treatment", 13, AMBER_TXT, "middle", 700))
    b.append(text(275, 200, "one-page checkout", 11, MUTED, "middle"))
    b.append(arrow(354, 85, 404, 124))
    b.append(arrow(354, 185, 404, 140))
    b.append(rect(408, 104, 104, 56, fill="#fbfafb", stroke=LINE, rx=10))
    b.append(text(460, 128, "measure", 12.5, INK, "middle", 700))
    b.append(text(460, 145, "conversion", 11, MUTED, "middle"))
    b.append(arrow(514, 132, 540, 132))
    b.append(text(580, 120, "test +", 12, INK, "middle", 700))
    b.append(text(580, 136, "guardrail", 12, INK, "middle", 700))
    b.append(text(580, 152, "→ decide", 12, GREEN, "middle", 700))
    b.append(text(320, 248, "Fix the metric, α and sample size before starting; do not stop early when the result looks good.", 12, MUTED, "middle"))
    return svg(640, 266, b, "A/B test flow: random split, control and treatment, measurement and decision")


def ab_result() -> str:
    b = [text(24, 34, "Reading an A/B result: uplift with its 95% CI", 15, weight=700)]
    X = lambda v: 140 + (v - 3.6) * 85  # noqa: E731  (v = conversion %)
    for i, (name, rate, half, color) in enumerate([("A  control", 5.0, 0.96, BRAND), ("B  treatment", 6.0, 1.04, ACCENT)]):
        y = 92 + i * 56
        b.append(text(124, y + 5, name, 12.5, INK, "end", 700))
        b.append(line(X(rate - half), y, X(rate + half), y, stroke=color, sw=3))
        b.append(line(X(rate - half), y - 8, X(rate - half), y + 8, stroke=color, sw=2))
        b.append(line(X(rate + half), y - 8, X(rate + half), y + 8, stroke=color, sw=2))
        b.append(circle(X(rate), y, 6, fill=color))
        b.append(text(X(rate), y - 14, f"{rate:.1f}%", 12, color, "middle", 700))
    _axis(X(3.6), X(7.4), 190, b)
    for v in (4.0, 5.0, 6.0, 7.0):
        b.append(text(X(v), 208, f"{v:.1f}%", 11, MUTED, "middle"))
    b.append(text(548, 84, "uplift = (6.0 / 5.0 − 1)", 11.5, INK, "middle", mono=True))
    b.append(text(548, 102, "= +20%", 13, GREEN, "middle", 700, mono=True))
    b.append(text(548, 132, "n = 2,000 per group", 12, INK, "middle", mono=True))
    b.append(text(548, 150, "z ≈ 1.39 < 1.96", 12, INK, "middle", mono=True))
    b.append(text(548, 172, "not significant yet:", 11.5, RED, "middle", 700))
    b.append(text(548, 188, "collect more users", 11.5, RED, "middle", 700))
    b.append(text(320, 246, "Overlapping CIs do not prove “no difference”: test the difference itself (two-proportion z-test).", 12, MUTED, "middle"))
    return svg(640, 264, b, "Conversion rates of control and treatment with confidence intervals and the uplift")


FIGURES = {
    "stats-central-tendency": [
        ("skew-mean-median-mode", skew_markers, "## 4. ", "In right-skewed data the mean is pulled above the median",
         "Với dữ liệu lệch phải, mean bị kéo lên cao hơn median"),
        ("weighted-average", weighted_average, "## 5. ", "Weighted average vs average of averages", "Trung bình có trọng số và trung bình của trung bình"),
    ],
    "stats-dispersion-outliers": [
        ("sd-compare", sd_compare, "## 2. ", "Same mean, different standard deviation", "Cùng mean, độ lệch chuẩn khác nhau"),
        ("boxplot-iqr", boxplot_anatomy, "## 4. ", "Box plot: quartiles, IQR and Tukey fences", "Box plot: tứ phân vị, IQR và hàng rào Tukey"),
    ],
    "stats-distributions": [
        ("shapes", shapes, "## 2. ", "Symmetric, right-skewed and left-skewed distributions", "Phân phối đối xứng, lệch phải và lệch trái"),
        ("normal-68-95-997", normal_rule, "## 3. ", "The 68-95-99.7 rule of the normal distribution", "Quy tắc 68-95-99,7 của phân phối chuẩn"),
    ],
    "stats-probability": [
        ("venn-addition", venn, "## 2. ", "The addition rule on a Venn diagram", "Quy tắc cộng trên biểu đồ Venn"),
        ("bayes-tree", bayes_tree, "## 5. ", "Bayes' rule with natural frequencies", "Định lý Bayes bằng tần suất tự nhiên"),
    ],
    "stats-random-variables": [
        ("binomial", binomial_pmf, "## 4. ", "Binomial distribution and a tail probability", "Phân phối nhị thức và xác suất phần đuôi"),
        ("poisson", poisson_pmf, "## 5. ", "Poisson distribution: probability of exceeding capacity", "Phân phối Poisson: xác suất vượt công suất"),
    ],
    "stats-sampling-estimation": [
        ("clt", clt, "## 3. ", "Central limit theorem: means of samples are near-normal", "Định lý giới hạn trung tâm: trung bình mẫu gần phân phối chuẩn"),
        ("ci-coverage", ci_coverage, "## 5. ", "What a 95% confidence interval means", "Ý nghĩa của khoảng tin cậy 95%"),
    ],
    "stats-hypothesis-testing": [
        ("p-value", p_value, "## 2. ", "p-value and the rejection region", "p-value và miền bác bỏ"),
        ("type-i-ii", error_matrix, "## 3. ", "Type I and type II errors", "Sai lầm loại I và loại II"),
    ],
    "stats-correlation-regression": [
        ("pearson-r", scatter_r, "## 2. ", "Scatter plots with different correlations", "Biểu đồ phân tán với các mức tương quan khác nhau"),
        ("regression-residuals", regression_fig, "## 5. ", "Regression line and residuals", "Đường hồi quy và phần dư"),
    ],
    "stats-ab-testing": [
        ("ab-flow", ab_flow, "## 1. ", "The steps of an A/B test", "Các bước của một A/B test"),
        ("ab-result", ab_result, "## 2. ", "Reading an A/B result with confidence intervals", "Đọc kết quả A/B kèm khoảng tin cậy"),
    ],
}
