# Inventory planning

Goods on a shelf are money that cannot be used for anything else. Keep too much and there is no cash to pay suppliers; keep too little and customers go to the shop next door. For every product a planner has to answer two questions: when to order and how much.

This lesson covers how to measure the speed at which stock turns, how to calculate the order point with risk in mind, and how to turn demand into an actual purchase order.

## Turnover and days on hand

```formula
inventory turnover = cost of goods sold / average inventory value
days on hand       = days in the period / turnover
```

Suppose the cost of goods sold in a quarter is 900 million, with inventory of 140 million at the start, 160 million at the end and 150 million on average. Turnover is 900 / 150 = 6, so goods stay in the warehouse for 90 / 6 = 15 days on average.

Two things often go wrong here. First, both parts must be measured at cost. If you use revenue of 1,350 million instead, turnover becomes 9 and the warehouse looks faster than it is. Second, use average inventory, because the closing figure depends on whether a truck arrived yesterday.

High turnover is not always good news either. It can come from running out of stock all the time, so read it together with availability.

## When should you order?

Suppliers need time to deliver, so you have to order before the shelf is empty. The stock level at which you must order is the **reorder point**.

![Reorder point and safety stock](/lessons/scm-inventory-planning/reorder.svg)

```formula
reorder point = average daily demand × lead time + safety stock
safety stock  = z × standard deviation of daily demand × √(lead time)
```

The **safety stock** is a buffer for days when sales are higher than usual. Say average demand is 40 a day with a standard deviation of 10, delivery takes 9 days, and z = 1.65. Safety stock is 1.65 × 10 × 3 = 49.5, rounded to 50. The reorder point is 40 × 9 + 50 = 410.

Compare this number with the **inventory position**, which is stock on hand plus stock on order. Suppose 300 units are on the shelf and another 200 arrive on Thursday. Looking only at the shelf, you see 300 below 410 and order at once. Counted properly the position is 500, still above 410, so there is no need to order today. Forgetting the goods on the way is a common reason for ordering twice for the same demand.

## Why the square root?

Over several days, busy and quiet days partly balance each other. That is why the variation over 9 days is only 3 times that of a single day. The formula assumes that days are independent and that the supplier is always on time. If delivery times vary too, you need a larger buffer.

The value of z depends on the service level you want:

| Cycle service level | z |
|---|---|
| 90% | 1.28 |
| 95% | 1.65 |
| 99% | 2.33 |

A higher service level costs more buffer stock, and the last few percentage points are the most expensive. With a standard deviation of 10 over 9 days:

| Service level | Safety stock | Extra units |
|---|---|---|
| 90% | 38 | |
| 95% | 50 | +12 |
| 99% | 70 | +20 |

So keep 99% for the products that matter most, and accept 90% for group C.

## How much should you order?

The quantity also depends on three limits: the supplier's minimum, the pack size and the shelf life.

Suppose the target level is 600 and the current position is 380, so you need 220 units. A box holds 48, so you round up to 5 boxes, or 240 units. The supplier's minimum is 200, which is met. At 40 units a day this sells out in 6 days, far from the expiry date. You can order 240.

> [!TRY]
>
> Demand is 20 a day with a standard deviation of 6, delivery takes 4 days, z = 1.65. There are 70 units on the shelf and 40 on the way. Calculate the safety stock and the reorder point, then decide whether to order today.

> [!ANSWER]
>
> Safety stock = 1.65 × 6 × √4 = 19.8, rounded to 20. Reorder point = 20 × 4 + 20 = 100.
>
> The position is 70 + 40 = 110, still above 100, so do not order today. Tomorrow it will be about 90, so have the order ready.

## In short

For turnover, divide the cost of goods sold by average inventory. The reorder point is the demand during the waiting time plus a buffer. When you decide whether to order, look at the inventory position so that goods already on the way are not forgotten.
