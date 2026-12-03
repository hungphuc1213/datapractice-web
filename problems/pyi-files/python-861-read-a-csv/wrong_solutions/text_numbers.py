# Expected verdict: WA
# Bug: keeps qty and price as text
# Bug (vi): giữ qty và price dạng chữ
import csv
import io


def parse_orders(csv_text):
    return list(csv.DictReader(io.StringIO(csv_text)))
