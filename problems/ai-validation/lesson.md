# Validation and evaluation

A monthly report drafted by AI shows five sales channels. It is neatly laid out and the total looks reasonable. Ten minutes before the meeting someone asks, "Where is Kiosk?" Nobody had noticed, because when we check a report we usually look only at what is on the page.

This lesson makes your checking more systematic. You will learn four layers of verification, how to reconcile with the source so that missing items show up too, and how to measure the quality of a prompt with a golden set, precision and recall.

## Four layers of verification

| Layer | Question | Example |
|---|---|---|
| Structure | Enough rows, right grain, right types? | Number of rows = number of stores |
| Reconciliation | Does it match an independent source? | Less than 1% away from the ledger |
| Plausibility | Does the number make sense? | A rate between 0 and 100% |
| Business | Is the definition right? | Cancelled orders excluded, like Finance does |

Apply them to a revenue report by store with 48 rows and a total of 9.6 billion. At the structure layer, you remember the company has 50 stores, so two are missing. At the reconciliation layer, Finance has 9.9 billion, a gap of about 3%. The other two layers are fine: every store is between 50 and 400 million, and both sides already deducted refunds. Put together, the likely story is that two stores were dropped in a join.

Two popular habits do not help at all. Running the same query again reproduces the same mistake. Asking the assistant "are you sure?" only gets you another plausible paragraph. Real verification needs a second calculation that is independent of the first.

## Reconcile from both sides

If you `LEFT JOIN` from the report to the source, you only see channels the report already has, and Kiosk will never appear. A `FULL JOIN` looks from both sides:

![One-sided and two-sided reconciliation](/lessons/ai-validation/reconcile.svg)

```sql
SELECT COALESCE(s.channel, r.channel) AS channel,
       CASE WHEN r.channel IS NULL THEN 'missing in report'
            WHEN s.channel IS NULL THEN 'not in source'
            WHEN ABS(r.revenue - s.revenue) <= 0.01 * s.revenue THEN 'match'
            ELSE 'mismatch' END AS status
FROM source s
FULL JOIN report r ON r.channel = s.channel;
```

Agree on the acceptable difference beforehand, for example 1% at most. If you wait for the result before choosing the threshold, it is easy to persuade yourself that any gap is fine.

## Golden set

A **golden set** is a collection of cases whose answers were verified by a person. Whenever you change the prompt or the model, you run the same set again so the comparison is fair.

| id | input | verified answer | type |
|---|---|---|---|
| 1 | "3 days late" | Delivery | typical |
| 2 | "Late and broken, refund please" | Needs review | difficult |
| 3 | "" | Needs review | rare |

Include common, difficult and rare cases, because with easy cases alone every version scores 100%. Start with about 50, and add a new one each time you meet an error in real work. Do not use golden set cases as examples in the prompt, since that would be like showing students the exam in advance.

## Precision and recall

A model flags 50 tickets as fraud, and 40 of them really are. In reality there are 100 cases. Is the model good or bad? It depends on which question you ask.

![Precision and recall](/lessons/ai-validation/precision-recall.svg)

```formula
Precision = correct alerts ÷ all alerts = 40 ÷ 50 = 80%
Recall = correct alerts ÷ all real cases = 40 ÷ 100 = 40%
```

**Precision** tells you how far to trust the model when it raises an alarm. **Recall** tells you how many of the real cases it found. This model is fairly reliable when it speaks up, but it misses 60 cases.

Think of a fishing net. A fine mesh catches nearly all the fish and a lot of rubbish, like high recall with low precision. A wide mesh does the opposite: less rubbish, but many fish escape. Which one to choose depends on which mistake costs more:

| Where a mistake hurts most | Look first at |
|---|---|
| False alarm: the account of an honest customer is blocked | Precision |
| Missed case: a fraud goes through | Recall |

When you can only use one number for comparison, people often use F1. It is high only when precision and recall are both high:

```formula
F1 = 2 × precision × recall ÷ (precision + recall) = 2 × 0.8 × 0.4 ÷ 1.2 = 53%
```

## Why accuracy can mislead

Out of 1,000 orders, 10 are fraudulent. A model that always answers "not fraud" is right 990 times, an accuracy of 99%, although it never finds a single case.

So look at the result for each label. Read the confusion table below across the rows:

| | Predicted Delivery | Predicted Refund |
|---|---|---|
| Really Delivery | 45 | 5 |
| Really Refund | 20 | 30 |

Of the 50 real Refund cases, 20 were labelled as Delivery. That cell tells you which definition in the prompt needs work. Also remember the labels the model never predicted, because they do not appear in a table built only from its output.

## Checklist before publishing

1. The number of rows and the grain are as expected.
2. The total matches an independent source, within the agreed threshold.
3. No group is missing, including groups equal to 0.
4. NULLs, duplicates and the last day of the period were tested.
5. The report states the metric definition.
6. The person who verified it is named.

AI can help here too, if you ask it to find errors instead of asking it to confirm:

```prompt
Here are my query, the table definitions and the first 20 rows of the result.
Write 5 test queries that try to prove this result wrong: missing groups, duplicates, boundaries, NULL, total against the source.
For each test: the result I should see if everything is fine.
```

> [!TRY]
>
> A model reads 200 comments and labels 30 of them as Refund, 24 correctly. In reality 40 comments are about refunds. Calculate precision and recall. Customers who get no reply become very annoyed, so which number would you improve first?

> [!ANSWER]
>
> Precision = 24 / 30 = 80%. Recall = 24 / 40 = 60%.
>
> Every missed refund request is one more annoyed customer, so recall comes first. There are 16 requests still not found. Read all 16; you will probably notice one or two things they share that you can add to the prompt.

## In short

When you check a result, look for what is missing as well, and always use a second, independent calculation. Precision tells you whether alarms can be trusted, recall tells you whether everything was found. Each time you change the prompt or the model, run the golden set again before using it.
