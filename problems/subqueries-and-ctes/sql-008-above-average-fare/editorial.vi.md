## Hướng làm

1. Trước tiên tính cước trung bình của chuyến hoàn thành trong một subquery vô hướng: `(SELECT AVG(fare) FROM rides WHERE ride_status = 'completed')`.
2. Ở truy vấn ngoài, giữ các chuyến hoàn thành có cước lớn hơn giá trị đó.
3. Bộ lọc trạng thái cần ở **cả hai** nơi: bên trong subquery (chuyến bị hủy không được làm thay đổi trung bình) và bên ngoài (chúng không được trả về).

## Câu truy vấn mẫu

```sql
SELECT
    ride_id,
    rider_id,
    fare
FROM rides
WHERE ride_status = 'completed'
  AND fare > (
        SELECT AVG(fare)
        FROM rides
        WHERE ride_status = 'completed'
  );
```

## Lỗi thường gặp

- Tính trung bình trên mọi chuyến (kể cả bị hủy/hoàn tiền)
- Quên lọc ride_status ở truy vấn ngoài → chuyến bị hủy lọt vào

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
