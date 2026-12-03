# Count a keyword in reviews

> Topic: **Working with Strings** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

Marketing wants to know how often customers mention free shipping in their reviews.

## Function

```python
def count_keyword(reviews, keyword):
    ...
```

## Arguments

- **`reviews`**: a list of values (str): one customer review
- **`keyword`**: a single value (str): keyword to count, lower case

## Requirements

- Count every occurrence of `keyword` in all reviews together.
- Ignore letter case: `FreeShip` counts.
- Hint: `text.lower().count(keyword)`.

## Return

An `int`: the total count.

## Example (Test case 1)

```python
reviews = ['small ok small slow fast',
 'ok nice fast slow freeship nice',
 'great small big small beautiful',
 'fast beautiful bi freeship g fast beautiful great',
 'beauti FREESHIP ful small be FreeShip autiful n FREESHIP ice big slow big']
keyword = 'freeship'

>>> count_keyword(reviews, keyword)
5
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
