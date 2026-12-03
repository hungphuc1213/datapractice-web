## Cách làm

1. Biên lợi nhuận = lợi nhuận ÷ giá bán, nên giá bán = giá vốn ÷ (1 − biên). Ví dụ: giá vốn 60, biên 40% cho 60 ÷ 0.6 = 100.
2. `B2`: `=ROUND(products!D2/(1-settings!$C$2),2)`; dấu ngoặc để phép trừ chạy trước phép chia.
3. `C2`: `=ROUND(products!E2-B2,2)`, rồi kéo `A2:C2` xuống dòng 11.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=products!A2",
  "B2": "=ROUND(products!D2/(1-settings!$C$2),2)",
  "C2": "=ROUND(products!E2-B2,2)",
  "A3": "=products!A3",
  "B3": "=ROUND(products!D3/(1-settings!$C$2),2)",
  "C3": "=ROUND(products!E3-B3,2)",
  "A4": "=products!A4",
  "B4": "=ROUND(products!D4/(1-settings!$C$2),2)",
  "C4": "=ROUND(products!E4-B4,2)",
  "A5": "=products!A5",
  "B5": "=ROUND(products!D5/(1-settings!$C$2),2)",
  "C5": "=ROUND(products!E5-B5,2)",
  "A6": "=products!A6",
  "B6": "=ROUND(products!D6/(1-settings!$C$2),2)",
  "C6": "=ROUND(products!E6-B6,2)",
  "A7": "=products!A7",
  "B7": "=ROUND(products!D7/(1-settings!$C$2),2)",
  "C7": "=ROUND(products!E7-B7,2)",
  "A8": "=products!A8",
  "B8": "=ROUND(products!D8/(1-settings!$C$2),2)",
  "C8": "=ROUND(products!E8-B8,2)",
  "A9": "=products!A9",
  "B9": "=ROUND(products!D9/(1-settings!$C$2),2)",
  "C9": "=ROUND(products!E9-B9,2)",
  "A10": "=products!A10",
  "B10": "=ROUND(products!D10/(1-settings!$C$2),2)",
  "C10": "=ROUND(products!E10-B10,2)",
  "A11": "=products!A11",
  "B11": "=ROUND(products!D11/(1-settings!$C$2),2)",
  "C11": "=ROUND(products!E11-B11,2)"
}
```

## Lỗi thường gặp

- Dùng giá vốn × (1 + biên) -> đó là markup trên giá vốn; biên trên giá bán cần giá vốn ÷ (1 − biên)
- Viết settings!C2 không có $ -> từ dòng 3 ô biên lợi nhuận trống nên giá mục tiêu bằng giá vốn
- Tính giá mục tiêu − giá bán -> chênh lệch là giá bán − giá mục tiêu (âm khi sản phẩm đang quá rẻ)

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
