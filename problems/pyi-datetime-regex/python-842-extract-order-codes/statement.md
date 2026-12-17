# Extract Order Codes With Regex

> Topic: **Dates, Times & Regular Expressions** · Difficulty: **easy** · Exercise: **Write the function** · Language: **Python**

## Task

Customer messages mention tracking codes like `SS-482913`. Pull them out for the support tool.

## Function

```python
def order_codes(messages):
    ...
```

## Arguments

- **`messages`**: a list of values (str): customer chat message

## Requirements

- A code is `SS-` (upper case) followed by exactly 6 digits.
- Return every code of every message, in order (`re.findall`).
- `SS-12345` (5 digits), `ss-123456` and `SS 654321` are not codes.

## Return

A list of codes.

## Example (Test case 1)

```python
messages = ['SS-863579 late is parcel SS 654321 my Hi',
 'is my ss-123456 late Hi parcel',
 'parcel order is my Hi late',
 'parcel SS-985596 my Hi SS-12345 late is',
 'my SS-435913 order parcel is late Hi']

>>> order_codes(messages)
['SS-863579', 'SS-985596', 'SS-435913']
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
