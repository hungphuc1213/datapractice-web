# Distinct Pet Type × Category Pairs

> Topic: **SQL Basics: SELECT & Filtering** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **PawPantry**, an online pet-supplies shop. The `products` table is the catalog that the merchandising team maintains. The site team is redesigning the navigation menu. For the *New arrivals* menu they need every combination of pet type and category that exists among recently launched products, each combination only once.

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

- Consider only products with `launch_year` **2022 or later** (2022 is included).
- Return each (`pet_type`, `category`) combination **once**, even if several products share it.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `pet_type` | Pet type |
| 2 | `category` | Category |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (9/9 rows)

| pet_type | category |
|---|---|
| Cat | Health |
| Small Pet | Food |
| Dog | Treats |
| Cat | Toys |
| Dog | Habitat |
| Fish | Habitat |
| Dog | Accessories |
| Cat | Habitat |
| Fish | Food |

## Notes

- `SELECT DISTINCT a, b` removes duplicate **rows**, i.e. duplicate combinations of `a` and `b`.
- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
