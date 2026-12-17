## Hướng dẫn giải

Các điều kiện của conditional column được xét từ trên xuống, điều kiện đúng đầu tiên thắng: xét `< 500000` trước, nếu không thì mọi sản phẩm Budget đã khớp `< 2000000`.

## Lời giải mẫu

```json
{
  "steps": [
    {
      "op": "source",
      "table": "products"
    },
    {
      "op": "add_custom_column",
      "name": "margin",
      "formula": "[list_price] - [unit_cost]"
    },
    {
      "op": "add_conditional_column",
      "name": "price_band",
      "rules": [
        {
          "column": "list_price",
          "condition": "less_than",
          "value": 500000,
          "output": "Budget"
        },
        {
          "column": "list_price",
          "condition": "less_than",
          "value": 2000000,
          "output": "Mid-range"
        }
      ],
      "else_output": "Premium"
    },
    {
      "op": "choose_columns",
      "columns": [
        "product_id",
        "margin",
        "price_band"
      ]
    }
  ]
}
```

## Lỗi hay gặp

- Sai thứ tự điều kiện
