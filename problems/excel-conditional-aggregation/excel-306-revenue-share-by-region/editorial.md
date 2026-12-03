## Approach

1. Numerator: the region's kept revenue, as in the revenue-by-region problem: `SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A2,sales!$J$2:$J$31,"No")`.
2. Denominator: the same without the region condition: `SUMIFS(sales!$H$2:$H$31,sales!$J$2:$J$31,"No")`. It has no relative reference, so it is identical on every row.
3. `=ROUND(numerator/denominator,4)`, filled down to B5; check that the shares add up to 1.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "B2": "=ROUND(SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A2,sales!$J$2:$J$31,\"No\")/SUMIFS(sales!$H$2:$H$31,sales!$J$2:$J$31,\"No\"),4)",
  "B3": "=ROUND(SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A3,sales!$J$2:$J$31,\"No\")/SUMIFS(sales!$H$2:$H$31,sales!$J$2:$J$31,\"No\"),4)",
  "B4": "=ROUND(SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A4,sales!$J$2:$J$31,\"No\")/SUMIFS(sales!$H$2:$H$31,sales!$J$2:$J$31,\"No\"),4)",
  "B5": "=ROUND(SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A5,sales!$J$2:$J$31,\"No\")/SUMIFS(sales!$H$2:$H$31,sales!$J$2:$J$31,\"No\"),4)"
}
```

## Common mistakes

- Divides by the revenue of every sale -> the total must also exclude returns, otherwise the shares do not add up to 1
- Keeps returns in the region's revenue -> numerator and denominator must use the same sales
- Rounds to 2 decimals -> the share is kept to 4 decimals (0.1234 = 12.34%)

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
