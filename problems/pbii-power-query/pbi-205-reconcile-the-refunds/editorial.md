## Walkthrough

Bring both tables to the same grain before joining. `refunds` has one row per payment and `fact_orders` one row per order; after the Group By both have one row per order. Merging first repeats `sales_amount` on each payment, and any later sum of it is too high.

## Reference solution

```json
{
  "steps": [
    {
      "op": "source",
      "table": "refunds"
    },
    {
      "op": "group_by",
      "columns": [
        "order_id"
      ],
      "aggregations": [
        {
          "name": "payments",
          "operation": "count_rows"
        },
        {
          "name": "refunded",
          "operation": "sum",
          "column": "refund_amount"
        }
      ]
    },
    {
      "op": "merge_queries",
      "table": "fact_orders",
      "left_on": [
        "order_id"
      ],
      "right_on": [
        "order_id"
      ],
      "join_kind": "left_outer",
      "expand": [
        "sales_amount"
      ],
      "prefix": false
    },
    {
      "op": "add_custom_column",
      "name": "refund_rate",
      "formula": "[refunded] / [sales_amount]"
    },
    {
      "op": "choose_columns",
      "columns": [
        "order_id",
        "payments",
        "sales_amount",
        "refunded",
        "refund_rate"
      ]
    }
  ]
}
```

## Common mistakes

- merged first, then summed: sales_amount is counted once per payment
