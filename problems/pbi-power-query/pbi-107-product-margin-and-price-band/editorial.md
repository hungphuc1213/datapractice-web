## Walkthrough

The rules of a conditional column are read top-down and the first true one wins: test `< 500000` first, otherwise every Budget product would already match `< 2000000`.

## Reference solution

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

## Common mistakes

- rules in the wrong order
