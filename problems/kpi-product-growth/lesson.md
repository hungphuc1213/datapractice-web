# Product & Growth Metrics

Financial KPIs tell you what happened to the money; product metrics tell you **why**. They follow users along their journey: do they arrive, do they experience the value, do they come back, do they pay, do they bring others? This topic covers the funnel framework, activation, cohort retention, engagement and growth accounting: the toolkit every product analyst uses daily.

## 1. AARRR: the user journey

| Stage | Question | Example metrics |
|---|---|---|
| **Acquisition** | Do the right people arrive? | Installs and sign-ups by channel, CAC |
| **Activation** | Do they experience the core value quickly? | % of new users completing the first lesson within 3 days |
| **Retention** | Do they come back? | D1 / D7 / D30 retention, WAU |
| **Revenue** | Do they pay? | Trial-to-paid conversion, ARPU, LTV |
| **Referral** | Do they bring others? | Invites sent per user, referral sign-ups |

![The AARRR funnel](/lessons/kpi-product-growth/aarrr.svg)

Read it as a funnel: each stage has a conversion rate from the previous one. The biggest drop is usually the best place to invest. Retention sits in the middle for a reason: without it, acquisition spending fills a leaky bucket.

## 2. Activation: the "aha moment"

**Activation** = a new user completes the key action that predicts long-term use, within a time window.

| Product | Activation event (example) | Window |
|---|---|---|
| E-wallet | First successful payment after linking a bank | 7 days |
| Language app | First lesson completed | 3 days |
| Social app | Follows ≥ 5 accounts | 7 days |
| B2B SaaS | Team invites ≥ 2 colleagues and creates a project | 14 days |

How to find the event: compare users who are still active at day 30 with those who are not, and look for early actions that strongly separate the two groups. Then confirm with an experiment: pushing more users to the action should raise retention.

**Activation rate by acquisition channel** shows which channels bring real users, not just installs. A cheap channel with a low activation rate is often more expensive per *activated* user.

```sql
-- Activation within 3 days of sign-up, by channel
SELECT u.channel,
       COUNT(*) AS signups,
       COUNT(*) FILTER (WHERE a.first_lesson_at < u.signup_at + INTERVAL '3 days') AS activated,
       ROUND(100.0 * COUNT(*) FILTER (WHERE a.first_lesson_at < u.signup_at + INTERVAL '3 days')
             / COUNT(*), 2) AS activation_pct
FROM users u
LEFT JOIN first_lessons a ON a.user_id = u.user_id
GROUP BY u.channel;
```

Note the `LEFT JOIN`: users who never completed a lesson must stay in the denominator.

## 3. Retention and cohorts

A **cohort** groups users by when they started (install day, sign-up week, first purchase month). Comparing cohorts compares like with like: users who joined after a product change vs before it.

- **DN retention** (classic) = % of the cohort active **exactly** on day N after joining: D1, D7, D30.
- **Rolling / unbounded retention** = % active on day N **or later**. Higher, useful for infrequent products.
- **Weekly / monthly retention** for products used weekly (groceries) or monthly (bill payment).

A cohort retention table:

| Cohort (install week) | Users | D1 | D7 | D30 |
|---|---|---|---|---|
| 2026-W14 | 4,200 | 41% | 22% | 13% |
| 2026-W15 | 3,900 | 43% | 24% | 14% |
| 2026-W16 | 4,500 | 47% | 27% | (not yet) |

Read it down a column to see whether newer cohorts retain better; read along a row to see the decay curve. A curve that **flattens** (D30 ≈ D60) means you have a core of retained users; a curve that keeps falling towards zero means no product-market fit yet.

Young cohorts do not have D30 data yet: leave the cell **empty**, never 0%.

## 4. Engagement: DAU, WAU, MAU and stickiness

- **DAU / WAU / MAU** = distinct users active on a day / in a week / in a month. Always count **distinct users**, never events.
- **Stickiness = average DAU / MAU.** 20% means the average monthly user is active about 6 days a month. Messaging apps reach 50%+; travel apps are naturally low.
- Define "active" carefully (previous topic): an app open is weaker than a transaction.

Stickiness depends on the natural frequency of the use case: compare it with similar products, not across categories.

## 5. Growth accounting

Reporting "MAU +5%" hides what happened underneath. Growth accounting splits the users of a month into groups:

![Growth accounting waterfall](/lessons/kpi-product-growth/growth-accounting.svg)

| Group | Definition (this month = M) |
|---|---|
| **New** | Active in M for the first time ever |
| **Retained** | Active in M and in M−1 |
| **Resurrected** | Active in M, not in M−1, but active at some earlier month |
| **Churned** | Active in M−1 but not in M |

Identities:

> **MAU(M) = New + Retained + Resurrected**
> **MAU(M) − MAU(M−1) = New + Resurrected − Churned**

| Month | MAU | New | Retained | Resurrected | Churned |
|---|---|---|---|---|---|
| May | 100,000 | 30,000 | 62,000 | 8,000 | 35,000 |
| Jun | 105,000 | 33,000 | 64,000 | 8,000 | 36,000 |

MAU grew 5%, but 36% of May's users churned. Growth relies on 33,000 new users a month: when acquisition spending stops, MAU falls. The useful ratio is the **quick ratio** = (New + Resurrected) / Churned = 41,000 / 36,000 ≈ 1.1; healthy consumer products are usually above 1.5.

## 6. Referral and virality

- **Invites per user** and **invite acceptance rate**.
- **Viral coefficient K** = invites per user × acceptance rate. K = 0.3 means every 10 users bring 3 more; K > 1 means self-sustaining growth (rare).

## 7. Common mistakes

- Counting events instead of distinct users for DAU / MAU.
- Showing 0% for cohorts that are too young to have the metric.
- Activation events chosen because they are easy to log, not because they predict retention.
- Celebrating MAU growth without looking at churn and the quick ratio.
- Comparing stickiness across products with different natural frequencies.

## Key takeaways

- AARRR organises metrics along the user journey; invest at the biggest drop.
- Activation = key action within a window; validate it against retention and compare by channel.
- Retention by cohort (D1 / D7 / D30); a flattening curve signals a retained core; leave young cohorts empty.
- Stickiness = average DAU / MAU, counted on distinct users.
- Growth accounting: MAU = New + Retained + Resurrected; watch churn and the quick ratio.
