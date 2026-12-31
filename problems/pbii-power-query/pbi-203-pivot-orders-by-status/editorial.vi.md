## Hướng dẫn giải

Group trước để bảng chỉ còn `channel`, `status` và số đếm. Pivot giữ **mọi cột còn lại** làm khóa của dòng: nếu `order_id` vẫn còn, mỗi đơn sẽ nằm riêng một dòng. Và nếu bỏ qua bước làm sạch, `completed` với `COMPLETED` sẽ thành hai cột khác nhau.

## Lời giải mẫu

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

## Lỗi hay gặp

- Chưa làm sạch status: chỉ đếm được một cách viết
