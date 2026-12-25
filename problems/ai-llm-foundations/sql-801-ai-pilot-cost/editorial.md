## Approach

1. Compare the cost formula in the draft with the price list: two prices exist, the draft uses one.
2. Price each kind of token separately, then sum.
3. Keep failed calls: the provider charges them.

## A better request next time

The one-sentence request left this out, so the assistant had to guess. Add it, and the first draft is likely to be right:

```prompt-good
Write a SQL query for the token cost and the success rate of each team.
token_prices holds two prices per 1,000,000 tokens: input_price for input tokens and output_price for output tokens. Failed calls are charged too.
```

## Reference query

```sql
SELECT r.team, COUNT(*) AS requests,
       ROUND(COUNT(*) FILTER (WHERE r.status = 'success') * 100.0 / COUNT(*), 2) AS success_rate,
       ROUND(SUM(r.input_tokens::numeric * p.input_price + r.output_tokens::numeric * p.output_price) / 1000000, 2) AS cost
FROM ai_requests r
CROSS JOIN token_prices p
GROUP BY r.team
ORDER BY cost DESC, r.team;
```

## Common mistakes

- charges output tokens at the input price
- ignores the cost of failed calls

## Try it yourself

Close this tab, rewrite the query from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
