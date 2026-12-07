# Conditional Logic

Business rules are full of "if": free shipping **if** the basket is big enough, a voucher **if** the order was late. This topic turns such rules into formulas that you write once in row 2 and fill down.

## 1. IF

```text
=IF(test, value_if_true, value_if_false)
=IF(orders!C2>=settings!$A$2,"Free","Paid")
```

- The **test** is a comparison that gives TRUE or FALSE: `=`, `<>` (not equal), `>`, `>=`, `<`, `<=`.
- Text results go in double quotes. Text comparison ignores case: `"gold"="Gold"` is TRUE.
- Thresholds live in a settings cell, referenced with `$` so they stay put when you fill down.

**Boundaries matter.** "Free from 50 USD" means `>= 50`; "more than 50" means `> 50`. Test cases here always contain a value exactly on the threshold.

## 2. Nested IF and IFS

When there are more than two outcomes, put an IF inside the "else" part:

![Nested IF as a decision ladder](/lessons/excel-conditional-logic/nested-if-ladder.svg)

```text
=IF(orders!I2<=orders!H2,"On time",IF(orders!I2-orders!H2<=10,"Slightly late","Late"))
```

`IFS` writes the same thing as a flat list of (test, value) pairs. Excel returns the value of the **first** TRUE test:

```text
=IFS(orders!F2="","No rating", orders!F2>=5,"Excellent", orders!F2>=4,"Good", orders!F2>=3,"Fair", TRUE,"Poor")
```

Two rules for IFS:

1. **Order** the tests from the most specific / highest threshold to the lowest. `>=3` first would catch 4 and 5 too.
2. End with `TRUE, value` as the "else". Without it, a row that matches nothing returns `#N/A`.

## 3. AND, OR, NOT

| Function | TRUE when | Example |
|---|---|---|
| `AND(t1, t2, …)` | every test is TRUE | Gold **and** big basket |
| `OR(t1, t2, …)` | at least one test is TRUE | cancelled **or** low rating |
| `NOT(t)` | the test is FALSE | `NOT(orders!G2="Cancelled")` |

```text
=IF(AND(orders!B2="Gold",orders!C2>=settings!$B$2),"Priority","Normal")
```

## 4. Blank cells in tests

A blank cell behaves like **0** in a comparison and like `""` in a text test. So `F2<=2` is TRUE when the rating is blank. If a blank means "unknown", test it first or guard it:

```text
=AND(orders!F2<>"",orders!F2<=2)          low rating, blanks excluded
=COUNTBLANK(orders!C2:E2)>0               at least one required field is missing
```

## 5. SWITCH

`SWITCH` compares **one** value with a list of exact matches, with an optional default at the end:

```text
=SWITCH(orders!B2,"Gold",0.1,"Silver",0.05,0)
```

Use it for lookups by exact label (tier -> rate, code -> name). For ranges of numbers (>= 100…) use IFS.

## 6. IFERROR and IFNA

![IFERROR vs IFNA](/lessons/excel-conditional-logic/iferror-vs-ifna.svg)

```text
=IFERROR(ROUND(orders!C2/orders!D2,2),0)     0 instead of #DIV/0! when items = 0
```

`IFERROR` hides **every** error, including real mistakes such as a typo in a sheet name. Use it for an error you expect (a division by 0) and choose the fallback on purpose: 0, `""` or a label. `IFNA` only catches `#N/A` (used with lookups, next topics).

## 7. Checklist before you submit

- Every threshold is a reference with `$`, not a typed number.
- `>` vs `>=`: read the statement word by word.
- Special cases (cancelled, blank, 0) are tested **before** the general rule.
- IFS ends with `TRUE, …`; SWITCH has a default.
