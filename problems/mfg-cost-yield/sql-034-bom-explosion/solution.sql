WITH RECURSIVE x AS (
    SELECT product AS item, quantity::bigint AS qty FROM orders
    UNION ALL
    SELECT b.component, x.qty * b.quantity FROM x JOIN bom b ON b.parent = x.item
)
SELECT item AS component, SUM(qty)::bigint AS needed FROM x WHERE item NOT IN (SELECT parent FROM bom) GROUP BY item ORDER BY item;
