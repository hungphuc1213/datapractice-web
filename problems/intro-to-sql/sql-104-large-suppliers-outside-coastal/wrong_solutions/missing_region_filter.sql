-- Expected verdict: WA
-- Bug: Forgets the region condition -> Coastal suppliers appear
-- Bug (vi): Quên điều kiện vùng → nhà cung cấp Coastal xuất hiện
SELECT supplier_id, supplier_name, region, employees
FROM suppliers
WHERE employees > 200;
