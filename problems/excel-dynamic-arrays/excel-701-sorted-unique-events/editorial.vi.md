## Cách làm

1. `UNIQUE(sales!B2:B21)` trả về mỗi giá trị khác nhau một lần, theo thứ tự xuất hiện đầu tiên, và **tràn** xuống.
2. `SORT(mảng)` sắp xếp mọi mảng, kể cả kết quả của một hàm khác.
3. Chỉ gõ `=SORT(UNIQUE(sales!B2:B21))` ở A2. Viền xanh cho thấy vùng tràn.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=SORT(UNIQUE(sales!B2:B21))"
}
```

## Lỗi thường gặp

- Sắp xếp cột mà không có UNIQUE -> mỗi sự kiện xuất hiện một lần cho mỗi đơn
- Dùng sales!B1:B21 -> tiêu đề 'event' trở thành một sự kiện
- Không sắp xếp -> UNIQUE giữ thứ tự xuất hiện đầu tiên; danh sách phải theo A→Z

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
