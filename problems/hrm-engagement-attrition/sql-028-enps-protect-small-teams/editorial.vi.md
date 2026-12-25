## Hướng giải

1. Bắt đầu từ `teams` với `LEFT JOIN`.
2. `CASE` không có `ELSE` trả về NULL.
3. Passives vẫn nằm trong mẫu số.

## Query tham khảo

```sql
SELECT t.team, t.employees, COUNT(a.answer_id) AS answers, ROUND(COUNT(a.answer_id) * 100.0 / t.employees, 1) AS response_rate_pct,
       CASE WHEN COUNT(a.answer_id) >= 5 THEN ROUND((COUNT(*) FILTER (WHERE a.score >= 9) - COUNT(*) FILTER (WHERE a.score <= 6)) * 100.0 / COUNT(a.answer_id), 1) END AS enps
FROM teams t LEFT JOIN answers a ON a.team = t.team GROUP BY t.team, t.employees ORDER BY t.team;
```

## Lỗi thường gặp

- công bố điểm của team có dưới 5 câu trả lời
- chỉ chia cho promoters và detractors: quên điểm 7 và 8

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi **Run** trên dữ liệu mẫu và **Submit**. Đọc lời giải không giống với tự viết được.
