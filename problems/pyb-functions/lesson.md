# Functions

A function packages steps under a name so you can reuse them, test them and read your code like a list of business rules: `commission(amount)`, `kpi_bonus(sales, target)`, `monthly_payout(reps)`.

## 1. Defining and calling

![The parts of a function](/lessons/pyb-functions/function-anatomy.svg)

```python
def commission(amount):
    """5% of the amount, rounded to whole đồng."""
    return round(amount * 0.05)

commission(80_000_000)    # 4000000
```

- **Parameters** are the names in the definition; **arguments** are the values you pass when calling.
- The optional text in triple quotes is a *docstring*: it says what the function does.

## 2. return vs print

`return` gives a value back to the caller and **ends the function**. `print` only shows text on the screen; a function without `return` gives `None`.

![return vs print](/lessons/pyb-functions/return-vs-print.svg)

```python
def bad(amount):
    print(amount * 0.05)     # shows the number...
bad(100) + 1                 # ...but returns None -> TypeError
```

Because `return` ends the function, a `return` inside a loop stops after the first item. Put it after the loop (same indentation as `for`) unless you want to stop early.

## 3. Default and keyword arguments

```python
def bonus(sales, rate=0.02):
    return round(sales * rate)

bonus(50_000_000)             # uses rate=0.02
bonus(50_000_000, rate=0.03)  # keyword argument: explicit and readable
```

Parameters with defaults come after those without.

## 4. Returning several values

Return a tuple (or a dict when names matter):

```python
def stats(sales):
    return (sum(sales), sum(sales) / len(sales), max(sales))

total, avg, best = stats(sales)
```

## 5. Scope

Variables created inside a function are **local**: they disappear when the function ends and do not change variables of the same name outside. Pass what a function needs as arguments and return the result instead of relying on global variables.

## 6. Small functions, composed

Split a long calculation into helpers and combine them:

```python
def tiered_commission(amount):
    first = min(amount, 50_000_000) * 0.03
    second = min(max(amount - 50_000_000, 0), 50_000_000) * 0.05
    third = max(amount - 100_000_000, 0) * 0.07
    return round(first + second + third)

def kpi_bonus(sales, target):
    return 2_000_000 if sales >= target else 0

def payout(rep):
    return rep["base"] + tiered_commission(rep["sales"]) + kpi_bonus(rep["sales"], rep["target"])
```

Each helper is easy to check on its own, and `payout` reads like the HR policy.

## 7. Guard clauses

Handle special cases first and return early:

```python
def attainment(actual, target):
    if target == 0:
        return None
    return round(actual / target, 3)
```

## Key takeaways

- `def name(params):` + indented body + `return value`.
- `return` ends the function; `print` returns nothing.
- Default arguments make parameters optional; keyword arguments make calls clear.
- Build big results from small, well-named helper functions.
