## Approach

1. `FIND("#", leads!K2)` = position of the #, wherever it is in the note.
2. `MID(text, start, 5)` takes 5 characters from start = that position + 1; `VALUE` turns them into a number.
3. `=IFERROR(VALUE(MID(leads!K2,FIND("#",leads!K2)+1,5)),0)`, filled down.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=leads!A2",
  "B2": "=IFERROR(VALUE(MID(leads!K2,FIND(\"#\",leads!K2)+1,5)),0)",
  "A3": "=leads!A3",
  "B3": "=IFERROR(VALUE(MID(leads!K3,FIND(\"#\",leads!K3)+1,5)),0)",
  "A4": "=leads!A4",
  "B4": "=IFERROR(VALUE(MID(leads!K4,FIND(\"#\",leads!K4)+1,5)),0)",
  "A5": "=leads!A5",
  "B5": "=IFERROR(VALUE(MID(leads!K5,FIND(\"#\",leads!K5)+1,5)),0)",
  "A6": "=leads!A6",
  "B6": "=IFERROR(VALUE(MID(leads!K6,FIND(\"#\",leads!K6)+1,5)),0)",
  "A7": "=leads!A7",
  "B7": "=IFERROR(VALUE(MID(leads!K7,FIND(\"#\",leads!K7)+1,5)),0)",
  "A8": "=leads!A8",
  "B8": "=IFERROR(VALUE(MID(leads!K8,FIND(\"#\",leads!K8)+1,5)),0)",
  "A9": "=leads!A9",
  "B9": "=IFERROR(VALUE(MID(leads!K9,FIND(\"#\",leads!K9)+1,5)),0)",
  "A10": "=leads!A10",
  "B10": "=IFERROR(VALUE(MID(leads!K10,FIND(\"#\",leads!K10)+1,5)),0)",
  "A11": "=leads!A11",
  "B11": "=IFERROR(VALUE(MID(leads!K11,FIND(\"#\",leads!K11)+1,5)),0)",
  "A12": "=leads!A12",
  "B12": "=IFERROR(VALUE(MID(leads!K12,FIND(\"#\",leads!K12)+1,5)),0)",
  "A13": "=leads!A13",
  "B13": "=IFERROR(VALUE(MID(leads!K13,FIND(\"#\",leads!K13)+1,5)),0)",
  "A14": "=leads!A14",
  "B14": "=IFERROR(VALUE(MID(leads!K14,FIND(\"#\",leads!K14)+1,5)),0)",
  "A15": "=leads!A15",
  "B15": "=IFERROR(VALUE(MID(leads!K15,FIND(\"#\",leads!K15)+1,5)),0)",
  "A16": "=leads!A16",
  "B16": "=IFERROR(VALUE(MID(leads!K16,FIND(\"#\",leads!K16)+1,5)),0)"
}
```

## Common mistakes

- Starts at FIND("#") instead of FIND("#")+1 -> the # is included and VALUE fails
- Keeps the digits as text -> order numbers are matched as numbers
- Does not catch notes without # -> FIND returns #VALUE!; show 0

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
