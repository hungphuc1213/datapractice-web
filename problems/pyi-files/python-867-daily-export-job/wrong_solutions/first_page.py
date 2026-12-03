# Expected verdict: WA
# Bug: reads only the first page
# Bug (vi): chỉ đọc trang đầu
import json


def daily_csv(pages_json):
    tot = {}
    for o in json.loads(pages_json)[0]["orders"]:
        if o["status"] == "delivered":
            c, r = tot.get(o["created_at"][:10], (0, 0))
            tot[o["created_at"][:10]] = (c + 1, r + o["amount"])
    return ["date,orders,revenue"] + [f"{d},{tot[d][0]},{tot[d][1]}" for d in sorted(tot)]
