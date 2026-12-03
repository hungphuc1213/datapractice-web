import json


def flatten_orders(json_text):
    rows = []
    for o in json.loads(json_text):
        c = o["customer"]
        rows.append({
            "order_id": o["order_id"],
            "restaurant_id": o["restaurant_id"],
            "customer_name": c["name"],
            "customer_city": c["address"]["city"],
            "customer_district": c["address"]["district"],
            "voucher_code": o["voucher"]["code"] if o["voucher"] else None,
        })
    return rows
