# Clean City Names

> Topic: **Data Cleaning with pandas** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **QuickFix**, a (fictional) home-repair service in Vietnam. Bookings come from the app, the hotline and partner shops, and nobody validated the input. `bookings` has one row per booking and `technicians` lists the repair staff. City names were typed freely. Marketing needs one official name per city.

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

- Build a key with `city.str.strip().str.lower()`.
- Map: `'ho chi minh city'`, `'hcmc'`, `'saigon'` → `'Ho Chi Minh City'`; `'ha noi'`, `'hanoi'` → `'Hanoi'`; `'da nang'`, `'danang'` → `'Da Nang'`; `'can tho'` → `'Can Tho'`.
- Missing or blank cities → `'Unknown'`.
- Return every booking with `booking_id`, `city_clean`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `booking_id` | Booking ID |
| 2 | `city_clean` | Official city name or 'Unknown' |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (24/24 rows)

| booking_id | city_clean |
|---|---|
| 7000 | Ho Chi Minh City |
| 7001 | Hanoi |
| 7002 | Ho Chi Minh City |
| 7003 | Unknown |
| 7004 | Hanoi |
| 7005 | Da Nang |
| 7006 | Ho Chi Minh City |
| 7007 | Hanoi |
| 7008 | Ho Chi Minh City |
| 7009 | Unknown |
| 7010 | Hanoi |
| 7011 | Da Nang |
| 7012 | Da Nang |
| 7013 | Unknown |
| 7014 | Can Tho |
| 7015 | Hanoi |
| 7016 | Hanoi |
| 7017 | Can Tho |
| 7018 | Ho Chi Minh City |
| 7019 | Da Nang |
| 7020 | Ho Chi Minh City |
| 7021 | Unknown |
| 7072 | Da Nang |
| 7073 | Unknown |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
