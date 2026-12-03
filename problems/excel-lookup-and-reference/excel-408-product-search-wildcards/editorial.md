## Approach

1. In wildcard mode `*` = any characters (even none), `?` = one character.
2. `"*"&settings!$A$2&"*"` turns "Lamp" into "*Lamp*": any name containing Lamp.
3. `=XLOOKUP("*"&settings!$A$2&"*",products!$B$2:$B$11,products!$A$2:$A$11,"Not found",2)` and the same with the price column.

## Reference answer

Formula of each cell (the **Load into sheet** button puts them on the sheet):

```json
{
  "A2": "=XLOOKUP(\"*\"&settings!$A$2&\"*\",products!$B$2:$B$11,products!$A$2:$A$11,\"Not found\",2)",
  "B2": "=XLOOKUP(\"*\"&settings!$A$2&\"*\",products!$B$2:$B$11,products!$D$2:$D$11,\"Not found\",2)"
}
```

## Common mistakes

- Uses an exact match -> "Keyboard" never equals "Mechanical Keyboard"; use match_mode 2 with *
- Puts * only after the keyword -> that means 'starts with'; a word in the middle of the name is missed
- Has no if_not_found -> an unknown keyword shows #N/A instead of "Not found"

## Try it yourself

Close this tab, type the formulas again on the sheet, **Run** them on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
