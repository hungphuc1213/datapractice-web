# Volumetric Weight and Shipping Price

> Topic: **Transport Cost and COD** · Difficulty: **easy** · Tool: **Excel (formulas)**

## Context

You are a Data Analyst at **Vela Express**, a (fictional) logistics company. A van is full long before it is heavy. That is why carriers charge for space as well as for weight.

## Data

**Sheet `parcels`** — 9 parcels in rows 2-10

| Column | Name | Type | Description |
|---|---|---|---|
| A | `parcel` | text | Parcel |
| B | `weight_kg` | number (2 decimals) | Weight on the scale (kg) |
| C | `length_cm` | number (integer) | Length (cm) |
| D | `width_cm` | number (integer) | Width (cm) |
| E | `height_cm` | number (integer) | Height (cm) |

**Sheet `settings`** — one row (row 2)

| Column | Name | Type | Description |
|---|---|---|---|
| A | `divisor` | number (integer) | Volumetric divisor (cm³ per kg) |
| B | `base_kg` | number (integer) | Kilos included in the base price |
| C | `base_price` | number (integer) | Base price (VND) |
| D | `extra_per_kg` | number (integer) | Price of each further kilo (VND) |

## Answer sheet

Fill the highlighted cells **A2:D10** of the `Answer` sheet with formulas. Row 1 already holds the labels. One answer row per row of `parcels`; `parcel` is a reference to `parcels!A2`, `parcels!A3`…

## Requirements

- `volumetric_kg` = length × width × height ÷ `divisor`, 2 decimals. The chargeable weight is the **larger** of the scale weight and the volumetric weight.
- `chargeable_kg` is rounded **up** to a whole kilo.
- `price` = `base_price` + `extra_per_kg` for each kilo **above** `base_kg`.

## Output

Answer table (range A1:D10), exact column names in this order:

| # | Column | Description |
|---|---|---|
| 1 | `parcel` | Parcel |
| 2 | `volumetric_kg` | 2 decimals |
| 3 | `chargeable_kg` | whole kilos |
| 4 | `price` | VND |

**Row order:** Rows follow the data sheet (Answer row 2 = data row 2).

## Example output on the sample data (9/9 rows)

| parcel | volumetric_kg | chargeable_kg | price |
|---|---|---|---|
| P-01 | 0.96 | 5 | 35500 |
| P-02 | 18 | 18 | 94000 |
| P-03 | 2.39 | 9 | 53500 |
| P-04 | 3.42 | 4 | 31000 |
| P-05 | 0.5 | 5 | 35500 |
| P-06 | 4.7 | 8 | 49000 |
| P-07 | 0.4 | 1 | 22000 |
| P-08 | 3.17 | 8 | 49000 |
| P-09 | 2.57 | 4 | 31000 |

## Notes

- There are 3 test cases with the same layout (same number of rows) but different values; your formulas are recalculated on all three. Test case *n* focuses on requirement *n* above, and its data is chosen to expose the usual mistake for that requirement.
- Reference cells instead of typing numbers: typed numbers can only match one dataset.
- Required functions: `MAX`, `ROUNDUP` (an answer that does not use them is not accepted, even if the numbers match).
- Numbers are compared with a tolerance of 0.000001; round only where asked (`ROUND`).
