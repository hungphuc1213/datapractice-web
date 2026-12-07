# Putting It Together: Order Data Case

Real data arrives as a list of records: one dict per order. In this case you combine everything from the course — strings, conditions, loops, lists, dicts and functions — on 30-45 orders of NestNow, a homeware shop.

## 1. The shape of the data

```python
orders = [
    {"order_id": "O0001", "customer": "K007", "city": " Hcm", "category": "kitchen",
     "product": "Rice Cooker", "qty": 1, "price": 890000, "status": "Completed ",
     "order_date": "2026-03-15"},
    ...
]
```

A list of dicts is exactly what one row of a table looks like in plain Python; later, pandas turns it into a DataFrame. Read a field with `o["price"]`.

## 2. A method for any case question

1. **Read the question twice** and write down the definition of every number (which orders count? what is "revenue"?).
2. **Clean** the fields you filter or group on: `strip()`, `lower()` / `upper()`.
3. **Filter**: skip what does not count (`continue`).
4. **Accumulate**: totals, counts, dicts per group.
5. **Finish**: divide, round, sort, pick the top item.
6. **Check** on the example: does the result make sense?

![Five steps to solve a case question](/lessons/pyb-case-orders/case-method.svg)

## 3. Clean before you compare

Hand-typed fields are messy: `"Completed "`, `"completed"`, `"HCM"`, `" hcm"`. Normalise once:

```python
status = o["status"].strip().lower()
city = o["city"].strip().upper()
```

## 4. Handling bad values with try / except

Some exports store prices as text, with `"n/a"` or empty cells. `int("n/a")` raises `ValueError`, `int(None)` raises `TypeError`. Catch them and keep going:

```python
total, bad = 0, 0
for o in orders:
    try:
        price = int(o["price"])
    except (ValueError, TypeError):
        bad += 1
        continue
    total += o["qty"] * price
```

Keep the `try` block small (only the line that can fail) and **count** what you skip: a report should say how many rows were ignored.

## 5. Groups, months and rankings

```python
by_month = {}
for o in orders:
    month = o["order_date"][:7]                 # "2026-03"
    by_month[month] = by_month.get(month, 0) + o["qty"] * o["price"]

ranked = sorted(by_product.items(), key=lambda kv: (-kv[1], kv[0]))[:5]
```

ISO dates (`YYYY-MM-DD`) sort correctly as text, so sorting the month keys gives chronological order.

## 6. Rates need the right denominator

"Return rate" = returned orders / **all** orders, not / completed orders. AOV = revenue / number of **completed** orders. Most wrong answers in case studies come from the wrong denominator, not from the code.

![Choosing the denominator of a rate](/lessons/pyb-case-orders/denominator.svg)

## 7. One function, several helpers

```python
def best_key(totals):
    return sorted(totals.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
```

A helper like this is used twice in the dashboard (top city and top product) and applies the tie rule in one place.

## Key takeaways

- Records = a list of dicts; one loop can compute several metrics at once.
- Clean, filter, accumulate, finish, check.
- `try / except` skips bad rows; always count them.
- Define every metric precisely, especially its denominator.
