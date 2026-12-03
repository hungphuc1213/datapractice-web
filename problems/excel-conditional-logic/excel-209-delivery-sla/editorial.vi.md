## Cách làm

1. Mức đầu: `IF(orders!I2<=orders!H2,"On time", …)`.
2. Ở phần "ngược lại" chỉ còn đơn trễ: `IF(orders!I2-orders!H2<=10,"Slightly late","Late")`.
3. Ghép lại, kéo xuống và tự kiểm tra một dòng: cam kết 40, thực tế 50 -> trễ 10 -> Slightly late.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=IF(orders!I2<=orders!H2,\"On time\",IF(orders!I2-orders!H2<=10,\"Slightly late\",\"Late\"))",
  "A3": "=orders!A3",
  "B3": "=IF(orders!I3<=orders!H3,\"On time\",IF(orders!I3-orders!H3<=10,\"Slightly late\",\"Late\"))",
  "A4": "=orders!A4",
  "B4": "=IF(orders!I4<=orders!H4,\"On time\",IF(orders!I4-orders!H4<=10,\"Slightly late\",\"Late\"))",
  "A5": "=orders!A5",
  "B5": "=IF(orders!I5<=orders!H5,\"On time\",IF(orders!I5-orders!H5<=10,\"Slightly late\",\"Late\"))",
  "A6": "=orders!A6",
  "B6": "=IF(orders!I6<=orders!H6,\"On time\",IF(orders!I6-orders!H6<=10,\"Slightly late\",\"Late\"))",
  "A7": "=orders!A7",
  "B7": "=IF(orders!I7<=orders!H7,\"On time\",IF(orders!I7-orders!H7<=10,\"Slightly late\",\"Late\"))",
  "A8": "=orders!A8",
  "B8": "=IF(orders!I8<=orders!H8,\"On time\",IF(orders!I8-orders!H8<=10,\"Slightly late\",\"Late\"))",
  "A9": "=orders!A9",
  "B9": "=IF(orders!I9<=orders!H9,\"On time\",IF(orders!I9-orders!H9<=10,\"Slightly late\",\"Late\"))",
  "A10": "=orders!A10",
  "B10": "=IF(orders!I10<=orders!H10,\"On time\",IF(orders!I10-orders!H10<=10,\"Slightly late\",\"Late\"))",
  "A11": "=orders!A11",
  "B11": "=IF(orders!I11<=orders!H11,\"On time\",IF(orders!I11-orders!H11<=10,\"Slightly late\",\"Late\"))",
  "A12": "=orders!A12",
  "B12": "=IF(orders!I12<=orders!H12,\"On time\",IF(orders!I12-orders!H12<=10,\"Slightly late\",\"Late\"))",
  "A13": "=orders!A13",
  "B13": "=IF(orders!I13<=orders!H13,\"On time\",IF(orders!I13-orders!H13<=10,\"Slightly late\",\"Late\"))"
}
```

## Lỗi thường gặp

- Dùng thực tế < cam kết -> giao đúng phút đã hứa vẫn là đúng hạn
- Dùng độ trễ < 10 -> trễ đúng 10 phút vẫn là hơi trễ
- Tính cam kết − thực tế -> với đơn trễ hiệu này âm nên đơn trễ nào cũng thành hơi trễ

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
