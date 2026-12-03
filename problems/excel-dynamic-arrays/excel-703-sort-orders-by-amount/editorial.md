## Approach

1. `SORT(array, sort_index, sort_order)`: `sort_index` is the column number **inside the array**, `sort_order` 1 = ascending, -1 = descending.
2. `=SORT(sales!A2:E21,5,-1)` in A2.
3. The source data is not changed: the sorted copy lives on the Answer sheet.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=SORT(sales!A2:E21,5,-1)"
}
```

## Common mistakes

- Sorts by column 4 -> that is tickets; amount is the 5th column of A:E
- Sorts ascending -> the biggest orders must come first (-1)
- Sorts sales!B2:E21 -> the order_id column is lost and every column shifts left

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
