# Text Functions & Data Cleaning

Data typed by people is messy: extra spaces, random capitals, codes packed into one field, numbers stored as text. Clean it **with formulas in new columns**: the raw data stays untouched, and the cleaning re-runs on next month's export.

## 1. Spaces and case

| Function | Result for `"  an   NGUYEN "` |
|---|---|
| `TRIM(x)` | `"an NGUYEN"` — no spaces at the ends, single spaces inside |
| `PROPER(x)` | capital first letter of every word |
| `UPPER(x)` / `LOWER(x)` | all capitals / all lower case |
| `SUBSTITUTE(x," ","")` | removes **every** space (emails, phones) |

![Text cleaning functions before and after](/lessons/excel-text-functions-data-cleaning/text-cleaning.svg)

```text
=PROPER(TRIM(leads!B2))          "  an   NGUYEN " -> "An Nguyen"
=LOWER(SUBSTITUTE(leads!C2," ",""))
```

`TRIM` keeps one space between words, so it is right for names and wrong for emails.

## 2. Position-based extraction

```text
=LEFT(text, n)        first n characters
=RIGHT(text, n)       last n characters
=MID(text, start, n)  n characters from position start
=LEN(text)            number of characters
=FIND(find, text)     position of find (case-sensitive; SEARCH ignores case)
```

Typical pattern: the first word is everything before the first space:

```text
=LEFT(B2, FIND(" ", B2) - 1)
=MID(K2, FIND("#", K2) + 1, 5)          5 characters right after the #
```

Counting characters breaks when the pieces have variable lengths (HN vs HCM). Prefer delimiters.

## 3. Delimiter-based extraction

![Extracting parts with delimiters](/lessons/excel-text-functions-data-cleaning/delimiters.svg)

```text
=TEXTBEFORE(text, "-")              before the first "-"
=TEXTAFTER(text, "-")               after the first "-"
=TEXTAFTER(text, "-", -1)           after the LAST "-"
=TEXTBEFORE(TEXTAFTER(E2,"-"),"-")  between the 1st and 2nd "-"
```

Key=value strings: `TEXTBEFORE(TEXTAFTER(ref,"source=")&"|","|")` — appending the delimiter makes it work when the key is the last one.

## 4. Replacing and joining

```text
=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(D2," ",""),"-",""),".","")     remove 3 separators
=A2&" <"&B2&">"                                                    join with &
=TEXTJOIN(", ", TRUE, G2:I2)                                       join a range, skip blanks
```

## 5. Text that should be numbers

Text functions always return **text**. `"0042"` is not 42 and `SUM` ignores text. Convert with `VALUE`, after removing units and thousands separators:

```text
=VALUE(TEXTAFTER(E2,"-",-1))                                  "0042" -> 42
=VALUE(SUBSTITUTE(SUBSTITUTE(F2," USD",""),",",""))           "1,250.50 USD" -> 1250.5
```

But keep phone numbers and IDs with leading zeros as **text**: converting them loses the 0.

## 6. Duplicates

An **expanding range** counts how many times a value appeared up to the current row:

```text
=COUNTIF(leads!$C$2:C2, leads!C2)      1 on the first entry, 2 on the second…
```

## 7. Cleaning checklist

1. Spaces: TRIM (names) or SUBSTITUTE (codes, emails, phones).
2. Case: PROPER for names, LOWER for emails, UPPER for codes.
3. Split by delimiter, not by character count.
4. Convert numbers with VALUE; keep IDs as text.
5. Handle blanks and missing pieces (`IF(x="",…)`, `IFERROR`).
6. Flag duplicates instead of deleting them.
