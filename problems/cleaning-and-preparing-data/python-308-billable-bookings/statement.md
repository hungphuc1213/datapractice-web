# Billable Bookings

> Topic: **Data Cleaning with pandas** · Difficulty: **medium** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **QuickFix**, a (fictional) home-repair service in Vietnam. Bookings come from the app, the hotline and partner shops, and nobody validated the input. `bookings` has one row per booking and `technicians` lists the repair staff. Billing can only invoice bookings that have a customer name, an assigned technician and a valid price.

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

- `name` = `customer_name` stripped; blank names count as missing.
- `price_usd` = `price_text` parsed as in the price-parsing problem (remove `$` and `,`, `errors='coerce'`).
- Drop bookings where `name`, `technician_id` or `price_usd` is missing (`dropna(subset=...)`).
- `technician_id` must be an **integer** column in the result (`astype(int)`).
- Return `booking_id`, `name`, `technician_id`, `price_usd`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `booking_id` | Booking ID |
| 2 | `name` | Stripped name |
| 3 | `technician_id` | Technician (integer) |
| 4 | `price_usd` | Parsed price |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (13/13 rows)

| booking_id | name | technician_id | price_usd |
|---|---|---|---|
| 7002 | Do Thanh Long | 6 | 1200 |
| 7003 | Hoang Mai Linh | 3 | 1875.25 |
| 7009 | Do  Thanh Long | 4 | 850 |
| 7010 | pham minh duc | 2 | 1875.25 |
| 7013 | Truong Khanh Vy | 1 | 420 |
| 7014 | Le Hoang Cuong | 3 | 300.5 |
| 7015 | vo thu ha | 2 | 650 |
| 7017 | Truong Khanh Vy | 2 | 95.5 |
| 7018 | Bui Lan Anh | 3 | 1875.25 |
| 7019 | truong  khanh vy | 1 | 850 |
| 7020 | Dang  Quoc Huy | 2 | 420 |
| 7021 | Vo Thu Ha | 5 | 300.5 |
| 7073 | Do  Thanh Long | 4 | 850 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
