# Insurance claims and revenue

In June Lam Giang Hospital delivers services worth 10 billion VND, but only 6.4 billion arrives in the bank. Nobody has taken the money. Most of the rest is in claims that insurers are still checking, some was refused, and some the hospital will never receive.

This lesson follows a bill from the treatment to the payment. You will calculate the denial rate, measure how fast the money comes in, and see which operation really earns the most when theatre time is limited.

## The journey of a claim

![From treatment to payment](/lessons/hlc-claims-revenue/journey.svg)

After the treatment the hospital records codes for the diagnosis and the services and sends a **claim** to the insurer. The insurer can pay in full, pay a part, or refuse. A mistake in the coding step only shows up weeks later, when the claim comes back.

## The denial rate

```formula
Denial rate = denied claims ÷ claims with a decision
```

The hospital sends 500 claims. So far 400 have a decision, 40 of them were denied, and 100 are still open. The denial rate is 40 / 400 = 10%. If you divide by all 500 you get 8%, and this number falls every time a new batch of claims is sent, although nothing has improved.

Calculate it by value as well. The decided claims are worth 2 billion and the denied ones 340 million, which is 17%. The rate by value is much higher than the rate by number, so it is the large claims that are refused more often.

| Reason | Claims | Can it be avoided? |
|---|---|---|
| Missing document | 18 | Yes, check before sending |
| Wrong code | 11 | Yes, automatic comparison |
| Sent too late | 7 | Yes, warning before the deadline |
| Service not covered | 4 | No, but tell the patient in advance |

36 of the 40 claims, or 90%, were denied for reasons the hospital can fix by itself. This table is far more useful than a single total.

## How fast does the money arrive?

**Accounts receivable** (A/R) is money that has been billed but not received. To see whether the amount is large, turn it into days of revenue.

```formula
Days in A/R = receivables at the end of the period ÷ average revenue per day
```

April to June has 91 days and a revenue of 27.3 billion, or 0.3 billion per day. Receivables at the end of June are 13.5 billion, which equals 45 days of revenue. Three months of revenue are used so that one unusually high or low month does not distort the result.

![Receivables by age](/lessons/hlc-claims-revenue/ageing.svg)

The 45 days are still an average. An **ageing report** splits the receivables by the number of days since the invoice was sent. Here 2.4 billion is older than 90 days, which is 18%. The longer you wait, the harder it is to collect, so look at this part first.

Be careful with invoices that are paid in several parts. If you join the payments directly, an invoice with two payments appears twice and the open amount doubles. Add up the payments per invoice first.

```sql
WITH paid AS (
    SELECT invoice_id, SUM(amount) AS paid
    FROM payments
    GROUP BY invoice_id
)
SELECT i.invoice_id,
       i.amount - COALESCE(p.paid, 0) AS open_amount,
       DATE '2026-06-30' - i.sent_on AS age_days
FROM invoices i
LEFT JOIN paid p ON p.invoice_id = i.invoice_id
WHERE i.amount > COALESCE(p.paid, 0);
```

## Who pays how much?

The hospital charges 10 million for a service. The insurer accepts at most 9 million and pays 80% of that.

| Part | Amount |
|---|---|
| Insurer, 80% of 9 million | 7.2 million |
| Patient's share, 20% | 1.8 million |
| Written off by the hospital | 1.0 million |

If the treatment cost 7.5 million, the real margin is 9 − 7.5 = 1.5 million. Subtracting 7.5 from 10 counts money that never arrives. The rules differ between insurers, so always ask the finance department which ones apply.

## Margin per theatre hour

The operating theatre is often the scarcest resource. Management wants more spine operations, because each one earns the most.

| Operation | Margin per case | Minutes | Margin per hour |
|---|---|---|---|
| Spine | 37 million | 240 | 9.25 million |
| Hip replacement | 26 million | 150 | 10.4 million |
| Cataract | 6 million | 30 | 12.0 million |

A cataract operation earns the least per case and the most per hour, because eight of them fit into the time of one spine operation. When a resource is limited, divide the margin by that resource.

> [!WARNING] This number does not decide who is treated first
>
> Medical need decides the order of treatment. The calculation only helps to plan the time that is left for scheduled operations, and to renegotiate the price of services that are paid too poorly.

> [!TRY]
>
> The hospital sends 300 claims, 240 have a decision and 36 were denied, 30 of them because of missing documents. The last three months have 90 days and a revenue of 14.4 billion, and receivables are 8 billion. Calculate the denial rate, the days in A/R, and the denial rate if no document were missing.

> [!ANSWER]
>
> The denial rate is 36 / 240 = 15%. Revenue per day is 14.4 / 90 = 0.16 billion, so the days in A/R are 8 / 0.16 = 50.
>
> With complete documents only 6 claims would be denied, or 2.5%. A checklist before sending may be worth more than a long negotiation with the insurer.

## In short

Calculate the denial rate on claims with a decision, by number and by value. Days in A/R and the ageing report show how fast the money comes in. The margin is based on the amount that is really paid. When theatre time is limited, compare the margin per hour, and let the doctors decide on the priorities.
