# The collections Toolkit

Counting, grouping and "top N" questions come up in every analysis. The standard library has ready-made, fast tools for them, so you stop rewriting the same loops.

## 1. Counter

![Counter and defaultdict](/lessons/pyi-collections/counter-defaultdict.svg)

```python
from collections import Counter

views = Counter(["drama", "anime", "drama", "kids", "drama"])
views["drama"]            # 3
views.most_common(2)      # [('drama', 3), ('anime', 1)]
```

`most_common` breaks ties by first appearance. `Counter` also adds up: `c[key] += minutes` works even for a new key.

## 2. defaultdict

```python
from collections import defaultdict

history = defaultdict(list)
for v in views_log:
    history[v["user"]].append(v["title"])   # no "if key not in" needed
```

`defaultdict(int)` counts, `defaultdict(list)` groups, `defaultdict(set)` collects distinct values (e.g. active days per user).

## 3. heapq: top N without sorting everything

![Picking the top N values](/lessons/pyi-collections/heapq-top-n.svg)

```python
import heapq

heapq.nlargest(5, videos, key=lambda v: v["views"])
heapq.nsmallest(3, prices)
```

For millions of rows and a small N this is much cheaper than `sorted(...)[:5]`.

## 4. Sets for fast membership

`x in some_list` scans the list; `x in some_set` answers almost instantly. Convert once, before the loop:

```python
blocked = set(banned_users)
bots = sum(1 for u in views if u in blocked)
```

Set operations answer overlap questions: `a & b` (in both), `a - b` (only in a), `a | b` (in either).

## 5. Ranking

| Method | Equal values | Next rank |
|---|---|---|
| row number | different ranks | +1 |
| standard rank | same rank | skips (1, 1, 3) |
| dense rank | same rank | no gap (1, 1, 2) |

Dense rank: sort, then increase the rank only when the value changes. You will meet the same three in SQL window functions.

## 6. Generators: process data as a stream

A function with `yield` produces values one at a time instead of building a whole list:

```python
def batches(values, size):
    batch = []
    for v in values:
        batch.append(v)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch           # don't forget the last, shorter batch

for b in batches(log_rows, 1000):
    load(b)
```

Memory stays small whatever the input size.

## Key takeaways

- `Counter` counts and finds the most common; `defaultdict` groups without key checks.
- `heapq.nlargest` for top N; `set` for fast `in`.
- Know row number vs rank vs dense rank.
- `yield` turns a function into a generator for streaming work.
