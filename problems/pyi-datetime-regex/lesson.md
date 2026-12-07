# Dates, Times & Regular Expressions

Dates arrive as text in many formats, and the information you need is often buried in free text (chat messages, addresses, phone numbers). The `datetime` and `re` modules turn that text into values you can compute with.

## 1. Text → datetime → text

![Parsing and formatting dates](/lessons/pyi-datetime-regex/text-datetime-text.svg)

```python
from datetime import datetime, date

d = datetime.strptime("15/03/2026", "%d/%m/%Y")   # parse
d.strftime("%Y-%m-%d")                             # '2026-03-15'
date.fromisoformat("2026-03-15")                   # ISO text → date
```

Common codes: `%d` day, `%m` month, `%Y` 4-digit year, `%H:%M` hour and minute.

## 2. Never compare dates as text

`"03/03/2026" > "28/02/2026"` is `False`: text compares character by character, and `"0" < "2"`. Parse first, then compare. (ISO text `YYYY-MM-DD` happens to sort correctly, but parsing is still safer.)

## 3. timedelta: date arithmetic

```python
from datetime import timedelta

due = d + timedelta(days=3)
(delivered - promised).days                  # whole days
(reply - opened).total_seconds() / 60        # minutes
```

## 4. Weeks and business days

```python
year, week, weekday = date(2026, 1, 1).isocalendar()   # (2026, 1, 4)
f"{year}-W{week:02d}"                                   # '2026-W01'
date(2026, 3, 14).weekday()                             # 5 = Saturday (0 = Monday)
```

ISO weeks start on Monday and week 1 contains the first Thursday of the year, so the ISO year can differ from the calendar year around New Year. To count business days, step through the dates with `timedelta(days=1)` and skip weekends and holidays (keep holidays in a `set`).

## 5. Regular expressions

A regex is a pattern for text:

![Parts of a regular expression](/lessons/pyi-datetime-regex/regex-parts.svg)

| Pattern | Meaning |
|---|---|
| `\d` / `\D` | a digit / a non-digit |
| `{6}` | exactly 6 times |
| `+` / `*` | one or more / zero or more |
| `\b` | word boundary |
| `[35789]` | one of these characters |

```python
import re

re.findall(r"\bSS-\d{6}\b", "my parcel SS-482913 is late")   # ['SS-482913']
re.sub(r"\D", "", "+84 912 345 678")                          # '84912345678'
re.fullmatch(r"0[35789]\d{8}", "0912345678")                  # match object (truthy)
```

Write patterns as raw strings `r"..."` so backslashes stay as typed. Use `findall` to extract, `sub` to clean, `fullmatch` to validate a whole value.

## Key takeaways

- `strptime` reads, `strftime` writes; compare datetimes, not strings.
- Subtracting datetimes gives a `timedelta`.
- `isocalendar()` gives ISO weeks; `weekday()` < 5 means Monday-Friday.
- `re.findall` / `re.sub` / `re.fullmatch` extract, clean and validate text.
