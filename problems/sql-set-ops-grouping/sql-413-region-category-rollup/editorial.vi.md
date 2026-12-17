## Hướng giải

1. `ROLLUP (region, category)` = các nhóm (region, category), (region) và ().
2. Ở dòng tổng, cột bị gộp là NULL; `GROUPING(cột) = 1` báo điều đó, rồi CASE ghi nhãn.
3. Sắp xếp bằng GROUPING() để mỗi tổng phụ nằm sau vùng của nó và tổng chung ở cuối.

## Query tham khảo

```sql
SELECT
    CASE WHEN GROUPING(region) = 1   THEN 'All regions'    ELSE region   END AS region,
    CASE WHEN GROUPING(category) = 1 THEN 'All categories' ELSE category END AS category,
    SUM(amount) AS revenue
FROM sales
WHERE NOT returned
GROUP BY ROLLUP (region, category)
ORDER BY GROUPING(region), sales.region, GROUPING(category), sales.category;
```

## Lỗi thường gặp

- GROUP BY thường: không có dòng tổng phụ và tổng chung
- CUBE thêm cả tổng theo danh mục trên mọi vùng
- ROLLUP (category, region) cho tổng phụ theo danh mục thay vì theo vùng

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
