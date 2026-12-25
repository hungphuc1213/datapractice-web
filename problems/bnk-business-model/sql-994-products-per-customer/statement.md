# Products per Customer

> Course: **Banking & Fintech Analytics** · Topic: **How a Bank Makes Money** · Difficulty: **easy** · Dialect: **PostgreSQL**

## Context

You are a Data Analyst at **Sen Bank**, a (fictional) retail bank. A customer with three products rarely leaves the bank. Management follows the cross-sell ratio for each segment.

## Data

**`customers`**

| Column | Type | Description |
|---|---|---|
| `customer_id` | INTEGER | customer |
| `segment` | TEXT | segment |

**`accounts`**

| Column | Type | Description |
|---|---|---|
| `account_id` | INTEGER | account |
| `customer_id` | INTEGER | owner |
| `product` | TEXT | 'current', 'card', 'loan' or 'savings'; a customer can hold several of the same |
| `status` | TEXT | 'active' or 'closed' |

## Requirements

- Count **different** products with at least one `active` account. Two cards are one product.
- `products_per_customer` = average over **all** customers of the segment, 2 decimals; a customer without a product counts as 0.
- `multi_product_pct` = share of customers with 2 or more products, 2 decimals.

## Output

Exact column names, in this order:

| # | Column | Description |
|---|---|---|
| 1 | `segment` | segment |
| 2 | `customers` | customers |
| 3 | `products_per_customer` | average number of products |
| 4 | `multi_product_pct` | % with 2 or more |

**Sorting:** By `segment` A→Z.

## Example output on the sample data (3/3 rows)

| segment | customers | products_per_customer | multi_product_pct |
|---|---|---|---|
| Affluent | 9 | 1.56 | 66.67 |
| Mass | 8 | 1.38 | 50 |
| Student | 10 | 1.8 | 80 |

## Notes

- Only `SELECT` / `WITH` statements are allowed (one statement).
- Your query is graded on Test cases 1-3 (public data, shown with the expected output after you submit) and on a hidden check with new, private data; do not hardcode values.
