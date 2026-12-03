## Cách làm

1. `OR(đk1, đk2)` TRUE khi có ít nhất một điều kiện TRUE.
2. Trong Excel ô trống được so như số 0 nên `F2<=2` là TRUE với ô trống. Chặn lại: `AND(orders!F2<>"",orders!F2<=2)`.
3. `=IF(OR(orders!G2="Cancelled",AND(orders!F2<>"",orders!F2<=2)),"Review","OK")`, rồi kéo xuống.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=IF(OR(orders!G2=\"Cancelled\",AND(orders!F2<>\"\",orders!F2<=2)),\"Review\",\"OK\")",
  "A3": "=orders!A3",
  "B3": "=IF(OR(orders!G3=\"Cancelled\",AND(orders!F3<>\"\",orders!F3<=2)),\"Review\",\"OK\")",
  "A4": "=orders!A4",
  "B4": "=IF(OR(orders!G4=\"Cancelled\",AND(orders!F4<>\"\",orders!F4<=2)),\"Review\",\"OK\")",
  "A5": "=orders!A5",
  "B5": "=IF(OR(orders!G5=\"Cancelled\",AND(orders!F5<>\"\",orders!F5<=2)),\"Review\",\"OK\")",
  "A6": "=orders!A6",
  "B6": "=IF(OR(orders!G6=\"Cancelled\",AND(orders!F6<>\"\",orders!F6<=2)),\"Review\",\"OK\")",
  "A7": "=orders!A7",
  "B7": "=IF(OR(orders!G7=\"Cancelled\",AND(orders!F7<>\"\",orders!F7<=2)),\"Review\",\"OK\")",
  "A8": "=orders!A8",
  "B8": "=IF(OR(orders!G8=\"Cancelled\",AND(orders!F8<>\"\",orders!F8<=2)),\"Review\",\"OK\")",
  "A9": "=orders!A9",
  "B9": "=IF(OR(orders!G9=\"Cancelled\",AND(orders!F9<>\"\",orders!F9<=2)),\"Review\",\"OK\")",
  "A10": "=orders!A10",
  "B10": "=IF(OR(orders!G10=\"Cancelled\",AND(orders!F10<>\"\",orders!F10<=2)),\"Review\",\"OK\")",
  "A11": "=orders!A11",
  "B11": "=IF(OR(orders!G11=\"Cancelled\",AND(orders!F11<>\"\",orders!F11<=2)),\"Review\",\"OK\")",
  "A12": "=orders!A12",
  "B12": "=IF(OR(orders!G12=\"Cancelled\",AND(orders!F12<>\"\",orders!F12<=2)),\"Review\",\"OK\")",
  "A13": "=orders!A13",
  "B13": "=IF(OR(orders!G13=\"Cancelled\",AND(orders!F13<>\"\",orders!F13<=2)),\"Review\",\"OK\")"
}
```

## Lỗi thường gặp

- Đòi vừa bị hủy VÀ vừa đánh giá thấp -> chỉ một lý do là đủ
- Dùng rating < 2 -> đánh giá 2 cũng là thấp
- Không loại đánh giá trống -> Excel coi ô trống là 0 nên đơn chưa đánh giá trông như bị chê

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
