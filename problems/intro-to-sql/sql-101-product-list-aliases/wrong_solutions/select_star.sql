-- Expected verdict: WA
-- Bug: SELECT * -> returns every column instead of the four requested
-- Bug (vi): SELECT * → trả về mọi cột thay vì bốn cột được yêu cầu
SELECT *
FROM products;
