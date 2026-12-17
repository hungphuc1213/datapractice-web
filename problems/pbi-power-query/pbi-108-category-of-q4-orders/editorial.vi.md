## Hướng dẫn giải

Merge từ bảng đơn hàng (mỗi đơn một dòng) sang bảng sản phẩm: Left Outer giữ mọi đơn kể cả khi thiếu sản phẩm. Merge theo chiều ngược lại sẽ ra mỗi sản phẩm một dòng.

## Lời giải mẫu

```json
{
  "steps": [
    {
      "op": "source",
      "table": "orders_2025_q4"
    },
    {
      "op": "merge_queries",
      "table": "products",
      "left_on": [
        "product_id"
      ],
      "right_on": [
        "product_id"
      ],
      "join_kind": "left_outer",
      "expand": [
        "category"
      ],
      "prefix": false
    },
    {
      "op": "choose_columns",
      "columns": [
        "order_id",
        "category"
      ]
    }
  ]
}
```

## Lỗi hay gặp

- Expand nhầm subcategory
