# Business Case Studies: EDA, Cohort & RFM

This topic puts everything together on real analyst questions: summarising a metric, spotting outliers, correlations, cohort retention, RFM, funnels, channel quality, repeat purchase timing and a monthly business review. Each section is a reusable recipe.

Example `orders(order_id, customer_id, ordered_at, amount, channel, is_subscription)` and `events(user_id, step, ts)`.

## 1. Describe a metric

```python
s = orders["amount"]
summary = s.describe(percentiles=[0.25, 0.5, 0.75, 0.9])
# count, mean, std, min, 25%, 50%, 75%, 90%, max
summary.to_frame("amount").reset_index(names="stat")
```

The **median** is robust to a few huge orders; the mean is not. When mean ≫ median, the distribution is skewed: report both.

## 2. Outliers with the IQR rule

```python
q1, q3 = s.quantile([0.25, 0.75])
iqr = q3 - q1
low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
orders["is_outlier"] = ~s.between(low, high)
```

`quantile` uses linear interpolation by default; keep the default unless the statement says otherwise. Outliers are flagged, not automatically deleted: they may be real VIP orders or data errors.

## 3. Correlation between customer metrics

```python
cust = orders.groupby("customer_id").agg(orders=("order_id", "count"),
                                         revenue=("amount", "sum"),
                                         avg_order=("amount", "mean"))
cust.corr(method="pearson").round(2)        # or method="spearman" for rank correlation
```

Correlation measures a linear relationship between −1 and 1; it does **not** prove causation, and one outlier can drive it. Spearman is safer with skewed data.

## 4. Monthly cohort retention

![Reading a cohort retention matrix](/lessons/eda-and-business-case-studies/cohort-retention.svg)

```python
o = orders.assign(month=orders["ordered_at"].dt.to_period("M"))
o["cohort"] = o.groupby("customer_id")["month"].transform("min")
o["age"] = (o["month"] - o["cohort"]).apply(lambda d: d.n)          # months since first order

active = o.groupby(["cohort", "age"])["customer_id"].nunique().unstack(fill_value=0)
retention = active.div(active[0], axis=0).round(3)                  # divide by cohort size
```

Same logic as in SQL: cohort = first month, count **unique** customers, divide by month 0. Subtracting two monthly Periods gives an offset whose `.n` is the number of months.

## 5. RFM with qcut

```python
ref = pd.Timestamp("2026-07-01")
rfm = orders.groupby("customer_id").agg(
    recency=("ordered_at", lambda x: (ref - x.max()).days),
    frequency=("order_id", "count"),
    monetary=("amount", "sum"),
)
rfm["R"] = pd.qcut(rfm["recency"], 5, labels=[5, 4, 3, 2, 1]).astype(int)          # recent → 5
rfm["F"] = pd.qcut(rfm["frequency"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
rfm["M"] = pd.qcut(rfm["monetary"], 5, labels=[1, 2, 3, 4, 5]).astype(int)
rfm["RFM"] = rfm["R"].astype(str) + rfm["F"].astype(str) + rfm["M"].astype(str)
```

- Reversed labels for recency: fewer days = better.
- Frequency has many ties (lots of customers with 1 order) so the quantile edges collide; ranking first (`rank(method="first")`) makes qcut work and is a common convention. Follow the statement.

## 6. Funnel

![A conversion funnel with step rates](/lessons/eda-and-business-case-studies/funnel.svg)

```python
steps = ["visit", "view_product", "add_to_cart", "checkout", "purchase"]
users = events.groupby("step")["user_id"].nunique().reindex(steps, fill_value=0)
funnel = users.to_frame("users")
funnel["conv_from_prev"] = (funnel["users"] / funnel["users"].shift(1)).round(3)
funnel["conv_from_top"]  = (funnel["users"] / funnel["users"].iloc[0]).round(3)
```

`reindex(steps)` forces the business order (groupby would sort alphabetically). A stricter funnel only counts users who did **all previous steps** (and in time order): check the statement's definition.

## 7. Channel quality report

```python
first = orders.sort_values("ordered_at").drop_duplicates("customer_id")[["customer_id", "channel"]]
cust = cust.reset_index().merge(first, on="customer_id")
report = cust.groupby("channel").agg(
    customers=("customer_id", "nunique"),
    repeat_rate=("orders", lambda x: (x >= 2).mean()),
    avg_revenue=("revenue", "mean"),
).round(3).sort_values("avg_revenue", ascending=False).reset_index()
```

Quality is about what customers do **after** acquisition, so attribute each customer to the channel of their first order.

## 8. Time to second order

```python
o = orders.sort_values(["customer_id", "ordered_at"])
o["n"] = o.groupby("customer_id").cumcount() + 1
first_two = o[o["n"] <= 2].pivot(index="customer_id", columns="n", values="ordered_at")
days = (first_two[2] - first_two[1]).dt.days.dropna()
days.median()
```

`cumcount()` numbers rows within each group from 0. Customers with only one order have no second date (NaN) and are excluded from the median, but they count in the "never returned" share.

## 9. Subscription vs one-off

```python
seg = np.where(orders.groupby("customer_id")["is_subscription"].transform("any"), "subscriber", "one-off")
comp = orders.assign(segment=seg).groupby("segment").agg(
    customers=("customer_id", "nunique"),
    orders=("order_id", "count"),
    revenue=("amount", "sum"),
)
comp["orders_per_customer"] = (comp["orders"] / comp["customers"]).round(2)
comp["revenue_share"] = (comp["revenue"] / comp["revenue"].sum()).round(3)
```

Define the segment at customer level first, then aggregate; otherwise one customer can land in both groups.

## 10. Monthly business review (MBR)

```python
m = orders.set_index("ordered_at").resample("MS").agg(
    orders=("order_id", "count"),
    customers=("customer_id", "nunique"),
    revenue=("amount", "sum"),
)
m["aov"] = (m["revenue"] / m["orders"]).round(0)
m["revenue_mom_pct"] = (m["revenue"].pct_change() * 100).round(1)
m = m.reset_index().rename(columns={"ordered_at": "month"})
```

A good MBR table has: volume (orders, customers), value (revenue, AOV), and change vs last month. Then write 2–3 sentences of insight: what changed, why (which segment/channel drove it) and what to do next.

## Checklist

- Metric definition from the statement (paid only? unique customers?) applied first.
- Reference date fixed; recency direction correct; qcut ties handled.
- Funnel steps in business order; strict vs loose definition.
- Customer-level segmentation before aggregating.
- Denominators correct (cohort size, previous step, total), rounding as asked.
