## Hướng làm

1. Một quận có thể nằm ở một trong hai bảng hoặc cả hai, nên dùng `FULL JOIN` theo `district_name`: nó giữ các dòng không khớp ở cả hai phía.
2. Tên quận lấy từ phía nào tồn tại: `COALESCE(b.district_name, a.district_name)`.
3. Phía bị thiếu cho ra NULL, nên thay bằng 0: `COALESCE(b.budget, 0)`, `COALESCE(a.spend, 0)`.
4. Tính chênh lệch từ các giá trị đã làm sạch, nếu không NULL - số = NULL.

## Câu truy vấn mẫu

```sql
SELECT
    COALESCE(b.district_name, a.district_name)                  AS district_name,
    COALESCE(b.budget, 0)                                 AS budget,
    COALESCE(a.spend, 0)                           AS spend,
    COALESCE(a.spend, 0) - COALESCE(b.budget, 0)   AS variance
FROM maintenance_budget b
FULL JOIN maintenance_spend a
    ON b.district_name = a.district_name;
```

## Lỗi thường gặp

- FULL JOIN nhưng chọn b.district_name → NULL với quận chỉ có trong maintenance_spend
- LEFT JOIN → mất các quận chỉ có chi phí
- Không có COALESCE khi tính chênh lệch → NULL

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
