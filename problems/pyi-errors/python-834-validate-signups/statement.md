# Validate Sign-Up Forms

> Topic: **Errors & Data Validation** · Difficulty: **medium** · Exercise: **Write the function** · Language: **Python**

## Task

Each sign-up form gets a list of problems so the app can show them to the user.

## Function

```python
def validate_forms(forms):
    ...
```

## Arguments

- **`forms`**: a list of dicts, one per row:
    - `email` (str): email (may be empty)
    - `phone` (str): phone (may be empty)
    - `age` (int): age (may be empty)

## Requirements

- `email`: missing, or no `@`, or nothing after `@` → problem `'email'`.
- `phone`: missing, or not exactly 10 digits → `'phone'`.
- `age`: missing, or outside 16-100 → `'age'`.
- Return one string per form: the problems joined by `','` in the order email, phone, age, or `'ok'`.

## Return

A list of strings.

## Example (Test case 1)

```python
forms = [{'email': 'dung@', 'phone': '0911042460', 'age': 15},
 {'email': 'an', 'phone': '0947321492', 'age': 18},
 {'email': 'ha@', 'phone': '0912', 'age': 101},
 {'email': 'dung@', 'phone': '0980350137', 'age': 101}, ...]  # first 4 of 9

>>> validate_forms(forms)
['email,age',
 'email',
 'email,phone,age',
 'email,age',
 'phone,age',
 'email',
 'age',
 'email,phone',
 'age']
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
