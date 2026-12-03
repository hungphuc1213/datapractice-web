# Expected verdict: WA
# Bug: items = total quantity instead of item lines
# Bug (vi): items = tổng số lượng thay vì số dòng món
import json


def order_summary(json_text):
    o = json.loads(json_text)
    total = sum(i["qty"] * i["price"] for i in o["items"]) - (o["voucher"]["amount"] if o["voucher"] else 0)
    return {"order_id": o["order_id"], "city": o["customer"]["address"]["city"], "items": sum(i["qty"] for i in o["items"]),
            "total": total}
