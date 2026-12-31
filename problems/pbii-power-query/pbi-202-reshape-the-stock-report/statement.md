# Clean a Printed Stock Report

> Course: **Intermediate Power BI** · Topic: **Advanced Power Query** · Difficulty: **medium** · Type: **Power Query**

## Context

The warehouse team sends a report made for printing: the warehouse name appears once per block, every block ends with a `Total` row, and each month is a column. Loaded as it is, the totals would be counted twice.

One block of the report:

| warehouse | category | jan | … |
|---|---|---|---|
| Binh Duong | Electronics | 298 | … |
|  | Home & Kitchen | 488 | … |
|  | Total | 2,161 | … |

## Requirements

- Start from `stock_report`.
- Fill the empty `warehouse` cells with the name above (**Fill Down**).
- Remove the rows whose `category` is `Total`.
- Turn the month columns into rows, then rename `Attribute` → `month` and `Value` → `stock_units`.
- Keep `warehouse`, `category`, `month`, `stock_units`.

## Output

The table the last step returns, with the columns `warehouse`, `category`, `month`, `stock_units`, in this order (row order does not matter). Source tables: `stock_report` (see the *Data* tab).

