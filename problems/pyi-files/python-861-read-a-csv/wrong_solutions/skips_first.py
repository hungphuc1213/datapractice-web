# Expected verdict: WA
# Bug: skips the first data row (thinks it is the header)
# Bug (vi): bỏ dòng dữ liệu đầu tiên (tưởng là tiêu đề)
import csv
import io


def parse_orders(csv_text):
    rows = list(csv.DictReader(io.StringIO(csv_text)))[1:]
    for r in rows:
        r["qty"], r["price"] = int(r["qty"]), int(r["price"])
    return rows
