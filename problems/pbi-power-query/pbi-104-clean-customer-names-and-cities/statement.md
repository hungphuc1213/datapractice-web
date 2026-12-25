# Standardise Customer Master Data

> Course: **Power BI Fundamentals** · Topic: **Data Preparation with Power Query** · Difficulty: **medium** · Type: **Power Query**

## Context

The CRM migration needs clean customer master data. Names mix upper and lower case with stray spaces, and one city appears under several spellings.

| Spelling | Replace with |
|---|---|
| `HCM` | `Ho Chi Minh City` |
| `TP HCM` | `Ho Chi Minh City` |
| `Ho Chi Minh` | `Ho Chi Minh City` |
| `Hanoi` | `Ha Noi` |
| `HN` | `Ha Noi` |
| `Danang` | `Da Nang` |

![The raw customers: random upper case, spaces, empty cities.](/pbi/pq-quality.webp)

## Requirements

- Start from `customers_raw`.
- `full_name`: **Trim**, then **Capitalize Each Word** ("  NGUYEN minh anh " → "Nguyen Minh Anh").
- `city`: replace each spelling above with its standard name (**Match entire cell contents** on), and empty cities (`null`) with `Unknown`.
- Keep `customer_id`, `full_name`, `city`.

## Output

The table the last step returns, with the columns `customer_id`, `full_name`, `city` (row order does not matter). Source tables: `customers_raw` (see the *Data* tab).

