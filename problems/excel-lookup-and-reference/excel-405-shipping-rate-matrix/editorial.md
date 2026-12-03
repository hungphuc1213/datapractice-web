## Approach

1. `INDEX(matrix, row_number, column_number)` returns one cell of a 2-D range.
2. Find the row with `MATCH(orders!E2,rates!$A$2:$A$5,0)` and the column with `MATCH(orders!F2,rates!$B$1:$D$1,0)`.
3. `=INDEX(rates!$B$2:$D$5,MATCH(…zone…),MATCH(…band…))`, filled down.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E2,rates!$A$2:$A$5,0),MATCH(orders!F2,rates!$B$1:$D$1,0))",
  "A3": "=orders!A3",
  "B3": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E3,rates!$A$2:$A$5,0),MATCH(orders!F3,rates!$B$1:$D$1,0))",
  "A4": "=orders!A4",
  "B4": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E4,rates!$A$2:$A$5,0),MATCH(orders!F4,rates!$B$1:$D$1,0))",
  "A5": "=orders!A5",
  "B5": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E5,rates!$A$2:$A$5,0),MATCH(orders!F5,rates!$B$1:$D$1,0))",
  "A6": "=orders!A6",
  "B6": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E6,rates!$A$2:$A$5,0),MATCH(orders!F6,rates!$B$1:$D$1,0))",
  "A7": "=orders!A7",
  "B7": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E7,rates!$A$2:$A$5,0),MATCH(orders!F7,rates!$B$1:$D$1,0))",
  "A8": "=orders!A8",
  "B8": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E8,rates!$A$2:$A$5,0),MATCH(orders!F8,rates!$B$1:$D$1,0))",
  "A9": "=orders!A9",
  "B9": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E9,rates!$A$2:$A$5,0),MATCH(orders!F9,rates!$B$1:$D$1,0))",
  "A10": "=orders!A10",
  "B10": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E10,rates!$A$2:$A$5,0),MATCH(orders!F10,rates!$B$1:$D$1,0))",
  "A11": "=orders!A11",
  "B11": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E11,rates!$A$2:$A$5,0),MATCH(orders!F11,rates!$B$1:$D$1,0))",
  "A12": "=orders!A12",
  "B12": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E12,rates!$A$2:$A$5,0),MATCH(orders!F12,rates!$B$1:$D$1,0))",
  "A13": "=orders!A13",
  "B13": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E13,rates!$A$2:$A$5,0),MATCH(orders!F13,rates!$B$1:$D$1,0))",
  "A14": "=orders!A14",
  "B14": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E14,rates!$A$2:$A$5,0),MATCH(orders!F14,rates!$B$1:$D$1,0))",
  "A15": "=orders!A15",
  "B15": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E15,rates!$A$2:$A$5,0),MATCH(orders!F15,rates!$B$1:$D$1,0))",
  "A16": "=orders!A16",
  "B16": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E16,rates!$A$2:$A$5,0),MATCH(orders!F16,rates!$B$1:$D$1,0))",
  "A17": "=orders!A17",
  "B17": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E17,rates!$A$2:$A$5,0),MATCH(orders!F17,rates!$B$1:$D$1,0))",
  "A18": "=orders!A18",
  "B18": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E18,rates!$A$2:$A$5,0),MATCH(orders!F18,rates!$B$1:$D$1,0))",
  "A19": "=orders!A19",
  "B19": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E19,rates!$A$2:$A$5,0),MATCH(orders!F19,rates!$B$1:$D$1,0))",
  "A20": "=orders!A20",
  "B20": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E20,rates!$A$2:$A$5,0),MATCH(orders!F20,rates!$B$1:$D$1,0))",
  "A21": "=orders!A21",
  "B21": "=INDEX(rates!$B$2:$D$5,MATCH(orders!E21,rates!$A$2:$A$5,0),MATCH(orders!F21,rates!$B$1:$D$1,0))"
}
```

## Common mistakes

- Swaps the two MATCH -> the zone position is used as a column and the band as a row
- Matches the band in rates!A1:D1 while INDEX starts at column B -> every rate is one column to the left
- Uses relative ranges -> filled down, the matrix and the zone list slide

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
