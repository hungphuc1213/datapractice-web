# Normalize Phone Numbers

> Topic: **Data Cleaning with pandas** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **QuickFix**, a (fictional) home-repair service in Vietnam. Bookings come from the app, the hotline and partner shops, and nobody validated the input. `bookings` has one row per booking and `technicians` lists the repair staff. The SMS system needs every phone in one format: 10 digits starting with `0`.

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

- Keep only the digits of `phone` (`str.replace(r'\D', '', regex=True)`).
- A number starting with the country code `84` and 11 digits long becomes `0` + the rest (e.g. `'84901234567'` → `'0901234567'`).
- `phone_clean` is the result when it has exactly **10 digits and starts with `0`**, otherwise **missing (NaN)** (also when `phone` is missing).
- Return every booking with `booking_id`, `phone`, `phone_clean`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `booking_id` | Booking ID |
| 2 | `phone` | Original phone |
| 3 | `phone_clean` | 10-digit phone or NaN |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (24/24 rows)

| booking_id | phone | phone_clean |
|---|---|---|
| 7000 | 0984.687.885 | 0984687885 |
| 7001 | +84 901-234-567 | 0901234567 |
| 7002 | (090) 1234567 | 0901234567 |
| 7003 | 0901 23 45 | NaN |
| 7004 | 84938544728 | 0938544728 |
| 7005 | 84949977760 | 0949977760 |
| 7006 | 0976 895 791 | 0976895791 |
| 7007 | +84 904-719-788 | 0904719788 |
| 7008 | 84990989297 | 0990989297 |
| 7009 | +84 981-932-198 | 0981932198 |
| 7010 | 0981 778 003 | 0981778003 |
| 7011 | 0986 408 659 | 0986408659 |
| 7012 | 0919 670 403 | 0919670403 |
| 7013 | (091) 0264735 | 0910264735 |
| 7014 | 84924533616 | 0924533616 |
| 7015 | +84 974-073-921 | 0974073921 |
| 7016 | NaN | NaN |
| 7017 | +84 905-872-396 | 0905872396 |
| 7018 | NaN | NaN |
| 7019 | 0974 552 358 | 0974552358 |
| 7020 | (095) 8193877 | 0958193877 |
| 7021 | (099) 8368728 | 0998368728 |
| 7072 | 84949977760 | 0949977760 |
| 7073 | +84 981-932-198 | 0981932198 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
