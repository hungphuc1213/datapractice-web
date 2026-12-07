# Python Basics: Variables, Types & Operators

Python is the language most data analysts use after SQL. In this course you write small **functions** that take business data and return an answer. This first lesson covers the building blocks: values, variables, types and arithmetic.

## 1. Values and variables

A variable is a name for a value. `=` stores the value on the right in the name on the left.

![Variables are names pointing at values](/lessons/pyb-basics/variables.svg)

```python
price = 45000        # an int (whole number)
vat_rate = 0.08      # a float (decimal number)
shop = "BeanBox"     # a str (text), in quotes
is_open = True       # a bool: True or False
discount = None      # None: "no value"
```

Names use lowercase and underscores (`cost_per_cup`), cannot start with a digit and are case-sensitive (`Price` ≠ `price`).

## 2. Types

Every value has a type. Check it with `type()`:

| Value | Type | Notes |
|---|---|---|
| `120` | `int` | whole numbers, any size |
| `0.08`, `3.0` | `float` | decimals; may have tiny rounding errors |
| `"120"` | `str` | text, even if it looks like a number |
| `True` | `bool` | result of comparisons |
| `None` | `NoneType` | a missing value |

**Converting types:** `int("120")` → `120`, `float("0.5")` → `0.5`, `str(155)` → `"155"`. Data exported from systems often stores numbers as text; `"120" + "35"` gives `"12035"`, not `155`.

## 3. Arithmetic operators

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+ - *` | add, subtract, multiply | `45000 * 3` | `135000` |
| `/` | division (always a float) | `7 / 2` | `3.5` |
| `//` | whole division | `7 // 2` | `3` |
| `%` | remainder | `7 % 2` | `1` |
| `**` | power | `1.005 ** 12` | `1.0617...` |

![Division, floor division and remainder](/lessons/pyb-basics/division.svg)

**Order of operations** is the same as in maths: `**`, then `* / // %`, then `+ -`. Use parentheses when in doubt: `price * (1 - pct / 100)` is not the same as `price * 1 - pct / 100`.

## 4. Rounding

- `round(x)` rounds to a whole number, `round(x, 2)` to 2 decimals.
- `math.ceil(x)` always rounds **up**, `math.floor(x)` always **down** (add `import math` at the top).
- Round the **final** result, not the intermediate steps, unless the task says otherwise.

```python
import math

round(37800.54)        # 37801
math.ceil(1250.3)      # 1251  -> "cups needed to break even"
0.1 + 0.2              # 0.30000000000000004 (float rounding error)
```

## 5. Functions in one minute

Every exercise asks you to complete a function:

```python
def order_total(price, qty):
    total = price * qty
    return total
```

- `def` starts the function, the names in parentheses are its **parameters**.
- The indented lines (4 spaces) are its body.
- `return` hands the result back. Without `return` the function gives `None`, even if you `print` something.

## 6. How exercises are graded

The grader calls your function with the data of Test cases 1-3 (public) and a hidden test, then compares what you **return** with the expected answer. `"155000"` (text) and `155000` (number) are different answers.

## Key takeaways

- Variables are names for values; every value has a type (`int`, `float`, `str`, `bool`, `None`).
- Convert text to numbers with `int()` / `float()` before calculating.
- `//` and `%` split a quantity into whole parts and a remainder.
- Use parentheses for clear formulas, and round only the final result.
- Always `return` the answer.
