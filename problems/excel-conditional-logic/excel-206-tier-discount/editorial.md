## Approach

1. `SWITCH(value, match1, result1, match2, result2, default)` compares one value with a list of exact matches: `SWITCH(orders!B2,"Gold",0.1,"Silver",0.05,0)`.
2. Multiply the basket by that rate, then wrap everything in `ROUND(…,2)`.
3. Fill down to row 13.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=ROUND(orders!C2*SWITCH(orders!B2,\"Gold\",0.1,\"Silver\",0.05,0),2)",
  "A3": "=orders!A3",
  "B3": "=ROUND(orders!C3*SWITCH(orders!B3,\"Gold\",0.1,\"Silver\",0.05,0),2)",
  "A4": "=orders!A4",
  "B4": "=ROUND(orders!C4*SWITCH(orders!B4,\"Gold\",0.1,\"Silver\",0.05,0),2)",
  "A5": "=orders!A5",
  "B5": "=ROUND(orders!C5*SWITCH(orders!B5,\"Gold\",0.1,\"Silver\",0.05,0),2)",
  "A6": "=orders!A6",
  "B6": "=ROUND(orders!C6*SWITCH(orders!B6,\"Gold\",0.1,\"Silver\",0.05,0),2)",
  "A7": "=orders!A7",
  "B7": "=ROUND(orders!C7*SWITCH(orders!B7,\"Gold\",0.1,\"Silver\",0.05,0),2)",
  "A8": "=orders!A8",
  "B8": "=ROUND(orders!C8*SWITCH(orders!B8,\"Gold\",0.1,\"Silver\",0.05,0),2)",
  "A9": "=orders!A9",
  "B9": "=ROUND(orders!C9*SWITCH(orders!B9,\"Gold\",0.1,\"Silver\",0.05,0),2)",
  "A10": "=orders!A10",
  "B10": "=ROUND(orders!C10*SWITCH(orders!B10,\"Gold\",0.1,\"Silver\",0.05,0),2)",
  "A11": "=orders!A11",
  "B11": "=ROUND(orders!C11*SWITCH(orders!B11,\"Gold\",0.1,\"Silver\",0.05,0),2)",
  "A12": "=orders!A12",
  "B12": "=ROUND(orders!C12*SWITCH(orders!B12,\"Gold\",0.1,\"Silver\",0.05,0),2)",
  "A13": "=orders!A13",
  "B13": "=ROUND(orders!C13*SWITCH(orders!B13,\"Gold\",0.1,\"Silver\",0.05,0),2)"
}
```

## Common mistakes

- Gives Gold 5% and Silver 10% -> Gold is the higher tier
- Has no default value -> Basic customers match nothing and show #N/A instead of 0
- Does not round -> money is shown to the cent (2 decimals)

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
