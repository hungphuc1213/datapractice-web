-- Expected verdict: WA
-- Bug: uses the plain average of the prices, ignoring how much was bought
-- Bug (vi): dùng trung bình đơn giản của giá, bỏ qua lượng mua
WITH u AS (SELECT SUM(units) AS units FROM production),
a AS (SELECT material, SUM(kg) AS kg, SUM(kg) * AVG(price_per_kg) AS cost FROM purchases GROUP BY material)
SELECT s.material, a.cost AS actual_cost, ROUND(u.units * s.kg_per_unit * s.std_price, 0) AS standard_cost,
       ROUND(a.cost - a.kg * s.std_price, 0) AS price_variance, ROUND((a.kg - u.units * s.kg_per_unit) * s.std_price, 0) AS usage_variance
FROM standards s JOIN a ON a.material = s.material CROSS JOIN u ORDER BY s.material;
