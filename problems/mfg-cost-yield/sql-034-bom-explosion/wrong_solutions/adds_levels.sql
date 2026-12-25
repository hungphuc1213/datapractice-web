-- Expected verdict: WA
-- Bug: forgets the quantity of the level above: spokes for one wheel per bicycle
-- Bug (vi): quên số lượng của cấp trên: chỉ tính nan hoa cho một bánh mỗi xe
WITH RECURSIVE x AS (
    SELECT product AS item, quantity::bigint AS qty, quantity::bigint AS n FROM orders
    UNION ALL SELECT b.component, x.n * b.quantity, x.n FROM x JOIN bom b ON b.parent = x.item
)
SELECT item AS component, SUM(qty)::bigint AS needed FROM x WHERE item NOT IN (SELECT parent FROM bom) GROUP BY item ORDER BY item;
