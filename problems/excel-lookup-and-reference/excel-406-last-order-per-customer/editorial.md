## Approach

1. XLOOKUP's arguments: `XLOOKUP(key, lookup, return, if_not_found, match_mode, search_mode)`.
2. `match_mode` 0 = exact, `search_mode` -1 = start from the last row.
3. `=XLOOKUP(customers!A2,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)`, filled down to row 13.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=customers!A2",
  "B2": "=XLOOKUP(customers!A2,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)",
  "A3": "=customers!A3",
  "B3": "=XLOOKUP(customers!A3,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)",
  "A4": "=customers!A4",
  "B4": "=XLOOKUP(customers!A4,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)",
  "A5": "=customers!A5",
  "B5": "=XLOOKUP(customers!A5,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)",
  "A6": "=customers!A6",
  "B6": "=XLOOKUP(customers!A6,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)",
  "A7": "=customers!A7",
  "B7": "=XLOOKUP(customers!A7,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)",
  "A8": "=customers!A8",
  "B8": "=XLOOKUP(customers!A8,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)",
  "A9": "=customers!A9",
  "B9": "=XLOOKUP(customers!A9,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)",
  "A10": "=customers!A10",
  "B10": "=XLOOKUP(customers!A10,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)",
  "A11": "=customers!A11",
  "B11": "=XLOOKUP(customers!A11,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)",
  "A12": "=customers!A12",
  "B12": "=XLOOKUP(customers!A12,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)",
  "A13": "=customers!A13",
  "B13": "=XLOOKUP(customers!A13,orders!$B$2:$B$21,orders!$A$2:$A$21,0,0,-1)"
}
```

## Common mistakes

- Searches from the top -> returns the customer's FIRST order; the orders are sorted by date, the latest is the last match
- Has no if_not_found -> a customer without orders shows #N/A instead of 0
- Uses relative ranges -> filled down they slide past the first orders

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
