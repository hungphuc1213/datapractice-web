# Subscription revenue and MRR

In January the sales team of Nodara celebrates 900 million VND. In February only 320 million comes in, and the mood in the meeting room drops. In fact no customer has left. A few companies simply paid for the whole year in January.

A subscription business receives its money very unevenly, so it needs a number that shows how much revenue really comes back every month. In this lesson you learn to calculate that number, explain why it goes up or down, and tell money received from revenue earned.

## MRR and ARR

**MRR** (monthly recurring revenue) is the recurring revenue brought to one month. If a customer pays monthly, take the monthly amount. If the customer pays yearly, divide by 12.

```formula
MRR = recurring revenue of all active subscriptions, brought to one month
ARR = MRR × 12
```

Take three payments as an example:

| Customer | Agreement | Counts for MRR |
|---|---|---|
| Lumi Studio | 10 seats at 120,000 VND per seat and month | 1,200,000 |
| Vela Bikes | 25 seats at 1,200,000 VND per seat and year | 30,000,000 / 12 = 2,500,000 |
| Pixel Forge | One-time setup fee of 5,000,000 VND | 0 |

MRR is 3.7 million and ARR is 44.4 million. The setup fee is real money, but it does not come back next month, so it is not part of MRR. The same goes for a training day sold separately and for people on a free trial. If a customer has a discount, use the amount after the discount.

The harder question is which customers count as active. A customer who says on 20 June that they will stop on 15 July is still paying on 30 June, so they belong to the MRR of June. In a query you choose one day and check two things: the subscription has started, and it has not ended yet.

```sql
SELECT SUM(seats * price_per_seat * 1.0
           / CASE WHEN billing = 'yearly' THEN 12 ELSE 1 END) AS mrr
FROM subscriptions
WHERE start_date <= DATE '2026-06-30'
  AND (end_date IS NULL OR end_date > DATE '2026-06-30');
```

## What makes MRR change?

If you only report "MRR rose by 50 million", you tell half of the story. Every change belongs to one of five movements.

| Movement | What happened |
|---|---|
| New | A customer pays for the first time |
| Reactivation | A customer who had left comes back |
| Expansion | An existing customer buys more seats or a higher plan |
| Contraction | An existing customer takes fewer seats or a lower plan |
| Churn | A customer stops paying |

![From opening MRR to closing MRR](/lessons/sas-subscription-revenue/bridge.svg)

In the picture Nodara starts the month with 500 million, wins 100 million from new, returning and growing customers, and loses 50 million. The month ends at 550 million, a growth of 10%.

Now imagine another month that also ends at 550 million, but with 220 million won and 170 million lost. The net number is the same and the situation is very different: the company is pouring water into a leaking bucket. The **quick ratio** makes this visible.

```formula
Quick ratio = (new + reactivation + expansion) ÷ (contraction + churn)
```

The first month has a quick ratio of 100 / 50 = 2.0. The second one only reaches 220 / 170 = 1.3. When the ratio comes close to 1, nearly all the sales work goes into replacing what was lost.

> [!WARNING] Always check the total
>
> Opening MRR plus all five movements must give exactly the closing MRR. If it does not, returning customers were probably counted as new, or customers who left have no row in the month and the query missed them.

## Money received is not yet revenue

Vela Bikes pays 12 million on 1 March for one year. In March the company receives 12 million, but it has only delivered one month of service. Accounting recognises 1 million of revenue per month. The rest is **deferred revenue**: the money is there, and the service is still owed to the customer.

![One yearly invoice spread over twelve months](/lessons/sas-subscription-revenue/spread.svg)

| End of | Recognised | Deferred |
|---|---|---|
| March | 1 million | 11 million |
| June | 4 million | 8 million |
| December | 10 million | 2 million |

So one month can have three correct numbers. The billed amount tells you how much new money is coming in. Revenue tells you how much of the work has been delivered. MRR tells you at which level the recurring business is running. When somebody asks for "the revenue of this month", ask which of the three they need.

## Average revenue per account

```formula
ARPA = MRR ÷ number of paying accounts
```

With an MRR of 550 million and 250 accounts, ARPA is 2.2 million. If MRR rises while the number of customers stays the same, ARPA rises too: customers are buying more, or the price went up. Look at each plan separately as well. A few large customers can lift the average while nothing changes for the many small ones.

> [!TRY]
>
> Nodara starts July with an MRR of 200 million. During the month 8 new customers join at 2.5 million each. Three customers leave who paid 9 million in total. One customer adds seats for 6 million, and another moves to a lower plan and pays 2 million less. Calculate the closing MRR, the growth and the quick ratio.

> [!ANSWER]
>
> Won: 8 × 2.5 + 6 = 26 million. Lost: 9 + 2 = 11 million.
>
> The closing MRR is 200 + 26 − 11 = 215 million, a growth of 7.5%. The quick ratio is 26 / 11 = 2.4.
>
> Of the amount won, 20 million came from new customers and 6 million from existing ones. Name both sources in your report, because two different teams are responsible for them.

## In short

MRR brings every subscription to one month and leaves out one-time payments. When it changes, split the change into five movements and check the total. A payment for a whole year has to be spread over the months, otherwise an ordinary month of sales looks like a record.
