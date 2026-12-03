-- Expected verdict: WA
-- Bug: OR instead of AND -> small non-Coastal suppliers appear too
-- Bug (vi): OR thay cho AND → nhà cung cấp nhỏ ngoài Coastal cũng xuất hiện
SELECT supplier_id, supplier_name, region, employees
FROM suppliers
WHERE employees > 200
   OR region <> 'Coastal';
