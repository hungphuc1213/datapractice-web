## Cách làm

1. Bên trong FILTER, AND/OR không tính theo từng dòng. Hãy dùng phép tính trên các mảng TRUE/FALSE: `*` = VÀ, `+` = HOẶC.
2. `(sales!C2:C21=settings!$A$2)*(sales!D2:D21>=settings!$B$2)` chỉ bằng 1 ở những dòng cả hai đều TRUE.
3. `=FILTER(sales!A2:D21, …,"None")` ở A2.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=FILTER(sales!A2:D21,(sales!C2:C21=settings!$A$2)*(sales!D2:D21>=settings!$B$2),\"None\")"
}
```

## Lỗi thường gặp

- Cộng hai điều kiện -> + nghĩa là HOẶC; VÀ là phép nhân
- Dùng > min_tickets -> đơn có đúng min_tickets vé vẫn được tính
- Thiếu đối số thứ 3 -> không có dòng khớp sẽ cho #CALC! thay vì "None"

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
