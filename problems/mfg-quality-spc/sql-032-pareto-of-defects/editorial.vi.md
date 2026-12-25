## Hướng giải

1. Đếm trước, rồi cộng dồn theo thứ tự giảm dần.
2. running − cases là phần trước dòng hiện tại.

## Query tham khảo

```sql
WITH c AS (SELECT defect_type, COUNT(*) AS cases FROM defects GROUP BY defect_type),
p AS (SELECT defect_type, cases, SUM(cases) OVER (ORDER BY cases DESC, defect_type) AS running, SUM(cases) OVER () AS total FROM c)
SELECT defect_type, cases, ROUND(cases * 100.0 / total, 1) AS share_pct, ROUND(running * 100.0 / total, 1) AS cumulative_pct,
       CASE WHEN (running - cases) * 100.0 / total < 80 THEN 'Focus' ELSE 'Later' END AS priority
FROM p ORDER BY cases DESC, defect_type;
```

## Lỗi thường gặp

- xét tỷ trọng cộng dồn gồm cả dòng đó nên loại vượt mốc 80% bị bỏ ra
- cộng dồn theo thứ tự bảng chữ cái

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
