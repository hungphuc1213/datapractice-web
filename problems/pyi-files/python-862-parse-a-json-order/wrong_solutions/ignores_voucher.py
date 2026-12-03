# Expected verdict: WA
# Bug: forgets the voucher
# Bug (vi): quên trừ voucher
import json


def order_summary(json_text):
    o = json.loads(json_text)
    return {"order_id": o["order_id"], "city": o["customer"]["address"]["city"], "items": len(o["items"]),
            "total": sum(i["qty"] * i["price"] for i in o["items"])}
