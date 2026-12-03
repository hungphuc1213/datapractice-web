# Expected verdict: WA
# Bug: amount = unit price
# Bug (vi): amount = đơn giá
import json


def line_items(json_text):
    return [(o["order_id"], i["dish"], i["qty"], i["price"]) for o in json.loads(json_text) for i in o["items"]]
