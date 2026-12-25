# Parse Names for Email Personalisation

> Course: **Power BI Fundamentals** · Topic: **Data Preparation with Power Query** · Difficulty: **medium** · Type: **Power Query**

## Context

The email platform personalises greetings from two separate fields. `customers_raw` stores a single `full_name`, which also needs cleaning first.

![The Split column menu of the Power Query Editor.](/pbi/pq-split-menu.webp)

## Requirements

- Clean `full_name` (**Trim**, **Capitalize Each Word**).
- **Split Column** `full_name` by the space delimiter **at the left-most delimiter** ("Nguyen Minh Anh" → "Nguyen" + "Minh Anh").
- Rename `full_name.1` → `family_name` and `full_name.2` → `other_names`.
- Keep `customer_id`, `family_name`, `other_names`.

## Output

The table the last step returns, with the columns `customer_id`, `family_name`, `other_names` (row order does not matter). Source tables: `customers_raw` (see the *Data* tab).

