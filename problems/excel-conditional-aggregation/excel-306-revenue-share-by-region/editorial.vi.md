## Cách làm

1. Tử số: doanh thu không bị trả của vùng, như bài doanh thu theo vùng: `SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A2,sales!$J$2:$J$31,"No")`.
2. Mẫu số: như trên nhưng bỏ điều kiện vùng: `SUMIFS(sales!$H$2:$H$31,sales!$J$2:$J$31,"No")`. Nó không có tham chiếu tương đối nên giống nhau ở mọi dòng.
3. `=ROUND(tử/mẫu,4)`, kéo xuống B5; kiểm tra tổng các tỷ trọng bằng 1.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "B2": "=ROUND(SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A2,sales!$J$2:$J$31,\"No\")/SUMIFS(sales!$H$2:$H$31,sales!$J$2:$J$31,\"No\"),4)",
  "B3": "=ROUND(SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A3,sales!$J$2:$J$31,\"No\")/SUMIFS(sales!$H$2:$H$31,sales!$J$2:$J$31,\"No\"),4)",
  "B4": "=ROUND(SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A4,sales!$J$2:$J$31,\"No\")/SUMIFS(sales!$H$2:$H$31,sales!$J$2:$J$31,\"No\"),4)",
  "B5": "=ROUND(SUMIFS(sales!$H$2:$H$31,sales!$C$2:$C$31,$A5,sales!$J$2:$J$31,\"No\")/SUMIFS(sales!$H$2:$H$31,sales!$J$2:$J$31,\"No\"),4)"
}
```

## Lỗi thường gặp

- Chia cho doanh thu của mọi giao dịch -> tổng cũng phải loại hàng trả, nếu không các tỷ trọng cộng lại không bằng 1
- Giữ hàng trả trong doanh thu của vùng -> tử số và mẫu số phải dùng cùng một tập giao dịch
- Làm tròn 2 chữ số -> tỷ trọng giữ 4 chữ số thập phân (0.1234 = 12.34%)

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
