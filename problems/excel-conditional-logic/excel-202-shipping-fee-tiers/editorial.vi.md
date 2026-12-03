## Cách làm

1. `IFS(đk1, giá trị1, đk2, giá trị2, …)` trả về giá trị của điều kiện TRUE **đầu tiên**, nên quy tắc mạnh nhất đặt trước.
2. `=IFS(orders!C2>=settings!$A$2,0,orders!E2<=5,2.5,TRUE,4.5)`: `TRUE` ở cuối đóng vai 'ngược lại'.
3. Kéo xuống tới dòng 13, bên cạnh là `=orders!A2`.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=IFS(orders!C2>=settings!$A$2,0,orders!E2<=5,2.5,TRUE,4.5)",
  "A3": "=orders!A3",
  "B3": "=IFS(orders!C3>=settings!$A$2,0,orders!E3<=5,2.5,TRUE,4.5)",
  "A4": "=orders!A4",
  "B4": "=IFS(orders!C4>=settings!$A$2,0,orders!E4<=5,2.5,TRUE,4.5)",
  "A5": "=orders!A5",
  "B5": "=IFS(orders!C5>=settings!$A$2,0,orders!E5<=5,2.5,TRUE,4.5)",
  "A6": "=orders!A6",
  "B6": "=IFS(orders!C6>=settings!$A$2,0,orders!E6<=5,2.5,TRUE,4.5)",
  "A7": "=orders!A7",
  "B7": "=IFS(orders!C7>=settings!$A$2,0,orders!E7<=5,2.5,TRUE,4.5)",
  "A8": "=orders!A8",
  "B8": "=IFS(orders!C8>=settings!$A$2,0,orders!E8<=5,2.5,TRUE,4.5)",
  "A9": "=orders!A9",
  "B9": "=IFS(orders!C9>=settings!$A$2,0,orders!E9<=5,2.5,TRUE,4.5)",
  "A10": "=orders!A10",
  "B10": "=IFS(orders!C10>=settings!$A$2,0,orders!E10<=5,2.5,TRUE,4.5)",
  "A11": "=orders!A11",
  "B11": "=IFS(orders!C11>=settings!$A$2,0,orders!E11<=5,2.5,TRUE,4.5)",
  "A12": "=orders!A12",
  "B12": "=IFS(orders!C12>=settings!$A$2,0,orders!E12<=5,2.5,TRUE,4.5)",
  "A13": "=orders!A13",
  "B13": "=IFS(orders!C13>=settings!$A$2,0,orders!E13<=5,2.5,TRUE,4.5)"
}
```

## Lỗi thường gặp

- Kiểm tra khoảng cách trước quy tắc miễn phí -> giỏ hàng lớn ở gần bị tính 2.5
- Dùng < 5 -> địa chỉ cách đúng 5 km vẫn thuộc vùng gần
- Thiếu nhánh TRUE cuối -> đơn nhỏ ở xa không khớp điều kiện nào và hiện #N/A

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
