## Walkthrough

Group first, so that the table only has `channel`, `status` and the count. Pivot keeps **every other column** as a row key: if `order_id` is still there, each order stays on its own row. And without the cleaning step, `completed` and `COMPLETED` would each become a column.

## Reference solution

```json
{
  "steps": [
    {
      "op": "source",
      "table": "orders_2026_raw"
    },
    {
      "op": "trim",
      "columns": [
        "status"
      ]
    },
    {
      "op": "capitalize_each_word",
      "columns": [
        "status"
      ]
    },
    {
      "op": "group_by",
      "columns": [
        "channel",
        "status"
      ],
      "aggregations": [
        {
          "name": "orders",
          "operation": "count_rows"
        }
      ]
    },
    {
      "op": "pivot_column",
      "column": "status",
      "values_column": "orders",
      "aggregation": "sum"
    },
    {
      "op": "choose_columns",
      "columns": [
        "channel",
        "Completed",
        "Cancelled",
        "Returned"
      ]
    }
  ]
}
```

## Common mistakes

- status not cleaned: only one spelling is counted
