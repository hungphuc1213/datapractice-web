# Catalog Size: Row and Distinct Counts

> Topic: **SQL Basics: SELECT & Filtering** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **PawPantry**, an online pet-supplies shop. The `products` table is the catalog that the merchandising team maintains. For the quarterly investor update, the CEO wants four quick numbers that show how varied the catalog is.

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

- Return **one row** with four counts over the whole `products` table.
- `total_products`: number of products (rows).
- `brand_count`: number of **different** brands.
- `origin_city_count`: number of **different** known origin cities (NULL is not a city).
- `rated_products`: number of products that have a rating (`rating` is not NULL).
- Values are compared exactly as stored (no trimming or case changes needed).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `total_products` | Number of products |
| 2 | `brand_count` | Number of distinct brands |
| 3 | `origin_city_count` | Number of distinct non-NULL origin cities |
| 4 | `rated_products` | Number of products with a rating |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (1/1 rows)

| total_products | brand_count | origin_city_count | rated_products |
|---|---|---|---|
| 21 | 7 | 7 | 18 |

## Notes

- `COUNT(*)` counts rows, `COUNT(col)` counts non-NULL values, `COUNT(DISTINCT col)` counts different non-NULL values.
- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
