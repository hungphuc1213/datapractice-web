## Approach

1. `\D` matches any non-digit.
2. `re.fullmatch` checks that the whole string matches the pattern.

## Reference solution

```python
import re


def normalise(phone):
    digits = re.sub(r"\D", "", phone)
    if digits.startswith("84"):
        digits = "0" + digits[2:]
    if re.fullmatch(r"0[35789]\d{8}", digits):
        return digits
    return None


def normalise_phones(phones):
    return [normalise(p) for p in phones]
```

## Common mistakes

- does not check the 03/05/07/08/09 prefix
- keeps the 84 country code (11 digits are rejected)

## Try it yourself

Close this tab, rewrite `normalise_phones` from memory, **Run** it on the sample data and **Submit**.
