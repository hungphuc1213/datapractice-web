## Hướng dẫn giải

Đưa hai bảng về cùng grain rồi mới nối. `refunds` có mỗi lần chi một dòng, `fact_orders` có mỗi đơn một dòng; sau Group By cả hai đều là mỗi đơn một dòng. Nếu merge trước, `sales_amount` bị lặp lại ở từng lần chi và mọi phép cộng về sau đều bị thừa.

## Lời giải mẫu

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

## Lỗi hay gặp

- Merge trước rồi mới cộng: sales_amount bị tính theo từng lần chi
