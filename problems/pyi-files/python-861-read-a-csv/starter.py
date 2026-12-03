import csv
import io


def parse_orders(csv_text):
    rows = []
    for r in csv.___(io.StringIO(csv_text)):
        r["qty"] = ___(r["qty"])
        r["price"] = ___(r["price"])
        rows.append(r)
    return rows
