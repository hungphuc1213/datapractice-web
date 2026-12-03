## Hướng làm

1. Chọn (`rider_id`, `unlock_date`) từ mỗi bảng, lọc tháng 1/2026 ở **cả hai** SELECT (`BETWEEN DATE '2026-01-01' AND DATE '2026-01-31'`).
2. Kết hợp bằng `UNION` (không phải UNION ALL): nó loại các cặp trùng, cả trong một bảng lẫn giữa hai bảng.
3. WHERE chỉ áp dụng cho SELECT của chính nó, nên một bộ lọc viết một lần ở cuối sẽ để bảng kia không được lọc.

## Câu truy vấn mẫu

```sql
SELECT rider_id, unlock_date
FROM app_unlocks
WHERE unlock_date BETWEEN DATE '2026-01-01' AND DATE '2026-01-31'

UNION

SELECT rider_id, unlock_date
FROM card_unlocks
WHERE unlock_date BETWEEN DATE '2026-01-01' AND DATE '2026-01-31';
```

## Lỗi thường gặp

- Unlock_date < '2026-01-31' → mất ngày cuối cùng của tháng
- WHERE chỉ ở SELECT thứ hai → lượt mở khóa bằng app ngoài tháng 1 lọt vào
- UNION ALL → các dòng trùng vẫn còn

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
