## Walkthrough

**Left Anti** keeps the rows of the first table that have no match in the second. There is nothing to expand: by definition the other table has no value for these customers. Check the result with a count: dormant customers + customers with an order = all consumers.

## Reference solution

```json
{
  "steps": [
    {
      "op": "source",
      "table": "dim_customer"
    },
    {
      "op": "filter_rows",
      "column": "segment",
      "condition": "equals",
      "value": "Consumer"
    },
    {
      "op": "merge_queries",
      "table": "orders_2026_raw",
      "left_on": [
        "customer_id"
      ],
      "right_on": [
        "customer_id"
      ],
      "join_kind": "left_anti",
      "expand": [],
      "prefix": false
    },
    {
      "op": "choose_columns",
      "columns": [
        "customer_id",
        "full_name",
        "city"
      ]
    }
  ]
}
```

## Common mistakes

- Inner join: customers who did order
