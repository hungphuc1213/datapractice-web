## Cách làm

1. Ở chế độ ký tự đại diện `*` = ký tự bất kỳ (kể cả không có), `?` = một ký tự.
2. `"*"&settings!$A$2&"*"` biến "Lamp" thành "*Lamp*": mọi tên có chứa Lamp.
3. `=XLOOKUP("*"&settings!$A$2&"*",products!$B$2:$B$11,products!$A$2:$A$11,"Not found",2)` và làm tương tự với cột giá.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=XLOOKUP(\"*\"&settings!$A$2&\"*\",products!$B$2:$B$11,products!$A$2:$A$11,\"Not found\",2)",
  "B2": "=XLOOKUP(\"*\"&settings!$A$2&\"*\",products!$B$2:$B$11,products!$D$2:$D$11,\"Not found\",2)"
}
```

## Lỗi thường gặp

- Dùng khớp chính xác -> "Keyboard" không bao giờ bằng "Mechanical Keyboard"; dùng match_mode 2 với *
- Chỉ đặt * sau từ khóa -> nghĩa là 'bắt đầu bằng'; từ nằm giữa tên bị bỏ sót
- Thiếu if_not_found -> từ khóa không có hiện #N/A thay vì "Not found"

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
