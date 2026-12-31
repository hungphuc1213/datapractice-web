## Walkthrough

Select the column that stays (`region`) and use **Unpivot Other Columns**. Selecting the twelve months and using **Unpivot Columns** gives the same table today. The difference shows later: when a new column arrives in the file, *Unpivot Other Columns* turns it into rows too, while a fixed list leaves it behind as an extra column.

## Reference solution

```json
{
  "steps": [
    {
      "op": "source",
      "table": "targets_2026"
    },
    {
      "op": "unpivot_other_columns",
      "columns": [
        "region"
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
      "new_name": "target_amount"
    },
    {
      "op": "choose_columns",
      "columns": [
        "region",
        "month",
        "target_amount"
      ]
    }
  ]
}
```

## Common mistakes

- only the first six months are unpivoted
