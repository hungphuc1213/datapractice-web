## Approach

1. Test the empty cell with `=""`.
2. Time to fill belongs to the team, time to hire to the candidate.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=positions!A2",
  "B2": "=IF(positions!D2=\"\",\"Open\",\"Filled\")",
  "C2": "=IF(positions!D2=\"\",settings!$A$2,positions!D2)-positions!B2",
  "D2": "=IF(positions!D2=\"\",\"\",positions!D2-positions!C2)",
  "E2": "=IF(C2>settings!$B$2,\"yes\",\"no\")",
  "A3": "=positions!A3",
  "B3": "=IF(positions!D3=\"\",\"Open\",\"Filled\")",
  "C3": "=IF(positions!D3=\"\",settings!$A$2,positions!D3)-positions!B3",
  "D3": "=IF(positions!D3=\"\",\"\",positions!D3-positions!C3)",
  "E3": "=IF(C3>settings!$B$2,\"yes\",\"no\")",
  "A4": "=positions!A4",
  "B4": "=IF(positions!D4=\"\",\"Open\",\"Filled\")",
  "C4": "=IF(positions!D4=\"\",settings!$A$2,positions!D4)-positions!B4",
  "D4": "=IF(positions!D4=\"\",\"\",positions!D4-positions!C4)",
  "E4": "=IF(C4>settings!$B$2,\"yes\",\"no\")",
  "A5": "=positions!A5",
  "B5": "=IF(positions!D5=\"\",\"Open\",\"Filled\")",
  "C5": "=IF(positions!D5=\"\",settings!$A$2,positions!D5)-positions!B5",
  "D5": "=IF(positions!D5=\"\",\"\",positions!D5-positions!C5)",
  "E5": "=IF(C5>settings!$B$2,\"yes\",\"no\")",
  "A6": "=positions!A6",
  "B6": "=IF(positions!D6=\"\",\"Open\",\"Filled\")",
  "C6": "=IF(positions!D6=\"\",settings!$A$2,positions!D6)-positions!B6",
  "D6": "=IF(positions!D6=\"\",\"\",positions!D6-positions!C6)",
  "E6": "=IF(C6>settings!$B$2,\"yes\",\"no\")",
  "A7": "=positions!A7",
  "B7": "=IF(positions!D7=\"\",\"Open\",\"Filled\")",
  "C7": "=IF(positions!D7=\"\",settings!$A$2,positions!D7)-positions!B7",
  "D7": "=IF(positions!D7=\"\",\"\",positions!D7-positions!C7)",
  "E7": "=IF(C7>settings!$B$2,\"yes\",\"no\")",
  "A8": "=positions!A8",
  "B8": "=IF(positions!D8=\"\",\"Open\",\"Filled\")",
  "C8": "=IF(positions!D8=\"\",settings!$A$2,positions!D8)-positions!B8",
  "D8": "=IF(positions!D8=\"\",\"\",positions!D8-positions!C8)",
  "E8": "=IF(C8>settings!$B$2,\"yes\",\"no\")",
  "A9": "=positions!A9",
  "B9": "=IF(positions!D9=\"\",\"Open\",\"Filled\")",
  "C9": "=IF(positions!D9=\"\",settings!$A$2,positions!D9)-positions!B9",
  "D9": "=IF(positions!D9=\"\",\"\",positions!D9-positions!C9)",
  "E9": "=IF(C9>settings!$B$2,\"yes\",\"no\")"
}
```

## Common mistakes

- Subtracts from the empty cell -> an open position gets a huge negative number
- Measures the candidate from the opening -> time to hire and time to fill are the same
- Checks only filled positions -> the oldest open ones never appear as late

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
