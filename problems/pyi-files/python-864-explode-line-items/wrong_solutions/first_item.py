# Expected verdict: WA
# Bug: keeps only the first item of each order
# Bug (vi): chỉ giữ món đầu tiên của mỗi đơn
import json


def line_items(json_text):
    return [(o["order_id"], o["items"][0]["dish"], o["items"][0]["qty"], o["items"][0]["qty"] * o["items"][0]["price"])
            for o in json.loads(json_text)]
