# Clean Customer Names and Cities

> Course: **Power BI Fundamentals** · Topic: **Get Data & Power Query** · Difficulty: **medium** · Type: **Power Query**

## Context

The CRM team will import the customer list, but names are typed in every case with stray spaces and cities use several spellings.

| Spelling | Replace with |
|---|---|
| `HCM` | `Ho Chi Minh City` |
| `TP HCM` | `Ho Chi Minh City` |
| `Ho Chi Minh` | `Ho Chi Minh City` |
| `Hanoi` | `Ha Noi` |
| `HN` | `Ha Noi` |
| `Danang` | `Da Nang` |

## Requirements

- Start from `customers_raw`.
- `full_name`: **Trim**, then **Capitalize Each Word** ("  NGUYEN minh anh " → "Nguyen Minh Anh").
- `city`: replace each spelling above with its standard name (**Match entire cell contents** on), and empty cities (`null`) with `Unknown`.
- Keep `customer_id`, `full_name`, `city`.

## Output

The table the last step returns, with the columns `customer_id`, `full_name`, `city` (row order does not matter). Source tables: `customers_raw` (see the *Data* tab).

