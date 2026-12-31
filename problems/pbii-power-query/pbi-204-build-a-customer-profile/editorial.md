## Walkthrough

In the Group By window, choose *Advanced* to add several aggregations at once. The filter has to come first: after grouping, `status` no longer exists and a cancelled order can no longer be told apart.

## Reference solution

```json
{
  "steps": [
    {
      "op": "source",
      "table": "fact_orders"
    },
    {
      "op": "filter_rows",
      "column": "status",
      "condition": "equals",
      "value": "Completed"
    },
    {
      "op": "group_by",
      "columns": [
        "customer_id"
      ],
      "aggregations": [
        {
          "name": "orders",
          "operation": "count_rows"
        },
        {
          "name": "first_order",
          "operation": "min",
          "column": "order_date"
        },
        {
          "name": "last_order",
          "operation": "max",
          "column": "order_date"
        },
        {
          "name": "revenue",
          "operation": "sum",
          "column": "sales_amount"
        }
      ]
    }
  ]
}
```

## Common mistakes

- cancelled and returned orders counted
