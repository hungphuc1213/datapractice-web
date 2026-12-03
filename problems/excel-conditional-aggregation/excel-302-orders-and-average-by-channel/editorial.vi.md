## Cách làm

1. `COUNTIFS(vùng1, đk1, vùng2, đk2)` đếm các dòng thỏa mọi điều kiện: `=COUNTIFS(sales!$D$2:$D$31,$A2,sales!$J$2:$J$31,"No")`.
2. `AVERAGEIFS` có cùng dạng với `SUMIFS` (vùng lấy trung bình đứng đầu): `=ROUND(AVERAGEIFS(sales!$H$2:$H$31,sales!$D$2:$D$31,$A2,sales!$J$2:$J$31,"No"),2)`.
3. Kéo B2:C2 xuống dòng 3.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "B2": "=COUNTIFS(sales!$D$2:$D$31,$A2,sales!$J$2:$J$31,\"No\")",
  "C2": "=ROUND(AVERAGEIFS(sales!$H$2:$H$31,sales!$D$2:$D$31,$A2,sales!$J$2:$J$31,\"No\"),2)",
  "B3": "=COUNTIFS(sales!$D$2:$D$31,$A3,sales!$J$2:$J$31,\"No\")",
  "C3": "=ROUND(AVERAGEIFS(sales!$H$2:$H$31,sales!$D$2:$D$31,$A3,sales!$J$2:$J$31,\"No\"),2)"
}
```

## Lỗi thường gặp

- Đếm cả giao dịch bị trả -> chỉ giao dịch được giữ mới là đơn hàng
- Lấy trung bình toàn bộ sheet -> trung bình phải theo từng kênh (AVERAGEIFS)
- Không làm tròn -> giá trị trung bình hiển thị tới cent

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
