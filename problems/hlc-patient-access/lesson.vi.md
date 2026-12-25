# Lịch hẹn và thời gian chờ

Sáng nay phòng khám Da liễu của Bệnh viện Lam Giang có 9 bệnh nhân không đến khám. Bác sĩ ngồi chờ, còn một người bệnh mới gọi điện được trả lời rằng ba tuần nữa mới có lịch. Phòng khám vừa thừa chỗ vừa thiếu chỗ trong cùng một ngày.

Bài này giúp bạn đo tỷ lệ vắng hẹn, tính số lịch có thể nhận thêm, báo cáo thời gian chờ sao cho người đọc hiểu được trải nghiệm thật của bệnh nhân, và tìm ra vì sao hàng đợi dài ra dù tính cả ngày thì đủ bác sĩ.

## Tỷ lệ vắng hẹn

**No-show** là bệnh nhân có hẹn nhưng không đến và cũng không báo trước.

```formula
No-show rate = số lượt vắng ÷ (số lịch đã đặt − số lịch hủy đúng hạn)
```

Phòng khám có 45 lịch, 5 người gọi hủy trước, 40 người được chờ đón và 9 người không đến. No-show rate là 9 / 40 = 22,5%. Lịch hủy đúng hạn không nằm trong mẫu số, vì khung giờ đó đã có thể dành cho người khác. Nếu vẫn chia cho 45, bạn được 20% và con số trông đẹp hơn thực tế.

![Đặt hẹn càng sớm thì càng dễ vắng](/lessons/hlc-patient-access/leadtime.vi.svg)

Khi chia theo thời gian đặt trước, nguyên nhân hiện ra khá rõ. Lịch đặt trong ngày hoặc hôm trước chỉ vắng 6%, lịch đặt trước hơn hai tuần vắng 29%. Người bệnh quên, đã khỏi, hoặc đã khám ở nơi khác.

Có ba cách thường giúp ích: nhắn tin nhắc hẹn trước một hai ngày, cho phép hủy bằng một lần bấm trong tin nhắn, và giữ lại một phần khung giờ cho lịch đặt gấp. Cách thứ hai làm số lịch hủy tăng lên, và đó là điều tốt, vì khung giờ được trả lại kịp lúc.

## Nhận thêm bao nhiêu lịch?

Nếu đã nhắc hẹn mà vẫn có người vắng, phòng khám có thể nhận nhiều lịch hơn số khung giờ.

```formula
Số lịch nhận = số khung giờ ÷ (1 − no-show rate), làm tròn xuống
```

Với 40 khung giờ và tỷ lệ vắng 22,5%, bạn nhận 40 / 0,775 = 51,6, làm tròn xuống 51 lịch. Trung bình sẽ có 51 × 0,775 = 39,5 người đến.

Nhiều người chỉ cộng thêm 9 lịch cho 9 người vắng, thành 49. Cách đó vẫn để trống khung giờ, vì trong nhóm nhận thêm cũng có người không đến.

Con số 39,5 là trung bình. Có ngày 45 người cùng đến và phòng khám phải làm thêm giờ. Vì vậy, khi đề xuất nhận thêm lịch, bạn nên thống nhất trước với bác sĩ về mức quá tải chấp nhận được, và không áp dụng cho những lịch khám có thời gian dài hoặc cho bệnh nhân nặng.

## Báo cáo thời gian chờ

Hãy xem thời gian chờ (phút) của mười bệnh nhân:

5, 8, 10, 12, 15, 18, 20, 25, 60, 127

| Cách đo | Kết quả | Cho biết điều gì |
|---|---|---|
| Trung bình | 30 phút | Tám trong mười người chờ ít hơn mức này |
| Trung vị | 16,5 phút | Trải nghiệm của một bệnh nhân điển hình |
| Phân vị 90 | 67 phút | Mười phần trăm số người còn chờ lâu hơn |

Trung bình không mô tả đúng ai cả. Một báo cáo tốt ghi trung vị cho trải nghiệm điển hình và phân vị 90 cho những người kém may mắn. Phần lớn lời phàn nàn đến từ nhóm thứ hai.

Bạn cũng cần tính cả những người bỏ về trước khi gặp bác sĩ. Họ không có thời gian chờ trong dữ liệu, nên các phép tính lặng lẽ bỏ qua họ. Kết quả là càng nhiều người bỏ về vì chờ quá lâu, thời gian chờ trung bình lại càng đẹp. Hãy báo cáo riêng số người bỏ về, và giữ họ trong mẫu số khi tính tỷ lệ khám đúng hạn.

```sql
SELECT level,
       PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY wait_min) AS median_wait,
       PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY wait_min) AS p90_wait,
       COUNT(*) FILTER (WHERE wait_min <= target_min) * 100.0
         / COUNT(*) AS within_target_pct      -- COUNT(*) gồm cả người bỏ về
FROM waits
GROUP BY level;
```

Ở phòng cấp cứu, bệnh nhân được phân loại theo mức độ khẩn cấp, gọi là **triage**. Mỗi mức có mục tiêu riêng, ví dụ 10 phút cho mức nặng nhất và 90 phút cho mức nhẹ. Đừng gộp các mức lại: trung bình chung sẽ tốt lên chỉ vì hôm đó có nhiều ca nhẹ.

## Vì sao hàng đợi dài ra?

Phòng khám ngoại trú có ba bác sĩ, mỗi người khám bốn bệnh nhân một giờ, tức 12 bệnh nhân mỗi giờ. Từ 8 giờ đến 16 giờ có 90 người đến, trong khi có thể khám 96 người. Tính cả ngày thì đủ, vậy mà 11 giờ hành lang chật kín.

![Số người đến và hàng đợi theo giờ](/lessons/hlc-patient-access/queue.vi.svg)

Ba giờ đầu có 16, 19 rồi 17 người đến, luôn nhiều hơn 12. Mỗi giờ lại dồn thêm vài người sang giờ sau, đến 11 giờ đã có 16 người chờ. Với tốc độ 12 người một giờ, người cuối hàng còn phải chờ khoảng 80 phút. Chiều ít người đến, hàng đợi mới tan dần.

Thời gian rảnh lúc 15 giờ không giúp gì cho người đến lúc 9 giờ. Vì vậy bạn cần xem dữ liệu theo từng giờ. Ở đây, chuyển một phần lịch hẹn sang buổi chiều hoặc thêm một bác sĩ từ 8 đến 11 giờ sẽ hiệu quả hơn nhiều so với việc tuyển người làm cả ngày.

> [!TRY]
>
> Một phòng khám có 60 lịch hẹn, 6 lịch được hủy đúng hạn và 48 bệnh nhân đến khám. Mỗi ngày phòng khám có 50 khung giờ. Bạn tính no-show rate và số lịch nên nhận.

> [!ANSWER]
>
> Có 60 − 6 = 54 bệnh nhân được chờ đón, 6 người không đến. No-show rate là 6 / 54 = 11,1%.
>
> Số lịch nên nhận là 50 / (1 − 0,111) = 56,25, làm tròn xuống 56. Trung bình có khoảng 49,8 người đến, vừa khít 50 khung giờ.

## Tóm lại

Khi tính no-show rate, hãy bỏ lịch hủy đúng hạn ra khỏi mẫu số. Số lịch nhận thêm được tính bằng phép chia và làm tròn xuống. Thời gian chờ cần trung vị, phân vị 90 và số người bỏ về. Khi hàng đợi dài ra, hãy so số người đến với khả năng khám theo từng giờ thay vì theo ngày.
