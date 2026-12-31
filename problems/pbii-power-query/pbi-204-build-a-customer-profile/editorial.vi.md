## Hướng dẫn giải

Trong cửa sổ Group By, chọn *Advanced* để thêm nhiều phép tính cùng lúc. Bước lọc phải đứng trước: sau khi group, cột `status` không còn nữa nên không thể tách đơn hủy ra được.

## Lời giải mẫu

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

## Lỗi hay gặp

- Tính cả đơn hủy và đơn trả
