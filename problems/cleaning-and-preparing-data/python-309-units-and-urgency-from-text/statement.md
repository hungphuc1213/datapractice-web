# Extract Units and Urgency From Service Notes

> Topic: **Data Cleaning with pandas** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **QuickFix**, a (fictional) home-repair service in Vietnam. Bookings come from the app, the hotline and partner shops, and nobody validated the input. `bookings` has one row per booking and `technicians` lists the repair staff. The service description hides two useful fields: how many units are serviced and whether the job is urgent.

This problem only uses the `bookings` table.

## Data

**`bookings`**

| Column | Type | Description |
|---|---|---|
| `booking_id` | int | Booking ID (unique). A booking re-sent by the app gets a new ID |
| `customer_name` | str | Customer name as typed: extra spaces, any letter case; may be missing or blank |
| `phone` | str | Phone as typed, e.g. `'0901 234 567'`, `'+84 901-234-567'`, `'(090) 1234567'`; may be missing |
| `city` | str | City as typed: `'Ho Chi Minh City'`, `'hcmc'`, `' Saigon '`, `'Ha Noi'`, `'hanoi'`...; may be missing or blank |
| `service_type` | str | Service description as typed, e.g. `'AC repair - 2 units'`, `'Plumbing (urgent)'` |
| `technician_id` | int | Assigned technician (`technicians.technician_id`); missing when not assigned yet |
| `booked_at` | datetime64 | Booking date |
| `price_text` | str | Quoted price as text: `'$1,250.00'`, `'850'`, `'1,200'`; invalid values such as `'N/A'`, `'call'`, `''` |
| `technician_rating` | float | Customer rating 1.0-5.0; missing when the customer did not rate |
| `status` | str | Status as typed: `'Completed'`, `'done '`, `'CANCELLED'`, `'canceled'`, `'pending'`, `'New'`... |

## Function

Write a function that receives the tables as DataFrames (parameter names = table names) and **returns a DataFrame**:

```python
def solve(bookings):
    ...
```

## Requirements

- `units` = the number written before the word `unit`/`units` (e.g. `'AC repair - 2 units'` → 2); **1** when no number is written.
- `is_urgent` = `True` when the text contains `urgent` in any letter case.
- Return every booking with `booking_id`, `service_type`, `units` (integer), `is_urgent`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `booking_id` | Booking ID |
| 2 | `service_type` | Original text |
| 3 | `units` | Units, 1 when not written |
| 4 | `is_urgent` | True when urgent |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (24/24 rows)

| booking_id | service_type | units | is_urgent |
|---|---|---|---|
| 7000 | Electrical wiring | 1 | False |
| 7001 | AC repair - 2 units | 2 | False |
| 7002 | AC repair - 4 units (urgent) | 4 | True |
| 7003 | AC repair - 4 units (urgent) | 4 | True |
| 7004 | Plumbing (urgent) | 1 | True |
| 7005 | plumbing | 1 | False |
| 7006 | Electrical (URGENT) | 1 | True |
| 7007 | plumbing | 1 | False |
| 7008 | AC cleaning - 3 units | 3 | False |
| 7009 | Washing machine repair | 1 | False |
| 7010 | plumbing | 1 | False |
| 7011 | AC cleaning - 3 units | 3 | False |
| 7012 | Electrical (URGENT) | 1 | True |
| 7013 | Water heater install | 1 | False |
| 7014 | Electrical wiring | 1 | False |
| 7015 | Electrical (URGENT) | 1 | True |
| 7016 | plumbing | 1 | False |
| 7017 | Electrical wiring | 1 | False |
| 7018 | AC repair - 1 unit | 1 | False |
| 7019 | Plumbing (urgent) | 1 | True |
| 7020 | AC repair - 4 units (urgent) | 4 | True |
| 7021 | AC repair - 2 units | 2 | False |
| 7072 | plumbing | 1 | False |
| 7073 | Washing machine repair | 1 | False |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
