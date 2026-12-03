## Approach

1. Strip the unit and the separator: `SUBSTITUTE(SUBSTITUTE(leads!F2," USD",""),",","")` -> "1250.50" (still text).
2. `VALUE(…)` converts that text into the number 1250.5.
3. `=IF(leads!F2="",0,VALUE(…))`, filled down. Check with `=SUM(B2:B16)` that it now adds up.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=leads!A2",
  "B2": "=IF(leads!F2=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F2,\" USD\",\"\"),\",\",\"\")))",
  "A3": "=leads!A3",
  "B3": "=IF(leads!F3=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F3,\" USD\",\"\"),\",\",\"\")))",
  "A4": "=leads!A4",
  "B4": "=IF(leads!F4=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F4,\" USD\",\"\"),\",\",\"\")))",
  "A5": "=leads!A5",
  "B5": "=IF(leads!F5=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F5,\" USD\",\"\"),\",\",\"\")))",
  "A6": "=leads!A6",
  "B6": "=IF(leads!F6=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F6,\" USD\",\"\"),\",\",\"\")))",
  "A7": "=leads!A7",
  "B7": "=IF(leads!F7=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F7,\" USD\",\"\"),\",\",\"\")))",
  "A8": "=leads!A8",
  "B8": "=IF(leads!F8=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F8,\" USD\",\"\"),\",\",\"\")))",
  "A9": "=leads!A9",
  "B9": "=IF(leads!F9=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F9,\" USD\",\"\"),\",\",\"\")))",
  "A10": "=leads!A10",
  "B10": "=IF(leads!F10=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F10,\" USD\",\"\"),\",\",\"\")))",
  "A11": "=leads!A11",
  "B11": "=IF(leads!F11=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F11,\" USD\",\"\"),\",\",\"\")))",
  "A12": "=leads!A12",
  "B12": "=IF(leads!F12=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F12,\" USD\",\"\"),\",\",\"\")))",
  "A13": "=leads!A13",
  "B13": "=IF(leads!F13=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F13,\" USD\",\"\"),\",\",\"\")))",
  "A14": "=leads!A14",
  "B14": "=IF(leads!F14=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F14,\" USD\",\"\"),\",\",\"\")))",
  "A15": "=leads!A15",
  "B15": "=IF(leads!F15=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F15,\" USD\",\"\"),\",\",\"\")))",
  "A16": "=leads!A16",
  "B16": "=IF(leads!F16=\"\",0,VALUE(SUBSTITUTE(SUBSTITUTE(leads!F16,\" USD\",\"\"),\",\",\"\")))"
}
```

## Common mistakes

- Removes the text but does not convert -> the result is still text, SUM ignores it
- Keeps " USD" -> VALUE cannot read a number followed by a unit (#VALUE!)
- Does not handle blanks -> VALUE of an empty text is an error; unknown amounts are 0

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
