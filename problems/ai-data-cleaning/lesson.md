# Data cleaning and text classification

A survey brings in 5,000 answers. The question "Which city do you live in?" alone has 214 different spellings, and the comment box holds everything from a single "ok" to a full page of complaints. By hand this takes about a week. With AI it takes an afternoon, provided you can show afterwards what you changed.

In this lesson you learn how to choose a tool for each cleaning task, write a controlled labelling prompt, remove duplicates without losing real customers, and keep a trail that lets you explain the result later.

## When to use rules and when to use AI

| Task | Use | Why |
|---|---|---|
| Remove spaces, change case, parse dates | Rule | Same input, same output, free |
| Map 30 known spellings of a city | Mapping table | Everybody can read and correct it |
| Label free comments | AI, then a check | Meaning cannot be written as a rule |
| Fill in a missing income | Neither | An invented value is not data |

The sensible order is rules first, a mapping table next, and AI only for what is left. You spend less money and have fewer results to check.

![Rules first, AI last](/lessons/ai-data-cleaning/rules-first.svg)

Back to the 214 city spellings. `trim` and `lower` alone bring them down to 90. A mapping table for the common spellings covers 4,850 answers. The last 150 go to AI along with the list of standard names. Of these, 20 still end up as "Unknown", and that is correct, because not every answer contains enough information.

## Write a labelling prompt

![From free text to labels](/lessons/ai-data-cleaning/label-flow.svg)

When you ask AI to classify comments, list the fixed labels, define each one, and say what to do when it is unsure.

```prompt-good
Task: label each comment with exactly one category.
Categories:
- Delivery: late, lost or damaged in transport
- Product: quality, size, colour, smell
- Payment: price, voucher, refund
- Other: anything else
- Unclear: two problems at once, irony, or not enough text
Rules: use only these labels. Copy the words that decided the label. If in doubt, choose Unclear.
Output: a table with id | label | evidence

Comments:
101 | "came 4 days late but nice colour"
102 | "the voucher did not work"
103 | "great, as always..."
```

```ai
101 | Delivery | "4 days late"
102 | Payment  | "voucher did not work"
103 | Unclear  | "great, as always..."
```

Look at line 101. The comment both complains and praises, and the model chose Delivery although the rule says Unclear. You can spot this thanks to the evidence column, where the model has to copy the words it relied on. From here you can correct the label, or add a rule that praise does not count as an issue.

The definitions deserve most of your time. With just "Payment", the model cannot know whether a refund belongs to Payment or Delivery. One line of definition per label improves the result far more than a long introduction.

## Check a sample before labelling everything

Before you run all 5,000 comments, try a small sample:

1. Take 100 comments at random, not the first 100 rows.
2. Label them yourself without looking at the AI labels.
3. Compare the two columns and read every difference.
4. Improve the definitions, then test again on new comments.

Suppose AI agrees with you on 88 out of 100. Reading the 12 differences, you find that 9 of them are refund comments labelled as Delivery. One incomplete definition caused three quarters of the errors, so that is the first thing to fix.

## Standardise without losing rows

```sql
SELECT r.raw_city,
       COALESCE(m.clean_city, 'Unknown') AS city,
       COUNT(*) AS answers
FROM responses r
LEFT JOIN city_map m ON m.raw_key = LOWER(TRIM(r.raw_city))
GROUP BY 1, 2
ORDER BY answers DESC;
```

This query uses `LEFT JOIN` to keep values that are not in the mapping table yet. With an inner join they would vanish without anyone noticing. Here they show up as "Unknown", so you can measure their share: below 2% is usually acceptable, while 20% means the mapping needs more work.

Before running it, check that `raw_key` is unique in `city_map`. If the key is repeated, the customers' answers are repeated too.

## Remove duplicates safely

Two rows with the same name are not necessarily the same person. Choose a key that identifies people first, then decide which row to keep.

```sql
WITH ranked AS (
    SELECT *, ROW_NUMBER() OVER (
        PARTITION BY LOWER(TRIM(email))
        ORDER BY updated_at DESC, customer_id DESC) AS rn
    FROM customers
    WHERE NULLIF(TRIM(email), '') IS NOT NULL
)
SELECT * FROM ranked WHERE rn = 1;
```

> [!WARNING] Watch out for empty keys
>
> All customers without an e-mail share the same empty key. If they go through the deduplication, 300 people become one. Handle the rows without a key separately and keep them.

Choosing which row to keep also takes some thought. Say two rows share the e-mail `an@example.com`: the one updated in 2024 has a phone number, the one updated in 2026 does not. Keeping the latest row loses the phone number. In that case decide field by field, and write down why.

## Keep a trail

| raw_value | clean_value | method | checked_by | date |
|---|---|---|---|---|
| hcm | Ho Chi Minh City | mapping v3 | | 2026-07-02 |
| "4 days late..." | Delivery | AI, prompt v5 | Linh | 2026-07-02 |

Sooner or later someone will ask who changed this value and why. With these columns you can answer at once. Keep the original column untouched, version your prompt, and count the rows before and after cleaning. You should be able to explain any difference.

> [!TRY]
>
> For each case, would you use a rule, a mapping table, AI, or nothing at all?
>
> 1. `"15/6/26"` and `"2026-06-15"`
> 2. `"sg"`, `"Saigon"`, `"SÀI GÒN"`
> 3. "For that price I guess it is okay"
> 4. An empty age field

> [!ANSWER]
>
> 1. A rule. First find out whether the system writes the day or the month first, because 5/6/26 could be 5 June or 6 May.
> 2. A rule for case and spaces, then a mapping table.
> 3. AI, with an Unclear label available, since the meaning is ambiguous.
> 4. Nothing. Leave it empty and report the share of missing ages.

## In short

Start with rules, then a mapping table, then AI. A labelling prompt needs fixed labels, clear definitions, evidence and a label for doubtful cases. Always check a random sample yourself, and never lose a row without knowing why.
