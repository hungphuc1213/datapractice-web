# Split Family and Given Names

> Course: **Power BI Fundamentals** · Topic: **Get Data & Power Query** · Difficulty: **medium** · Type: **Power Query**

## Context

The email tool greets customers by their given names, so it needs the family name apart from the rest.

## Requirements

- Clean `full_name` (**Trim**, **Capitalize Each Word**).
- **Split Column** `full_name` by the space delimiter **at the left-most delimiter** ("Nguyen Minh Anh" → "Nguyen" + "Minh Anh").
- Rename `full_name.1` → `family_name` and `full_name.2` → `other_names`.
- Keep `customer_id`, `family_name`, `other_names`.

## Output

The table the last step returns, with the columns `customer_id`, `family_name`, `other_names` (row order does not matter). Source tables: `customers_raw` (see the *Data* tab).

