# Expected verdict: WA
# Bug: revenue adds the price without the quantity
# Bug (vi): doanh thu chỉ cộng giá, quên số lượng
import csv
import io
import json


def to_json(csv_text):
    res = {}
    for r in csv.DictReader(io.StringIO(csv_text)):
        s = res.setdefault(r["restaurant"], {"orders": 0, "revenue": 0})
        s["orders"] += 1
        s["revenue"] += int(r["price"])
    return json.dumps(res, sort_keys=True)
