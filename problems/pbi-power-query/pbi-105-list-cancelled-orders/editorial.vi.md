## Hướng dẫn giải

Làm sạch trước, lọc sau: lọc `equals Cancelled` trước khi Trim / Capitalize thì chỉ giữ được một cách viết. Power Query so sánh text chính xác từng ký tự (chữ hoa và khoảng trắng đều tính).

## Lời giải mẫu

```json
{
  "steps": [
    {
      "op": "source",
      "table": "orders_raw"
    },
    {
      "op": "remove_duplicates",
      "columns": []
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
      "op": "filter_rows",
      "column": "status",
      "condition": "equals",
      "value": "Cancelled"
    },
    {
      "op": "choose_columns",
      "columns": [
        "order_id",
        "customer_id",
        "status"
      ]
    }
  ]
}
```

## Lỗi hay gặp

- Lọc trước khi làm sạch
- Chưa xóa dòng trùng
