## Approach

1. A cross-tab needs two moving labels: the region (left, column A) and the product line (top, row 1).
2. `$A2` fixes the column, `B$1` fixes the row: `=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A2,sales!$E$2:$E$31,B$1,sales!$J$2:$J$31,"No")`.
3. Fill B2 right to D2, then B2:D2 down to row 5. Click C4 to check: it should read `$A4` and `C$1`.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "B2": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A2,sales!$E$2:$E$31,B$1,sales!$J$2:$J$31,\"No\")",
  "C2": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A2,sales!$E$2:$E$31,C$1,sales!$J$2:$J$31,\"No\")",
  "D2": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A2,sales!$E$2:$E$31,D$1,sales!$J$2:$J$31,\"No\")",
  "B3": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A3,sales!$E$2:$E$31,B$1,sales!$J$2:$J$31,\"No\")",
  "C3": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A3,sales!$E$2:$E$31,C$1,sales!$J$2:$J$31,\"No\")",
  "D3": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A3,sales!$E$2:$E$31,D$1,sales!$J$2:$J$31,\"No\")",
  "B4": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A4,sales!$E$2:$E$31,B$1,sales!$J$2:$J$31,\"No\")",
  "C4": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A4,sales!$E$2:$E$31,C$1,sales!$J$2:$J$31,\"No\")",
  "D4": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A4,sales!$E$2:$E$31,D$1,sales!$J$2:$J$31,\"No\")",
  "B5": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A5,sales!$E$2:$E$31,B$1,sales!$J$2:$J$31,\"No\")",
  "C5": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A5,sales!$E$2:$E$31,C$1,sales!$J$2:$J$31,\"No\")",
  "D5": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A5,sales!$E$2:$E$31,D$1,sales!$J$2:$J$31,\"No\")"
}
```

## Common mistakes

- Writes A2 instead of $A2 -> filled to the right the region criteria becomes B2, C2 (numbers)
- Writes B1 instead of B$1 -> filled down the product-line criteria becomes B2, B3 (numbers)
- Keeps returned sales -> returned goods are not revenue

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
