## Walkthrough

Two steps: **Source** `orders_raw`, then **Choose Columns** with the five columns. Removing the other five (**Remove Columns**) gives the same table, but Choose Columns keeps working when the export gains new columns.

## Reference solution

```json
{
  "steps": [
    {
      "op": "source",
      "table": "orders_raw"
    },
    {
      "op": "choose_columns",
      "columns": [
        "order_id",
        "order_date",
        "customer_id",
        "quantity",
        "status"
      ]
    }
  ]
}
```

## Common mistakes

- status column missing
