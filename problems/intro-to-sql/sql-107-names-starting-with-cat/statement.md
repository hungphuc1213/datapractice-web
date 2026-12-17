# Product Names Starting With the Word "Cat"

> Topic: **SQL Basics: SELECT & Filtering** · Difficulty: **medium** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **PawPantry**, an online pet-supplies shop. The `products` table is the catalog that the merchandising team maintains. The search team is building a *Shop by pet* landing page. For the cat page they want every product whose name starts with the **word** "Cat", but single products only, no bundles.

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

- The name starts with the word `Cat` followed by a **space**, in **any letter case** (`Cat Bed`, `CAT BED`, `cat bed` all match).
- Names where `Cat` is only the beginning of a longer word do **not** match (e.g. `Catnip Mice`, `Catalina Bowl`, `Cats Cradle Toy`, `Cat-Proof Guard`).
- Names that merely contain "cat" later (e.g. `Kitty Cat Scratcher`) do **not** match.
- Exclude bundles: names that contain the word `bundle` anywhere, in **any letter case** (`Bundle`, `bundle`, `BUNDLE`).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product_id` | Product ID |
| 2 | `product_name` | Name exactly as stored |

**Sorting:** Not required (rows can be in any order).

## Example output on the sample data (3/3 rows)

| product_id | product_name |
|---|---|
| 1 | Cat Tree Tower |
| 4 | CAT WATER FOUNTAIN |
| 5 | cat grooming glove |

## Notes

- `LIKE` is case-sensitive: to compare without case, lower-case the column with `LOWER(...)` first. `%` matches any sequence of characters (including none).
- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
