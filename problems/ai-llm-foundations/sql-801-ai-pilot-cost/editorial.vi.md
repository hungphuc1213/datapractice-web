## Hướng giải

1. So công thức chi phí trong bản nháp với bảng giá: có hai mức giá nhưng bản nháp chỉ dùng một.
2. Nhân từng loại token với đúng giá của nó rồi mới cộng.
3. Giữ lại các lần gọi lỗi vì nhà cung cấp vẫn tính tiền.

## Lần sau nên hỏi AI thế nào?

Câu nhắn ban đầu thiếu thông tin này nên trợ lý phải tự đoán. Chỉ cần thêm vào, bản nháp đầu tiên đã có khả năng đúng cao hơn nhiều:

```prompt-good
Viết SQL tính chi phí token và tỷ lệ thành công của từng team.
token_prices có hai mức giá cho 1.000.000 token: input_price cho input token và output_price cho output token. Cuộc gọi lỗi vẫn bị tính tiền.
```

## Query tham khảo

```sql
SELECT r.team, COUNT(*) AS requests,
       ROUND(COUNT(*) FILTER (WHERE r.status = 'success') * 100.0 / COUNT(*), 2) AS success_rate,
       ROUND(SUM(r.input_tokens::numeric * p.input_price + r.output_tokens::numeric * p.output_price) / 1000000, 2) AS cost
FROM ai_requests r
CROSS JOIN token_prices p
GROUP BY r.team
ORDER BY cost DESC, r.team;
```

## Lỗi thường gặp

- tính output token theo giá của input token
- bỏ qua chi phí của các lần gọi lỗi

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc lời giải không giống với tự viết được.
