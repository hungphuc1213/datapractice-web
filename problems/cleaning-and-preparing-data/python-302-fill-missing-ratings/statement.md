# Fill Missing Ratings With the Median

> Topic: **Data Cleaning with pandas** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **QuickFix**, a (fictional) home-repair service in Vietnam. Bookings come from the app, the hotline and partner shops, and nobody validated the input. `bookings` has one row per booking and `technicians` lists the repair staff. The quality dashboard cannot show empty ratings. Missing ratings are filled with the median of the known ratings, and flagged.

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

- `rating_filled` = `technician_rating`, or the **median of all non-missing ratings** when it is missing.
- `was_missing` = `True` when the rating was filled, else `False`.
- Return every booking with `booking_id`, `rating_filled`, `was_missing`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `booking_id` | Booking ID |
| 2 | `rating_filled` | Rating or median |
| 3 | `was_missing` | True when filled |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (24/24 rows)

| booking_id | rating_filled | was_missing |
|---|---|---|
| 7000 | 3 | False |
| 7001 | 3.5 | True |
| 7002 | 2 | False |
| 7003 | 5 | False |
| 7004 | 3.5 | True |
| 7005 | 5 | False |
| 7006 | 3.5 | True |
| 7007 | 2 | False |
| 7008 | 3.5 | True |
| 7009 | 5 | False |
| 7010 | 3.5 | False |
| 7011 | 2 | False |
| 7012 | 3 | False |
| 7013 | 3.5 | True |
| 7014 | 3.5 | True |
| 7015 | 2 | False |
| 7016 | 3.5 | True |
| 7017 | 3.5 | False |
| 7018 | 4 | False |
| 7019 | 4.5 | False |
| 7020 | 3.5 | False |
| 7021 | 3.5 | True |
| 7072 | 5 | False |
| 7073 | 5 | False |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
