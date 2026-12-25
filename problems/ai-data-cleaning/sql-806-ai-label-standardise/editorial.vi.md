## Hướng giải

1. Đối chiếu: tổng `tickets` phải bằng số dòng của bảng nguồn.
2. LEFT JOIN giữ lại ticket không khớp và COALESCE đưa chúng vào nhóm cần xem lại.
3. Khi đó tỷ trọng mới có mẫu số là mọi ticket.

## Lần sau nên hỏi AI thế nào?

Câu nhắn ban đầu thiếu thông tin này nên trợ lý phải tự đoán. Chỉ cần thêm vào, bản nháp đầu tiên đã có khả năng đúng cao hơn nhiều:

```prompt-good
Đếm số ticket theo nhãn chuẩn, nối bảng tickets với label_map.
Nhãn bị trống hoặc không có trong label_map thì tính vào 'Needs review'. Tổng số ticket phải giữ nguyên.
```

## Query tham khảo

```sql
SELECT COALESCE(m.clean_label, 'Needs review') AS label, COUNT(*) AS tickets,
       ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS share
FROM tickets t
LEFT JOIN label_map m ON m.raw_label = LOWER(TRIM(t.ai_label))
GROUP BY COALESCE(m.clean_label, 'Needs review')
ORDER BY tickets DESC, label;
```

## Lỗi thường gặp

- INNER JOIN làm mất mọi ticket có nhãn không nằm trong bảng map
- so khớp nhãn thô nên khoảng trắng và chữ hoa không khớp

## Tự làm lại

Đóng tab này, tự viết lại query trong editor, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc lời giải không giống với tự viết được.
