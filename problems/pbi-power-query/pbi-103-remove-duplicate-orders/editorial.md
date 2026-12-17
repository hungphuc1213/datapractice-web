## Walkthrough

Remove Duplicates compares the selected columns. With every column selected it removes only fully identical rows. Choosing the two columns first and removing duplicates afterwards would also merge two different orders that happen to share the same id and status.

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
      "op": "choose_columns",
      "columns": [
        "order_id",
        "status"
      ]
    }
  ]
}
```

## Common mistakes

- duplicates kept
