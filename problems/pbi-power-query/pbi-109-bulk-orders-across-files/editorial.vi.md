## Hướng dẫn giải

Append xếp chồng dòng của hai bảng theo tên cột. *Greater than or equal to* 5 giữ cả đơn đúng 5 sản phẩm, *greater than* sẽ bỏ mất các đơn này.

## Lời giải mẫu

```json
{
  "steps": [
    {
      "op": "source",
      "table": "orders_raw"
    },
    {
      "op": "append_queries",
      "tables": [
        "orders_2025_q4"
      ]
    },
    {
      "op": "remove_duplicates",
      "columns": []
    },
    {
      "op": "filter_rows",
      "column": "quantity",
      "condition": "greater_or_equal",
      "value": 5
    },
    {
      "op": "choose_columns",
      "columns": [
        "order_id",
        "quantity"
      ]
    }
  ]
}
```

## Lỗi hay gặp

- Chưa append quý 4
- Lọc > 5 thay vì >= 5
