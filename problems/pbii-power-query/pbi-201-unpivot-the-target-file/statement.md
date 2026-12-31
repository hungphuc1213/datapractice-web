# Turn the Target File into a Table

> Course: **Intermediate Power BI** · Topic: **Advanced Power Query** · Difficulty: **easy** · Type: **Power Query**

## Context

Finance keeps the 2026 revenue targets in a planning file with one column per month. It is easy to read, but a model cannot relate twelve columns to a Date table. It needs one row per region and month.

The file (first columns):

| region | jan | feb | … |
|---|---|---|---|
| Central | 34,000,000 | 22,000,000 | … |

The table you need:

| region | month | target_amount |
|---|---|---|
| Central | jan | 34,000,000 |
| Central | feb | 22,000,000 |

## Requirements

- Start from `targets_2026`.
- Keep `region` and turn every month column into rows (**Unpivot Other Columns**).
- Rename `Attribute` → `month` and `Value` → `target_amount`.
- Keep `region`, `month`, `target_amount`.

## Output

The table the last step returns, with the columns `region`, `month`, `target_amount`, in this order (row order does not matter). Source tables: `targets_2026` (see the *Data* tab).

