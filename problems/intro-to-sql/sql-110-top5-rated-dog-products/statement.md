# Top 5 Rated Dog Products (2019-2023)

> Topic: **SQL Basics: SELECT & Filtering** · Difficulty: **hard** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **PawPantry**, an online pet-supplies shop. The `products` table is the catalog that the merchandising team maintains. For a *Customer favourites* banner on the dog page, the homepage team needs the five best-rated dog products launched between 2019 and 2023.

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

- Only products with `pet_type = 'Dog'`.
- `launch_year` **from 2019 to 2023, both years included**.
- Products with no rating (NULL `rating`) cannot be ranked and must be excluded.
- Rank by `rating` from highest to lowest. **Tie-breakers**: if two products have the same `rating`, the **cheaper** product (smaller `price`) comes first; if they also have the same price, the smaller `product_id` comes first.
- Return only the first **5** products of that ranking (fewer if fewer products qualify).

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `product_id` | Product ID |
| 2 | `product_name` | Product name |
| 3 | `launch_year` | Launch year |
| 4 | `rating` | Rating |
| 5 | `price` | Price in USD |

**Sorting:** `rating` DESC, then `price` ASC, then `product_id` ASC. **Row order is checked.**

## Example output on the sample data (5/5 rows)

| product_id | product_name | launch_year | rating | price |
|---|---|---|---|---|
| 12 | Dog Rope Tug | 2019 | 4.6 | 8.99 |
| 17 | Puppy Training Treats | 2020 | 4.6 | 9.99 |
| 19 | Dog Salmon Jerky | 2023 | 4.6 | 14.25 |
| 21 | Dog Paw Balm | 2021 | 4.4 | 11.50 |
| 3 | Dog Dental Chews | 2022 | 4.4 | 12.99 |

## Notes

- `ORDER BY rating DESC` puts NULL values **first** in PostgreSQL, so they would take places in your top 5 unless you remove them.
- Use `LIMIT 5` after `ORDER BY`.
- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
