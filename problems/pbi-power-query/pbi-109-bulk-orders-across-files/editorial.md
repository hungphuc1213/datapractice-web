## Walkthrough

Append stacks the rows of both tables by column name. *Greater than or equal to* 5 keeps the orders of exactly 5 items, *greater than* would drop them.

## Reference solution

```json
{
  "steps": [
    {
      "op": "source",
      "table": "orders_raw"
    },
    {
      "op": "append_queries",
      "tables": [
        "orders_2025_q4"
      ]
    },
    {
      "op": "remove_duplicates",
      "columns": []
    },
    {
      "op": "filter_rows",
      "column": "quantity",
      "condition": "greater_or_equal",
      "value": 5
    },
    {
      "op": "choose_columns",
      "columns": [
        "order_id",
        "quantity"
      ]
    }
  ]
}
```

## Common mistakes

- Q4 not appended
- greater than 5 instead of >= 5
