# Large Suppliers Outside the Coastal Region

> Topic: **SQL Basics: SELECT & Filtering** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **PawPantry**, an online pet-supplies shop. The `suppliers` table lists the companies that could manufacture PawPantry's private-label products. The sourcing team already works with many suppliers in the Coastal region. To spread the risk, they want a shortlist of large suppliers in the other regions.

## Data

**`suppliers`**

| Column | Type | Description |
|---|---|---|
| `supplier_id` | INTEGER | Supplier ID (primary key, unique) |
| `supplier_name` | TEXT | Supplier company name |
| `city` | TEXT | City of the supplier's main warehouse |
| `region` | TEXT | Sales region: `'North'`, `'South'`, `'Central'`, `'Coastal'` or `'West'` (never NULL) |
| `founded_year` | INTEGER | Year the supplier was founded |
| `employees` | INTEGER | Number of employees, may be NULL (unknown) |

## Requirements

- Return the suppliers whose `employees` is **strictly greater than 200** (exactly 200 is **not** enough)
- **and** whose `region` is **not** `'Coastal'`.
- Suppliers with an unknown (NULL) number of employees are not considered large and must not appear.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `supplier_id` | Supplier ID |
| 2 | `supplier_name` | Supplier name |
| 3 | `region` | Region |
| 4 | `employees` | Number of employees |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (4/4 rows)

| supplier_id | supplier_name | region | employees |
|---|---|---|---|
| 1 | Barkwell Foods | Central | 420 |
| 6 | Ridgeway Kennels Supply | Central | 230 |
| 8 | Northpine Grooming | North | 1200 |
| 11 | Oakhollow Toys | West | 201 |

## Notes

- `<>` (or `!=`) means *not equal* in SQL.
- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
