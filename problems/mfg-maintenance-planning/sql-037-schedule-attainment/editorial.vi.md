## Hướng giải

1. Mỗi bên một dòng cho mỗi tuần và dòng xe.
2. `LEAST(thực tế, kế hoạch)`: làm dư không được cộng.
3. `LEFT JOIN` từ bảng kế hoạch.

## Query tham khảo

```sql
WITH a AS (SELECT week_no, model, SUM(quantity) AS qty FROM produced GROUP BY week_no, model)
SELECT p.week_no, SUM(p.quantity) AS planned, SUM(COALESCE(a.qty, 0)) AS produced_of_plan, ROUND(SUM(LEAST(COALESCE(a.qty, 0), p.quantity)) * 100.0 / SUM(p.quantity), 1) AS attainment_pct,
       COUNT(*) FILTER (WHERE COALESCE(a.qty, 0) < p.quantity) AS models_short
FROM plan p LEFT JOIN a ON a.week_no = p.week_no AND a.model = p.model GROUP BY p.week_no ORDER BY p.week_no;
```

## Lỗi thường gặp

- chia tổng cho tổng: dư 40 xe city che mất thiếu 40 xe mountain
- join thẳng các lô mà không cộng trước nên kế hoạch bị lặp
- inner join bỏ quên dòng trong kế hoạch mà không làm chiếc nào

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
