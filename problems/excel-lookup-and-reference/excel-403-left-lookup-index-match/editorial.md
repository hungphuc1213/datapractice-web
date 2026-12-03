## Approach

1. VLOOKUP can only return columns to the right of the key. INDEX/MATCH has no such limit.
2. `MATCH(tickets!B2,customers!$B$2:$B$13,0)` gives the position of the name in the list (1, 2, 3…).
3. `INDEX(customers!$A$2:$A$13, position)` returns the ID at that position: `=INDEX(customers!$A$2:$A$13,MATCH(tickets!B2,customers!$B$2:$B$13,0))`.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=tickets!A2",
  "B2": "=INDEX(customers!$A$2:$A$13,MATCH(tickets!B2,customers!$B$2:$B$13,0))",
  "A3": "=tickets!A3",
  "B3": "=INDEX(customers!$A$2:$A$13,MATCH(tickets!B3,customers!$B$2:$B$13,0))",
  "A4": "=tickets!A4",
  "B4": "=INDEX(customers!$A$2:$A$13,MATCH(tickets!B4,customers!$B$2:$B$13,0))",
  "A5": "=tickets!A5",
  "B5": "=INDEX(customers!$A$2:$A$13,MATCH(tickets!B5,customers!$B$2:$B$13,0))",
  "A6": "=tickets!A6",
  "B6": "=INDEX(customers!$A$2:$A$13,MATCH(tickets!B6,customers!$B$2:$B$13,0))",
  "A7": "=tickets!A7",
  "B7": "=INDEX(customers!$A$2:$A$13,MATCH(tickets!B7,customers!$B$2:$B$13,0))",
  "A8": "=tickets!A8",
  "B8": "=INDEX(customers!$A$2:$A$13,MATCH(tickets!B8,customers!$B$2:$B$13,0))",
  "A9": "=tickets!A9",
  "B9": "=INDEX(customers!$A$2:$A$13,MATCH(tickets!B9,customers!$B$2:$B$13,0))",
  "A10": "=tickets!A10",
  "B10": "=INDEX(customers!$A$2:$A$13,MATCH(tickets!B10,customers!$B$2:$B$13,0))",
  "A11": "=tickets!A11",
  "B11": "=INDEX(customers!$A$2:$A$13,MATCH(tickets!B11,customers!$B$2:$B$13,0))"
}
```

## Common mistakes

- INDEX reads the name column -> it returns the name you searched for; the ID is customers!A
- MATCH searches customers!B1:B13 (header included) while INDEX starts at row 2 -> every ID is one row off
- Uses relative ranges -> filled down they slide and lose the first customers

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
