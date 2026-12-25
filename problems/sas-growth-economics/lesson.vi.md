# Hiệu quả tăng trưởng và định giá

Một chiến dịch tốn 500 triệu đồng và mang về 100 khách trả tiền. Giám đốc hỏi như vậy là tốt hay không. Bạn chưa trả lời được, vì với mô hình thuê bao, tiền thu về từng tháng một. Điều cần biết là bao lâu thì thu lại đủ chi phí, và khách có ở lại đến lúc đó không.

Bài này đi từ dùng thử đến trả tiền, tính xem một khách hàng tốn bao nhiêu và đáng giá bao nhiêu, rồi xem cách thử một mức giá mới mà không tự đánh lừa mình.

## Từ dùng thử đến trả tiền

Nodara cho dùng thử 14 ngày. Trong tháng 6 có 400 lượt dùng thử mới, 48 lượt đã trả tiền, tức 12%. Tháng 5 đạt 20%, nên marketing lo lắng.

Nhưng 190 trong số 400 lượt đó còn chưa kết thúc. Trong nhóm này mới có 6 người trả tiền, số còn lại vẫn đang dùng thử. Nếu chỉ xét 210 lượt đã đủ 14 ngày, tỷ lệ là 42 / 210 = 20%, y như tháng 5.

```formula
Trial-to-paid = số lượt đã trả tiền ÷ số lượt dùng thử đã kết thúc
```

Bạn sẽ gặp lại nguyên tắc này ở nhiều chỉ số khác: chỉ đánh giá những trường hợp đã có đủ thời gian.

## Một khách hàng tốn bao nhiêu?

**CAC** (customer acquisition cost) là chi phí để có một khách trả tiền mới.

```formula
CAC = toàn bộ chi phí sales và marketing ÷ số khách trả tiền mới
```

Chữ "toàn bộ" rất quan trọng. Chiến dịch ở đầu bài tốn 500 triệu tiền quảng cáo, nhưng lương đội sales và công cụ trong cùng thời gian là 300 triệu nữa. CAC là 800 / 100 = 8 triệu, không phải 5 triệu.

## Bao lâu thì hoàn vốn?

```formula
Lợi nhuận gộp mỗi tháng của một khách = ARPA × biên lợi nhuận gộp
CAC payback = CAC ÷ lợi nhuận gộp mỗi tháng của một khách
```

Mỗi khách trả trung bình 1 triệu một tháng. Hosting và hỗ trợ chiếm 20%, nên biên lợi nhuận gộp là 80% và mỗi tháng còn lại 800.000 đồng. Payback là 8 / 0,8 = 10 tháng.

![Một khách hàng hoàn vốn sau mười tháng](/lessons/sas-growth-economics/payback.vi.svg)

Khách rời đi ở tháng thứ sáu nghĩa là công ty lỗ với khách đó, dù họ đã trả 6 triệu. Khoảng hoàn vốn càng dài thì công ty càng cần nhiều tiền mặt để tăng trưởng, kể cả khi về lâu dài mọi khách đều có lãi.

## Một khách hàng đáng giá bao nhiêu?

Nếu mỗi tháng 2,5% khách rời đi, một khách ở lại trung bình khoảng 1 / 0,025 = 40 tháng.

```formula
LTV = lợi nhuận gộp mỗi tháng của một khách ÷ churn hằng tháng
```

LTV là 0,8 / 0,025 = 32 triệu, gấp bốn lần CAC. Nhiều công ty coi tỷ số LTV / CAC từ 3 trở lên là tốt. Nhưng nếu churn là 5% thay vì 2,5%, LTV chỉ còn 16 triệu và tỷ số còn 2. Giảm churn thường tác động mạnh hơn hẳn việc mua quảng cáo rẻ hơn một chút.

> [!WARNING] LTV là một ước lượng
>
> Công thức này giả định churn giữ nguyên mãi mãi. Một công ty mới hai tuổi không thể biết khách có thật sự ở lại 40 tháng hay không. Khi trình bày LTV, bạn ghi rõ giả định và đặt payback bên cạnh, vì payback dựa trên những con số đã quan sát được.

## Thử một mức giá mới

Nodara cho một nửa khách ghé thăm thấy giá cũ và một nửa thấy giá mới.

| | Giá mỗi tháng | Tỷ lệ mua | Doanh thu mỗi khách ghé thăm |
|---|---|---|---|
| A, giá cũ | 200.000 | 5,0% | 10.000 |
| B, giá mới | 260.000 | 4,2% | 10.920 |

Tỷ lệ mua giảm, nhưng mỗi khách ghé thăm lại mang về nhiều tiền hơn 9%. Khi giá khác nhau, chỉ so tỷ lệ mua là chưa đủ, vì giá cao hơn gần như luôn làm ít người mua hơn.

![Cùng một chênh lệch, hai mức độ chắc chắn](/lessons/sas-growth-economics/price.vi.svg)

Chênh lệch 920 đồng có thể chỉ do may rủi không? Với 10.000 khách ở mỗi nhóm, khoảng tin cậy 95% kéo dài từ khoảng −410 đến +2.250 đồng. Khoảng này chứa số 0 nên chưa thể kết luận. Với 40.000 khách mỗi nhóm, khoảng tin cậy hẹp lại còn khoảng +250 đến +1.590 đồng, và giá mới tốt hơn.

Ngay cả khi đó, công việc vẫn chưa xong. Hãy theo dõi hai nhóm này thêm vài tháng. Nếu khách trả giá cao rời đi nhanh hơn, lợi thế ban đầu sẽ mất dần.

## Seat trả tiền mà không ai dùng

Một khách trả tiền cho 50 seat nhưng chỉ 20 người đăng nhập. Trước mắt đó là doanh thu dễ chịu, nhưng đến kỳ gia hạn họ sẽ nhận ra. Khách dùng dưới một nửa số seat có nguy cơ giảm hợp đồng, còn khách dùng trên 90% là người nên được mời mua thêm. Cùng một query cho bạn cả hai danh sách.

## Cả công ty có khỏe không?

**Rule of 40** cộng tăng trưởng doanh thu với biên lợi nhuận hoạt động. Một công ty tăng trưởng 35% và lỗ 10% được 25 điểm, còn xa mốc 40. **Runway** cho biết tiền mặt đủ dùng bao lâu: 6 tỷ trong ngân hàng và mỗi tháng lỗ 400 triệu thì còn 15 tháng. Hai con số này giúp quyết định nên tăng tốc hay nên tiết kiệm.

> [!TRY]
>
> Webinar tốn 120 triệu và mang về 20 khách, ARPA 1,5 triệu, churn 3% mỗi tháng. Quảng cáo tốn 300 triệu và mang về 60 khách, ARPA 0,5 triệu, churn 6%. Biên lợi nhuận gộp đều là 80%. Kênh nào tốt hơn?

> [!ANSWER]
>
> Webinar có CAC 6 triệu, lợi nhuận gộp mỗi tháng 1,2 triệu, payback 5 tháng, LTV 1,2 / 0,03 = 40 triệu. Tỷ số LTV / CAC là 6,7.
>
> Quảng cáo có CAC 5 triệu, lợi nhuận gộp mỗi tháng 0,4 triệu, payback 12,5 tháng, LTV 0,4 / 0,06 = 6,7 triệu. Tỷ số chỉ là 1,3.
>
> Khách từ quảng cáo rẻ hơn 1 triệu nhưng kém hơn hẳn. Trước khi dồn tiền vào webinar, hãy kiểm tra xem kênh này còn mở rộng được không: 20 khách là một nhóm nhỏ.

## Tóm lại

Chỉ tính tỷ lệ chuyển đổi trên những lượt dùng thử đã kết thúc. CAC gồm toàn bộ chi phí, payback dựa trên lợi nhuận gộp chứ không phải doanh thu, và LTV phụ thuộc rất nhiều vào churn. Khi thử giá, bạn so doanh thu trên mỗi khách ghé thăm, xem khoảng tin cậy, rồi theo dõi tiếp xem khách có ở lại không.
