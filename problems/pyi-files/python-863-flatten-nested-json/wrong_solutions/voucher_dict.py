# Expected verdict: WA
# Bug: voucher_code keeps the whole voucher object
# Bug (vi): voucher_code giữ cả đối tượng voucher
import json


def flatten_orders(json_text):
    return [{"order_id": o["order_id"], "restaurant_id": o["restaurant_id"], "customer_name": o["customer"]["name"],
             "customer_city": o["customer"]["address"]["city"], "customer_district": o["customer"]["address"]["district"],
             "voucher_code": o["voucher"]} for o in json.loads(json_text)]
