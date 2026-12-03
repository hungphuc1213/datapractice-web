## Cách làm

1. `SUMIFS` bắt đầu bằng vùng cần cộng, sau đó là các cặp (vùng điều kiện, điều kiện): `=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A2,sales!$J$2:$J$31,"No")`.
2. Điều kiện `$A2` là nhãn đã có ở cột A nên một công thức dùng được cho mọi vùng.
3. Kéo B2 xuống B5. Các dấu `$` giữ vùng dữ liệu cố định còn `$A2` dịch thành `$A3`, `$A4`…

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "B2": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A2,sales!$J$2:$J$31,\"No\")",
  "B3": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A3,sales!$J$2:$J$31,\"No\")",
  "B4": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A4,sales!$J$2:$J$31,\"No\")",
  "B5": "=SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A5,sales!$J$2:$J$31,\"No\")"
}
```

## Lỗi thường gặp

- Cộng cột units -> doanh thu là cột H
- Dùng vùng tương đối (sales!H2:H31) -> khi kéo xuống chúng trượt thành H3:H32… và bỏ sót các giao dịch đầu
- Giữ cả giao dịch bị trả -> hàng bị trả lại không phải doanh thu

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
