# Products Eligible for the Newsletter Promo

> Topic: **SQL Basics: SELECT & Filtering** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **PawPantry**, an online pet-supplies shop. The `products` table is the catalog that the merchandising team maintains. Next week's newsletter targets owners of cats, birds and small pets. Products that are already on clearance or reserved for staff discounts must not be promoted.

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

- `pet_type` is one of `'Cat'`, `'Bird'`, `'Small Pet'`.
- `discount_code` is **not** `'CLEAR90'` (clearance) and **not** `'STAFF50'` (staff only).
- Products **without** a discount code (`discount_code` is NULL) **are eligible** and must be returned.
- Other codes such as `'SPRING10'` or `'WELCOME5'` are fine.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product_id` | Product ID |
| 2 | `product_name` | Product name |
| 3 | `pet_type` | Pet type |
| 4 | `discount_code` | Discount code (may be NULL) |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (7/7 rows)

| product_id | product_name | pet_type | discount_code |
|---|---|---|---|
| 1 | Cat Tree Tower | Cat | SPRING10 |
| 2 | Catnip Mice Trio | Cat | NULL |
| 6 | Parakeet Seed Mix | Bird | NULL |
| 8 | Hamster Hideaway Hut | Small Pet | NULL |
| 9 | Kitty Cat Scratcher | Cat | WELCOME5 |
| 11 | Cat Litter Starter Bundle | Cat | NULL |
| 15 | Rabbit Hay Bales | Small Pet | NULL |

## Notes

- `x NOT IN ('A', 'B')` is **NULL** (not true) when `x` is NULL, so such rows are filtered out unless you handle NULL explicitly.
- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
