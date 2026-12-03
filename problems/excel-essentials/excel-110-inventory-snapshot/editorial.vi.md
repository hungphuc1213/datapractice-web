## Cách làm

1. `SUMPRODUCT(vùng1, vùng2)` nhân hai vùng theo từng dòng rồi cộng lại: `=SUMPRODUCT(products!F2:F11,products!D2:D11)`.
2. Trung bình có trọng số lấy tổng đó chia cho tổng trọng số (số đơn vị): `=ROUND(B2/A2,2)`.
3. So với `AVERAGE` giản đơn của giá vốn: hai số khác nhau ngay khi các sản phẩm có lượng tồn khác nhau.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=SUM(products!F2:F11)",
  "B2": "=SUMPRODUCT(products!F2:F11,products!D2:D11)",
  "C2": "=ROUND(AVERAGE(products!E2:E11),2)",
  "D2": "=ROUND(B2/A2,2)"
}
```

## Lỗi thường gặp

- Nhân hai tổng (SUM × SUM) -> số lượng và giá vốn phải nhân theo từng dòng: SUMPRODUCT
- Lấy trung bình cộng unit_cost -> sản phẩm nhiều hàng phải nặng ký hơn: inventory_cost ÷ total_units
- Lấy trung bình giá có trọng số theo tồn kho -> avg_unit_price là trung bình cộng của bảng giá

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
