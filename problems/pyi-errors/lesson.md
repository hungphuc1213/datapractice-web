# Errors & Data Validation

Real data is dirty: empty cells, `"N/A"` amounts, new merchants with zero transactions. Good analysis code expects this, handles it on purpose and reports what it rejected instead of crashing or silently producing wrong numbers.

## 1. try / except

![Control flow of try / except / else / finally](/lessons/pyi-errors/try-except-flow.svg)

```python
try:
    rate = success / total
except ZeroDivisionError:
    rate = None
```

Python runs the `try` block; if the named exception happens, it jumps to `except`. Keep the `try` block small: only the line that can fail.

## 2. Catch the right exception

| Exception | Typical cause |
|---|---|
| `ValueError` | `int("N/A")`, a value of the right type but wrong content |
| `TypeError` | `int(None)`, `"a" + 1` |
| `KeyError` | `row["amout"]` (missing key) |
| `ZeroDivisionError` | dividing by 0 |

A bare `except:` catches **everything**, including your own typos. The code then "works" and returns `None` for every row. Always name the exception: `except ValueError:` or `except (ValueError, TypeError):`.

## 3. else and finally

```python
try:
    amount = int(text)
except ValueError:
    amount = None
else:
    print("parsed")     # only when no exception
finally:
    print("always runs")
```

## 4. Raising exceptions

A function that cannot do its job should **raise**, so the caller decides what to show:

```python
def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    return balance - amount
```

## 5. Custom exceptions

```python
class InsufficientBalance(Exception):
    pass

raise InsufficientBalance(f"balance {balance} < {amount}")
```

A custom class lets the caller catch exactly this business error: `except InsufficientBalance:`.

## 6. Validating rows

For data imports, check each rule in a fixed order and stop at the first problem:

![Splitting valid and invalid rows](/lessons/pyi-errors/validate-rows.svg)

```python
def check_row(r):
    if r["amount"] is None:
        return None, "missing_amount"
    try:
        amount = int(r["amount"])
    except ValueError:
        return None, "not_a_number"
    if amount < 0:
        return None, "negative"
    return amount, None
```

Return the reason with the row: a report that says *"12 rows rejected: 8 not_a_number, 4 negative"* is far more useful than a crash.

## Key takeaways

- Small `try` blocks, named exceptions.
- Never use a bare `except:`.
- `raise` errors when a function cannot do its job; define custom exceptions for business errors.
- Validate rules in order and record a reason for every rejected row.
