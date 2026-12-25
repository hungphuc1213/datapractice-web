## Cách làm

1. Tỷ lệ của holdout cho biết bao nhiêu người đằng nào cũng mua.
2. Cố định ô cài đặt bằng `$A$2`.

## Lời giải tham khảo

Công thức của từng ô (nút **Nạp vào sheet** đưa thẳng vào sheet):

```json
{
  "A2": "=campaigns!A2",
  "B2": "=ROUND((campaigns!C2/campaigns!B2-campaigns!E2/campaigns!D2)*100,2)",
  "C2": "=ROUND(campaigns!C2-campaigns!B2*campaigns!E2/campaigns!D2,0)",
  "D2": "=IF(C2>0,ROUND(campaigns!F2/C2,1),\"no effect\")",
  "E2": "=ROUND(C2*settings!$A$2-campaigns!F2,0)",
  "A3": "=campaigns!A3",
  "B3": "=ROUND((campaigns!C3/campaigns!B3-campaigns!E3/campaigns!D3)*100,2)",
  "C3": "=ROUND(campaigns!C3-campaigns!B3*campaigns!E3/campaigns!D3,0)",
  "D3": "=IF(C3>0,ROUND(campaigns!F3/C3,1),\"no effect\")",
  "E3": "=ROUND(C3*settings!$A$2-campaigns!F3,0)",
  "A4": "=campaigns!A4",
  "B4": "=ROUND((campaigns!C4/campaigns!B4-campaigns!E4/campaigns!D4)*100,2)",
  "C4": "=ROUND(campaigns!C4-campaigns!B4*campaigns!E4/campaigns!D4,0)",
  "D4": "=IF(C4>0,ROUND(campaigns!F4/C4,1),\"no effect\")",
  "E4": "=ROUND(C4*settings!$A$2-campaigns!F4,0)",
  "A5": "=campaigns!A5",
  "B5": "=ROUND((campaigns!C5/campaigns!B5-campaigns!E5/campaigns!D5)*100,2)",
  "C5": "=ROUND(campaigns!C5-campaigns!B5*campaigns!E5/campaigns!D5,0)",
  "D5": "=IF(C5>0,ROUND(campaigns!F5/C5,1),\"no effect\")",
  "E5": "=ROUND(C5*settings!$A$2-campaigns!F5,0)",
  "A6": "=campaigns!A6",
  "B6": "=ROUND((campaigns!C6/campaigns!B6-campaigns!E6/campaigns!D6)*100,2)",
  "C6": "=ROUND(campaigns!C6-campaigns!B6*campaigns!E6/campaigns!D6,0)",
  "D6": "=IF(C6>0,ROUND(campaigns!F6/C6,1),\"no effect\")",
  "E6": "=ROUND(C6*settings!$A$2-campaigns!F6,0)",
  "A7": "=campaigns!A7",
  "B7": "=ROUND((campaigns!C7/campaigns!B7-campaigns!E7/campaigns!D7)*100,2)",
  "C7": "=ROUND(campaigns!C7-campaigns!B7*campaigns!E7/campaigns!D7,0)",
  "D7": "=IF(C7>0,ROUND(campaigns!F7/C7,1),\"no effect\")",
  "E7": "=ROUND(C7*settings!$A$2-campaigns!F7,0)"
}
```

## Lỗi thường gặp

- Trừ số người mua của hai nhóm khác quy mô -> holdout nhỏ làm phóng đại tác động
- Chia cho mọi người mua -> ghi công cả khách đằng nào cũng mua
- Dùng settings!A2 không có $ -> khi kéo xuống, lãi thành ô trống

## Tự làm lại

Đóng tab này, tự gõ lại công thức trên sheet, **Run** trên dữ liệu mẫu rồi **Submit**. Đọc lời giải khác với tự viết được.
