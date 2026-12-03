## Cách làm

1. Viết mỗi KPI theo dạng 'cái gì ÷ trên tổng nào': chuyển đổi = số đơn trên số lượt truy cập.
2. `=ROUND(monthly!C2/monthly!B2,4)` và `=ROUND(monthly!D2/monthly!C2,2)`.
3. Định dạng cột B là phần trăm: 0.0237 hiển thị thành 2.37%. Kéo A2:C2 xuống dòng 13.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=monthly!A2",
  "B2": "=ROUND(monthly!C2/monthly!B2,4)",
  "C2": "=ROUND(monthly!D2/monthly!C2,2)",
  "A3": "=monthly!A3",
  "B3": "=ROUND(monthly!C3/monthly!B3,4)",
  "C3": "=ROUND(monthly!D3/monthly!C3,2)",
  "A4": "=monthly!A4",
  "B4": "=ROUND(monthly!C4/monthly!B4,4)",
  "C4": "=ROUND(monthly!D4/monthly!C4,2)",
  "A5": "=monthly!A5",
  "B5": "=ROUND(monthly!C5/monthly!B5,4)",
  "C5": "=ROUND(monthly!D5/monthly!C5,2)",
  "A6": "=monthly!A6",
  "B6": "=ROUND(monthly!C6/monthly!B6,4)",
  "C6": "=ROUND(monthly!D6/monthly!C6,2)",
  "A7": "=monthly!A7",
  "B7": "=ROUND(monthly!C7/monthly!B7,4)",
  "C7": "=ROUND(monthly!D7/monthly!C7,2)",
  "A8": "=monthly!A8",
  "B8": "=ROUND(monthly!C8/monthly!B8,4)",
  "C8": "=ROUND(monthly!D8/monthly!C8,2)",
  "A9": "=monthly!A9",
  "B9": "=ROUND(monthly!C9/monthly!B9,4)",
  "C9": "=ROUND(monthly!D9/monthly!C9,2)",
  "A10": "=monthly!A10",
  "B10": "=ROUND(monthly!C10/monthly!B10,4)",
  "C10": "=ROUND(monthly!D10/monthly!C10,2)",
  "A11": "=monthly!A11",
  "B11": "=ROUND(monthly!C11/monthly!B11,4)",
  "C11": "=ROUND(monthly!D11/monthly!C11,2)",
  "A12": "=monthly!A12",
  "B12": "=ROUND(monthly!C12/monthly!B12,4)",
  "C12": "=ROUND(monthly!D12/monthly!C12,2)",
  "A13": "=monthly!A13",
  "B13": "=ROUND(monthly!C13/monthly!B13,4)",
  "C13": "=ROUND(monthly!D13/monthly!C13,2)"
}
```

## Lỗi thường gặp

- Lấy lượt truy cập chia số đơn -> tỷ lệ chuyển đổi là phần khách truy cập có đặt hàng (orders ÷ visitors)
- Lấy doanh thu chia lượt truy cập -> đó là doanh thu trên mỗi lượt truy cập; AOV chia cho số đơn
- Làm tròn tỷ lệ chuyển đổi 2 chữ số -> tỷ lệ 2.37% (0.0237) cần 4 chữ số thập phân

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
