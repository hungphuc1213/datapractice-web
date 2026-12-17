## Hướng dẫn giải

Hai bước: **Source** `orders_raw`, rồi **Choose Columns** với năm cột. Xóa năm cột còn lại (**Remove Columns**) cũng ra cùng bảng, nhưng Choose Columns vẫn đúng khi file xuất thêm cột mới.

## Lời giải mẫu

```json
{
  "steps": [
    {
      "op": "source",
      "table": "orders_raw"
    },
    {
      "op": "choose_columns",
      "columns": [
        "order_id",
        "order_date",
        "customer_id",
        "quantity",
        "status"
      ]
    }
  ]
}
```

## Lỗi hay gặp

- Thiếu cột status
