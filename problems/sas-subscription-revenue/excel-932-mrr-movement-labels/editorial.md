## Approach

1. Test the two special cases (0 before, 0 now) before you compare.
2. `MIN` gives the retained part.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=accounts!A2",
  "B2": "=accounts!C2-accounts!B2",
  "C2": "=IF(accounts!B2=0,\"New\",IF(accounts!C2=0,\"Churn\",IF(B2>0,\"Expansion\",IF(B2<0,\"Contraction\",\"No change\"))))",
  "D2": "=accounts!C2*12",
  "E2": "=MIN(accounts!B2,accounts!C2)",
  "A3": "=accounts!A3",
  "B3": "=accounts!C3-accounts!B3",
  "C3": "=IF(accounts!B3=0,\"New\",IF(accounts!C3=0,\"Churn\",IF(B3>0,\"Expansion\",IF(B3<0,\"Contraction\",\"No change\"))))",
  "D3": "=accounts!C3*12",
  "E3": "=MIN(accounts!B3,accounts!C3)",
  "A4": "=accounts!A4",
  "B4": "=accounts!C4-accounts!B4",
  "C4": "=IF(accounts!B4=0,\"New\",IF(accounts!C4=0,\"Churn\",IF(B4>0,\"Expansion\",IF(B4<0,\"Contraction\",\"No change\"))))",
  "D4": "=accounts!C4*12",
  "E4": "=MIN(accounts!B4,accounts!C4)",
  "A5": "=accounts!A5",
  "B5": "=accounts!C5-accounts!B5",
  "C5": "=IF(accounts!B5=0,\"New\",IF(accounts!C5=0,\"Churn\",IF(B5>0,\"Expansion\",IF(B5<0,\"Contraction\",\"No change\"))))",
  "D5": "=accounts!C5*12",
  "E5": "=MIN(accounts!B5,accounts!C5)",
  "A6": "=accounts!A6",
  "B6": "=accounts!C6-accounts!B6",
  "C6": "=IF(accounts!B6=0,\"New\",IF(accounts!C6=0,\"Churn\",IF(B6>0,\"Expansion\",IF(B6<0,\"Contraction\",\"No change\"))))",
  "D6": "=accounts!C6*12",
  "E6": "=MIN(accounts!B6,accounts!C6)",
  "A7": "=accounts!A7",
  "B7": "=accounts!C7-accounts!B7",
  "C7": "=IF(accounts!B7=0,\"New\",IF(accounts!C7=0,\"Churn\",IF(B7>0,\"Expansion\",IF(B7<0,\"Contraction\",\"No change\"))))",
  "D7": "=accounts!C7*12",
  "E7": "=MIN(accounts!B7,accounts!C7)"
}
```

## Common mistakes

- Looks only at the sign: a new customer becomes Expansion, a lost one Contraction
- Counts the expansion as retained revenue
- Annualises the change instead of the MRR

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
