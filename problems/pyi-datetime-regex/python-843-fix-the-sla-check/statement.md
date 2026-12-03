# Fix the SLA check

> Topic: **Dates, Times & Regular Expressions** · Difficulty: **medium** · Exercise: **Fix the bug** · Language: **Python**

## Task

The SLA report says a parcel delivered on 03/03 is on time for a promise of 28/02. The dates are compared as text.

The starter code runs but gives wrong results. Find the bug and fix it.

## Function

```python
def late_shipments(shipments):
    ...
```

## Arguments

- **`shipments`**: a list of dicts, one per row:
    - `parcel` (str): parcel id
    - `promised` (str): promised date DD/MM/YYYY
    - `delivered` (str): delivery date DD/MM/YYYY

## Requirements

- Return the ids of parcels delivered **after** the promised date.
- Parse the dates before comparing.

## Return

A list of parcel ids.

## Example (Test case 1)

```python
shipments = [{'parcel': 'P000', 'promised': '28/02/2026', 'delivered': '03/03/2026'},
 {'parcel': 'P002', 'promised': '23/06/2026', 'delivered': '22/06/2026'},
 {'parcel': 'P003', 'promised': '06/04/2026', 'delivered': '03/04/2026'},
 {'parcel': 'P004', 'promised': '14/04/2026', 'delivered': '13/04/2026'},
 {'parcel': 'P005', 'promised': '22/03/2026', 'delivered': '22/03/2026'}]

>>> late_shipments(shipments)
['P000']
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
