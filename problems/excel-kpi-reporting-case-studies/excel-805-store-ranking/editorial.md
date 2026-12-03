## Approach

1. `RANK.EQ(number, ref, order)`: order 0 (or omitted) ranks the biggest as 1.
2. `=RANK.EQ(stores!C2,stores!$C$2:$C$9,0)`.
3. Then `=IF(B2<=3,"Top 3","Others")`; fill down to row 9.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=stores!A2",
  "B2": "=RANK.EQ(stores!C2,stores!$C$2:$C$9,0)",
  "C2": "=IF(B2<=3,\"Top 3\",\"Others\")",
  "A3": "=stores!A3",
  "B3": "=RANK.EQ(stores!C3,stores!$C$2:$C$9,0)",
  "C3": "=IF(B3<=3,\"Top 3\",\"Others\")",
  "A4": "=stores!A4",
  "B4": "=RANK.EQ(stores!C4,stores!$C$2:$C$9,0)",
  "C4": "=IF(B4<=3,\"Top 3\",\"Others\")",
  "A5": "=stores!A5",
  "B5": "=RANK.EQ(stores!C5,stores!$C$2:$C$9,0)",
  "C5": "=IF(B5<=3,\"Top 3\",\"Others\")",
  "A6": "=stores!A6",
  "B6": "=RANK.EQ(stores!C6,stores!$C$2:$C$9,0)",
  "C6": "=IF(B6<=3,\"Top 3\",\"Others\")",
  "A7": "=stores!A7",
  "B7": "=RANK.EQ(stores!C7,stores!$C$2:$C$9,0)",
  "C7": "=IF(B7<=3,\"Top 3\",\"Others\")",
  "A8": "=stores!A8",
  "B8": "=RANK.EQ(stores!C8,stores!$C$2:$C$9,0)",
  "C8": "=IF(B8<=3,\"Top 3\",\"Others\")",
  "A9": "=stores!A9",
  "B9": "=RANK.EQ(stores!C9,stores!$C$2:$C$9,0)",
  "C9": "=IF(B9<=3,\"Top 3\",\"Others\")"
}
```

## Common mistakes

- Ranks ascending (order 1) -> rank 1 must be the highest revenue
- Uses a relative range -> filled down it shrinks to C3:C10, C4:C11… and drops the stores above
- Uses < 3 -> rank 3 is in the top 3

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
