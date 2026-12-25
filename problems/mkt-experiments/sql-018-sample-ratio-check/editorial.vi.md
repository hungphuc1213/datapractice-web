## Hướng giải

1. Đưa A và B về cùng một dòng bằng `FILTER`.
2. Một nửa tổng số là quy mô kỳ vọng.
3. `ABS` bắt được cả hai chiều lệch.

## Query tham khảo

```sql
WITH g AS (
    SELECT experiment, SUM(visitors) FILTER (WHERE variant = 'A') AS visitors_a, SUM(visitors) FILTER (WHERE variant = 'B') AS visitors_b, SUM(visitors) AS n
    FROM experiment_groups GROUP BY experiment
), z AS (SELECT *, ROUND((visitors_b - n / 2.0) / SQRT(n * 0.25), 2) AS z FROM g)
SELECT experiment, visitors_a, visitors_b, z AS z_score, CASE WHEN ABS(z) > 3 THEN 'Broken split' ELSE 'OK' END AS status
FROM z ORDER BY experiment;
```

## Lỗi thường gặp

- chỉ xét z > 3: không phát hiện nhóm B quá nhỏ
- quên căn bậc hai nên cách chia nào trông cũng ổn

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
