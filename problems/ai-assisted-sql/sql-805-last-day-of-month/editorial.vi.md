## Hướng giải

1. Khi so với timestamp, `end_date` được hiểu là 00:00 đầu ngày hôm đó.
2. Dùng khoảng nửa mở: >= ngày đầu và < ngày liền sau ngày cuối.
3. Chủ động kiểm tra hai biên: 21:35 ngày cuối kỳ và 00:00 ngày hôm sau.

## Lần sau nên hỏi AI thế nào?

Câu nhắn ban đầu thiếu thông tin này nên trợ lý phải tự đoán. Chỉ cần thêm vào, bản nháp đầu tiên đã có khả năng đúng cao hơn nhiều:

```prompt-good
Tính tổng tiền theo phương thức thanh toán trong kỳ báo cáo.
paid_at là timestamp có cả giờ phút. Lấy từ đầu ngày start_date đến hết ngày end_date, viết bằng >= và <.
```

## Query tham khảo

```sql
SELECT p.method, COUNT(*) AS payments, SUM(p.amount) AS amount,
       ROUND(SUM(p.amount) * 100.0 / SUM(SUM(p.amount)) OVER (), 2) AS share
FROM payments p
CROSS JOIN report_period r
WHERE p.paid_at >= r.start_date
  AND p.paid_at < r.end_date + 1
GROUP BY p.method
ORDER BY amount DESC, p.method;
```

## Lỗi thường gặp

- BETWEEN dừng ở 00:00:00 của ngày cuối kỳ
- BETWEEN start AND end + 1 lấy luôn 00:00 của ngày hôm sau

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc lời giải không giống với tự viết được.
