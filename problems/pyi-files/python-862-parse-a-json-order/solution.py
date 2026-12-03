import json


def order_summary(json_text):
    order = json.loads(json_text)
    total = sum(i["qty"] * i["price"] for i in order["items"])
    if order["voucher"] is not None:
        total -= order["voucher"]["amount"]
    return {"order_id": order["order_id"], "city": order["customer"]["address"]["city"], "items": len(order["items"]), "total": total}
