## Hướng làm

1. Giá trị so sánh thay đổi theo từng khách, nên dùng subquery **tương quan**: bên trong, `WHERE rd2.rider_id = rd.rider_id` tham chiếu tới dòng của truy vấn ngoài.
2. Subquery tính cước hoàn thành trung bình của khách đó; giữ các chuyến bên ngoài có `fare >` giá trị trung bình đó (lớn hơn hẳn).
3. Hiển thị chính giá trị trung bình đó, đã làm tròn, thành một cột (subquery cũng có thể dùng trong SELECT).
4. Loại chuyến có `rider_id` NULL và lọc chuyến hoàn thành ở cả bên trong lẫn bên ngoài.

## Câu truy vấn mẫu

```sql
SELECT
    rd.ride_id,
    rd.rider_id,
    rd.fare,
    ROUND((
        SELECT AVG(rd2.fare)
        FROM rides rd2
        WHERE rd2.rider_id = rd.rider_id
          AND rd2.ride_status = 'completed'
    ), 2) AS rider_avg_fare
FROM rides rd
WHERE rd.ride_status = 'completed'
  AND rd.rider_id IS NOT NULL
  AND rd.fare > (
        SELECT AVG(rd3.fare)
        FROM rides rd3
        WHERE rd3.rider_id = rd.rider_id
          AND rd3.ride_status = 'completed'
  );
```

## Lỗi thường gặp

- So sánh với trung bình chung thay vì trung bình của chính khách
- Dùng >= → khách chỉ có một chuyến (cước = trung bình) lọt vào
- Subquery tương quan không lọc ride_status → chuyến bị hủy kéo lệch trung bình

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
