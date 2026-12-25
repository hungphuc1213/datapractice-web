## Cách làm

1. Cùng tử số, hai mẫu số.
2. Khóa mục tiêu bằng `$A$2`.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=categories!A2",
  "B2": "=ROUND((categories!B2-categories!C2)/categories!B2,4)",
  "C2": "=ROUND((categories!B2-categories!C2)/categories!D2,2)",
  "D2": "=IF(C2>=settings!$A$2,\"Grow\",\"Review\")",
  "A3": "=categories!A3",
  "B3": "=ROUND((categories!B3-categories!C3)/categories!B3,4)",
  "C3": "=ROUND((categories!B3-categories!C3)/categories!D3,2)",
  "D3": "=IF(C3>=settings!$A$2,\"Grow\",\"Review\")",
  "A4": "=categories!A4",
  "B4": "=ROUND((categories!B4-categories!C4)/categories!B4,4)",
  "C4": "=ROUND((categories!B4-categories!C4)/categories!D4,2)",
  "D4": "=IF(C4>=settings!$A$2,\"Grow\",\"Review\")",
  "A5": "=categories!A5",
  "B5": "=ROUND((categories!B5-categories!C5)/categories!B5,4)",
  "C5": "=ROUND((categories!B5-categories!C5)/categories!D5,2)",
  "D5": "=IF(C5>=settings!$A$2,\"Grow\",\"Review\")",
  "A6": "=categories!A6",
  "B6": "=ROUND((categories!B6-categories!C6)/categories!B6,4)",
  "C6": "=ROUND((categories!B6-categories!C6)/categories!D6,2)",
  "D6": "=IF(C6>=settings!$A$2,\"Grow\",\"Review\")",
  "A7": "=categories!A7",
  "B7": "=ROUND((categories!B7-categories!C7)/categories!B7,4)",
  "C7": "=ROUND((categories!B7-categories!C7)/categories!D7,2)",
  "D7": "=IF(C7>=settings!$A$2,\"Grow\",\"Review\")",
  "A8": "=categories!A8",
  "B8": "=ROUND((categories!B8-categories!C8)/categories!B8,4)",
  "C8": "=ROUND((categories!B8-categories!C8)/categories!D8,2)",
  "D8": "=IF(C8>=settings!$A$2,\"Grow\",\"Review\")"
}
```

## Lỗi thường gặp

- Chia cho giá vốn -> đó là markup, luôn cao hơn margin
- Dùng doanh thu thay cho lợi nhuận gộp -> bán bằng giá vốn cũng trông như có lãi
- Quên dấu $ -> từ dòng 3 mục tiêu là ô trống

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
