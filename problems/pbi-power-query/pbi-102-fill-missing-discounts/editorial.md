## Walkthrough

**Replace Values** on `discount_pct` with *Value To Find* = `null` and *Replace With* = `0`. Filtering the empty rows out instead would lose real orders: an empty discount means "no discount", not "no order".

## Reference solution

```json
{
  "steps": [
    {
      "op": "source",
      "table": "orders_raw"
    },
    {
      "op": "replace_values",
      "column": "discount_pct",
      "find": null,
      "replace_with": 0
    },
    {
      "op": "choose_columns",
      "columns": [
        "order_id",
        "discount_pct"
      ]
    }
  ]
}
```

## Common mistakes

- rows with an empty discount removed
