## Cách làm

1. `=ROUND(stores!C2/stores!D2,4)`: 0.9732 = 97.32% chỉ tiêu.
2. Trạng thái từ mức cao nhất xuống, dùng lại B2: `=IF(B2>=1,"On target",IF(B2>=0.9,"Close","Behind"))`.
3. Kéo A2:C2 xuống dòng 9.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=stores!A2",
  "B2": "=ROUND(stores!C2/stores!D2,4)",
  "C2": "=IF(B2>=1,\"On target\",IF(B2>=0.9,\"Close\",\"Behind\"))",
  "A3": "=stores!A3",
  "B3": "=ROUND(stores!C3/stores!D3,4)",
  "C3": "=IF(B3>=1,\"On target\",IF(B3>=0.9,\"Close\",\"Behind\"))",
  "A4": "=stores!A4",
  "B4": "=ROUND(stores!C4/stores!D4,4)",
  "C4": "=IF(B4>=1,\"On target\",IF(B4>=0.9,\"Close\",\"Behind\"))",
  "A5": "=stores!A5",
  "B5": "=ROUND(stores!C5/stores!D5,4)",
  "C5": "=IF(B5>=1,\"On target\",IF(B5>=0.9,\"Close\",\"Behind\"))",
  "A6": "=stores!A6",
  "B6": "=ROUND(stores!C6/stores!D6,4)",
  "C6": "=IF(B6>=1,\"On target\",IF(B6>=0.9,\"Close\",\"Behind\"))",
  "A7": "=stores!A7",
  "B7": "=ROUND(stores!C7/stores!D7,4)",
  "C7": "=IF(B7>=1,\"On target\",IF(B7>=0.9,\"Close\",\"Behind\"))",
  "A8": "=stores!A8",
  "B8": "=ROUND(stores!C8/stores!D8,4)",
  "C8": "=IF(B8>=1,\"On target\",IF(B8>=0.9,\"Close\",\"Behind\"))",
  "A9": "=stores!A9",
  "B9": "=ROUND(stores!C9/stores!D9,4)",
  "C9": "=IF(B9>=1,\"On target\",IF(B9>=0.9,\"Close\",\"Behind\"))"
}
```

## Lỗi thường gặp

- Lấy chỉ tiêu chia doanh thu -> mức hoàn thành là doanh thu tính theo phần trăm chỉ tiêu
- Dùng > 1 -> cửa hàng đạt đúng 100% là đã hoàn thành chỉ tiêu
- Dùng > 0.9 -> đúng 90% vẫn là "Close"

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
