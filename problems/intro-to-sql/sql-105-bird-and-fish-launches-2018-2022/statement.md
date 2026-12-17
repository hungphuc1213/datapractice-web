# Bird and Fish Products Launched 2018 to 2022

> Topic: **SQL Basics: SELECT & Filtering** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **PawPantry**, an online pet-supplies shop. The `products` table is the catalog that the merchandising team maintains. The category manager for birds and fish is reviewing how the range grew. She needs the bird and fish products launched over a five-year window.

## Data

**`products`**

| Column | Type | Description |
|---|---|---|
| `product_id` | INTEGER | Product ID (primary key, unique) |
| `product_name` | TEXT | Product name as listed on the shop (letter case varies, e.g. `Cat ...`, `CAT ...`, `cat ...`) |
| `brand` | TEXT | Brand name (never NULL) |
| `pet_type` | TEXT | Target pet: `'Dog'`, `'Cat'`, `'Bird'`, `'Fish'` or `'Small Pet'` (never NULL) |
| `category` | TEXT | Product category, e.g. `'Food'`, `'Toys'`, `'Habitat'` (never NULL) |
| `price` | NUMERIC(8,2) | Selling price in USD |
| `weight_g` | INTEGER | Shipping weight in grams |
| `rating` | NUMERIC(2,1) | Average customer rating from 1.0 to 5.0, NULL when the product has no reviews yet |
| `stock_qty` | INTEGER | Units in the warehouse, NULL when the last stock count is missing (0 means sold out) |
| `launch_year` | INTEGER | Year the product was added to the catalog |
| `origin_city` | TEXT | City where the product is made, may be NULL (unknown) |
| `discount_code` | TEXT | Active discount code, e.g. `'CLEAR90'`, `'STAFF50'`, `'SPRING10'`, or NULL (no discount) |

## Requirements

- `pet_type` is `'Bird'` **or** `'Fish'`.
- `launch_year` is **from 2018 to 2022, both years included**.
- Both conditions must hold for every returned product.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product_id` | Product ID |
| 2 | `product_name` | Product name |
| 3 | `pet_type` | Pet type |
| 4 | `launch_year` | Launch year |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (3/3 rows)

| product_id | product_name | pet_type | launch_year |
|---|---|---|---|
| 6 | Parakeet Seed Mix | Bird | 2018 |
| 13 | Goldfish Flakes | Fish | 2022 |
| 18 | Betta Leaf Hammock | Fish | 2021 |

## Notes

- `BETWEEN a AND b` includes both ends.
- `AND` is evaluated before `OR`. Use parentheses when you combine them.
- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
