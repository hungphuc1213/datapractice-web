# Expected verdict: WA
# Bug: percent rules use the original price, not the current one
# Bug (vi): quy tắc phần trăm tính trên giá gốc, không phải giá hiện tại
def promotions(prices, rules):
    ordered = sorted(rules, key=lambda r: r["priority"])
    out = []
    for p in prices:
        c = p
        for r in ordered:
            c = c - p * r["value"] / 100 if r["kind"] == "pct" else c - r["value"]
        out.append((p, round(max(c, p * 0.5)), "+".join(r["name"] for r in ordered)))
    return out
