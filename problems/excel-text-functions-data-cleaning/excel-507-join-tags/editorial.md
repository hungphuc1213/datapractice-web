## Approach

1. `TEXTJOIN(delimiter, ignore_empty, range)` joins a range: `TEXTJOIN(", ",TRUE,leads!G2:I2)`.
2. `COUNTA(leads!G2:I2)=0` is TRUE when the three tags are blank.
3. `=IF(COUNTA(leads!G2:I2)=0,"No tags",TEXTJOIN(", ",TRUE,leads!G2:I2))`, filled down.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=leads!A2",
  "B2": "=IF(COUNTA(leads!G2:I2)=0,\"No tags\",TEXTJOIN(\", \",TRUE,leads!G2:I2))",
  "A3": "=leads!A3",
  "B3": "=IF(COUNTA(leads!G3:I3)=0,\"No tags\",TEXTJOIN(\", \",TRUE,leads!G3:I3))",
  "A4": "=leads!A4",
  "B4": "=IF(COUNTA(leads!G4:I4)=0,\"No tags\",TEXTJOIN(\", \",TRUE,leads!G4:I4))",
  "A5": "=leads!A5",
  "B5": "=IF(COUNTA(leads!G5:I5)=0,\"No tags\",TEXTJOIN(\", \",TRUE,leads!G5:I5))",
  "A6": "=leads!A6",
  "B6": "=IF(COUNTA(leads!G6:I6)=0,\"No tags\",TEXTJOIN(\", \",TRUE,leads!G6:I6))",
  "A7": "=leads!A7",
  "B7": "=IF(COUNTA(leads!G7:I7)=0,\"No tags\",TEXTJOIN(\", \",TRUE,leads!G7:I7))",
  "A8": "=leads!A8",
  "B8": "=IF(COUNTA(leads!G8:I8)=0,\"No tags\",TEXTJOIN(\", \",TRUE,leads!G8:I8))",
  "A9": "=leads!A9",
  "B9": "=IF(COUNTA(leads!G9:I9)=0,\"No tags\",TEXTJOIN(\", \",TRUE,leads!G9:I9))",
  "A10": "=leads!A10",
  "B10": "=IF(COUNTA(leads!G10:I10)=0,\"No tags\",TEXTJOIN(\", \",TRUE,leads!G10:I10))",
  "A11": "=leads!A11",
  "B11": "=IF(COUNTA(leads!G11:I11)=0,\"No tags\",TEXTJOIN(\", \",TRUE,leads!G11:I11))",
  "A12": "=leads!A12",
  "B12": "=IF(COUNTA(leads!G12:I12)=0,\"No tags\",TEXTJOIN(\", \",TRUE,leads!G12:I12))",
  "A13": "=leads!A13",
  "B13": "=IF(COUNTA(leads!G13:I13)=0,\"No tags\",TEXTJOIN(\", \",TRUE,leads!G13:I13))",
  "A14": "=leads!A14",
  "B14": "=IF(COUNTA(leads!G14:I14)=0,\"No tags\",TEXTJOIN(\", \",TRUE,leads!G14:I14))",
  "A15": "=leads!A15",
  "B15": "=IF(COUNTA(leads!G15:I15)=0,\"No tags\",TEXTJOIN(\", \",TRUE,leads!G15:I15))",
  "A16": "=leads!A16",
  "B16": "=IF(COUNTA(leads!G16:I16)=0,\"No tags\",TEXTJOIN(\", \",TRUE,leads!G16:I16))"
}
```

## Common mistakes

- Uses CONCAT -> the tags are glued together (vipb2b); separate them with ', '
- Uses FALSE in TEXTJOIN -> a blank tag leaves ", ," in the text
- Does not handle leads without tags -> they must show "No tags", not an empty cell

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
