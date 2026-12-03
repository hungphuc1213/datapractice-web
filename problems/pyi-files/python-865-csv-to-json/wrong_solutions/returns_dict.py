# Expected verdict: WA
# Bug: returns the dict, not JSON text
# Bug (vi): trả về dict, không phải chuỗi JSON
import csv
import io


def to_json(csv_text):
    res = {}
    for r in csv.DictReader(io.StringIO(csv_text)):
        s = res.setdefault(r["restaurant"], {"orders": 0, "revenue": 0})
        s["orders"] += 1
        s["revenue"] += int(r["qty"]) * int(r["price"])
    return res
