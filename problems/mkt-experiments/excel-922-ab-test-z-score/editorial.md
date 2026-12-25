## Approach

1. Build the formula in parts: difference, p, root.
2. `Not proven` does not mean `no effect`.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=tests!A2",
  "B2": "=ROUND(tests!C2/tests!B2,4)",
  "C2": "=ROUND(tests!E2/tests!D2,4)",
  "D2": "=ROUND((tests!E2/tests!D2-tests!C2/tests!B2)/SQRT(((tests!C2+tests!E2)/(tests!B2+tests!D2))*(1-((tests!C2+tests!E2)/(tests!B2+tests!D2)))*(1/tests!B2+1/tests!D2)),2)",
  "E2": "=IF(D2>1.96,\"B better\",IF(D2<-1.96,\"B worse\",\"Not proven\"))",
  "A3": "=tests!A3",
  "B3": "=ROUND(tests!C3/tests!B3,4)",
  "C3": "=ROUND(tests!E3/tests!D3,4)",
  "D3": "=ROUND((tests!E3/tests!D3-tests!C3/tests!B3)/SQRT(((tests!C3+tests!E3)/(tests!B3+tests!D3))*(1-((tests!C3+tests!E3)/(tests!B3+tests!D3)))*(1/tests!B3+1/tests!D3)),2)",
  "E3": "=IF(D3>1.96,\"B better\",IF(D3<-1.96,\"B worse\",\"Not proven\"))",
  "A4": "=tests!A4",
  "B4": "=ROUND(tests!C4/tests!B4,4)",
  "C4": "=ROUND(tests!E4/tests!D4,4)",
  "D4": "=ROUND((tests!E4/tests!D4-tests!C4/tests!B4)/SQRT(((tests!C4+tests!E4)/(tests!B4+tests!D4))*(1-((tests!C4+tests!E4)/(tests!B4+tests!D4)))*(1/tests!B4+1/tests!D4)),2)",
  "E4": "=IF(D4>1.96,\"B better\",IF(D4<-1.96,\"B worse\",\"Not proven\"))",
  "A5": "=tests!A5",
  "B5": "=ROUND(tests!C5/tests!B5,4)",
  "C5": "=ROUND(tests!E5/tests!D5,4)",
  "D5": "=ROUND((tests!E5/tests!D5-tests!C5/tests!B5)/SQRT(((tests!C5+tests!E5)/(tests!B5+tests!D5))*(1-((tests!C5+tests!E5)/(tests!B5+tests!D5)))*(1/tests!B5+1/tests!D5)),2)",
  "E5": "=IF(D5>1.96,\"B better\",IF(D5<-1.96,\"B worse\",\"Not proven\"))",
  "A6": "=tests!A6",
  "B6": "=ROUND(tests!C6/tests!B6,4)",
  "C6": "=ROUND(tests!E6/tests!D6,4)",
  "D6": "=ROUND((tests!E6/tests!D6-tests!C6/tests!B6)/SQRT(((tests!C6+tests!E6)/(tests!B6+tests!D6))*(1-((tests!C6+tests!E6)/(tests!B6+tests!D6)))*(1/tests!B6+1/tests!D6)),2)",
  "E6": "=IF(D6>1.96,\"B better\",IF(D6<-1.96,\"B worse\",\"Not proven\"))",
  "A7": "=tests!A7",
  "B7": "=ROUND(tests!C7/tests!B7,4)",
  "C7": "=ROUND(tests!E7/tests!D7,4)",
  "D7": "=ROUND((tests!E7/tests!D7-tests!C7/tests!B7)/SQRT(((tests!C7+tests!E7)/(tests!B7+tests!D7))*(1-((tests!C7+tests!E7)/(tests!B7+tests!D7)))*(1/tests!B7+1/tests!D7)),2)",
  "E7": "=IF(D7>1.96,\"B better\",IF(D7<-1.96,\"B worse\",\"Not proven\"))"
}
```

## Common mistakes

- Forgets the square root -> the z-score explodes
- Uses the simple average of the two rates instead of the common rate -> wrong when the groups differ in size
- Declares a winner from the higher rate

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
