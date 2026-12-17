# Convert Price Text to Numbers

> Topic: **Data Cleaning with pandas** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **QuickFix**, a (fictional) home-repair service in Vietnam. Bookings come from the app, the hotline and partner shops, and nobody validated the input. `bookings` has one row per booking and `technicians` lists the repair staff. `price_text` mixes dollar signs, thousands separators and free text. Finance needs a real number.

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

- Remove `$` and `,` from `price_text`, then convert to a number with `pd.to_numeric(..., errors='coerce')`.
- Values that are not numbers after removing those characters (`'N/A'`, `'call'`, `''`) become **missing (NaN)**.
- Return every booking with `booking_id`, `price_text`, `price_usd`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `booking_id` | Booking ID |
| 2 | `price_text` | Original text |
| 3 | `price_usd` | Parsed price or NaN |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (24/24 rows)

| booking_id | price_text | price_usd |
|---|---|---|
| 7000 | $1,250.00 | 1250 |
| 7001 | N/A | NaN |
| 7002 | 1,200 | 1200 |
| 7003 | 1,875.25 | 1875.25 |
| 7004 | 1,875.25 | 1875.25 |
| 7005 | 850 | 850 |
| 7006 | NaN | NaN |
| 7007 | 2,000 | 2000 |
| 7008 | call | NaN |
| 7009 | 850 | 850 |
| 7010 | 1,875.25 | 1875.25 |
| 7011 | NaN | NaN |
| 7012 | NaN | NaN |
| 7013 | $420 | 420 |
| 7014 | 300.50 | 300.5 |
| 7015 | 650 | 650 |
| 7016 | $420 | 420 |
| 7017 | $95.5 | 95.5 |
| 7018 | 1,875.25 | 1875.25 |
| 7019 | 850 | 850 |
| 7020 | $420 | 420 |
| 7021 | 300.50 | 300.5 |
| 7072 | 850 | 850 |
| 7073 | 850 | 850 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
