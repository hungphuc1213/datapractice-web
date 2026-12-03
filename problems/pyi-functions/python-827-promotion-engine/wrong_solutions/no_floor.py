# Expected verdict: WA
# Bug: no 50% floor
# Bug (vi): không có sàn 50%
def promotions(prices, rules):
    ordered = sorted(rules, key=lambda r: r["priority"])
    out = []
    for p in prices:
        c = p
        for r in ordered:
            c = c * (1 - r["value"] / 100) if r["kind"] == "pct" else c - r["value"]
        out.append((p, round(c), "+".join(r["name"] for r in ordered)))
    return out
