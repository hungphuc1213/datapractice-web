# Dictionaries & Sets

A dictionary maps **keys** to **values**: a product code to its price, a category to its revenue, a customer to their profile. A set holds unique values. Together they let you look things up, count and group — the core of every report.

## 1. Dictionaries

![Dictionary keys and values](/lessons/pyb-dicts/dict-pairs.svg)

```python
prices = {"RICE5": 120000, "OIL1": 65000}
prices["RICE5"]               # 120000
prices["SALT"]                # KeyError: the key does not exist
prices.get("SALT", 0)         # 0: a default instead of an error
prices["SALT"] = 8000         # add or overwrite
"OIL1" in prices              # True (checks the keys)
len(prices)                   # 3
```

Keys are unique and usually strings or numbers. Since Python 3.7 a dict keeps the **insertion order**.

## 2. Looping over a dict

```python
for sku in prices:                 # keys
    ...
for sku, price in prices.items():  # key and value together
    ...
list(prices.values())              # the values
```

## 3. Counting and grouping

Counting is the most common pattern:

![Counting items with a dictionary](/lessons/pyb-dicts/counting.svg)

```python
counts = {}
for item in items:
    counts[item] = counts.get(item, 0) + 1
```

Totals per group work the same way:

```python
totals = {}
for o in orders:
    totals[o["category"]] = totals.get(o["category"], 0) + o["qty"] * o["price"]
```

A frequent bug is `counts[item] = 1` (overwriting) instead of adding 1.

Grouping items into lists:

```python
groups = {}
for sku, cat in catalog.items():
    if cat not in groups:
        groups[cat] = []
    groups[cat].append(sku)
```

## 4. Nested dicts

A value can itself be a dict — a small record:

```python
profile = {"C01": {"orders": 3, "total": 950000, "top_category": "drinks"}}
profile["C01"]["total"]      # 950000
```

## 5. Sorting a dict

Dicts are not sorted, but you can build a new one in the order you need:

```python
{k: totals[k] for k in sorted(totals)}                          # by key
dict(sorted(totals.items(), key=lambda kv: -kv[1]))             # by value, high first
```

## 6. Sets

```python
march = {"C01", "C02", "C05"}
april = {"C02", "C05", "C09"}
march & april     # {'C02', 'C05'}  intersection: in both
april - march     # {'C09'}         difference: new customers
march - april     # {'C01'}         lost customers
march | april     # union: in either
len(set(ids))     # number of unique values
```

Sets have no order and no duplicates; membership tests (`x in s`) are very fast.

## Key takeaways

- `d[key]` fails on a missing key; `d.get(key, default)` does not.
- `counts[k] = counts.get(k, 0) + 1` counts; the same pattern sums per group.
- `.items()` loops over keys and values together.
- Sets remove duplicates and compare groups with `&`, `-`, `|`.
