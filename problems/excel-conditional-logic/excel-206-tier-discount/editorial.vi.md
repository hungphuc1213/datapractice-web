## Cách làm

1. `SWITCH(giá trị, khớp1, kết quả1, khớp2, kết quả2, mặc định)` so một giá trị với danh sách giá trị chính xác: `SWITCH(orders!B2,"Gold",0.1,"Silver",0.05,0)`.
2. Nhân giỏ hàng với tỷ lệ đó rồi bọc tất cả trong `ROUND(…,2)`.
3. Kéo xuống tới dòng 13.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=orders!A2",
  "B2": "=ROUND(orders!C2*SWITCH(orders!B2,\"Gold\",0.1,\"Silver\",0.05,0),2)",
  "A3": "=orders!A3",
  "B3": "=ROUND(orders!C3*SWITCH(orders!B3,\"Gold\",0.1,\"Silver\",0.05,0),2)",
  "A4": "=orders!A4",
  "B4": "=ROUND(orders!C4*SWITCH(orders!B4,\"Gold\",0.1,\"Silver\",0.05,0),2)",
  "A5": "=orders!A5",
  "B5": "=ROUND(orders!C5*SWITCH(orders!B5,\"Gold\",0.1,\"Silver\",0.05,0),2)",
  "A6": "=orders!A6",
  "B6": "=ROUND(orders!C6*SWITCH(orders!B6,\"Gold\",0.1,\"Silver\",0.05,0),2)",
  "A7": "=orders!A7",
  "B7": "=ROUND(orders!C7*SWITCH(orders!B7,\"Gold\",0.1,\"Silver\",0.05,0),2)",
  "A8": "=orders!A8",
  "B8": "=ROUND(orders!C8*SWITCH(orders!B8,\"Gold\",0.1,\"Silver\",0.05,0),2)",
  "A9": "=orders!A9",
  "B9": "=ROUND(orders!C9*SWITCH(orders!B9,\"Gold\",0.1,\"Silver\",0.05,0),2)",
  "A10": "=orders!A10",
  "B10": "=ROUND(orders!C10*SWITCH(orders!B10,\"Gold\",0.1,\"Silver\",0.05,0),2)",
  "A11": "=orders!A11",
  "B11": "=ROUND(orders!C11*SWITCH(orders!B11,\"Gold\",0.1,\"Silver\",0.05,0),2)",
  "A12": "=orders!A12",
  "B12": "=ROUND(orders!C12*SWITCH(orders!B12,\"Gold\",0.1,\"Silver\",0.05,0),2)",
  "A13": "=orders!A13",
  "B13": "=ROUND(orders!C13*SWITCH(orders!B13,\"Gold\",0.1,\"Silver\",0.05,0),2)"
}
```

## Lỗi thường gặp

- Cho Gold 5% và Silver 10% -> Gold là hạng cao hơn
- Thiếu giá trị mặc định -> khách Basic không khớp gì và hiện #N/A thay vì 0
- Không làm tròn -> tiền phải hiển thị tới cent (2 chữ số thập phân)

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
