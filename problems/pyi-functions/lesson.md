# Functions in Depth

Beginner functions take a few values and return one. Real analysis code also passes functions around, builds them on the fly and must never surprise its caller. This topic covers the function features you meet in libraries such as pandas.

## 1. *args: any number of arguments

```python
def group_price(*prices):        # prices is a tuple
    total = sum(prices)
    return round(total * 0.9) if len(prices) >= 4 else total

group_price(90000, 75000)
group_price(*[90000, 90000, 75000, 65000])   # * unpacks a list into arguments
```

`**kwargs` does the same for keyword arguments (a dict).

## 2. The mutable default trap

Default values are created **once**, when the function is defined:

![The mutable default trap and its fix](/lessons/pyi-functions/mutable-default.svg)

```python
def book(seat, booked=[]):    # BUG: every call shares this list
    booked.append(seat)
    return booked

def book(seat, booked=None):  # fix
    if booked is None:
        booked = []
    booked.append(seat)
    return booked
```

## 3. Functions are values

You can store a function in a variable or pass it to another function:

```python
def apply_rule(prices, rule):
    return [round(rule(p)) for p in prices]

apply_rule(prices, lambda p: p * 0.8)          # 20% off
apply_rule(prices, lambda p: max(p - 10000, 0))
```

`lambda x: ...` is a short, unnamed function, handy as a `key` or a rule.

## 4. Closures: functions that make functions

![How a closure keeps outer variables](/lessons/pyi-functions/closure.svg)

```python
def make_discount(pct):
    def apply(price):
        return round(price * (1 - pct / 100))   # remembers pct
    return apply                                 # the function itself, not apply(...)

student = make_discount(20)
student(100000)    # 80000
```

## 5. Pure functions: don't mutate the input

A function that changes the dicts it receives breaks every report that uses the same data later. Return new objects instead:

```python
def with_fee(bookings):
    return [{**b, "total": (b["price"] + 5000) * b["tickets"]} for b in bookings]
```

`{**b, "total": ...}` copies `b` into a new dict and adds a key.

## 6. Keyword-only parameters

A bare `*` forces the following parameters to be named, so calls stay readable:

```python
def ticket_price(base, *, member=False, student=False):
    ...

ticket_price(90000, student=True)   # OK
ticket_price(90000, True)           # TypeError
```

## 7. Composing small functions

Large rules (a promotion engine, a payroll policy) become a few helpers plus a loop that applies them in order. Each helper can be tested alone.

## Key takeaways

- `*args` collects positional arguments; `*list` unpacks one.
- Never use a mutable default: use `None` and create the object inside.
- Pass functions as arguments; return inner functions to build closures.
- Prefer pure functions; use `*` for clear keyword-only flags.
