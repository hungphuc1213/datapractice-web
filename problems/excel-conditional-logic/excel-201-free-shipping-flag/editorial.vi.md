## Cách làm

1. `IF(điều kiện, giá trị nếu đúng, giá trị nếu sai)`: `=IF(orders!C2>=settings!$A$2,"Free","Paid")`. Kết quả dạng chữ đặt trong ngoặc kép.
2. Bọc nó trong một phép thử trạng thái: `=IF(orders!G2="Cancelled","N/A", <IF ở trên>)`. Điều kiện đúng đầu tiên thắng nên trường hợp đặc biệt đi trước.
3. Thêm `=orders!A2` ở A2 rồi kéo cả hai ô xuống tới dòng 13: `C2` và `G2` dịch theo, `$A$2` đứng yên.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=IF(orders!G2=\"Cancelled\",\"N/A\",IF(orders!C2>=settings!$A$2,\"Free\",\"Paid\"))",
  "A3": "=orders!A3",
  "B3": "=IF(orders!G3=\"Cancelled\",\"N/A\",IF(orders!C3>=settings!$A$2,\"Free\",\"Paid\"))",
  "A4": "=orders!A4",
  "B4": "=IF(orders!G4=\"Cancelled\",\"N/A\",IF(orders!C4>=settings!$A$2,\"Free\",\"Paid\"))",
  "A5": "=orders!A5",
  "B5": "=IF(orders!G5=\"Cancelled\",\"N/A\",IF(orders!C5>=settings!$A$2,\"Free\",\"Paid\"))",
  "A6": "=orders!A6",
  "B6": "=IF(orders!G6=\"Cancelled\",\"N/A\",IF(orders!C6>=settings!$A$2,\"Free\",\"Paid\"))",
  "A7": "=orders!A7",
  "B7": "=IF(orders!G7=\"Cancelled\",\"N/A\",IF(orders!C7>=settings!$A$2,\"Free\",\"Paid\"))",
  "A8": "=orders!A8",
  "B8": "=IF(orders!G8=\"Cancelled\",\"N/A\",IF(orders!C8>=settings!$A$2,\"Free\",\"Paid\"))",
  "A9": "=orders!A9",
  "B9": "=IF(orders!G9=\"Cancelled\",\"N/A\",IF(orders!C9>=settings!$A$2,\"Free\",\"Paid\"))",
  "A10": "=orders!A10",
  "B10": "=IF(orders!G10=\"Cancelled\",\"N/A\",IF(orders!C10>=settings!$A$2,\"Free\",\"Paid\"))",
  "A11": "=orders!A11",
  "B11": "=IF(orders!G11=\"Cancelled\",\"N/A\",IF(orders!C11>=settings!$A$2,\"Free\",\"Paid\"))",
  "A12": "=orders!A12",
  "B12": "=IF(orders!G12=\"Cancelled\",\"N/A\",IF(orders!C12>=settings!$A$2,\"Free\",\"Paid\"))",
  "A13": "=orders!A13",
  "B13": "=IF(orders!G13=\"Cancelled\",\"N/A\",IF(orders!C13>=settings!$A$2,\"Free\",\"Paid\"))"
}
```

## Lỗi thường gặp

- Dùng > thay cho >= -> giỏ hàng đúng bằng ngưỡng cũng phải được miễn phí
- Viết settings!A2 không có $ -> khi kéo xuống ngưỡng trỏ vào ô trống nên đơn nào cũng thành miễn phí
- Không kiểm tra trạng thái trước -> đơn bị hủy không giao nên phải hiện N/A

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
