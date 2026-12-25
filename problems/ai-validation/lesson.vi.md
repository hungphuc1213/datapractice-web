# Validation và evaluation

Báo cáo tháng do AI soạn có năm kênh bán, trình bày sạch đẹp, tổng số có vẻ hợp lý. Mười phút trước giờ họp, có người hỏi: "Kênh Kiosk đâu rồi?" Trước đó không ai phát hiện, vì khi kiểm tra báo cáo, chúng ta thường chỉ nhìn những gì đang có trên trang.

Bài này giúp bạn kiểm tra một cách có hệ thống hơn. Bạn sẽ học bốn lớp kiểm chứng, cách đối chiếu với nguồn để tìm ra cả phần bị thiếu, và cách đo chất lượng của prompt bằng golden set, precision và recall.

## Bốn lớp kiểm chứng

| Lớp | Câu hỏi | Ví dụ |
|---|---|---|
| Cấu trúc | Đủ dòng, đúng grain, đúng kiểu? | Số dòng = số cửa hàng |
| Đối chiếu | Khớp với một nguồn độc lập? | Lệch sổ cái dưới 1% |
| Hợp lý | Con số có nghĩa không? | Tỷ lệ nằm trong khoảng 0 đến 100% |
| Nghiệp vụ | Định nghĩa đúng chưa? | Đã loại đơn hủy giống Finance |

Thử áp dụng cho một báo cáo doanh thu theo cửa hàng gồm 48 dòng, tổng 9,6 tỷ. Ở lớp cấu trúc, bạn nhớ ra công ty có 50 cửa hàng, vậy là thiếu hai. Ở lớp đối chiếu, Finance ghi 9,9 tỷ, tức là lệch khoảng 3%. Hai lớp còn lại đều ổn: cửa hàng nào cũng nằm trong khoảng 50 đến 400 triệu, và cả hai bên đều đã trừ hoàn tiền. Ghép lại, bạn đoán được ngay hai cửa hàng đã bị rơi mất ở một phép join nào đó.

Có hai việc nhiều người làm mà không giúp ích gì. Chạy lại đúng query cũ chỉ cho ra đúng lỗi cũ. Hỏi trợ lý "bạn chắc chưa?" thì chỉ nhận thêm một đoạn văn nghe hợp lý. Kiểm chứng thật sự cần một cách tính thứ hai, độc lập với cách đầu.

## Đối chiếu từ cả hai phía

Nếu bạn `LEFT JOIN` từ báo cáo sang nguồn, bạn chỉ thấy những kênh báo cáo đã có. Kênh Kiosk sẽ không bao giờ xuất hiện. `FULL JOIN` thì nhìn được từ cả hai phía:

![Đối chiếu một phía và hai phía](/lessons/ai-validation/reconcile.vi.svg)

```sql
SELECT COALESCE(s.channel, r.channel) AS channel,
       CASE WHEN r.channel IS NULL THEN 'missing in report'
            WHEN s.channel IS NULL THEN 'not in source'
            WHEN ABS(r.revenue - s.revenue) <= 0.01 * s.revenue THEN 'match'
            ELSE 'mismatch' END AS status
FROM source s
FULL JOIN report r ON r.channel = s.channel;
```

Bạn cũng nên chốt trước mức chênh lệch chấp nhận được, chẳng hạn tối đa 1%. Nếu đợi thấy kết quả rồi mới chọn ngưỡng, rất dễ tự thuyết phục mình rằng mức lệch nào cũng ổn.

## Golden set

**Golden set** là một tập câu hỏi đã có đáp án do người kiểm chứng. Mỗi lần đổi prompt hoặc đổi mô hình, bạn chạy lại trên cùng tập này để so sánh công bằng.

| id | đầu vào | đáp án đã kiểm chứng | loại |
|---|---|---|---|
| 1 | "Giao trễ 3 ngày" | Delivery | thường gặp |
| 2 | "Vừa trễ vừa vỡ, cho hoàn tiền" | Needs review | khó |
| 3 | "" | Needs review | hiếm |

Tập này nên có cả ca thường gặp, ca khó và ca hiếm, vì nếu chỉ toàn ca dễ thì phiên bản nào cũng được 100%. Bạn bắt đầu với khoảng 50 ca, sau đó mỗi khi gặp lỗi trong thực tế thì bổ sung thêm. Và đừng lấy ca trong golden set làm ví dụ trong prompt, vì như vậy chẳng khác nào cho học sinh xem trước đề thi.

## Precision và recall

Một mô hình đánh dấu 50 ticket là gian lận, trong đó 40 ticket đúng là gian lận. Thực tế có 100 vụ. Vậy mô hình này tốt hay dở? Còn tùy bạn hỏi câu nào.

![Precision và recall](/lessons/ai-validation/precision-recall.vi.svg)

```formula
Precision = số cảnh báo đúng ÷ tổng cảnh báo = 40 ÷ 50 = 80%
Recall = số cảnh báo đúng ÷ tổng vụ thật = 40 ÷ 100 = 40%
```

**Precision** cho biết khi mô hình báo động thì đáng tin đến đâu. **Recall** cho biết trong số các vụ thật, mô hình tìm ra được bao nhiêu. Mô hình trên khá đáng tin mỗi khi lên tiếng, nhưng bỏ sót tới 60 vụ.

Bạn có thể hình dung một tấm lưới đánh cá. Lưới mắt nhỏ bắt được gần hết cá nhưng kéo theo nhiều rác, giống như recall cao và precision thấp. Lưới mắt to thì ngược lại, ít rác nhưng lọt nhiều cá. Chọn loại nào phụ thuộc vào sai sót nào gây thiệt hại hơn:

| Sai ở đâu thì đau nhất | Ưu tiên nhìn vào |
|---|---|
| Báo động nhầm: khóa oan tài khoản của khách | Precision |
| Bỏ sót: để lọt một vụ gian lận | Recall |

Khi chỉ được dùng một con số để so sánh, người ta hay dùng F1. Con số này chỉ cao khi cả precision và recall cùng cao:

```formula
F1 = 2 × precision × recall ÷ (precision + recall) = 2 × 0,8 × 0,4 ÷ 1,2 = 53%
```

## Vì sao accuracy dễ gây hiểu lầm

Trong 1.000 đơn có 10 đơn gian lận. Một mô hình lúc nào cũng trả lời "không gian lận" sẽ đúng 990 lần, tức là accuracy 99%, dù nó chẳng tìm ra vụ nào cả.

Vì vậy bạn nên xem kết quả của từng nhãn. Bảng nhầm lẫn dưới đây đọc theo hàng ngang:

| | Đoán là Delivery | Đoán là Refund |
|---|---|---|
| Thật là Delivery | 45 | 5 |
| Thật là Refund | 20 | 30 |

Trong 50 ca Refund thật, có 20 ca bị gán thành Delivery. Nhìn vào ô này, bạn biết ngay cần sửa định nghĩa nào trong prompt. Cũng đừng quên những nhãn mà mô hình chưa từng dự đoán, vì chúng không xuất hiện trong bảng nếu bạn chỉ thống kê từ kết quả của mô hình.

## Checklist trước khi công bố

1. Số dòng và grain đúng như mong đợi.
2. Tổng khớp với nguồn độc lập, trong ngưỡng đã chốt.
3. Không thiếu nhóm nào, kể cả nhóm bằng 0.
4. Đã thử NULL, dòng trùng và ngày cuối kỳ.
5. Báo cáo có ghi định nghĩa chỉ số.
6. Có tên người đã kiểm chứng.

AI cũng giúp được ở bước này nếu bạn yêu cầu nó tìm lỗi, đừng yêu cầu nó xác nhận:

```prompt
Đây là query, định nghĩa bảng và 20 dòng đầu của kết quả.
Hãy viết 5 query kiểm thử để cố chứng minh kết quả này sai: thiếu nhóm, trùng lặp, biên ngày, NULL, tổng so với nguồn.
Với mỗi phép thử: kết quả tôi phải thấy nếu mọi thứ đều ổn.
```

> [!TRY]
>
> Mô hình đọc 200 bình luận và gán nhãn Refund cho 30 bình luận, trong đó 24 cái đúng. Thực tế có 40 bình luận nói về hoàn tiền. Bạn tính precision và recall. Biết rằng khách không được trả lời sẽ rất bực, bạn cải thiện con số nào trước?

> [!ANSWER]
>
> Precision = 24 / 30 = 80%. Recall = 24 / 40 = 60%.
>
> Mỗi yêu cầu hoàn tiền bị bỏ sót là thêm một khách bực mình, nên ưu tiên recall. Hiện còn 16 yêu cầu chưa được tìm ra. Bạn hãy đọc cả 16 bình luận đó, nhiều khả năng sẽ thấy một hai điểm chung để bổ sung vào prompt.

## Tóm lại

Khi kiểm tra, hãy tìm cả những gì đang thiếu, và luôn dùng một cách tính thứ hai độc lập. Precision cho biết cảnh báo có đáng tin không, recall cho biết đã tìm hết chưa. Mỗi lần đổi prompt hay đổi mô hình, bạn chạy lại golden set trước khi đưa vào sử dụng.
