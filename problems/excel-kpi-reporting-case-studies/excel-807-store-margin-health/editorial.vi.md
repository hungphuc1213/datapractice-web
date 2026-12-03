## Cách làm

1. Biên lợi nhuận trả lời 'mỗi đồng doanh thu còn lại bao nhiêu'; markup trả lời 'cộng thêm bao nhiêu trên chi phí'. Cùng lợi nhuận, khác gốc.
2. `=ROUND((stores!C2-stores!E2)/stores!C2,4)`.
3. `=IF(B2>=settings!$A$2,"Healthy","Review")`; kéo xuống.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=stores!A2",
  "B2": "=ROUND((stores!C2-stores!E2)/stores!C2,4)",
  "C2": "=IF(B2>=settings!$A$2,\"Healthy\",\"Review\")",
  "A3": "=stores!A3",
  "B3": "=ROUND((stores!C3-stores!E3)/stores!C3,4)",
  "C3": "=IF(B3>=settings!$A$2,\"Healthy\",\"Review\")",
  "A4": "=stores!A4",
  "B4": "=ROUND((stores!C4-stores!E4)/stores!C4,4)",
  "C4": "=IF(B4>=settings!$A$2,\"Healthy\",\"Review\")",
  "A5": "=stores!A5",
  "B5": "=ROUND((stores!C5-stores!E5)/stores!C5,4)",
  "C5": "=IF(B5>=settings!$A$2,\"Healthy\",\"Review\")",
  "A6": "=stores!A6",
  "B6": "=ROUND((stores!C6-stores!E6)/stores!C6,4)",
  "C6": "=IF(B6>=settings!$A$2,\"Healthy\",\"Review\")",
  "A7": "=stores!A7",
  "B7": "=ROUND((stores!C7-stores!E7)/stores!C7,4)",
  "C7": "=IF(B7>=settings!$A$2,\"Healthy\",\"Review\")",
  "A8": "=stores!A8",
  "B8": "=ROUND((stores!C8-stores!E8)/stores!C8,4)",
  "C8": "=IF(B8>=settings!$A$2,\"Healthy\",\"Review\")",
  "A9": "=stores!A9",
  "B9": "=ROUND((stores!C9-stores!E9)/stores!C9,4)",
  "C9": "=IF(B9>=settings!$A$2,\"Healthy\",\"Review\")"
}
```

## Lỗi thường gặp

- Chia lợi nhuận cho chi phí -> đó là markup; biên lợi nhuận chia cho doanh thu
- Viết settings!A2 không có $ -> dưới dòng 2 mục tiêu là ô trống (0) nên cửa hàng nào cũng trông lành mạnh
- Dùng > mục tiêu -> cửa hàng đúng bằng biên mục tiêu vẫn lành mạnh

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
