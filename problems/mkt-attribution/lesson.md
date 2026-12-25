# Attribution and incrementality

The shop sells one lipstick. The video team claims it, the search team claims it, and so does the e-mail team. Add up their reports and you get 180% of the real orders.

This lesson answers two questions. The first is how to share the credit for an order between channels. The second is harder: would the order have come without any advertising?

## One journey, several ways to share

Before buying, customers usually meet a brand several times. Each contact is a **touchpoint**. The rule for sharing an order's revenue between touchpoints is an **attribution** model.

![Three attribution models for one sale](/lessons/mkt-attribution/models.svg)

| Model | Who gets the credit | Tends to favour |
|---|---|---|
| Last click | The last touchpoint | Search, e-mail, vouchers |
| First click | The first touchpoint | Video, influencers |
| Linear | Everybody, in equal parts | Nobody, but also weak contacts |

Take an order of 600,000 VND. The customer watched a video on Monday, searched on Google on Wednesday, opened an e-mail on Friday and then bought. Three models give three results:

| Model | Video | Search | E-mail |
|---|---|---|---|
| Last click | 0 | 0 | 600,000 |
| First click | 600,000 | 0 | 0 |
| Linear | 200,000 | 200,000 | 200,000 |

The customer did exactly the same in all three rows; only the sharing rule differs. But next month's budget may follow that rule, so the report has to say which model it uses.

Whichever model you choose, the revenue shared between channels must add up to exactly the real revenue. If it does not, some orders are counted twice or missing.

## How many days back?

A touchpoint only counts if it happened within a certain period before the purchase, called the **lookback window**. A longer window gives more credit to channels that customers meet early, such as video. A short one favours channels close to the purchase.

For example, a customer buys on 20 June after watching a video on 8 June and searching on 15 June. With 14 days both channels count. With 7 days only search remains, and video loses an order although its quality has not changed. So never compare two months that use different lookback windows.

Orders without any touchpoint in the window go into a "Direct" group and stay in the report.

## Share orders with SQL

```sql
WITH touches AS (
    SELECT o.order_id, o.amount, t.channel,
           ROW_NUMBER() OVER (PARTITION BY o.order_id ORDER BY t.touched_at DESC) AS from_last,
           COUNT(*)     OVER (PARTITION BY o.order_id)                          AS n
    FROM orders o
    JOIN touchpoints t ON t.customer_id = o.customer_id
                      AND t.touched_at <= o.ordered_at
                      AND t.touched_at >  o.ordered_at - INTERVAL '7 days'
)
SELECT channel,
       SUM(amount) FILTER (WHERE from_last = 1) AS last_click,
       SUM(amount / n)                          AS linear
FROM touches
GROUP BY channel;
```

Pay attention to the join in this query. Touchpoints after the purchase are excluded, as they should be. But orders without any touchpoint disappear too. To keep them, use a `LEFT JOIN` and label them "Direct".

## What if there had been no advertising?

Attribution only shares orders that already exist. To know how many orders the advertising really added, you need a randomly chosen group of customers who do not see the campaign, called a **holdout**.

![Exposed group against holdout](/lessons/mkt-attribution/holdout.svg)

```formula
Incremental orders = customers reached × (rate of the exposed group − rate of the holdout)
```

Suppose 100,000 customers receive an e-mail and 2.4% of them buy, which makes 2,400 orders. In a holdout group of the same size, 2.0% buy without receiving anything. So the e-mail only added 100,000 × 0.4% = 400 orders. In other words, five out of six buyers would have bought anyway.

The cost per order changes completely too. The campaign cost 40 million VND. Divided by 2,400 orders that is 16,667 VND each; divided by the 400 additional orders it is 100,000 VND each.

> [!WARNING] The holdout must be random
>
> If you use customers who have not bought for a long time, they buy less for other reasons and the e-mail looks brilliant. Draw the group at random before the campaign starts.

> [!TRY]
>
> Order A is worth 900,000 VND: the customer met an influencer once and then searched twice. Order B is worth 300,000 VND: the customer only opened an e-mail. Share the revenue between the channels by last click and by linear, counting every touchpoint once.

> [!ANSWER]
>
> By last click, search gets 900,000, e-mail 300,000 and influencer 0.
>
> By linear, order A gives 300,000 to each touchpoint. Influencer gets 300,000, search appears twice and gets 600,000, and e-mail gets 300,000 from order B.
>
> Both ways add up to 1,200,000, which matches the real revenue.

## In short

Attribution is a rule for sharing orders, and it does not prove which channel created them. When you report, state the model and the lookback window, and check that the total matches real revenue. To know what a campaign added, compare it with a random holdout.
