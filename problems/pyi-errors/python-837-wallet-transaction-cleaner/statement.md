# Wallet transaction cleaner

> Topic: **Errors & Data Validation** · Difficulty: **hard** · Exercise: **Mini case** · Language: **Python**

## Task

Monthly reconciliation of PayNow wallets: clean the transactions and summarise them.

## Function

```python
def clean_summary(txns):
    ...
```

## Arguments

- **`txns`**: a list of dicts, one per row:
    - `txn_id` (str): transaction id
    - `user` (str): user id
    - `type` (str): topup / pay / refund, typed inconsistently
    - `amount` (str): amount as text (may be empty or invalid)

## Requirements

- Type: strip + lower; anything other than topup / pay / refund is a bad type.
- Amount: int, else a bad amount (check the type first).
- Return `{'clean': n, 'bad_type': n, 'bad_amount': n, 'topup': total, 'pay': total, 'refund': total, 'net': topup - pay + refund}`.

## Return

A dict.

## Example (Test case 1)

```python
txns = [{'txn_id': 'W0001', 'user': 'U05', 'type': 'PAY', 'amount': '411000'},
 {'txn_id': 'W0002', 'user': 'U03', 'type': 'TopUp ', 'amount': '109000'},
 {'txn_id': 'W0003', 'user': 'U07', 'type': 'TopUp ', 'amount': '138000'},
 {'txn_id': 'W0004', 'user': 'U09', 'type': 'TopUp ', 'amount': '280000'}, ...]  # first 4 of 27

>>> clean_summary(txns)
{'clean': 21,
 'bad_type': 4,
 'bad_amount': 2,
 'topup': 2671000,
 'pay': 1877000,
 'refund': 1314000,
 'net': 2108000}
```

## Notes

- **Return** the result; printing it is not enough (a function without `return` gives `None`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected result after you submit) and on a hidden check with new, private data: do not hardcode values from the example.
