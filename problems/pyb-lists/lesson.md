# Lists & Tuples

A list holds many values in order: the prices of a category, the titles in a basket, the revenue of every day. It is the first data structure every analyst uses.

## 1. Creating and reading lists

![List indexes and common operations](/lessons/pyb-lists/list-index.svg)

```python
prices = [129000, 89000, 245000, 99000]
prices[0]        # 129000 (first)
prices[-1]       # 99000  (last)
prices[1:3]      # [89000, 245000]
len(prices)      # 4
245000 in prices # True
```

Indexes and slices work exactly like for strings. A list can hold any type, even other lists: `[["Dune", 3], ["Grit", 5]]` is a small table.

## 2. Changing a list

Lists are **mutable**: these methods change the list in place and return `None`.

| Method | Effect |
|---|---|
| `xs.append(x)` | add at the end |
| `xs.insert(i, x)` | insert at position i |
| `xs.remove(x)` | remove the first x |
| `xs.pop()` / `xs.pop(i)` | remove and return the last / i-th item |
| `xs.sort()` / `xs.reverse()` | sort / reverse in place |

**Classic bug:** `xs = xs.sort()` stores `None`. Use `sorted(xs)`, which returns a **new** sorted list and leaves the original untouched.

```python
sorted(prices)                     # ascending
sorted(prices, reverse=True)[:3]   # top 3
sorted(books, key=lambda b: (-b[1], b[0]))   # by number desc, then name
```

## 3. Built-ins on lists

`sum(xs)`, `min(xs)`, `max(xs)`, `len(xs)`, `sorted(xs)`. An average is `sum(xs) / len(xs)` (watch out for empty lists). A median needs the sorted list and the middle position `n // 2`.

## 4. Building a new list

Filtering is safest by creating a new list:

```python
in_stock = []
for b in books:
    if b["stock"] > 0:
        in_stock.append(b["title"])
```

Never remove items from the list you are looping over: the loop skips the item that slides into the removed position.

## 5. Copies and aliases

`b = a` does **not** copy a list; both names point to the same list, so changing `b` changes `a`. Use `a.copy()` or `list(a)` for a real copy. Functions should usually return a new list instead of modifying their argument.

![Aliasing vs copying a list](/lessons/pyb-lists/alias-copy.svg)

## 6. Tuples

A tuple is a fixed, immutable sequence: `(2, 15)`, `("Dune", 3, 129000)`. Use it to return several values from a function and to unpack them:

```python
def price_range(prices):
    return (min(prices), max(prices), max(prices) - min(prices))

low, high, spread = price_range(prices)
```

## 7. Removing duplicates while keeping order

```python
merged = []
for t in store_a + store_b:
    if t not in merged:
        merged.append(t)
```

`sorted(set(xs))` also removes duplicates, but changes the order.

## Key takeaways

- Lists are ordered and mutable; tuples are ordered and fixed.
- `sorted()` returns a new list; `.sort()` returns `None`.
- Filter by building a new list; do not modify a list while looping over it.
- `key=lambda ...` with a tuple `(-number, text)` sorts by several criteria.
