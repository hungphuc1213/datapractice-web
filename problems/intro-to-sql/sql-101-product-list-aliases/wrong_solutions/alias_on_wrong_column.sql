-- Expected verdict: WA
-- Bug: Puts stock_qty under pack_weight_g instead of weight_g
-- Bug (vi): Đặt stock_qty vào pack_weight_g thay vì weight_g
SELECT
    product_id,
    product_name AS item_name,
    price        AS unit_price_usd,
    stock_qty    AS pack_weight_g
FROM products;
