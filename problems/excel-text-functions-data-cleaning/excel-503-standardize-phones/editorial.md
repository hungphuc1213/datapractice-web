## Approach

1. Nest SUBSTITUTE: the inner one removes spaces, the next dashes, the outer dots: `=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D2," ",""),"-",""),".","")`.
2. `LEFT(B2,3)="+84"` tests the prefix; `MID(B2,4,20)` is everything from the 4th character.
3. `=IF(LEFT(B2,3)="+84","0"&MID(B2,4,20),B2)`; fill B2:C2 down.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=leads!A2",
  "B2": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D2,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C2": "=IF(LEFT(B2,3)=\"+84\",\"0\"&MID(B2,4,20),B2)",
  "A3": "=leads!A3",
  "B3": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D3,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C3": "=IF(LEFT(B3,3)=\"+84\",\"0\"&MID(B3,4,20),B3)",
  "A4": "=leads!A4",
  "B4": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D4,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C4": "=IF(LEFT(B4,3)=\"+84\",\"0\"&MID(B4,4,20),B4)",
  "A5": "=leads!A5",
  "B5": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D5,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C5": "=IF(LEFT(B5,3)=\"+84\",\"0\"&MID(B5,4,20),B5)",
  "A6": "=leads!A6",
  "B6": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D6,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C6": "=IF(LEFT(B6,3)=\"+84\",\"0\"&MID(B6,4,20),B6)",
  "A7": "=leads!A7",
  "B7": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D7,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C7": "=IF(LEFT(B7,3)=\"+84\",\"0\"&MID(B7,4,20),B7)",
  "A8": "=leads!A8",
  "B8": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D8,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C8": "=IF(LEFT(B8,3)=\"+84\",\"0\"&MID(B8,4,20),B8)",
  "A9": "=leads!A9",
  "B9": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D9,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C9": "=IF(LEFT(B9,3)=\"+84\",\"0\"&MID(B9,4,20),B9)",
  "A10": "=leads!A10",
  "B10": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D10,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C10": "=IF(LEFT(B10,3)=\"+84\",\"0\"&MID(B10,4,20),B10)",
  "A11": "=leads!A11",
  "B11": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D11,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C11": "=IF(LEFT(B11,3)=\"+84\",\"0\"&MID(B11,4,20),B11)",
  "A12": "=leads!A12",
  "B12": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D12,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C12": "=IF(LEFT(B12,3)=\"+84\",\"0\"&MID(B12,4,20),B12)",
  "A13": "=leads!A13",
  "B13": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D13,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C13": "=IF(LEFT(B13,3)=\"+84\",\"0\"&MID(B13,4,20),B13)",
  "A14": "=leads!A14",
  "B14": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D14,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C14": "=IF(LEFT(B14,3)=\"+84\",\"0\"&MID(B14,4,20),B14)",
  "A15": "=leads!A15",
  "B15": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D15,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C15": "=IF(LEFT(B15,3)=\"+84\",\"0\"&MID(B15,4,20),B15)",
  "A16": "=leads!A16",
  "B16": "=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(leads!D16,\" \",\"\"),\"-\",\"\"),\".\",\"\")",
  "C16": "=IF(LEFT(B16,3)=\"+84\",\"0\"&MID(B16,4,20),B16)"
}
```

## Common mistakes

- Removes dashes and dots but not spaces
- Removes spaces and dashes only -> phones typed with dots keep them
- Keeps +84 -> local format starts with 0

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
