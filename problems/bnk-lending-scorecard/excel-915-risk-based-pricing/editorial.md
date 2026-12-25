## Approach

1. The first three settings sit side by side: `SUM(settings!$A$2:$C$2)`.
2. Combine two reasons to refuse with `OR`.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=applicants!A2",
  "B2": "=ROUND(SUM(settings!$A$2:$C$2)+applicants!E2*applicants!F2,4)",
  "C2": "=ROUND((applicants!C2+applicants!D2)/applicants!B2,4)",
  "D2": "=IF(OR(C2>settings!$D$2,B2>settings!$E$2),\"Decline\",\"Offer\")",
  "A3": "=applicants!A3",
  "B3": "=ROUND(SUM(settings!$A$2:$C$2)+applicants!E3*applicants!F3,4)",
  "C3": "=ROUND((applicants!C3+applicants!D3)/applicants!B3,4)",
  "D3": "=IF(OR(C3>settings!$D$2,B3>settings!$E$2),\"Decline\",\"Offer\")",
  "A4": "=applicants!A4",
  "B4": "=ROUND(SUM(settings!$A$2:$C$2)+applicants!E4*applicants!F4,4)",
  "C4": "=ROUND((applicants!C4+applicants!D4)/applicants!B4,4)",
  "D4": "=IF(OR(C4>settings!$D$2,B4>settings!$E$2),\"Decline\",\"Offer\")",
  "A5": "=applicants!A5",
  "B5": "=ROUND(SUM(settings!$A$2:$C$2)+applicants!E5*applicants!F5,4)",
  "C5": "=ROUND((applicants!C5+applicants!D5)/applicants!B5,4)",
  "D5": "=IF(OR(C5>settings!$D$2,B5>settings!$E$2),\"Decline\",\"Offer\")",
  "A6": "=applicants!A6",
  "B6": "=ROUND(SUM(settings!$A$2:$C$2)+applicants!E6*applicants!F6,4)",
  "C6": "=ROUND((applicants!C6+applicants!D6)/applicants!B6,4)",
  "D6": "=IF(OR(C6>settings!$D$2,B6>settings!$E$2),\"Decline\",\"Offer\")",
  "A7": "=applicants!A7",
  "B7": "=ROUND(SUM(settings!$A$2:$C$2)+applicants!E7*applicants!F7,4)",
  "C7": "=ROUND((applicants!C7+applicants!D7)/applicants!B7,4)",
  "D7": "=IF(OR(C7>settings!$D$2,B7>settings!$E$2),\"Decline\",\"Offer\")",
  "A8": "=applicants!A8",
  "B8": "=ROUND(SUM(settings!$A$2:$C$2)+applicants!E8*applicants!F8,4)",
  "C8": "=ROUND((applicants!C8+applicants!D8)/applicants!B8,4)",
  "D8": "=IF(OR(C8>settings!$D$2,B8>settings!$E$2),\"Decline\",\"Offer\")",
  "A9": "=applicants!A9",
  "B9": "=ROUND(SUM(settings!$A$2:$C$2)+applicants!E9*applicants!F9,4)",
  "C9": "=ROUND((applicants!C9+applicants!D9)/applicants!B9,4)",
  "D9": "=IF(OR(C9>settings!$D$2,B9>settings!$E$2),\"Decline\",\"Offer\")"
}
```

## Common mistakes

- Adds the whole PD -> a default does not lose 100% of the loan
- Forgets the loans the customer already repays
- Checks the income only -> offers a rate above the limit

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
