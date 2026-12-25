## Approach

1. `SUMPRODUCT` multiplies two ranges of the same shape.
2. Write the weights with `$`.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=accounts!A2",
  "B2": "=ROUND(SUMPRODUCT(accounts!B2:D2,weights!$A$2:$C$2),1)",
  "C2": "=IF(B2>=70,\"Healthy\",IF(B2>=45,\"Watch\",\"At risk\"))",
  "D2": "=INDEX({\"Usage\",\"Support\",\"Payment\"},MATCH(MIN(accounts!B2:D2),accounts!B2:D2,0))",
  "E2": "=IF(C2=\"At risk\",accounts!E2,0)",
  "A3": "=accounts!A3",
  "B3": "=ROUND(SUMPRODUCT(accounts!B3:D3,weights!$A$2:$C$2),1)",
  "C3": "=IF(B3>=70,\"Healthy\",IF(B3>=45,\"Watch\",\"At risk\"))",
  "D3": "=INDEX({\"Usage\",\"Support\",\"Payment\"},MATCH(MIN(accounts!B3:D3),accounts!B3:D3,0))",
  "E3": "=IF(C3=\"At risk\",accounts!E3,0)",
  "A4": "=accounts!A4",
  "B4": "=ROUND(SUMPRODUCT(accounts!B4:D4,weights!$A$2:$C$2),1)",
  "C4": "=IF(B4>=70,\"Healthy\",IF(B4>=45,\"Watch\",\"At risk\"))",
  "D4": "=INDEX({\"Usage\",\"Support\",\"Payment\"},MATCH(MIN(accounts!B4:D4),accounts!B4:D4,0))",
  "E4": "=IF(C4=\"At risk\",accounts!E4,0)",
  "A5": "=accounts!A5",
  "B5": "=ROUND(SUMPRODUCT(accounts!B5:D5,weights!$A$2:$C$2),1)",
  "C5": "=IF(B5>=70,\"Healthy\",IF(B5>=45,\"Watch\",\"At risk\"))",
  "D5": "=INDEX({\"Usage\",\"Support\",\"Payment\"},MATCH(MIN(accounts!B5:D5),accounts!B5:D5,0))",
  "E5": "=IF(C5=\"At risk\",accounts!E5,0)",
  "A6": "=accounts!A6",
  "B6": "=ROUND(SUMPRODUCT(accounts!B6:D6,weights!$A$2:$C$2),1)",
  "C6": "=IF(B6>=70,\"Healthy\",IF(B6>=45,\"Watch\",\"At risk\"))",
  "D6": "=INDEX({\"Usage\",\"Support\",\"Payment\"},MATCH(MIN(accounts!B6:D6),accounts!B6:D6,0))",
  "E6": "=IF(C6=\"At risk\",accounts!E6,0)",
  "A7": "=accounts!A7",
  "B7": "=ROUND(SUMPRODUCT(accounts!B7:D7,weights!$A$2:$C$2),1)",
  "C7": "=IF(B7>=70,\"Healthy\",IF(B7>=45,\"Watch\",\"At risk\"))",
  "D7": "=INDEX({\"Usage\",\"Support\",\"Payment\"},MATCH(MIN(accounts!B7:D7),accounts!B7:D7,0))",
  "E7": "=IF(C7=\"At risk\",accounts!E7,0)"
}
```

## Common mistakes

- Gives every area the same weight
- The weights move down with the row and become empty
- Reads the level from the usage alone and ignores the score

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
