# Product List With Readable Column Aliases

> Topic: **SQL Basics: SELECT & Filtering** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **PawPantry**, an online pet-supplies shop. The `products` table is the catalog that the merchandising team maintains. The marketing team wants a simple list of every product with column names they can read easily in their spreadsheet.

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

- Return **every** product in the catalog (no filtering).
- Select only the four columns below and rename them with `AS` exactly as written in the Output section.
- Keep values as they are (do not round or replace anything).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product_id` | Product ID (keep the original name) |
| 2 | `item_name` | `product_name` |
| 3 | `unit_price_usd` | `price` |
| 4 | `pack_weight_g` | `weight_g` |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (21/21 rows)

| product_id | item_name | unit_price_usd | pack_weight_g |
|---|---|---|---|
| 1 | Cat Tree Tower | 89.99 | 12500 |
| 2 | Catnip Mice Trio | 6.49 | 60 |
| 3 | Dog Dental Chews | 12.99 | 340 |
| 4 | CAT WATER FOUNTAIN | 34.50 | 1800 |
| 5 | cat grooming glove | 9.99 | 120 |
| 6 | Parakeet Seed Mix | 7.25 | 1000 |
| 7 | Aquarium Gravel Blend | 15.00 | 5000 |
| 8 | Hamster Hideaway Hut | 18.75 | 450 |
| 9 | Kitty Cat Scratcher | 21.00 | 900 |
| 10 | Catalina Ceramic Bowl | 24.00 | 700 |
| 11 | Cat Litter Starter Bundle | 42.00 | 9000 |
| 12 | Dog Rope Tug | 8.99 | 250 |
| 13 | Goldfish Flakes | 4.50 | 50 |
| 14 | Canary Swing Perch | 11.20 | 150 |
| 15 | Rabbit Hay Bales | 13.40 | 2000 |
| 16 | Dog Orthopedic Bed | 129.00 | 4200 |
| 17 | Puppy Training Treats | 9.99 | 200 |
| 18 | Betta Leaf Hammock | 5.75 | 30 |
| 19 | Dog Salmon Jerky | 14.25 | 300 |
| 20 | Dog Cooling Mat | 39.00 | 1500 |
| 21 | Dog Paw Balm | 11.50 | 60 |

## Notes

- `AS` gives a column a new name in the result; it does not change the table.
- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
