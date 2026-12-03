-- Expected verdict: WA
-- Bug: Uses >= -> suppliers with exactly 200 employees slip in
-- Bug (vi): Dùng >= → nhà cung cấp có đúng 200 nhân viên lọt vào
SELECT supplier_id, supplier_name, region, employees
FROM suppliers
WHERE employees >= 200
  AND region <> 'Coastal';
