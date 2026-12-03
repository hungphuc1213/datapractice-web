import csv
import io
import json


def join_files(orders_csv, restaurants_json):
    restaurants = json.loads(restaurants_json)
    rows = []
    for r in csv.DictReader(io.StringIO(orders_csv)):
        info = restaurants.get(r["restaurant"], {})
        rows.append({"order_id": r["order_id"], "restaurant_name": info.get("name"), "city": info.get("city"),
                     "amount": int(r["qty"]) * int(r["price"])})
    return rows
