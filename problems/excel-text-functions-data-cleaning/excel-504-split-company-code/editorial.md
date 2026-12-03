## Approach

1. `TEXTBEFORE(text,"-")` = before the first dash; `TEXTAFTER(text,"-")` = after it.
2. Middle part: `TEXTBEFORE(TEXTAFTER(leads!E2,"-"),"-")`. Last part: `TEXTAFTER(leads!E2,"-",-1)` (-1 = last dash).
3. Text functions always return text: wrap the branch in `VALUE` to get a number. Fill B2:D2 down.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=leads!A2",
  "B2": "=TEXTBEFORE(leads!E2,\"-\")",
  "C2": "=TEXTBEFORE(TEXTAFTER(leads!E2,\"-\"),\"-\")",
  "D2": "=VALUE(TEXTAFTER(leads!E2,\"-\",-1))",
  "A3": "=leads!A3",
  "B3": "=TEXTBEFORE(leads!E3,\"-\")",
  "C3": "=TEXTBEFORE(TEXTAFTER(leads!E3,\"-\"),\"-\")",
  "D3": "=VALUE(TEXTAFTER(leads!E3,\"-\",-1))",
  "A4": "=leads!A4",
  "B4": "=TEXTBEFORE(leads!E4,\"-\")",
  "C4": "=TEXTBEFORE(TEXTAFTER(leads!E4,\"-\"),\"-\")",
  "D4": "=VALUE(TEXTAFTER(leads!E4,\"-\",-1))",
  "A5": "=leads!A5",
  "B5": "=TEXTBEFORE(leads!E5,\"-\")",
  "C5": "=TEXTBEFORE(TEXTAFTER(leads!E5,\"-\"),\"-\")",
  "D5": "=VALUE(TEXTAFTER(leads!E5,\"-\",-1))",
  "A6": "=leads!A6",
  "B6": "=TEXTBEFORE(leads!E6,\"-\")",
  "C6": "=TEXTBEFORE(TEXTAFTER(leads!E6,\"-\"),\"-\")",
  "D6": "=VALUE(TEXTAFTER(leads!E6,\"-\",-1))",
  "A7": "=leads!A7",
  "B7": "=TEXTBEFORE(leads!E7,\"-\")",
  "C7": "=TEXTBEFORE(TEXTAFTER(leads!E7,\"-\"),\"-\")",
  "D7": "=VALUE(TEXTAFTER(leads!E7,\"-\",-1))",
  "A8": "=leads!A8",
  "B8": "=TEXTBEFORE(leads!E8,\"-\")",
  "C8": "=TEXTBEFORE(TEXTAFTER(leads!E8,\"-\"),\"-\")",
  "D8": "=VALUE(TEXTAFTER(leads!E8,\"-\",-1))",
  "A9": "=leads!A9",
  "B9": "=TEXTBEFORE(leads!E9,\"-\")",
  "C9": "=TEXTBEFORE(TEXTAFTER(leads!E9,\"-\"),\"-\")",
  "D9": "=VALUE(TEXTAFTER(leads!E9,\"-\",-1))",
  "A10": "=leads!A10",
  "B10": "=TEXTBEFORE(leads!E10,\"-\")",
  "C10": "=TEXTBEFORE(TEXTAFTER(leads!E10,\"-\"),\"-\")",
  "D10": "=VALUE(TEXTAFTER(leads!E10,\"-\",-1))",
  "A11": "=leads!A11",
  "B11": "=TEXTBEFORE(leads!E11,\"-\")",
  "C11": "=TEXTBEFORE(TEXTAFTER(leads!E11,\"-\"),\"-\")",
  "D11": "=VALUE(TEXTAFTER(leads!E11,\"-\",-1))",
  "A12": "=leads!A12",
  "B12": "=TEXTBEFORE(leads!E12,\"-\")",
  "C12": "=TEXTBEFORE(TEXTAFTER(leads!E12,\"-\"),\"-\")",
  "D12": "=VALUE(TEXTAFTER(leads!E12,\"-\",-1))",
  "A13": "=leads!A13",
  "B13": "=TEXTBEFORE(leads!E13,\"-\")",
  "C13": "=TEXTBEFORE(TEXTAFTER(leads!E13,\"-\"),\"-\")",
  "D13": "=VALUE(TEXTAFTER(leads!E13,\"-\",-1))",
  "A14": "=leads!A14",
  "B14": "=TEXTBEFORE(leads!E14,\"-\")",
  "C14": "=TEXTBEFORE(TEXTAFTER(leads!E14,\"-\"),\"-\")",
  "D14": "=VALUE(TEXTAFTER(leads!E14,\"-\",-1))",
  "A15": "=leads!A15",
  "B15": "=TEXTBEFORE(leads!E15,\"-\")",
  "C15": "=TEXTBEFORE(TEXTAFTER(leads!E15,\"-\"),\"-\")",
  "D15": "=VALUE(TEXTAFTER(leads!E15,\"-\",-1))",
  "A16": "=leads!A16",
  "B16": "=TEXTBEFORE(leads!E16,\"-\")",
  "C16": "=TEXTBEFORE(TEXTAFTER(leads!E16,\"-\"),\"-\")",
  "D16": "=VALUE(TEXTAFTER(leads!E16,\"-\",-1))"
}
```

## Common mistakes

- Takes LEFT(code,3) -> that includes the dash (VN-)
- Takes MID(code,4,3) -> city codes have 2 or 3 letters, HN becomes HN-
- Keeps the branch as text ("0042") -> convert it with VALUE

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
