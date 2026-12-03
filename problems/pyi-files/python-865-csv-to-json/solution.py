import csv
import io
import json


def to_json(csv_text):
    result = {}
    for r in csv.DictReader(io.StringIO(csv_text)):
        s = result.setdefault(r["restaurant"], {"orders": 0, "revenue": 0})
        s["orders"] += 1
        s["revenue"] += int(r["qty"]) * int(r["price"])
    return json.dumps(result, sort_keys=True)
