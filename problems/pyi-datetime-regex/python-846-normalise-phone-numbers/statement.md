# Normalise phone numbers

> Topic: **Dates, Times & Regular Expressions** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

Customers type phone numbers in many ways. SMS notifications need one standard format.

## Function

```python
def normalise_phones(phones):
    ...
```

## Arguments

- **`phones`**: a list of values (str): phone number as typed

## Requirements

- Keep only digits (`re.sub(r'\D', '', s)`).
- A leading `84` country code becomes `0`.
- Valid = 10 digits starting with 03, 05, 07, 08 or 09 → return them; otherwise `None`.

## Return

A list of str / None.

## Example (Test case 1)

```python
phones = ['+84 786 842 255', '0242271508', '0962716916', '0542-968-638', ...]  # first 4 of 7

>>> normalise_phones(phones)
['0786842255', None, '0962716916', '0542968638', None, '0593731907', '0323689180']
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
