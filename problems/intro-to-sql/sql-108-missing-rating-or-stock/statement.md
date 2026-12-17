# Recent Products With Missing Rating or Stock

> Topic: **SQL Basics: SELECT & Filtering** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **PawPantry**, an online pet-supplies shop. The `products` table is the catalog that the merchandising team maintains. The data quality team is cleaning up recent catalog entries. They want the products launched after 2020 that are missing either their rating or their stock count.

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

- Only products with `launch_year` **after 2020** (2020 itself is **not** included).
- Return a product if its `rating` is NULL, **or** its `stock_qty` is NULL, or both.
- A `stock_qty` of `0` is a real value (sold out), not a missing one.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product_id` | Product ID |
| 2 | `product_name` | Product name |
| 3 | `launch_year` | Launch year |
| 4 | `rating` | Rating (may be NULL) |
| 5 | `stock_qty` | Stock (may be NULL) |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (5/5 rows)

| product_id | product_name | launch_year | rating | stock_qty |
|---|---|---|---|---|
| 3 | Dog Dental Chews | 2022 | 4.4 | NULL |
| 4 | CAT WATER FOUNTAIN | 2023 | NULL | 22 |
| 8 | Hamster Hideaway Hut | 2021 | 4.7 | NULL |
| 13 | Goldfish Flakes | 2022 | NULL | NULL |
| 20 | Dog Cooling Mat | 2021 | NULL | 12 |

## Notes

- Use `IS NULL`; `= NULL` is never true.
- `AND` is evaluated before `OR`. Use parentheses when you combine them.
- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
