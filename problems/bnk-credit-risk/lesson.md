# Credit risk and loan quality

A bank lends aggressively over the summer. By September the bad debt ratio has fallen and everyone is pleased. The following March, bad debt surges. The signs were already in the data in autumn; the metric they were watching just did not show them.

This lesson helps you classify loans by days past due, understand why the bad debt ratio can improve while risk is rising, and use two early-warning tools: roll rates and vintages.

## Counting days past due

**DPD** (days past due) is the number of days since the oldest unpaid instalment. Loans are grouped by this number, and loans more than 90 days late are usually called non-performing loans, or **NPL**.

![Days past due buckets](/lessons/bnk-credit-risk/dpd-buckets.svg)

Day 90 itself often causes arguments, so the rule should clearly say more than 90. Many banks also classify by customer rather than by loan.

For example, Mr A has one loan of 200 million that is 95 days late and another of 300 million that is paid on time. Classified by loan, NPL is 200 million. Classified by customer, both loans are non-performing, 500 million in total. Both methods are valid, so ask the risk team which regulation applies before you build the report.

## Why the NPL ratio can mislead

```formula
NPL ratio = outstanding of the bad loans / total outstanding
```

The ratio is based on amounts, not on the number of loans. Suppose NPL is 30 billion out of 1,000 billion, or 3.0%. During the quarter the bank lends another 500 billion. NPL is still 30 billion but total loans are now 1,500 billion, so the ratio drops to 2.0%. The report looks much better, although no customer has paid back anything extra.

New lending is only one reason. The ratio also falls when the bank writes off loans, because they leave the numerator. And newly granted loans have not had time to go bad.

## Roll rates give an early signal

A **roll rate** is the share of one group of loans that moves into the next, later group within a month. Suppose 500 billion is 1 to 30 days late. Of this, 12% moves to 31-60 days, 40% of that to 61-90, and 60% of the rest passes 90 days. Multiplied out, 500 × 12% × 40% × 60% = 14.4 billion will become NPL in about three months.

If the first rate rises from 12% to 20% this month, the expected amount becomes 24 billion. You know this today, while the NPL ratio will take months to move.

## Vintage analysis

A **vintage** is a group of loans granted in the same month. Their age is measured in months since they were granted, called **MOB** (months on book).

| Vintage | MOB 3 | MOB 6 |
|---|---|---|
| January | 1.2% | 2.4% |
| April | 2.9% | not yet |

After three months, 2.9% of the April loans were late, against 1.2% for January at the same age. Loan quality is getting worse, and you can see it very early.

Read down a column to compare months at the same age, and across a row to see how one month ages. Leave a cell empty when not enough time has passed. A 0 there would look like an excellent result.

The rate in such a table is usually **ever 30+**: a loan that was once more than 30 days late still counts, even if the customer has caught up since.

> [!TRY]
>
> A vintage has 2,000 loans. By month three, 40 have been more than 30 days late at least once, and 10 of those have caught up. Calculate ever 30+ and current 30+. Which one is better for comparing vintages?

> [!ANSWER]
>
> Ever 30+ = 40 / 2,000 = 2.0%. Current 30+ = 30 / 2,000 = 1.5%.
>
> Use ever 30+. The current rate also depends on how well the collections team works, so it would mix lending quality with collections quality.

## In short

The NPL ratio tells you what has already happened, while roll rates and vintages show what is coming. When a bank grows fast, bad debt is easily hidden. To compare lending quality between months, compare loans at the same age.
