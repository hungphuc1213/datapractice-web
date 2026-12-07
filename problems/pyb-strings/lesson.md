# Working with Strings

Customer names, product codes, emails, addresses: much of business data is text. Cleaning and formatting text is one of the most common tasks of an analyst.

## 1. Strings, indexes and slices

A string is a sequence of characters. Each character has a position (index) starting at **0**; negative indexes count from the end.

![String indexes and slices](/lessons/pyb-strings/index-slice.svg)

```python
code = "HCM-00123-B"
code[0]      # 'H'
code[-1]     # 'B'
code[:3]     # 'HCM'      (from the start up to index 3, not included)
code[4:9]    # '00123'
code[-3:]    # '3-B'      (the last 3 characters)
len(code)    # 11
```

Strings are **immutable**: methods return a new string, they never change the original. Write `name = name.strip()` to keep the result.

## 2. Useful methods

| Method | Example | Result |
|---|---|---|
| `.strip()` | `"  an  ".strip()` | `'an'` (removes spaces at both ends) |
| `.lower()` / `.upper()` | `"HcM".upper()` | `'HCM'` |
| `.title()` | `"nguyen van an".title()` | `'Nguyen Van An'` |
| `.replace(a, b)` | `"1.250.000".replace(".", "")` | `'1250000'` |
| `.split(sep)` | `"HCM-001-B".split("-")` | `['HCM', '001', 'B']` |
| `sep.join(list)` | `" ".join(["An", "Le"])` | `'An Le'` |
| `.startswith(x)` | `"0912".startswith("09")` | `True` |
| `.count(x)` | `"ab ab".count("ab")` | `2` |
| `x in s` | `"@" in email` | `True` / `False` |

`.split()` **without an argument** splits on any run of spaces and drops empty parts, so `" ".join(name.split())` collapses multiple spaces into one.

## 3. Building text with f-strings

Put an `f` before the quotes and write expressions inside `{}`:

![Anatomy of an f-string](/lessons/pyb-strings/f-string.svg)

```python
name, qty, price = "Linen Shirt", 2, 390000
f"{name} x{qty}: {qty * price:,} đ"     # 'Linen Shirt x2: 780,000 đ'
f"{0.1234:.1%}"                           # '12.3%'
f"{3.14159:.2f}"                          # '3.14'
```

Format specs after `:` — `,` thousands separator, `.2f` two decimals, `.1%` percentage with one decimal.

## 4. Cleaning recipes

```python
" ".join(raw.split()).title()       # names: one space, capitalised words
email.strip().lower().split("@")[1] # domain of an email
"*" * (len(p) - 3) + p[-3:]         # mask a phone number, keep the last 3 digits
text.lower().count("freeship")      # count a keyword, ignoring case
```

## 5. Common mistakes

- Forgetting that methods return a new string (`name.strip()` alone does nothing).
- Comparing text without normalising case and spaces: `"Completed " != "completed"`.
- Concatenating numbers as text: `"120" + "35"` is `"12035"`.
- Slicing with fixed positions when parts have different lengths (`"HN"` vs `"HCM"`): prefer `split`.

## Key takeaways

- Index from 0; slices `s[a:b]` exclude `b`; negative indexes count from the end.
- `strip`, `lower/upper/title`, `split`, `join`, `replace` cover most cleaning work.
- f-strings build readable output; `{x:,}` and `{x:.1%}` format numbers.
- Normalise text before comparing or grouping.
