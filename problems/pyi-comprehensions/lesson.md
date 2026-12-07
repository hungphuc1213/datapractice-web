# Comprehensions & Pythonic Iteration

In the Beginner course you built lists with a loop, an empty list and `append`. Intermediate Python code says the same thing in one readable line. This topic is about writing loops the way experienced analysts read them.

## 1. List comprehensions

![Loop vs list comprehension](/lessons/pyi-comprehensions/comprehension.svg)

```python
prices = [120000, 89000, 450000]

with_vat = []
for p in prices:
    with_vat.append(round(p * 1.1))

with_vat = [round(p * 1.1) for p in prices]   # same result
```

Read it left to right: *"the rounded price with VAT, for every p in prices"*. Add a filter at the end:

```python
cheap = [p for p in prices if p < 100000]
```

## 2. Dict and set comprehensions

```python
price_of = {p["sku"]: p["price"] for p in products}          # dict
brands = {p["brand"] for p in products}                      # set: no duplicates
```

## 3. zip: walk two lists together

![Pairing two lists with zip](/lessons/pyi-comprehensions/zip.svg)

```python
skus = ["G001", "G002"]
prices = [120000, 89000]
dict(zip(skus, prices))      # {'G001': 120000, 'G002': 89000}
```

Do not write `{s: p for s in skus for p in prices}`: two `for` clauses pair *every* sku with *every* price.

## 4. Sorting with a key

`sorted(items, key=...)` sorts by whatever the key function returns. A tuple sorts by several criteria in order; negate a number to sort it descending:

```python
best = sorted(products, key=lambda p: (-p["rating"], p["price"]))   # rating high→low, then cheaper first
```

`reverse=True` reverses *every* criterion, which is usually not what you want for ties.

## 5. any and all

```python
all(o["paid"] for o in orders)        # True if every order is paid
any(not o["shipped"] for o in orders) # True if at least one is not shipped
```

They take a generator (a comprehension in round brackets) and stop as soon as the answer is known.

## 6. Nested comprehensions

The `for` clauses appear in the same order as nested loops:

```python
lines = [(o["id"], item) for o in orders for item in o["items"].split(";")]
```

If a comprehension needs more than two `for` clauses or a long condition, a normal loop is clearer.

## 7. Counting inside comprehensions

```python
in_stock = sum(1 for p in products if p["stock"] > 0)
```

## Key takeaways

- `[expr for x in xs if cond]`, `{k: v for ...}`, `{x for ...}`.
- `zip` pairs items by position.
- Sort with a tuple key; negate numbers for descending.
- `any` / `all` / `sum(1 for ...)` answer questions about a collection in one line.
