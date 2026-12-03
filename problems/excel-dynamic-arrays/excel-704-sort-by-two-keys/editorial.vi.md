## Cách làm

1. `SORTBY(mảng, khóa1, thứ_tự1, khóa2, thứ_tự2…)` sắp theo các vùng khác, không bắt buộc nằm trong kết quả.
2. `=SORTBY(sales!A2:B21,sales!C2:C21,1,sales!E2:E21,-1)`: thành phố tăng dần, rồi số tiền giảm dần.
3. Các dòng trùng khóa thứ nhất được phân thứ tự bằng khóa thứ hai.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=SORTBY(sales!A2:B21,sales!C2:C21,1,sales!E2:E21,-1)"
}
```

## Lỗi thường gặp

- Chỉ sắp theo số tiền -> danh sách phải được nhóm theo thành phố trước
- Sắp số tiền tăng dần trong mỗi thành phố -> đơn lớn nhất của mỗi thành phố phải đứng đầu
- Dùng sales!C2:C20 làm khóa -> mọi by_array phải có cùng số dòng với dữ liệu (#VALUE!)

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
