# First-response SLA report

> Topic: **Dates, Times & Regular Expressions** · Difficulty: **hard** · Exercise: **Mini case** · Language: **Python**

## Task

Support promises a first answer within 2 hours. Messages arrive unsorted.

## Function

```python
def sla_report(messages):
    ...
```

## Arguments

- **`messages`**: a list of dicts, one per row:
    - `ticket` (str): ticket id
    - `sender` (str): 'customer' or 'agent'
    - `sent_at` (str): time 'YYYY-MM-DD HH:MM'

## Requirements

- Each ticket starts with its customer message.
- First response = the earliest agent message; minutes between the two.
- Return `{'tickets': n, 'answered': n, 'avg_first_response_min': x (1 decimal), 'within_2h_pct': y (1 decimal, % of all tickets answered in ≤ 120 min)}`.

## Return

A dict.

## Example (Test case 1)

```python
messages = [{'ticket': 'K003', 'sender': 'customer', 'sent_at': '2026-03-11 08:54'},
 {'ticket': 'K002', 'sender': 'customer', 'sent_at': '2026-03-11 12:03'},
 {'ticket': 'K007', 'sender': 'customer', 'sent_at': '2026-03-10 10:21'},
 {'ticket': 'K005', 'sender': 'customer', 'sent_at': '2026-03-10 12:27'}, ...]  # first 4 of 13

>>> sla_report(messages)
{'tickets': 7, 'answered': 5, 'avg_first_response_min': 101.0, 'within_2h_pct': 57.1}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
