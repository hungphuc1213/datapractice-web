# Expected verdict: WA
# Bug: drops orders whose restaurant is missing (inner join)
# Bug (vi): bỏ các đơn có nhà hàng không tìm thấy (inner join)
import csv
import io
import json


def join_files(orders_csv, restaurants_json):
    rest = json.loads(restaurants_json)
    return [{"order_id": r["order_id"], "restaurant_name": rest[r["restaurant"]]["name"], "city": rest[r["restaurant"]]["city"],
             "amount": int(r["qty"]) * int(r["price"])}
            for r in csv.DictReader(io.StringIO(orders_csv)) if r["restaurant"] in rest]
