## Approach

1. `LARGE(range, k)` returns the k-th largest value (`SMALL` the k-th smallest).
2. A2: `=LARGE(stores!$C$2:$C$9,1)+LARGE(stores!$C$2:$C$9,2)+LARGE(stores!$C$2:$C$9,3)`; B2: `=SUM(stores!$C$2:$C$9)`.
3. C2: `=ROUND(A2/B2,4)`, formatted as a percentage.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=LARGE(stores!$C$2:$C$9,1)+LARGE(stores!$C$2:$C$9,2)+LARGE(stores!$C$2:$C$9,3)",
  "B2": "=SUM(stores!$C$2:$C$9)",
  "C2": "=ROUND(A2/B2,4)"
}
```

## Common mistakes

- Adds the first three rows -> the list is not sorted; use LARGE(…, 1), (…, 2), (…, 3)
- Divides the total by the top 3 -> the share is top 3 ÷ total (below 1)
- Rounds to 2 decimals -> keep 4 decimals (0.4731 = 47.31%)

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
