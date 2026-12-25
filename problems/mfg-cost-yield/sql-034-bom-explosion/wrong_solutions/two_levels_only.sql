-- Expected verdict: WA
-- Bug: stops after two levels: the parts inside the hub are missing
-- Bug (vi): dừng sau hai cấp: thiếu linh kiện bên trong hub
WITH x AS (SELECT b.component AS item, o.quantity * b.quantity AS qty FROM orders o JOIN bom b ON b.parent = o.product),
y AS (SELECT * FROM x UNION ALL SELECT b.component, x.qty * b.quantity FROM x JOIN bom b ON b.parent = x.item)
SELECT item AS component, SUM(qty)::bigint AS needed FROM y WHERE item NOT IN (SELECT parent FROM bom) GROUP BY item ORDER BY item;
