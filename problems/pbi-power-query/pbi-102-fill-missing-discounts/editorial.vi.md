## Hướng dẫn giải

**Replace Values** trên `discount_pct` với *Value To Find* = `null` và *Replace With* = `0`. Nếu lọc bỏ các dòng trống thì mất đơn thật: discount trống nghĩa là "không giảm giá", không phải "không có đơn".

## Lời giải mẫu

```json
{
  "steps": [
    {
      "op": "source",
      "table": "orders_raw"
    },
    {
      "op": "replace_values",
      "column": "discount_pct",
      "find": null,
      "replace_with": 0
    },
    {
      "op": "choose_columns",
      "columns": [
        "order_id",
        "discount_pct"
      ]
    }
  ]
}
```

## Lỗi hay gặp

- Lọc bỏ các dòng discount trống
