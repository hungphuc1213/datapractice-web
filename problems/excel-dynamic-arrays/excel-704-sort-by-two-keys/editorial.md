## Approach

1. `SORTBY(array, by_array1, order1, by_array2, order2…)` sorts by other ranges, which do not have to be part of the result.
2. `=SORTBY(sales!A2:B21,sales!C2:C21,1,sales!E2:E21,-1)`: city ascending, then amount descending.
3. Ties on the first key are broken by the second key.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=SORTBY(sales!A2:B21,sales!C2:C21,1,sales!E2:E21,-1)"
}
```

## Common mistakes

- Sorts by amount only -> the list must be grouped by city first
- Sorts the amounts ascending inside each city -> the biggest order of each city comes first
- Uses sales!C2:C20 as a key -> every by_array must have the same rows as the data (#VALUE!)

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
