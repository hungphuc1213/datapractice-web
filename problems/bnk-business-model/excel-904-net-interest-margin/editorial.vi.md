## Cách làm

1. Dùng `SUMIFS` theo `kind` để cộng lãi và số dư.
2. Quy năm bằng `*12/settings!A2`.
3. Tính NIM từ thu nhập lãi chưa làm tròn rồi mới làm tròn một lần.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=ROUND((SUMIFS(book!D2:D8,book!B2:B8,\"earning_asset\")-SUMIFS(book!D2:D8,book!B2:B8,\"liability\")),1)",
  "B2": "=ROUND((SUMIFS(book!D2:D8,book!B2:B8,\"earning_asset\")-SUMIFS(book!D2:D8,book!B2:B8,\"liability\"))*12/settings!A2/SUMIFS(book!C2:C8,book!B2:B8,\"earning_asset\"),4)",
  "C2": "=ROUND(SUMIFS(book!D2:D8,book!B2:B8,\"earning_asset\")*12/settings!A2/SUMIFS(book!C2:C8,book!B2:B8,\"earning_asset\"),4)",
  "D2": "=ROUND(SUMIFS(book!D2:D8,book!B2:B8,\"liability\")*12/settings!A2/SUMIFS(book!C2:C8,book!B2:B8,\"liability\"),4)"
}
```

## Lỗi thường gặp

- Cộng lãi trả vào lãi thu -> lãi trả cho tiền gửi là chi phí
- Quên quy năm -> margin của 3 hoặc 6 tháng trông rất nhỏ khi so với lãi suất năm
- Chia cho mọi tài sản -> tòa nhà và tiền mặt không sinh lãi, NIM dùng tài sản sinh lãi

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
