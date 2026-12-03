import csv
import io


def parse_orders(csv_text):
    rows = []
    for r in csv.DictReader(io.StringIO(csv_text)):
        r["qty"] = int(r["qty"])
        r["price"] = int(r["price"])
        rows.append(r)
    return rows
