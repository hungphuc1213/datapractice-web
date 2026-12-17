## Walkthrough

Clean first, filter after: filtering `equals Cancelled` before Trim / Capitalize keeps only one of the spellings. Power Query compares text exactly (case and spaces count).

## Reference solution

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

## Common mistakes

- filter before cleaning
- duplicates kept
