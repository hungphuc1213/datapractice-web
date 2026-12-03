## Cách làm

1. `COUNTBLANK(vùng)` đếm ô trống: `COUNTBLANK(orders!C2:E2)>0` là TRUE khi thiếu một trường bắt buộc.
2. Lồng các phép kiểm tra đúng thứ tự: `=IF(COUNTBLANK(orders!C2:E2)>0,"Incomplete",IF(orders!C2<=0,"Invalid","OK"))`.
3. Kéo xuống: `C2:E2` thành `C3:E3`… (tương đối), mỗi dòng kiểm tra riêng.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=IF(COUNTBLANK(orders!C2:E2)>0,\"Incomplete\",IF(orders!C2<=0,\"Invalid\",\"OK\"))",
  "A3": "=orders!A3",
  "B3": "=IF(COUNTBLANK(orders!C3:E3)>0,\"Incomplete\",IF(orders!C3<=0,\"Invalid\",\"OK\"))",
  "A4": "=orders!A4",
  "B4": "=IF(COUNTBLANK(orders!C4:E4)>0,\"Incomplete\",IF(orders!C4<=0,\"Invalid\",\"OK\"))",
  "A5": "=orders!A5",
  "B5": "=IF(COUNTBLANK(orders!C5:E5)>0,\"Incomplete\",IF(orders!C5<=0,\"Invalid\",\"OK\"))",
  "A6": "=orders!A6",
  "B6": "=IF(COUNTBLANK(orders!C6:E6)>0,\"Incomplete\",IF(orders!C6<=0,\"Invalid\",\"OK\"))",
  "A7": "=orders!A7",
  "B7": "=IF(COUNTBLANK(orders!C7:E7)>0,\"Incomplete\",IF(orders!C7<=0,\"Invalid\",\"OK\"))",
  "A8": "=orders!A8",
  "B8": "=IF(COUNTBLANK(orders!C8:E8)>0,\"Incomplete\",IF(orders!C8<=0,\"Invalid\",\"OK\"))",
  "A9": "=orders!A9",
  "B9": "=IF(COUNTBLANK(orders!C9:E9)>0,\"Incomplete\",IF(orders!C9<=0,\"Invalid\",\"OK\"))",
  "A10": "=orders!A10",
  "B10": "=IF(COUNTBLANK(orders!C10:E10)>0,\"Incomplete\",IF(orders!C10<=0,\"Invalid\",\"OK\"))",
  "A11": "=orders!A11",
  "B11": "=IF(COUNTBLANK(orders!C11:E11)>0,\"Incomplete\",IF(orders!C11<=0,\"Invalid\",\"OK\"))",
  "A12": "=orders!A12",
  "B12": "=IF(COUNTBLANK(orders!C12:E12)>0,\"Incomplete\",IF(orders!C12<=0,\"Invalid\",\"OK\"))",
  "A13": "=orders!A13",
  "B13": "=IF(COUNTBLANK(orders!C13:E13)>0,\"Incomplete\",IF(orders!C13<=0,\"Invalid\",\"OK\"))"
}
```

## Lỗi thường gặp

- Không kiểm tra ô trống -> thiếu khoảng cách vẫn báo "OK"
- Dùng giá trị < 0 -> giỏ hàng 0 USD cũng không hợp lệ
- Kiểm tra giá trị trước ô trống -> giá trị trống bị coi là 0 và báo "Invalid" thay vì "Incomplete"

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
