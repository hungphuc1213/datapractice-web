## Hướng làm

1. Hai bảng có cùng các cột, nên xếp chồng theo chiều dọc bằng một toán tử tập hợp.
2. Thêm một cột hằng trong mỗi SELECT để ghi nhớ nguồn: `'app' AS channel` và `'kiosk' AS channel`.
3. Dùng `UNION ALL`, giữ mọi dòng. `UNION` loại trùng, mà các dòng giống hệt ở đây là các lượt thuê thật khác nhau.

## Câu truy vấn mẫu

```sql
SELECT station_id, rent_date, fare, 'app' AS channel
FROM app_rentals

UNION ALL

SELECT station_id, rent_date, fare, 'kiosk' AS channel
FROM kiosk_rentals;
```

## Lỗi thường gặp

- UNION (DISTINCT) → mất các lượt thuê giống hệt nhau trong cùng bảng

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
