## Approach

1. The monthly loss is −result / 12.
2. In Excel, text is larger than any number. Use `ISNUMBER` before you compare.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=companies!A2",
  "B2": "=ROUND((companies!C2/companies!B2-1)*100,1)",
  "C2": "=ROUND(companies!D2/companies!C2*100,1)",
  "D2": "=ROUND((companies!C2/companies!B2-1+companies!D2/companies!C2)*100,1)",
  "E2": "=IF(companies!D2>=0,\"profitable\",ROUNDDOWN(companies!E2/(-companies!D2/12),0))",
  "F2": "=IF(D2>=40,\"Strong\",IF(ISNUMBER(E2),IF(E2<12,\"Raise money or cut cost\",\"Improve\"),\"Improve\"))",
  "A3": "=companies!A3",
  "B3": "=ROUND((companies!C3/companies!B3-1)*100,1)",
  "C3": "=ROUND(companies!D3/companies!C3*100,1)",
  "D3": "=ROUND((companies!C3/companies!B3-1+companies!D3/companies!C3)*100,1)",
  "E3": "=IF(companies!D3>=0,\"profitable\",ROUNDDOWN(companies!E3/(-companies!D3/12),0))",
  "F3": "=IF(D3>=40,\"Strong\",IF(ISNUMBER(E3),IF(E3<12,\"Raise money or cut cost\",\"Improve\"),\"Improve\"))",
  "A4": "=companies!A4",
  "B4": "=ROUND((companies!C4/companies!B4-1)*100,1)",
  "C4": "=ROUND(companies!D4/companies!C4*100,1)",
  "D4": "=ROUND((companies!C4/companies!B4-1+companies!D4/companies!C4)*100,1)",
  "E4": "=IF(companies!D4>=0,\"profitable\",ROUNDDOWN(companies!E4/(-companies!D4/12),0))",
  "F4": "=IF(D4>=40,\"Strong\",IF(ISNUMBER(E4),IF(E4<12,\"Raise money or cut cost\",\"Improve\"),\"Improve\"))",
  "A5": "=companies!A5",
  "B5": "=ROUND((companies!C5/companies!B5-1)*100,1)",
  "C5": "=ROUND(companies!D5/companies!C5*100,1)",
  "D5": "=ROUND((companies!C5/companies!B5-1+companies!D5/companies!C5)*100,1)",
  "E5": "=IF(companies!D5>=0,\"profitable\",ROUNDDOWN(companies!E5/(-companies!D5/12),0))",
  "F5": "=IF(D5>=40,\"Strong\",IF(ISNUMBER(E5),IF(E5<12,\"Raise money or cut cost\",\"Improve\"),\"Improve\"))",
  "A6": "=companies!A6",
  "B6": "=ROUND((companies!C6/companies!B6-1)*100,1)",
  "C6": "=ROUND(companies!D6/companies!C6*100,1)",
  "D6": "=ROUND((companies!C6/companies!B6-1+companies!D6/companies!C6)*100,1)",
  "E6": "=IF(companies!D6>=0,\"profitable\",ROUNDDOWN(companies!E6/(-companies!D6/12),0))",
  "F6": "=IF(D6>=40,\"Strong\",IF(ISNUMBER(E6),IF(E6<12,\"Raise money or cut cost\",\"Improve\"),\"Improve\"))",
  "A7": "=companies!A7",
  "B7": "=ROUND((companies!C7/companies!B7-1)*100,1)",
  "C7": "=ROUND(companies!D7/companies!C7*100,1)",
  "D7": "=ROUND((companies!C7/companies!B7-1+companies!D7/companies!C7)*100,1)",
  "E7": "=IF(companies!D7>=0,\"profitable\",ROUNDDOWN(companies!E7/(-companies!D7/12),0))",
  "F7": "=IF(D7>=40,\"Strong\",IF(ISNUMBER(E7),IF(E7<12,\"Raise money or cut cost\",\"Improve\"),\"Improve\"))"
}
```

## Common mistakes

- Divides the result of 2025 by the revenue of 2024
- Divides the cash by the yearly loss: months become years
- Compares the word `profitable` with 12 without checking for a number first and swaps the two answers

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
