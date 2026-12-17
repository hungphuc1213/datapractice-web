# Revenue by City After Cleaning (Full Pipeline)

> Topic: **Data Cleaning with pandas** · Difficulty: **hard** · Language: **Python (pandas)**

## Context

You are a Data Analyst at **QuickFix**, a (fictional) home-repair service in Vietnam. Bookings come from the app, the hotline and partner shops, and nobody validated the input. `bookings` has one row per booking and `technicians` lists the repair staff. Management wants completed revenue per city, computed only after every cleaning step.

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

1. Drop re-sent copies: duplicates on every column except `booking_id`, keep the smallest `booking_id`.
2. Clean `city` exactly as in the city-cleaning problem (missing or blank → `'Unknown'`).
3. Clean `status` exactly as in the status problem and keep only `'completed'` bookings.
4. Parse `price_text` (remove `$` and `,`, `errors='coerce'`) and drop bookings without a valid price.
5. Per clean city: `completed_jobs` (count) and `revenue_usd` (sum of prices, rounded to 2 decimals).
- Return `city`, `completed_jobs`, `revenue_usd`, sorted by `revenue_usd` from high to low, then `city`.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `city` | Clean city |
| 2 | `completed_jobs` | Completed bookings with a valid price |
| 3 | `revenue_usd` | Sum of prices, 2 decimals |

**Sorting:** `revenue_usd` descending, then `city` ascending. **Row order is checked.**

## Example output on the sample data (4/4 rows)

| city | completed_jobs | revenue_usd |
|---|---|---|
| Hanoi | 4 | 6400.5 |
| Ho Chi Minh City | 1 | 1250 |
| Da Nang | 1 | 850 |
| Can Tho | 1 | 300.5 |

## Notes

- Tables are loaded like `pd.read_csv`: an `int` column that has missing values arrives as `float64` with `NaN`; dates arrive as `datetime64`.
- The DataFrame index is ignored: keep group keys as **columns** (`reset_index()` or `as_index=False`).
- Your function is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
