# Expected verdict: WA
# Bug: counts cancelled orders
# Bug (vi): tính cả đơn đã hủy
import json


def daily_csv(pages_json):
    tot = {}
    for p in json.loads(pages_json):
        for o in p["orders"]:
            c, r = tot.get(o["created_at"][:10], (0, 0))
            tot[o["created_at"][:10]] = (c + 1, r + o["amount"])
    return ["date,orders,revenue"] + [f"{d},{tot[d][0]},{tot[d][1]}" for d in sorted(tot)]
