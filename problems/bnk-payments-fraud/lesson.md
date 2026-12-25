# Payments and fraud

In one payment app, 14% of transactions fail. The product team blames the design, the bank blames the customers, and the customers blame the app. The argument only ends when someone opens the table that records the reason for each failure.

In this lesson you learn to calculate the payment success rate, find the cause when it drops, write a rule that detects stolen cards, and choose an alert threshold based on cost.

## What is the success rate based on?

![Payment funnel](/lessons/bnk-payments-fraud/payment-funnel.svg)

```formula
Success rate = successful payments / payment attempts
```

A customer may try several times for the same order, so the number depends on how you count. Say order 88 fails twice before it succeeds, while order 89 succeeds at once. By attempt, the rate is 2 / 4 = 50%. By order, both were paid, so the rate is 100%.

Both are useful. The first shows how much trouble customers had, the second shows whether revenue was lost. Just do not mix them in one chart.

## Read the decline reasons

| Reason | Type | Who acts |
|---|---|---|
| Insufficient balance | customer | Reminder, another payment method |
| Wrong code (OTP) | customer or UX | Product team |
| Bank timeout | technical | Engineering, bank partner |
| Blocked by the risk rule | our decision | Fraud team |

When the success rate falls, split it by bank, payment method, app version and time of day. Technical faults tend to concentrate in one place, while changes in customer behaviour are spread out.

Suppose the rate falls from 93% to 88%. Split by bank, you see:

| Bank | Share of attempts | Before | After |
|---|---|---|---|
| Bank A | 80% | 93% | 92% |
| Bank B | 20% | 93% | 72% |

Bank B has only 20% of the attempts but fell by 21 points, so it pulls the overall rate down by 20% × 21 = 4.2 of the 5 points. The main cause is a technical incident with one partner, and there is no need to rush into redesigning the checkout.

## Detect stolen cards

Fraudsters usually test a stolen card with many small transactions within minutes. A **velocity rule** counts the attempts per card within a short period, looking back from each transaction:

```sql
COUNT(*) OVER (
  PARTITION BY card_id ORDER BY paid_at
  RANGE BETWEEN INTERVAL '10 minutes' PRECEDING AND CURRENT ROW
)
```

Why not count in fixed blocks such as 10:00 to 10:10? Suppose a card is tried at 10:08, 10:09, 10:11, 10:12 and 10:13, and the rule raises an alert at 5 attempts in 10 minutes. Fixed blocks split them into 2 and 3, so there is no alert. A sliding window works differently: at 10:13 it looks back to 10:03 and finds all 5.

Remember to keep the declined attempts too, because they are the clearest sign that someone is testing a card.

## Choose the alert threshold

A low threshold catches more fraud, but also blocks more good customers and creates more review work. A high threshold does the opposite. Two familiar metrics here are **precision** (how many alerts are real fraud) and **recall** (how much of all fraud is caught).

To choose, convert both kinds of mistakes into money. Suppose each manual review costs 50,000 VND:

| Threshold | Reviews | Review cost | Missed fraud | Total |
|---|---|---|---|---|
| 60 | 800 | 40 million | 20 million | 60 million |
| 75 | 300 | 15 million | 35 million | 50 million |
| 90 | 60 | 3 million | 80 million | 83 million |

Threshold 75 has the lowest total cost. It does not catch the most fraud, nor does it give the team the quietest day, but it loses the least money.

The payment industry also measures fraud in **basis points** (bp), where 1 bp is 0.01% of the transaction value.

> [!TRY]
>
> In one month the app processes 90 billion VND and loses 45 million to fraud. Convert the loss into basis points. Last month it was 3 bp. Is this good news?

> [!ANSWER]
>
> 45 million / 90,000 million = 0.05%, or 5 bp. That is up from 3 bp, so fraud is growing faster than payments.
>
> The next step is to split it by payment method and account age to see where the increase sits.

## In short

When you report a success rate, say whether it is by attempt, order or customer. Group failure reasons by who can fix them. Use a sliding window to detect card testing, and choose the alert threshold by total cost.
