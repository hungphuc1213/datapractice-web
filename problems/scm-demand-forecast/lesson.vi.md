# Dự báo nhu cầu

Dự báo nào cũng sai, nên câu hỏi có ích là sai bao nhiêu và thường lệch về phía nào. Một dự báo sai 15% nhưng lúc cao lúc thấp vẫn dễ dùng hơn một dự báo tháng nào cũng cao hơn thực tế.

Bài này giới thiệu vài cách dự báo đơn giản, hai chỉ số để chấm điểm một dự báo, và những việc cần làm với dữ liệu lịch sử trước khi dùng.

## Bắt đầu từ cách đơn giản nhất

| Phương pháp | Dự báo | Phù hợp khi |
|---|---|---|
| Naive | bằng kỳ trước | làm mốc so sánh cho mọi phương pháp khác |
| Seasonal naive | bằng cùng kỳ năm trước | mùa vụ rõ rệt, dịp Tết |
| Trung bình trượt | trung bình n kỳ gần nhất | nhu cầu ổn định nhưng nhiễu |

Trung bình trượt làm mượt được những dao động ngẫu nhiên, đổi lại nó phản ứng chậm. Giả sử ba tháng gần nhất bán 110, 120, 130 và tháng tới thực tế sẽ là 140. Dự báo naive cho ra 130, thiếu 10. Trung bình ba tháng cho ra 120, thiếu tới 20. Khi nhu cầu đang tăng đều, trung bình trượt luôn chạy theo sau. Khi nhu cầu đi ngang và nhiều nhiễu thì nó lại tốt hơn naive.

Dù chọn cách nào, bạn chỉ được dùng những gì đã biết vào ngày dự báo. Nếu dự báo tháng 4 có lẫn doanh số tháng 4, kết quả thử nghiệm sẽ rất đẹp nhưng không lặp lại được ngoài thực tế.

## Đo sai số bằng WAPE và bias

![Bias và sai số ngẫu nhiên](/lessons/scm-demand-forecast/bias-wape.vi.svg)

```formula
WAPE = tổng |forecast − thực tế| / tổng thực tế
bias = tổng (forecast − thực tế) / tổng thực tế
```

**WAPE** cho biết sai số lớn đến đâu. **Bias** cho biết dự báo lệch về hướng nào: số dương nghĩa là dự báo cao hơn thực tế và hàng sẽ tồn lại. Bạn cần cả hai, vì sai số cao và sai số thấp triệt tiêu nhau trong bias nhưng vẫn được tính đủ trong WAPE.

Hãy xem hai người lập kế hoạch, với doanh số thực tế 100 mỗi tháng trong bốn tháng:

| Người lập | Dự báo | WAPE | Bias |
|---|---|---|---|
| Lan | 120, 80, 110, 90 | 60 / 400 = 15% | 0% |
| Minh | 110, 110, 110, 110 | 40 / 400 = 10% | +10% |

Minh có WAPE thấp hơn, nhưng tháng nào cũng dự báo dư 10 nên sau bốn tháng kho thừa 40 sản phẩm. Lan sai nhiều hơn ở từng tháng, bù lại tổng thì đúng. May là kiểu sai đều đặn như của Minh khá dễ sửa, chỉ cần hạ dự báo xuống một chút.

Bạn có thể gặp thêm chỉ số MAPE, tức trung bình phần trăm sai số của từng kỳ. Chỉ số này dễ bị méo khi doanh số nhỏ. Một tháng bán 2 mà dự báo 6 đã bị tính sai 200%, còn tháng bán được 0 thì không tính được.

## So với dự báo naive

Một công cụ có WAPE 18% nghe khá ổn, cho đến khi bạn biết cách naive chỉ sai 16%. Vì vậy trong báo cáo, hãy luôn đặt hai con số cạnh nhau, ví dụ: "WAPE 14%, naive 19%, dự báo loại bỏ được khoảng một phần tư sai số." Người đọc sẽ hiểu ngay công cụ có đáng tiền hay không.

## Làm sạch dữ liệu lịch sử

Trước khi dự báo, bạn cần xử lý vài chỗ mà doanh số không phản ánh đúng nhu cầu.

Quan trọng nhất là những ngày hết hàng. Giả sử một sản phẩm bán 200 cái trong tháng 6 nhưng hết hàng 10 ngày. Nếu giữ nguyên số 200, bạn sẽ dự báo 200, đặt 200, rồi lại hết hàng. Nhu cầu thật là 200 / 20 × 30 = 300.

Những tuần khuyến mãi cũng cần được đánh dấu, nếu không đỉnh doanh số sẽ lặp lại trong dự báo năm sau. Còn những tháng không bán được gì thường không có dòng nào trong bảng, nên bạn phải tạo đủ lịch rồi điền 0:

```python
d = forecasts.merge(actuals, on=["sku", "month"], how="left")
d["units"] = d["units"].fillna(0)
```

Cuối cùng, hãy dự báo ở cấp mà quyết định được đưa ra. Tổng nhu cầu của cả công ty dễ dự báo hơn nhiều so với một sản phẩm ở một cửa hàng, nhưng người đặt hàng cho cửa hàng lại cần con số chi tiết.

> [!TRY]
>
> Dự báo ba tháng là 50, 60, 70. Thực tế là 40, 60, 80. Bạn tính WAPE và bias.

> [!ANSWER]
>
> Tổng sai số tuyệt đối là 10 + 0 + 10 = 20, tổng thực tế là 180, nên WAPE = 20 / 180 = 11,1%. Bias = (10 + 0 − 10) / 180 = 0%.
>
> Bias bằng 0 nhưng vẫn có điều đáng chú ý: tháng đầu dự báo cao, tháng cuối dự báo thấp. Nhu cầu đang tăng nhanh hơn bạn nghĩ.

## Tóm lại

WAPE đo độ lớn của sai số, bias đo hướng lệch, và bạn nên báo cáo cả hai. Một dự báo chỉ đáng dùng khi tốt hơn cách naive. Trước khi dự báo, hãy sửa những tháng hết hàng và bổ sung những tháng bán được 0.
