## Walkthrough

One **Replace Values** step per spelling, each with *Match entire cell contents*: without it, `HCM` is also replaced inside `TP HCM`, giving `TP Ho Chi Minh City`. Then one more Replace Values with *find* = `null`.

## Reference solution

```json
{
  "steps": [
    {
      "op": "source",
      "table": "customers_raw"
    },
    {
      "op": "trim",
      "columns": [
        "full_name"
      ]
    },
    {
      "op": "capitalize_each_word",
      "columns": [
        "full_name"
      ]
    },
    {
      "op": "replace_values",
      "column": "city",
      "find": "HCM",
      "replace_with": "Ho Chi Minh City",
      "match_entire_cell": true
    },
    {
      "op": "replace_values",
      "column": "city",
      "find": "TP HCM",
      "replace_with": "Ho Chi Minh City",
      "match_entire_cell": true
    },
    {
      "op": "replace_values",
      "column": "city",
      "find": "Ho Chi Minh",
      "replace_with": "Ho Chi Minh City",
      "match_entire_cell": true
    },
    {
      "op": "replace_values",
      "column": "city",
      "find": "Hanoi",
      "replace_with": "Ha Noi",
      "match_entire_cell": true
    },
    {
      "op": "replace_values",
      "column": "city",
      "find": "HN",
      "replace_with": "Ha Noi",
      "match_entire_cell": true
    },
    {
      "op": "replace_values",
      "column": "city",
      "find": "Danang",
      "replace_with": "Da Nang",
      "match_entire_cell": true
    },
    {
      "op": "replace_values",
      "column": "city",
      "find": null,
      "replace_with": "Unknown"
    },
    {
      "op": "choose_columns",
      "columns": [
        "customer_id",
        "full_name",
        "city"
      ]
    }
  ]
}
```

## Common mistakes

- Match entire cell contents off: TP HCM becomes TP Ho Chi Minh City
- names trimmed but not capitalized
