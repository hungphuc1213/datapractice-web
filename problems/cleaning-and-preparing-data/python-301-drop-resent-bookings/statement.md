# Remove Duplicate Re-Sent Bookings

> Topic: **Data Cleaning with pandas** · Difficulty: **easy** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **QuickFix**, a (fictional) home-repair service in Vietnam. Bookings come from the app, the hotline and partner shops, and nobody validated the input. `bookings` has one row per booking and `technicians` lists the repair staff. A bug in the app re-sends some bookings: the copy is identical except for a new `booking_id`.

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

- Two bookings are duplicates when **every column except `booking_id`** is identical (a missing value equals a missing value).
- Keep only the **first** booking of each duplicate group (the smallest `booking_id`), drop the copies.
- Return `booking_id`, `customer_name`, `status` of the kept bookings.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `booking_id` | Booking ID |
| 2 | `customer_name` | Name as stored |
| 3 | `status` | Status as stored |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (22/22 rows)

| booking_id | customer_name | status |
|---|---|---|
| 7000 |  | Completed |
| 7001 | hoang mai linh | canceled |
| 7002 | Do Thanh Long | pending |
| 7003 | Hoang Mai Linh | on hold |
| 7004 | HOANG MAI LINH | done |
| 7005 | Le Hoang Cuong | Completed |
| 7006 | Dang Quoc Huy | COMPLETE |
| 7007 | Hoang  Mai Linh | COMPLETE |
| 7008 | Phan  Bao Chau | Completed |
| 7009 | Do  Thanh Long | New |
| 7010 | pham minh duc | Completed |
| 7011 | LE HOANG CUONG | Cancel |
| 7012 | Phan  Bao Chau | on hold |
| 7013 | Truong Khanh Vy | Cancel |
| 7014 | Le Hoang Cuong | COMPLETE |
| 7015 | vo thu ha | Done |
| 7016 | NaN | CANCELLED |
| 7017 | Truong Khanh Vy | on hold |
| 7018 | Bui Lan Anh | pending |
| 7019 | truong  khanh vy | CANCELLED |
| 7020 | Dang  Quoc Huy | pending |
| 7021 | Vo Thu Ha | pending |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
