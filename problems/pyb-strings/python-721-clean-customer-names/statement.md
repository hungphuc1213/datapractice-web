# Clean Customer Names

> Topic: **Working with Strings** · Difficulty: **easy** · Exercise: **Fill in the blanks** · Language: **Python**

## Task

Staff type customer names quickly: extra spaces between words and random capital letters.

The starter code has blanks `___`: replace each one so the function works.

## Function

```python
def clean_names(names):
    ...
```

## Arguments

- **`names`**: a list of values (str): customer name typed by staff

## Requirements

- Keep one space between words: `' '.join(name.split())`.
- Capitalise each word with `.title()`.
- Return a new list in the same order.

## Return

A list of cleaned names (str).

## Example (Test case 1)

```python
names = ['hoang  quan', 'HOANG LINH', '  dang  chi ', 'vo   dung', '  VO BINH ']

>>> clean_names(names)
['Hoang Quan', 'Hoang Linh', 'Dang Chi', 'Vo Dung', 'Vo Binh']
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
