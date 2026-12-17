# Catalog Report for the Merchandising Team

> Topic: **SQL Basics: SELECT & Filtering** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **PawPantry**, an online pet-supplies shop. The `products` table is the catalog that the merchandising team maintains. The merchandisers review recent products city by city. They want a clean view without blank cells where they would expect a value, sorted so that the best-rated products of each city come first.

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

- Only products with `launch_year >= 2020`.
- `origin_label`: the `origin_city`, or the text `'Unknown'` (capital U) when `origin_city` is NULL.
- `stock_on_hand`: the `stock_qty`, or `0` when `stock_qty` is NULL.
- `rating` is returned as stored (NULL stays NULL).
- Sort by:
  1. `origin_label` A→Z (so `'Unknown'` is sorted alphabetically **between** the other city names, e.g. after `'Tampere'` and before `'Valencia'`),
  2. then `rating` from highest to lowest, with products whose `rating` is NULL at the **end** of their city,
  3. then `product_id` ascending.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product_id` | Product ID |
| 2 | `product_name` | Product name |
| 3 | `origin_label` | City or `'Unknown'` |
| 4 | `rating` | Rating (may be NULL) |
| 5 | `stock_on_hand` | Stock or 0 |

**Sorting:** `origin_label` ASC, `rating` DESC with NULLs last, `product_id` ASC. **Row order is checked.**

## Example output on the sample data (17/17 rows)

| product_id | product_name | origin_label | rating | stock_on_hand |
|---|---|---|---|---|
| 16 | Dog Orthopedic Bed | Austin | 4.9 | 6 |
| 20 | Dog Cooling Mat | Austin | NULL | 12 |
| 15 | Rabbit Hay Bales | Denver | 4.6 | 55 |
| 19 | Dog Salmon Jerky | Denver | 4.6 | 0 |
| 3 | Dog Dental Chews | Denver | 4.4 | 0 |
| 21 | Dog Paw Balm | Denver | 4.4 | 30 |
| 11 | Cat Litter Starter Bundle | Lyon | 4.3 | 10 |
| 10 | Catalina Ceramic Bowl | Osaka | 4.4 | 16 |
| 4 | CAT WATER FOUNTAIN | Osaka | NULL | 22 |
| 13 | Goldfish Flakes | Osaka | NULL | 0 |
| 1 | Cat Tree Tower | Porto | 4.6 | 14 |
| 9 | Kitty Cat Scratcher | Porto | 4.6 | 35 |
| 8 | Hamster Hideaway Hut | Unknown | 4.7 | 0 |
| 17 | Puppy Training Treats | Unknown | 4.6 | 90 |
| 5 | cat grooming glove | Unknown | 4.1 | 0 |
| 18 | Betta Leaf Hammock | Vancouver | 4.0 | 25 |
| 7 | Aquarium Gravel Blend | Vancouver | 3.9 | 40 |

## Notes

- In PostgreSQL NULLs are treated as larger than any value: they come **last** in `ASC` and **first** in `DESC`, unless you write `NULLS FIRST` / `NULLS LAST`.
- `ORDER BY` may use a column alias defined in `SELECT`.
- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
