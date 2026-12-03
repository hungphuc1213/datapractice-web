## Cách làm

1. `$` khóa phần đứng sau nó: `$A$2` giữ nguyên cả cột lẫn dòng khi chép công thức.
2. `B2`: `=ROUND(products!E2*(1+settings!$A$2),2)`. Dấu ngoặc giúp Excel cộng 1 + thuế suất trước.
3. Kéo `A2:B2` xuống dòng 11: `products!E2` dịch thành E3, E4… còn `settings!$A$2` đứng yên.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=products!A2",
  "B2": "=ROUND(products!E2*(1+settings!$A$2),2)",
  "A3": "=products!A3",
  "B3": "=ROUND(products!E3*(1+settings!$A$2),2)",
  "A4": "=products!A4",
  "B4": "=ROUND(products!E4*(1+settings!$A$2),2)",
  "A5": "=products!A5",
  "B5": "=ROUND(products!E5*(1+settings!$A$2),2)",
  "A6": "=products!A6",
  "B6": "=ROUND(products!E6*(1+settings!$A$2),2)",
  "A7": "=products!A7",
  "B7": "=ROUND(products!E7*(1+settings!$A$2),2)",
  "A8": "=products!A8",
  "B8": "=ROUND(products!E8*(1+settings!$A$2),2)",
  "A9": "=products!A9",
  "B9": "=ROUND(products!E9*(1+settings!$A$2),2)",
  "A10": "=products!A10",
  "B10": "=ROUND(products!E10*(1+settings!$A$2),2)",
  "A11": "=products!A11",
  "B11": "=ROUND(products!E11*(1+settings!$A$2),2)"
}
```

## Lỗi thường gặp

- Chỉ nhân với thuế suất -> đó là tiền thuế, không phải giá đã gồm thuế (dùng 1 + thuế suất)
- Viết settings!A2 không có $ -> khi kéo xuống, thuế suất trỏ vào ô trống (A3, A4...) nên mất VAT
- Làm tròn giá trước khi cộng thuế -> ROUND phải bao cả phép tính

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
