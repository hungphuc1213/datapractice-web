# Assortment and inventory

Stores usually lose money in two opposite ways. The item customers want is sold out, while the item nobody buys takes up the shelf. Both can happen on the same day.

This lesson helps you decide which products deserve your time, read stock health through two metrics, recognise when low sales are caused by missing stock, and find the items that are sitting dead in the warehouse.

## ABC analysis

Sort products by revenue from high to low and add up their shares. A handful usually carries most of the sales, and those are the ones to watch most closely.

| Class | Cumulative share | How to manage it |
|---|---|---|
| A | up to about 80% | Count often, never run out |
| B | next 15% | Standard rules |
| C | last 5% | Simplify, order rarely or remove |

Say a store has five products with total revenue of 1,000:

| Product | Revenue | Cumulative share | Class |
|---|---|---|---|
| Rice | 500 | 50% | A |
| Oil | 250 | 75% | A |
| Coffee | 130 | 88% | B |
| Candles | 70 | 95% | B |
| String | 50 | 100% | C |

Coffee is the product that takes the running share past 80%. Under the rule "A up to 80%", coffee belongs to B, though another company might put it in A. That is why the rule should be written down from the start.

It is worth ranking once more by profit. Some products are in group C for revenue yet in group A for profit.

## How much was sold, and how long will the rest last?

**Sell-through** tells you what part of the stock was sold. **Weeks of cover** tells you how many weeks the rest will last.

![Sell-through and weeks of cover](/lessons/ecm-assortment-inventory/stock-matrix.svg)

```formula
sell-through   = units sold / (opening stock + received)
weeks of cover = closing stock / average weekly sales
```

Read the two together. Suppose opening stock is 200, another 100 arrives, and 240 are sold in four weeks, leaving 60. Sell-through is 240 / 300 = 80%, which looks great. But the store sells 60 a week on average, so what is left covers exactly one week. If the supplier needs two weeks to deliver, the shelf will be empty for one.

When you calculate average weekly sales, include the weeks when the product was available and nobody bought it. If you skip them, slow products look better than they are.

## When stock runs out, sales no longer show demand

An empty shelf means zero sales, but customers still want the product. If you forecast from those days, you order too little and run out again. The remedy is to mark the out-of-stock days and leave them out of the average.

For example, a product sells 200 units in June and is out of stock for 10 of the 30 days. Divided by 30 days, demand looks like 6.7 a day. Divided by the 20 days in stock, real demand is 10 a day. The 10 empty days therefore cost about 100 units, and at a profit of 15,000 VND each the store lost 1.5 million VND. Sales missed this way are called **lost sales**.

For regular monitoring, many companies also use **availability**: the days in stock divided by all days, across all products.

Keep two kinds of zero apart. A week with stock and no sales still counts, because customers did not want the product. A week without stock does not count, because there was nothing to buy.

## Finding dead stock

Dead stock ties up money, takes space and ages. Ironically it never appears in the sales table, since nothing was sold. So the query has to start from the inventory table:

```sql
SELECT i.sku, COALESCE(SUM(s.units), 0) AS units_sold
FROM inventory i
LEFT JOIN sales s ON s.sku = i.sku
GROUP BY i.sku;
```

With the list in hand, decide with the team what to do: move items to another store, discount them, bundle them or return them to the supplier.

> [!TRY]
>
> In 9 weeks a blender sells 90 units, and it was out of stock for 3 of those weeks. Closing stock is 45. Calculate weeks of cover in two ways, over all weeks and over the weeks in stock, and say which one you would use.

> [!ANSWER]
>
> Over all weeks: 90 / 9 = 10 a week, so 4.5 weeks of cover. Over the weeks in stock: 90 / 6 = 15 a week, so 3 weeks.
>
> Use the second, because the three empty weeks were caused by missing stock, not by a lack of demand. If you trust 4.5 weeks, you will order too late.

## In short

ABC analysis tells you which products to look at first, and weeks of cover tells you what to do about them. When sales are zero, check whether customers did not buy or could not buy. To find dead stock, start from the inventory table.
