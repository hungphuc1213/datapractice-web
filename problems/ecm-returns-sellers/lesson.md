# Returns and seller quality

Every month the dashboard brings the same good news: the return rate has just fallen. And every time, four weeks later, the figure is revised upwards. Nothing has improved. The most recent customers simply have not returned their items yet.

In this lesson you learn to pick the orders that are old enough to judge, use the right denominator, calculate what a return costs, and build a fair scorecard for sellers.

## Only judge orders that are old enough

If customers have 30 days to return an item, an order delivered yesterday tells you nothing. An order can be judged once the whole return window has passed, and it is then called **mature**.

![The latest month is not mature](/lessons/ecm-returns-sellers/maturity.svg)

For example, a report is prepared on 30 June:

| Delivered | Window closes | On 30 June |
|---|---|---|
| 28 May | 27 June | Mature, include it |
| 5 June | 5 July | Not mature, wait |

So on 30 June you can only judge orders delivered up to 31 May. In a chart, group by delivery month, then hide the immature months or draw them with a dashed line so that nobody misreads them. The same approach works for retention, refunds and bad debt.

## Choose the right denominator

| Question | Numerator | Denominator |
|---|---|---|
| How often do orders come back? | orders with a return | delivered orders |
| How many items come back? | returned units | delivered units |
| How much money goes back? | refunded amount | net revenue |

Cancelled and undelivered orders cannot be returned, so they do not belong in the denominator. Suppose 1,000 orders are placed, 100 are cancelled, 50 could not be delivered and 102 are returned. Divided by 1,000 the rate is 10.2%. Divided correctly by the 850 delivered orders, it is 12.0%.

## Return reasons show who should act

Each reason usually leads to a different team. Wrong size points to the size chart and the product page. Not as described means checking the photos, the text and the seller. Damaged goods are a question for packaging and the carrier. A change of mind is fairly normal, especially after promotions that encourage impulse buying.

Look at the cost as well, because a return is more expensive than most people think. Take a dress priced at 400,000 VND. Delivery costs 30,000, the way back 30,000, checking and repacking 10,000. To sell it again you have to discount it by 25%, which costs another 100,000. In total the shop spends 170,000 VND on an order that brings in nothing.

## A scorecard for sellers

A good scorecard has few criteria and clear limits. Three are commonly used:

1. Late shipment rate: late shipments divided by shipped orders.
2. Cancellation rate: orders cancelled by the seller divided by all orders.
3. Rating, with a minimum number of reviews.

To be fair, add a minimum number of orders. Look at these two sellers, with a late shipment limit of 5% and a minimum of 50 orders:

| Seller | Orders | Late | Rate |
|---|---|---|---|
| Tiny Tea | 12 | 1 | 8.3% |
| Big Shoes | 2,000 | 120 | 6.0% |

By rate alone Tiny Tea looks worse, but it has only 12 orders and was late once, which could be one unlucky day. Big Shoes kept 120 customers waiting, so that is the seller to warn. Tiny Tea stays under observation until it has enough orders.

When you write the rule, say what happens exactly at the limit. "Above 5%" and "5% or more" will penalise different sellers.

> [!TRY]
>
> A report says: "The June return rate is 4.9%, down from 12.4% in May. Calculated on 1 July as returns made in June divided by June orders." The return window is 30 days. There are two mistakes in this calculation. Can you find them?

> [!ANSWER]
>
> The first is that the data is immature. On 1 July almost no June order has passed its 30 days.
>
> The second is that the numerator and the denominator describe different orders. Items returned in June were mostly delivered in May. Group by delivery month and divide by delivered orders. The June figure can be published from 31 July.

## In short

The latest period is almost always too young to judge. The numerator and the denominator must describe the same set of orders. For scores that can get a seller suspended, set a minimum number of orders and put the rules in writing.
