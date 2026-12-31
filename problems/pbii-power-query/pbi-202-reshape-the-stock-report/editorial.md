## Walkthrough

Fill down before anything else, while the rows are still in the printed order: the order is what tells which warehouse an empty cell belongs to. Then remove the totals and unpivot. A category a warehouse does not store has empty cells, and unpivot drops them, so those rows simply do not exist in the result.

## Reference solution

```json
{
  "steps": [
    {
      "op": "source",
      "table": "stock_report"
    },
    {
      "op": "fill_down",
      "columns": [
        "warehouse"
      ]
    },
    {
      "op": "filter_rows",
      "column": "category",
      "condition": "not_equals",
      "value": "Total"
    },
    {
      "op": "unpivot_other_columns",
      "columns": [
        "warehouse",
        "category"
      ]
    },
    {
      "op": "rename_column",
      "column": "Attribute",
      "new_name": "month"
    },
    {
      "op": "rename_column",
      "column": "Value",
      "new_name": "stock_units"
    },
    {
      "op": "choose_columns",
      "columns": [
        "warehouse",
        "category",
        "month",
        "stock_units"
      ]
    }
  ]
}
```

## Common mistakes

- Total rows kept
- Fill Down missing: the warehouse is empty on most rows
