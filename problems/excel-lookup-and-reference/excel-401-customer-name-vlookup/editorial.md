## Approach

1. `VLOOKUP(key, table, column_number, FALSE)` finds the key in the **first** column of the table and returns the value of column n on that row.
2. `=VLOOKUP(orders!B2,customers!$A$2:$D$13,2,FALSE)`: key = customer_id of the order, column 2 = name.
3. Fill down to row 21. Without FALSE, VLOOKUP assumes a sorted list and may return a neighbour's name.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=VLOOKUP(orders!B2,customers!$A$2:$D$13,2,FALSE)",
  "A3": "=orders!A3",
  "B3": "=VLOOKUP(orders!B3,customers!$A$2:$D$13,2,FALSE)",
  "A4": "=orders!A4",
  "B4": "=VLOOKUP(orders!B4,customers!$A$2:$D$13,2,FALSE)",
  "A5": "=orders!A5",
  "B5": "=VLOOKUP(orders!B5,customers!$A$2:$D$13,2,FALSE)",
  "A6": "=orders!A6",
  "B6": "=VLOOKUP(orders!B6,customers!$A$2:$D$13,2,FALSE)",
  "A7": "=orders!A7",
  "B7": "=VLOOKUP(orders!B7,customers!$A$2:$D$13,2,FALSE)",
  "A8": "=orders!A8",
  "B8": "=VLOOKUP(orders!B8,customers!$A$2:$D$13,2,FALSE)",
  "A9": "=orders!A9",
  "B9": "=VLOOKUP(orders!B9,customers!$A$2:$D$13,2,FALSE)",
  "A10": "=orders!A10",
  "B10": "=VLOOKUP(orders!B10,customers!$A$2:$D$13,2,FALSE)",
  "A11": "=orders!A11",
  "B11": "=VLOOKUP(orders!B11,customers!$A$2:$D$13,2,FALSE)",
  "A12": "=orders!A12",
  "B12": "=VLOOKUP(orders!B12,customers!$A$2:$D$13,2,FALSE)",
  "A13": "=orders!A13",
  "B13": "=VLOOKUP(orders!B13,customers!$A$2:$D$13,2,FALSE)",
  "A14": "=orders!A14",
  "B14": "=VLOOKUP(orders!B14,customers!$A$2:$D$13,2,FALSE)",
  "A15": "=orders!A15",
  "B15": "=VLOOKUP(orders!B15,customers!$A$2:$D$13,2,FALSE)",
  "A16": "=orders!A16",
  "B16": "=VLOOKUP(orders!B16,customers!$A$2:$D$13,2,FALSE)",
  "A17": "=orders!A17",
  "B17": "=VLOOKUP(orders!B17,customers!$A$2:$D$13,2,FALSE)",
  "A18": "=orders!A18",
  "B18": "=VLOOKUP(orders!B18,customers!$A$2:$D$13,2,FALSE)",
  "A19": "=orders!A19",
  "B19": "=VLOOKUP(orders!B19,customers!$A$2:$D$13,2,FALSE)",
  "A20": "=orders!A20",
  "B20": "=VLOOKUP(orders!B20,customers!$A$2:$D$13,2,FALSE)",
  "A21": "=orders!A21",
  "B21": "=VLOOKUP(orders!B21,customers!$A$2:$D$13,2,FALSE)"
}
```

## Common mistakes

- Omits FALSE (approximate match) -> on a list that is not sorted VLOOKUP returns wrong names
- Uses a relative table -> filled down it slides to customers!A3:D14… and loses the first customers (#N/A)
- Returns column 3 -> that is the city; the name is the 2nd column of the table

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
