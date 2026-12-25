# Attribution và incrementality

Shop bán được một thỏi son. Team video nhận công, team search nhận công, team e-mail cũng nhận công. Cộng báo cáo của các team lại, số đơn bằng 180% số đơn thật.

Bài này trả lời hai câu hỏi. Câu thứ nhất là nên chia công của một đơn hàng cho các kênh như thế nào. Câu thứ hai khó hơn: nếu không chạy quảng cáo thì đơn đó có đến không?

## Một hành trình, nhiều cách chia

Trước khi mua, khách thường gặp thương hiệu nhiều lần. Mỗi lần như vậy gọi là một **touchpoint**. Quy tắc chia doanh thu của đơn hàng cho các touchpoint gọi là mô hình **attribution**.

![Ba mô hình attribution cho một đơn](/lessons/mkt-attribution/models.vi.svg)

| Mô hình | Ai được ghi công | Thường có lợi cho |
|---|---|---|
| Last click | Lần tiếp xúc cuối cùng | Search, e-mail, voucher |
| First click | Lần tiếp xúc đầu tiên | Video, influencer |
| Linear | Tất cả, chia đều | Không ai, nhưng cả lần tiếp xúc hời hợt cũng được chia |

Lấy một đơn 600.000 đồng. Khách xem video hôm thứ Hai, tìm trên Google hôm thứ Tư, mở e-mail hôm thứ Sáu rồi mua. Ba mô hình cho ba kết quả:

| Mô hình | Video | Search | E-mail |
|---|---|---|---|
| Last click | 0 | 0 | 600.000 |
| First click | 600.000 | 0 | 0 |
| Linear | 200.000 | 200.000 | 200.000 |

Khách hàng đã làm y hệt nhau trong cả ba dòng, chỉ có quy tắc chia là khác. Nhưng ngân sách tháng sau có thể thay đổi theo quy tắc đó, nên báo cáo phải ghi rõ đang dùng mô hình nào.

Dù chọn mô hình nào, doanh thu chia cho các kênh cộng lại phải bằng đúng doanh thu thật. Nếu không khớp, có đơn đang bị tính hai lần hoặc bị bỏ sót.

## Tính ngược lại bao nhiêu ngày?

Một touchpoint chỉ được tính khi xảy ra trong một khoảng thời gian trước lúc mua, gọi là **lookback window**. Khoảng này càng dài thì những kênh khách gặp sớm như video càng được ghi công nhiều. Khoảng ngắn thì có lợi cho các kênh nằm sát lúc mua.

Ví dụ khách mua ngày 20/6, xem video ngày 8/6 và tìm kiếm ngày 15/6. Với 14 ngày, cả hai kênh đều được tính. Với 7 ngày thì chỉ còn search, và video mất một đơn dù chất lượng không thay đổi gì. Vì vậy, đừng so hai tháng có lookback window khác nhau.

Đơn nào không có touchpoint trong khoảng này thì xếp vào nhóm "Direct" và vẫn giữ lại trong báo cáo.

## Chia đơn hàng bằng SQL

```sql
WITH touches AS (
    SELECT o.order_id, o.amount, t.channel,
           ROW_NUMBER() OVER (PARTITION BY o.order_id ORDER BY t.touched_at DESC) AS from_last,
           COUNT(*)     OVER (PARTITION BY o.order_id)                          AS n
    FROM orders o
    JOIN touchpoints t ON t.customer_id = o.customer_id
                      AND t.touched_at <= o.ordered_at
                      AND t.touched_at >  o.ordered_at - INTERVAL '7 days'
)
SELECT channel,
       SUM(amount) FILTER (WHERE from_last = 1) AS last_click,
       SUM(amount / n)                          AS linear
FROM touches
GROUP BY channel;
```

Khi đọc query này, bạn chú ý phép join. Những touchpoint xảy ra sau khi mua đã bị loại ra, đúng như mong muốn. Nhưng những đơn không có touchpoint nào cũng biến mất. Muốn giữ chúng, bạn dùng `LEFT JOIN` rồi gán nhãn "Direct".

## Nếu không quảng cáo thì sao?

Attribution chỉ chia những đơn đã có. Để biết quảng cáo thật sự tạo thêm bao nhiêu đơn, bạn cần một nhóm khách được chọn ngẫu nhiên và không nhìn thấy chiến dịch, gọi là nhóm **holdout**.

![Nhóm nhận e-mail và nhóm holdout](/lessons/mkt-attribution/holdout.vi.svg)

```formula
Đơn tăng thêm = số khách được tiếp cận × (tỷ lệ mua nhóm nhận − tỷ lệ mua nhóm holdout)
```

Giả sử 100.000 khách nhận e-mail và 2,4% trong số đó mua hàng, tức 2.400 đơn. Trong nhóm holdout cùng quy mô, 2,0% khách vẫn mua dù không nhận e-mail nào. Vậy e-mail chỉ tạo thêm 100.000 × 0,4% = 400 đơn. Nói cách khác, cứ sáu người mua thì năm người đằng nào cũng mua.

Chi phí cho mỗi đơn vì thế cũng khác hẳn. Chiến dịch tốn 40 triệu đồng. Chia cho 2.400 đơn thì mỗi đơn tốn 16.667 đồng, còn chia cho 400 đơn tăng thêm thì mỗi đơn tốn 100.000 đồng.

> [!WARNING] Nhóm holdout phải được chọn ngẫu nhiên
>
> Nếu bạn lấy những khách đã lâu không mua làm nhóm holdout, họ mua ít hơn vì lý do khác và e-mail sẽ trông rất hiệu quả. Hãy bốc nhóm ngẫu nhiên trước khi chạy chiến dịch.

> [!TRY]
>
> Đơn A trị giá 900.000 đồng, khách gặp influencer một lần rồi tìm kiếm hai lần. Đơn B trị giá 300.000 đồng, khách chỉ mở e-mail. Bạn chia doanh thu cho từng kênh theo last click và theo linear, mỗi touchpoint tính một lần.

> [!ANSWER]
>
> Theo last click, search được 900.000, e-mail được 300.000 và influencer được 0.
>
> Theo linear, đơn A chia đều 300.000 cho mỗi touchpoint. Influencer được 300.000, search có hai lần nên được 600.000, còn e-mail được 300.000 từ đơn B.
>
> Cả hai cách đều cộng lại bằng 1.200.000, đúng với doanh thu thật.

## Tóm lại

Attribution là quy tắc chia đơn hàng, và nó không chứng minh kênh nào tạo ra đơn. Khi báo cáo, bạn ghi rõ mô hình cùng lookback window, rồi kiểm tra tổng có khớp doanh thu thật không. Muốn biết chiến dịch tạo thêm được gì, hãy so với một nhóm holdout chọn ngẫu nhiên.
