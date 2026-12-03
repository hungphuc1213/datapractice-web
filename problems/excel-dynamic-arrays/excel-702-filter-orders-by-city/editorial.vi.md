## Cách làm

1. `FILTER(mảng, điều_kiện, nếu_rỗng)`: `điều_kiện` là một cột TRUE/FALSE có cùng các dòng với `mảng`.
2. `sales!C2:C21=settings!$A$2` so mọi thành phố với giá trị cài đặt cùng lúc và trả về 20 giá trị TRUE/FALSE.
3. `=FILTER(sales!A2:E21,sales!C2:C21=settings!$A$2,"None")` ở A2; các dòng khớp tràn ra với đủ 5 cột.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=FILTER(sales!A2:E21,sales!C2:C21=settings!$A$2,\"None\")"
}
```

## Lỗi thường gặp

- Kiểm tra sales!C1:C20 -> điều kiện lệch lên một dòng so với dữ liệu nên lọc ra sai đơn
- Gõ tay "Hanoi" -> thành phố cần hiển thị nằm ở settings!A2 và thay đổi giữa các test
- Thiếu đối số thứ 3 -> khi không có đơn nào khớp FILTER trả về #CALC! thay vì "None"

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
