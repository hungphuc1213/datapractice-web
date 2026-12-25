## Hướng giải

1. Lọc bỏ lịch đã hủy trước.
2. `FILTER` giúp đếm và cộng có điều kiện trong cùng một nhóm.

## Query tham khảo

```sql
SELECT department, COUNT(*) AS expected_visits, COUNT(*) FILTER (WHERE status = 'no_show') AS no_shows,
       ROUND(COUNT(*) FILTER (WHERE status = 'no_show') * 100.0 / COUNT(*), 1) AS no_show_pct, COALESCE(SUM(fee) FILTER (WHERE status = 'no_show'), 0) AS lost_fees
FROM appointments WHERE status <> 'cancelled' GROUP BY department ORDER BY no_show_pct DESC, department;
```

## Lỗi thường gặp

- giữ lịch đã hủy trong mẫu số nên tỷ lệ trông thấp hơn
- tính cả lịch đã hủy là vắng hẹn

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
