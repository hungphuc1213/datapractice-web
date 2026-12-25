## Approach

1. `SUM(C:E)` gives the answers.
2. Decide about hiding before you calculate.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=survey!A2",
  "B2": "=ROUND(SUM(survey!C2:E2)/survey!B2,4)",
  "C2": "=IF(SUM(survey!C2:E2)<settings!$A$2,\"hidden\",ROUND((survey!C2-survey!E2)/SUM(survey!C2:E2)*100,1))",
  "D2": "=IF(C2=\"hidden\",\"Too few answers\",IF(B2<settings!$B$2,\"Low response\",\"OK\"))",
  "A3": "=survey!A3",
  "B3": "=ROUND(SUM(survey!C3:E3)/survey!B3,4)",
  "C3": "=IF(SUM(survey!C3:E3)<settings!$A$2,\"hidden\",ROUND((survey!C3-survey!E3)/SUM(survey!C3:E3)*100,1))",
  "D3": "=IF(C3=\"hidden\",\"Too few answers\",IF(B3<settings!$B$2,\"Low response\",\"OK\"))",
  "A4": "=survey!A4",
  "B4": "=ROUND(SUM(survey!C4:E4)/survey!B4,4)",
  "C4": "=IF(SUM(survey!C4:E4)<settings!$A$2,\"hidden\",ROUND((survey!C4-survey!E4)/SUM(survey!C4:E4)*100,1))",
  "D4": "=IF(C4=\"hidden\",\"Too few answers\",IF(B4<settings!$B$2,\"Low response\",\"OK\"))",
  "A5": "=survey!A5",
  "B5": "=ROUND(SUM(survey!C5:E5)/survey!B5,4)",
  "C5": "=IF(SUM(survey!C5:E5)<settings!$A$2,\"hidden\",ROUND((survey!C5-survey!E5)/SUM(survey!C5:E5)*100,1))",
  "D5": "=IF(C5=\"hidden\",\"Too few answers\",IF(B5<settings!$B$2,\"Low response\",\"OK\"))",
  "A6": "=survey!A6",
  "B6": "=ROUND(SUM(survey!C6:E6)/survey!B6,4)",
  "C6": "=IF(SUM(survey!C6:E6)<settings!$A$2,\"hidden\",ROUND((survey!C6-survey!E6)/SUM(survey!C6:E6)*100,1))",
  "D6": "=IF(C6=\"hidden\",\"Too few answers\",IF(B6<settings!$B$2,\"Low response\",\"OK\"))",
  "A7": "=survey!A7",
  "B7": "=ROUND(SUM(survey!C7:E7)/survey!B7,4)",
  "C7": "=IF(SUM(survey!C7:E7)<settings!$A$2,\"hidden\",ROUND((survey!C7-survey!E7)/SUM(survey!C7:E7)*100,1))",
  "D7": "=IF(C7=\"hidden\",\"Too few answers\",IF(B7<settings!$B$2,\"Low response\",\"OK\"))"
}
```

## Common mistakes

- Leaves the passives out of the denominator -> the score is exaggerated
- Publishes the score of a tiny team -> colleagues can guess who said what
- Never mentions that half of the team was silent

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
