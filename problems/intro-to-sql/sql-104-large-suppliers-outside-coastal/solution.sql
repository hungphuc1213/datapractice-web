SELECT
    supplier_id,
    supplier_name,
    region,
    employees
FROM suppliers
WHERE employees > 200
  AND region <> 'Coastal';
