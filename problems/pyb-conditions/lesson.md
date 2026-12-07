# Conditions & Logic

Business rules are conditions: free shipping above a threshold, a membership tier from yearly spend, an order approved only when paid. In Python they are written with `if`, `elif` and `else`.

## 1. Comparisons and booleans

Comparisons return `True` or `False`:

| Operator | Meaning |
|---|---|
| `==`, `!=` | equal, not equal (`=` assigns, `==` compares) |
| `<`, `<=`, `>`, `>=` | less / greater (or equal) |
| `in`, `not in` | membership: `"HCM" in cities` |
| `is None` | test for a missing value |

Combine them with `and`, `or`, `not`. **`and` is evaluated before `or`**, so `paid and in_stock or backorder` means `(paid and in_stock) or backorder`. Write the parentheses you mean: `paid and (in_stock or backorder)`.

## 2. if / elif / else

![if / elif / else checks top to bottom](/lessons/pyb-conditions/if-elif-else.svg)

```python
if spend >= 10_000_000:
    tier = "Gold"
elif spend >= 5_000_000:
    tier = "Silver"
else:
    tier = "Member"
```

- Python checks the conditions **from top to bottom and stops at the first true one**. Put the strictest threshold first; otherwise every Gold customer stops at the Silver test.
- The colon `:` and the 4-space indentation are required.
- `elif` and `else` are optional. Two **separate** `if`s are both checked; an `if/elif` chain runs at most one branch.

```python
# base fee from a chain, surcharge from a separate if
if zone == "inner":
    fee = 15000
elif zone == "outer":
    fee = 25000
else:
    fee = 40000
if weight > 3:
    fee += 10000
```

## 3. Boundaries

"From 300,000 đ" means `>= 300000`; "above 300,000 đ" means `> 300000`. Test cases always include values exactly on the boundary, because that is where `>` vs `>=` mistakes show.

![Inclusive and exclusive boundaries](/lessons/pyb-conditions/boundaries.svg)

## 4. Truthiness and None

In a condition, `0`, `0.0`, `""`, `[]`, `{}` and `None` count as false. This is convenient, but dangerous for numbers:

```python
qty = 0
if not qty:          # True for 0 AND for None: 0 is treated as "missing"
    ...
if qty is None:      # only a missing value
    ...
```

Check `None` first with `is None`: comparing `None < 0` raises a `TypeError`.

## 5. One-line conditions

```python
fee = 0 if value >= 300000 else 30000
```

Use it for short choices between two values; for three or more branches an `if/elif/else` block is clearer.

## 6. Choosing the best option

To pick the largest discount among several rules, start with a "best so far" and update it with separate `if`s:

```python
best_code, best = None, 0
if is_new and total >= 200_000 and 50_000 > best:
    best_code, best = "NEW50", 50_000
if items >= 5 and 30_000 > best:
    best_code, best = "MULTI", 30_000
```

## Key takeaways

- `if/elif` stops at the first true condition: order thresholds from strictest to loosest.
- Mind `>=` vs `>` at boundaries, and use parentheses with `and` / `or`.
- Use `is None` for missing values; `not x` also catches 0.
- Separate `if`s for independent rules, a chain for mutually exclusive cases.
