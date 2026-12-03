## Cách làm

1. `LARGE(vùng, k)` trả về giá trị lớn thứ k (`SMALL` là nhỏ thứ k).
2. A2: `=LARGE(stores!$C$2:$C$9,1)+LARGE(stores!$C$2:$C$9,2)+LARGE(stores!$C$2:$C$9,3)`; B2: `=SUM(stores!$C$2:$C$9)`.
3. C2: `=ROUND(A2/B2,4)`, định dạng phần trăm.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=LARGE(stores!$C$2:$C$9,1)+LARGE(stores!$C$2:$C$9,2)+LARGE(stores!$C$2:$C$9,3)",
  "B2": "=SUM(stores!$C$2:$C$9)",
  "C2": "=ROUND(A2/B2,4)"
}
```

## Lỗi thường gặp

- Cộng ba dòng đầu -> danh sách không được sắp xếp; hãy dùng LARGE(…, 1), (…, 2), (…, 3)
- Lấy tổng chia cho top 3 -> tỷ trọng là top 3 ÷ tổng (nhỏ hơn 1)
- Làm tròn 2 chữ số -> giữ 4 chữ số thập phân (0.4731 = 47.31%)

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
