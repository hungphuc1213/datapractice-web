## Approach

1. `&` joins texts: `"a"&"b"` = "ab". Spaces and brackets are texts too.
2. Clean each part: `PROPER(TRIM(leads!B2))` and `LOWER(SUBSTITUTE(leads!C2," ",""))`.
3. `=PROPER(TRIM(leads!B2))&" <"&LOWER(SUBSTITUTE(leads!C2," ",""))&">"`, filled down.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=leads!A2",
  "B2": "=PROPER(TRIM(leads!B2))&\" <\"&LOWER(SUBSTITUTE(leads!C2,\" \",\"\"))&\">\"",
  "A3": "=leads!A3",
  "B3": "=PROPER(TRIM(leads!B3))&\" <\"&LOWER(SUBSTITUTE(leads!C3,\" \",\"\"))&\">\"",
  "A4": "=leads!A4",
  "B4": "=PROPER(TRIM(leads!B4))&\" <\"&LOWER(SUBSTITUTE(leads!C4,\" \",\"\"))&\">\"",
  "A5": "=leads!A5",
  "B5": "=PROPER(TRIM(leads!B5))&\" <\"&LOWER(SUBSTITUTE(leads!C5,\" \",\"\"))&\">\"",
  "A6": "=leads!A6",
  "B6": "=PROPER(TRIM(leads!B6))&\" <\"&LOWER(SUBSTITUTE(leads!C6,\" \",\"\"))&\">\"",
  "A7": "=leads!A7",
  "B7": "=PROPER(TRIM(leads!B7))&\" <\"&LOWER(SUBSTITUTE(leads!C7,\" \",\"\"))&\">\"",
  "A8": "=leads!A8",
  "B8": "=PROPER(TRIM(leads!B8))&\" <\"&LOWER(SUBSTITUTE(leads!C8,\" \",\"\"))&\">\"",
  "A9": "=leads!A9",
  "B9": "=PROPER(TRIM(leads!B9))&\" <\"&LOWER(SUBSTITUTE(leads!C9,\" \",\"\"))&\">\"",
  "A10": "=leads!A10",
  "B10": "=PROPER(TRIM(leads!B10))&\" <\"&LOWER(SUBSTITUTE(leads!C10,\" \",\"\"))&\">\"",
  "A11": "=leads!A11",
  "B11": "=PROPER(TRIM(leads!B11))&\" <\"&LOWER(SUBSTITUTE(leads!C11,\" \",\"\"))&\">\"",
  "A12": "=leads!A12",
  "B12": "=PROPER(TRIM(leads!B12))&\" <\"&LOWER(SUBSTITUTE(leads!C12,\" \",\"\"))&\">\"",
  "A13": "=leads!A13",
  "B13": "=PROPER(TRIM(leads!B13))&\" <\"&LOWER(SUBSTITUTE(leads!C13,\" \",\"\"))&\">\"",
  "A14": "=leads!A14",
  "B14": "=PROPER(TRIM(leads!B14))&\" <\"&LOWER(SUBSTITUTE(leads!C14,\" \",\"\"))&\">\"",
  "A15": "=leads!A15",
  "B15": "=PROPER(TRIM(leads!B15))&\" <\"&LOWER(SUBSTITUTE(leads!C15,\" \",\"\"))&\">\"",
  "A16": "=leads!A16",
  "B16": "=PROPER(TRIM(leads!B16))&\" <\"&LOWER(SUBSTITUTE(leads!C16,\" \",\"\"))&\">\""
}
```

## Common mistakes

- Does not TRIM the name -> double spaces inside the name stay
- Does not lower-case the email
- Joins without the space -> the format is "Name <email>" with a space before <

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
