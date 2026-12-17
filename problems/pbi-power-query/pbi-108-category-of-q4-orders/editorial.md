## Walkthrough

Merge from the orders (one row per order) to the products: Left Outer keeps every order even if a product were missing. Merging the other way round would give one row per product.

## Reference solution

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

## Common mistakes

- subcategory expanded instead of category
