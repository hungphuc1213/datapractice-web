## Walkthrough

Clean before splitting: a leading space would give an empty family name. *Left-most delimiter* splits once, at the first space; *each occurrence* would give three columns and separate the middle name.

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
      "op": "split_column",
      "column": "full_name",
      "delimiter": " ",
      "at": "left_most"
    },
    {
      "op": "rename_column",
      "column": "full_name.1",
      "new_name": "family_name"
    },
    {
      "op": "rename_column",
      "column": "full_name.2",
      "new_name": "other_names"
    },
    {
      "op": "choose_columns",
      "columns": [
        "customer_id",
        "family_name",
        "other_names"
      ]
    }
  ]
}
```

## Common mistakes

- split at the right-most delimiter
