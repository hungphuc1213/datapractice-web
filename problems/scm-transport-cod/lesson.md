# Transport costs and COD

In delivery, the last kilometre is the most expensive one. Drivers spend most of their time looking for parking, making calls and waiting for customers. If nobody opens the door, all of that money is lost.

This lesson shows you how to calculate the real cost of a delivered parcel, avoid a join mistake that multiplies costs many times over, compare hubs fairly, and reconcile cash collected by the carrier.

## Cost per successful delivery

![Cost per successful delivery](/lessons/scm-transport-cod/cost-per-delivery.svg)

```formula
Cost per delivery = total route cost / parcels really delivered
```

The denominator is the number of parcels actually delivered. If you divide by all stops, failed attempts count as finished work and the cost looks lower than it is.

Suppose a route costs 900,000 VND and has 30 stops. With 60% success the driver delivers 18 parcels at 50,000 VND each. When the company calls ahead, success rises to 80%, or 24 parcels, and the cost falls to 37,500 VND. The same truck, driver and fuel, but 25% cheaper.

This makes the **first-attempt success rate** the metric most worth watching. A missed parcel has to be delivered two or three more times, and sometimes carried all the way back to the seller. Small things help, such as confirming the phone number, agreeing on a time slot or sending a message before arrival.

## An expensive join mistake

Costs are recorded per route, while delivery results are recorded per stop. If you join the two tables and then add up, the route's cost is repeated at every stop. A route of 900,000 VND with 30 stops turns into 27 million. This mistake is called **fan-out**.

To avoid it, aggregate each table at its own level first, then join the results:

```sql
SELECT hub, SUM(route_cost) AS cost   -- one row per route
FROM routes
GROUP BY hub;
```

When the cost per parcel looks dozens of times too high, check the join first.

## Comparing hubs

Two factors have a large effect on cost: how full the truck is and how far apart the stops are.

The **load factor** is the share of capacity in use. A truck costs 1.2 million VND a day and carries 10 m³. Fully loaded, each m³ costs 120,000 VND. With only 6 m³ on board, each costs 200,000 VND, because the truck still drives the same distance.

Drop density is the number of stops per kilometre or per hour. City hubs are usually cheaper than rural ones simply because their stops are closer together. So compare hubs of the same type before you conclude which team works better.

## Reconciling cash on delivery

For a COD order, the driver collects the money and the carrier transfers it to the shop later. These three amounts have to match:

| Amount | Source |
|---|---|
| To collect | orders delivered, not returned |
| Collected | driver's report |
| Remitted | bank statement |

Two points need care in the query. One parcel can be paid in several transfers, so add them up before joining. A parcel without any transfer must still be in the list, so use a `LEFT JOIN`.

Also separate what is not due yet from what is overdue. In this example the carrier has 7 days to pay, and amounts are in thousand VND:

| Parcel | Collected | Transfers | Delivered | Status |
|---|---|---|---|---|
| A | 500 | 300 + 200 | 9 days ago | Settled |
| B | 400 | none | 3 days ago | Not due yet |
| C | 700 | 500 | 12 days ago | Overdue: 200 |

If the report only says "missing 600", the two sides will argue about parcel B although nobody owes that money yet. The amount to claim is the 200 for parcel C. When the list is long, deal with the oldest and largest items first.

> [!TRY]
>
> Hub P costs 20 million, has 800 stops and delivers 500 parcels. Hub Q costs 24 million, has 800 stops and delivers 720. Calculate the cost per stop and per delivered parcel, then say which hub does better.

> [!ANSWER]
>
> Per stop, P costs 25,000 VND and Q 30,000, so P looks cheaper. Per delivered parcel, P costs 40,000 VND and Q only 33,333.
>
> Q does better because 90% of its stops succeed, compared with 62.5% for P. Before you conclude, check that the two hubs serve similar areas.

## In short

Divide delivery costs by the number of parcels actually delivered. Before joining, check whether each table is recorded per route, stop, parcel or transfer. With COD, a difference only becomes a concern after the due date.
