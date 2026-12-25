## Cách làm

1. Bốn loại chi phí nằm cạnh nhau: `SUM(channels!D2:G2)`.
2. Cùng tử số, hai mẫu số: số đơn, rồi net revenue.
3. Khóa mục tiêu bằng `settings!$A$2` trước khi kéo xuống.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=channels!A2",
  "B2": "=ROUND((channels!C2-SUM(channels!D2:G2))/channels!B2,2)",
  "C2": "=ROUND((channels!C2-SUM(channels!D2:G2))/channels!C2,4)",
  "D2": "=IF(B2<0,\"Losing\",IF(C2>=settings!$A$2,\"Healthy\",\"Thin\"))",
  "A3": "=channels!A3",
  "B3": "=ROUND((channels!C3-SUM(channels!D3:G3))/channels!B3,2)",
  "C3": "=ROUND((channels!C3-SUM(channels!D3:G3))/channels!C3,4)",
  "D3": "=IF(B3<0,\"Losing\",IF(C3>=settings!$A$2,\"Healthy\",\"Thin\"))",
  "A4": "=channels!A4",
  "B4": "=ROUND((channels!C4-SUM(channels!D4:G4))/channels!B4,2)",
  "C4": "=ROUND((channels!C4-SUM(channels!D4:G4))/channels!C4,4)",
  "D4": "=IF(B4<0,\"Losing\",IF(C4>=settings!$A$2,\"Healthy\",\"Thin\"))",
  "A5": "=channels!A5",
  "B5": "=ROUND((channels!C5-SUM(channels!D5:G5))/channels!B5,2)",
  "C5": "=ROUND((channels!C5-SUM(channels!D5:G5))/channels!C5,4)",
  "D5": "=IF(B5<0,\"Losing\",IF(C5>=settings!$A$2,\"Healthy\",\"Thin\"))",
  "A6": "=channels!A6",
  "B6": "=ROUND((channels!C6-SUM(channels!D6:G6))/channels!B6,2)",
  "C6": "=ROUND((channels!C6-SUM(channels!D6:G6))/channels!C6,4)",
  "D6": "=IF(B6<0,\"Losing\",IF(C6>=settings!$A$2,\"Healthy\",\"Thin\"))",
  "A7": "=channels!A7",
  "B7": "=ROUND((channels!C7-SUM(channels!D7:G7))/channels!B7,2)",
  "C7": "=ROUND((channels!C7-SUM(channels!D7:G7))/channels!C7,4)",
  "D7": "=IF(B7<0,\"Losing\",IF(C7>=settings!$A$2,\"Healthy\",\"Thin\"))"
}
```

## Lỗi thường gặp

- Bỏ quên marketing -> thiếu chi phí biến đổi để có được đơn hàng
- Chia cho giá vốn -> đó là markup; margin được tính trên doanh thu
- Dùng settings!A2 không có $ -> khi kéo xuống, mục tiêu thành ô trống và kênh mỏng lãi trông như khỏe mạnh

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
