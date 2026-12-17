# Working with CSV & JSON Files

Most data you receive is a CSV export or a JSON response from an API. In this topic the file content is given to your function as text, exactly what you would get after `open(path).read()` or `response.text`.

## 1. Reading CSV

```python
import csv
import io

for row in csv.DictReader(io.StringIO(csv_text)):   # with a real file: csv.DictReader(open(path))
    row["qty"] = int(row["qty"])                     # every value arrives as text
```

`DictReader` uses the header line as keys and handles quoted fields with commas inside. Do not split lines on `","` yourself.

## 2. Writing CSV lines

```python
lines = ["date,orders,revenue"]
for day in sorted(totals):
    lines.append(f"{day},{totals[day][0]},{totals[day][1]}")
```

For text that may contain commas, use `csv.writer` instead of f-strings.

## 3. JSON ↔ Python

| JSON | Python |
|---|---|
| object `{}` | dict |
| array `[]` | list |
| `null` / `true` | `None` / `True` |

```python
import json

order = json.loads(json_text)                 # text → Python
order["customer"]["address"]["city"]          # chain keys to go deeper
json.dumps(result, sort_keys=True)            # Python → text
```

## 4. Flattening nested JSON

A table needs one value per column:

![Turning nested JSON into a flat row](/lessons/pyi-files/flatten-json.svg)

```python
{"order_id": o["order_id"],
 "customer_city": o["customer"]["address"]["city"],
 "voucher_code": o["voucher"]["code"] if o["voucher"] else None}
```

Guard optional parts (`voucher` may be `null`) before reaching inside them.

## 5. Exploding lists

One order with three items becomes three rows: a nested loop over orders, then items. pandas calls this `explode`.

![Exploding list values into rows](/lessons/pyi-files/explode-lists.svg)

## 6. Joining two sources

Load the lookup side into a dict, then look each row up. `.get` keeps rows whose key is missing, like a SQL LEFT JOIN:

```python
info = restaurants.get(row["restaurant"], {})
info.get("name")      # None when the restaurant is unknown
```

Using `restaurants[row["restaurant"]]` or filtering missing keys would behave like an INNER JOIN and silently drop orders.

## 7. Paginated APIs

APIs often return data page by page. Loop over every page before aggregating; reading only the first page is a classic silent bug.

## Key takeaways

- `csv.DictReader` + type conversion; never split CSV by hand.
- `json.loads` / `json.dumps`; JSON null is `None`.
- Flatten nested fields, explode lists, join with dict lookups.
- `.get` = left join; check every page.
