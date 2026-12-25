# How online retail makes money

Lumo Mart announces a record month with a GMV of 100 billion VND. The same week, Finance has to borrow money to pay suppliers. Both stories are true; each side is simply looking at a different number.

This lesson follows the money in an online shop, from the moment a customer places an order to the profit that is left at the end. Once you know this path, you can tell which number belongs in a report, and when selling more actually loses more.

## From GMV to the money you keep

**GMV** (gross merchandise value) is the value of everything customers ordered. On the way from GMV to profit, each step takes something away.

![From GMV to contribution margin](/lessons/ecm-business-model/waterfall.svg)

| Level | What it removes | Who watches it |
|---|---|---|
| GMV | Nothing, cancelled orders included | Marketing, investors |
| Net revenue | Cancellations, vouchers, refunds | Finance |
| Gross profit | Cost of the goods | Category managers |
| Contribution margin | Shipping, payment fees, marketing | Whoever decides to grow |

With so many levels, always write the name of the level next to the number. If you only say "revenue of 68 billion", nobody knows what has been deducted.

Follow one order of 500,000 VND:

| Step | Amount | What is left |
|---|---|---|
| GMV | 500,000 | 500,000 |
| Voucher | −50,000 | 450,000 = net revenue |
| Cost of the goods | −330,000 | 120,000 = gross profit |
| Shipping 35,000, payment fee 10,000, advertising 40,000 | −85,000 | 35,000 = contribution |

The shop keeps 35,000 VND, or 7% of the amount the customer sees on the screen. If the order is refunded, the delivery fee and the advertising are lost too.

## Retailers and marketplaces

There are two common models. A retailer (1P) buys goods and resells them, so its revenue is what customers pay. A marketplace (3P) connects sellers with buyers, so its revenue is only commission and fees. Revenue divided by GMV is called the **take rate**, usually between 5% and 20%.

Suppose shop X works as 1P and platform Y as 3P, both with a GMV of 100 billion. X records about 100 billion in revenue, while Y charges 12% and records only 12 billion. Looking at revenue, you might think X is eight times larger. When you compare the two models, compare GMV with GMV and margin with margin.

## Does each order make money?

```formula
Contribution margin per order = (net revenue − variable costs) / orders
```

Variable costs only arise when there is an order: cost of goods, delivery, payment fees and advertising. Office rent and salaries are not included here.

Take an order of 180,000 VND with a gross margin of 25%, or 45,000. Delivery costs 30,000, payment 4,000 and advertising 20,000. That adds up to 54,000, so each order loses 9,000 VND. Sell ten times as many and you lose ten times as much.

Now the shop offers free delivery only from 240,000 VND, and customers add items to reach it. Gross margin rises to 60,000 and the payment fee to 5,000 while the rest stays the same, so each order earns 5,000 VND. Changing one delivery rule is enough to make growth worthwhile.

## Questions to settle before the analysis

Before writing the first query, agree on four points with the other teams. Otherwise the dashboards will hardly ever match:

1. Does an order count when it is placed, paid or delivered?
2. Who pays for the voucher, the platform or the seller?
3. Is a refund recorded on the order date or the refund date?
4. Do the amounts include VAT and delivery fees?

In the query, remember that one order can be refunded several times, so bring refunds to one row per order before joining:

```sql
-- One row per order first, then join: an order can have several refunds
SELECT order_id, SUM(amount) AS refunded
FROM refunds
GROUP BY order_id;
```

> [!TRY]
>
> In June a shop has a GMV of 200 billion. Cancelled orders are 10% of GMV, vouchers 8 billion, refunds 12 billion, cost of goods 110 billion, and delivery, fees and marketing 45 billion. Calculate the contribution margin.

> [!ANSWER]
>
> Net revenue = 200 − 20 − 8 − 12 = 160 billion. Gross profit = 160 − 110 = 50 billion. Contribution margin = 50 − 45 = 5 billion, or 2.5% of GMV.
>
> That is very thin. Another 5 billion in refunds would wipe it out.

## In short

GMV tells you how active a shop is, while contribution margin tells you how healthy it is. Every revenue figure needs a name and a definition. If each order loses money, selling more will not help.
