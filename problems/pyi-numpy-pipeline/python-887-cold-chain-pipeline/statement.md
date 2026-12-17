# Cold-Chain Data Pipeline

> Topic: **NumPy & a Mini Data Pipeline** · Difficulty: **hard** · Exercise: **Mini case** · Language: **Python**

## Task

End-to-end: raw sensor readings → clean → per-warehouse KPIs. Next course you will redo it in pandas.

## Function

```python
def cold_chain_report(readings):
    ...
```

## Arguments

- **`readings`**: a list of dicts, one per row:
    - `warehouse` (str): warehouse code
    - `hour` (int): hour of the reading
    - `temp` (float): temperature (°C), empty if missing

## Requirements

- Group the readings by warehouse (any order in the input).
- Per warehouse: `readings` (rows), `missing` (empty temps), `mean` (of available temps, 2 decimals), `max`, `alerts` (available temps outside 2-8), `status` = `'CHECK'` if alerts > 2 or missing > 1, else `'OK'`.
- Return a list of dicts sorted by warehouse, keys in this order: warehouse, readings, missing, mean, max, alerts, status.

## Return

A list of dicts.

## Example (Test case 1)

```python
readings = [{'warehouse': 'WH-B', 'hour': 7, 'temp': 9.5},
 {'warehouse': 'WH-B', 'hour': 1, 'temp': None},
 {'warehouse': 'WH-B', 'hour': 3, 'temp': None},
 {'warehouse': 'WH-C', 'hour': 0, 'temp': 6.8}, ...]  # first 4 of 38

>>> cold_chain_report(readings)
[{'warehouse': 'WH-A',
  'readings': 14,
  'missing': 0,
  'mean': 8.01,
  'max': 10.2,
  'alerts': 6,
  'status': 'CHECK'},
 {'warehouse': 'WH-B',
  'readings': 10,
  'missing': 2,
  'mean': 8.86,
  'max': 10.1,
  'alerts': 6,
  'status': 'CHECK'},
 {'warehouse': 'WH-C',
  'readings': 14,
  'missing': 0,
  'mean': 5.67,
  'max': 8.7,
  'alerts': 1,
  'status': 'OK'}]
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
