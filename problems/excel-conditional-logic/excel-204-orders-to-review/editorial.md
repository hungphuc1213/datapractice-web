## Approach

1. `OR(test1, test2)` is TRUE when at least one test is TRUE.
2. In Excel a blank cell compares like 0, so `F2<=2` is TRUE for a blank. Guard it: `AND(orders!F2<>"",orders!F2<=2)`.
3. `=IF(OR(orders!G2="Cancelled",AND(orders!F2<>"",orders!F2<=2)),"Review","OK")`, then fill down.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=IF(OR(orders!G2=\"Cancelled\",AND(orders!F2<>\"\",orders!F2<=2)),\"Review\",\"OK\")",
  "A3": "=orders!A3",
  "B3": "=IF(OR(orders!G3=\"Cancelled\",AND(orders!F3<>\"\",orders!F3<=2)),\"Review\",\"OK\")",
  "A4": "=orders!A4",
  "B4": "=IF(OR(orders!G4=\"Cancelled\",AND(orders!F4<>\"\",orders!F4<=2)),\"Review\",\"OK\")",
  "A5": "=orders!A5",
  "B5": "=IF(OR(orders!G5=\"Cancelled\",AND(orders!F5<>\"\",orders!F5<=2)),\"Review\",\"OK\")",
  "A6": "=orders!A6",
  "B6": "=IF(OR(orders!G6=\"Cancelled\",AND(orders!F6<>\"\",orders!F6<=2)),\"Review\",\"OK\")",
  "A7": "=orders!A7",
  "B7": "=IF(OR(orders!G7=\"Cancelled\",AND(orders!F7<>\"\",orders!F7<=2)),\"Review\",\"OK\")",
  "A8": "=orders!A8",
  "B8": "=IF(OR(orders!G8=\"Cancelled\",AND(orders!F8<>\"\",orders!F8<=2)),\"Review\",\"OK\")",
  "A9": "=orders!A9",
  "B9": "=IF(OR(orders!G9=\"Cancelled\",AND(orders!F9<>\"\",orders!F9<=2)),\"Review\",\"OK\")",
  "A10": "=orders!A10",
  "B10": "=IF(OR(orders!G10=\"Cancelled\",AND(orders!F10<>\"\",orders!F10<=2)),\"Review\",\"OK\")",
  "A11": "=orders!A11",
  "B11": "=IF(OR(orders!G11=\"Cancelled\",AND(orders!F11<>\"\",orders!F11<=2)),\"Review\",\"OK\")",
  "A12": "=orders!A12",
  "B12": "=IF(OR(orders!G12=\"Cancelled\",AND(orders!F12<>\"\",orders!F12<=2)),\"Review\",\"OK\")",
  "A13": "=orders!A13",
  "B13": "=IF(OR(orders!G13=\"Cancelled\",AND(orders!F13<>\"\",orders!F13<=2)),\"Review\",\"OK\")"
}
```

## Common mistakes

- Requires a cancellation AND a low rating -> either reason alone is enough
- Uses rating < 2 -> a rating of 2 is a low rating too
- Does not exclude blank ratings -> Excel treats a blank as 0, so unrated orders look like bad ratings

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
