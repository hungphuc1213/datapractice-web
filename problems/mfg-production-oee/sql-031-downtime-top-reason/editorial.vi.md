## Hướng giải

1. Nhóm theo chuyền và nguyên nhân, rồi xếp hạng trong từng chuyền.
2. Tổng bằng window function cho mẫu số mà không cần truy vấn thứ hai.

## Query tham khảo

```sql
WITH r AS (SELECT line, reason, COUNT(*) AS stops, SUM(minutes) AS minutes FROM stops WHERE reason <> 'Planned maintenance' GROUP BY line, reason),
k AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY line ORDER BY minutes DESC, reason) AS rn, SUM(minutes) OVER (PARTITION BY line) AS total FROM r)
SELECT line, reason AS top_reason, stops, minutes, ROUND(minutes * 100.0 / total, 1) AS share_pct FROM k WHERE rn = 1 ORDER BY line;
```

## Lỗi thường gặp

- chọn nguyên nhân xảy ra nhiều nhất: nhiều lần dừng ba phút thắng một lần hỏng dài
- coi bảo trì theo kế hoạch là vấn đề lớn nhất

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
