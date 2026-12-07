# MECE & Hypothesis-Driven Thinking

Once the problem is defined, you need to break it into parts you can analyse one by one. MECE is the rule for splitting well; hypotheses tell you which parts to test first.

## 1. Brainstorm first

Write down every idea that could explain or solve the problem. Rules: no limits on ideas, quantity over quality, stay on topic, encourage everyone to contribute. Sorting comes after.

## 2. MECE

**MECE = Mutually Exclusive, Collectively Exhaustive.**

![MECE vs overlapping groups](/lessons/ct-mece-hypothesis/mece.svg)

- **ME**: the parts do not overlap — each item belongs to exactly one part.
- **CE**: together the parts make up the whole — nothing is left out.

| Split of "restaurant customers" | ME? | CE? |
|---|---|---|
| Male customers / Takeaway customers | ✗ (a man can order takeaway) | ✗ |
| Male customers / Female customers | ✓ | ✓ (for binary data) |
| Online customers / Takeaway customers | ✓ | ✗ (dine-in missing) |
| Online / Takeaway / Dine-in / Other | ✓ | ✓ |

## 3. Three ways to build a MECE split

**1. A formula (math equation).** Formulas are MECE by construction.

- Profit = Revenue − Cost
- Revenue = Price per unit × Units sold
- Cost = Cost per unit × Units sold (+ fixed costs)

Also: Revenue = Users × Conversion × AOV; GMV = Orders × AOV.

**2. Opposites (antonyms).** Internal vs external factors; supply vs demand; new vs existing customers; online vs offline.

**3. Segments.** Split by a dimension with clear, non-overlapping ranges: income (low / middle / high), usage (0–1, 2–3, 4–5, >5 cups/day), region, category, process step (aware → find → interested → buy → repeat).

Example — why did a coffee-capsule brand lose market share in a city? Formula: % of households with a compatible machine × % of capsules bought from the brand. Process: fewer customers have the right machine → find the capsules nearby → notice them on the shelf → buy them → keep buying. Value framework: customers changed / competitors changed / the company changed.

Use an existing framework when one fits; build your own when it does not.

## 4. Hypothesis-driven thinking

Instead of analysing everything, state what you believe the answer might be, then test it.

- A clear hypothesis prevents over-complicating the problem.
- It makes the work specific, structured and focused.
- Hypotheses are **allowed to be wrong**; they are adjusted as findings come in.

Use the Pyramid Principle: the key question at the top, core hypotheses below it, each broken into sub-hypotheses that are MECE, each with the data that would confirm or reject it.

> Key question: Why did repeat rate fall? H1: delivery got slower (data: delivery time by week). H2: vouchers were cut (data: voucher usage). H3: new traffic is lower-intent (data: repeat rate by acquisition channel).

## Key takeaways

- Brainstorm freely, then structure.
- MECE: no overlap, no gap.
- Build MECE splits with formulas, opposites or segments.
- Hypotheses focus the analysis and are meant to be tested, not defended.
