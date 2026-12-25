# Sản xuất và OEE

Chuyền số 3 của Kova Works chạy cả ngày. Đèn xanh, công nhân bận rộn, 342 khung xe đạp đạt chuẩn ra khỏi chuyền. Quản đốc hài lòng cho đến khi có người hỏi đáng lẽ làm được bao nhiêu. Câu trả lời là 450.

Phần chênh lệch 108 khung đã mất ở đâu đó trong ca. Bài này giới thiệu OEE, chỉ số giúp bạn tìm ra chỗ mất ấy, và hướng dẫn cách tính cho một ca cũng như cho cả tuần.

## OEE gồm những gì?

**OEE** (overall equipment effectiveness, hiệu suất thiết bị tổng thể) so số sản phẩm đạt mà máy làm ra với số lượng tối đa có thể làm trong thời gian kế hoạch. Chỉ số này gồm ba thành phần:

![Tổn thất OEE theo số sản phẩm](/lessons/mfg-production-oee/losses.vi.svg)

| Thành phần | Câu hỏi | Công thức |
|---|---|---|
| Availability | Máy có chạy không? | thời gian chạy / thời gian kế hoạch |
| Performance | Máy có chạy đúng tốc độ không? | cycle time lý tưởng × tổng sản phẩm / thời gian chạy |
| Quality | Sản phẩm có đạt ngay lần đầu không? | sản phẩm đạt / tổng sản phẩm |

```formula
OEE = availability × performance × quality
```

Hãy tính cho chuyền số 3. Ca dài 480 phút, nghỉ theo kế hoạch 30 phút, nên thời gian kế hoạch là 450 phút. Máy hỏng 45 phút, còn chạy được 405 phút. Mỗi khung lý tưởng mất 1 phút. Cuối ca có 360 khung, trong đó 342 khung đạt.

Availability bằng 405 / 450 = 90,0%. Performance bằng 1 × 360 / 405 = 88,9%. Quality bằng 342 / 360 = 95,0%. Nhân lại, OEE bằng 0,900 × 0,889 × 0,950 = 76,0%.

Bạn có thể kiểm tra bằng một cách tính ngắn hơn: lấy số sản phẩm đạt nhân với thời gian lý tưởng rồi chia cho thời gian kế hoạch, tức 342 × 1 / 450 = 76,0%. Nếu hai cách cho kết quả khác nhau, có một loại thời gian nào đó đang được định nghĩa không thống nhất.

## Thời gian bị mất ở đâu?

| Tổn thất | Thuộc thành phần | Ví dụ thường gặp |
|---|---|---|
| Hỏng máy | Availability | Gãy dụng cụ, thiếu nguyên liệu |
| Đổi mã hàng (changeover) | Availability | Chuyển từ size M sang size L |
| Dừng ngắn | Performance | Cảm biến kẹt 40 giây |
| Chạy chậm | Performance | Dụng cụ mòn, cài đặt dè dặt |
| Hàng lỗi | Quality | Mối hàn hỏng, trầy xước |
| Phế phẩm lúc khởi động | Quality | Vài sản phẩm đầu sau khi đổi mã |

Đổi ra số khung xe thì dễ hình dung hơn. Trong 450 khung có thể làm, chuyền 3 mất 45 khung vì máy hỏng, 45 khung vì chạy chậm và 18 khung vì lỗi. Ở xưởng, ai cũng nói về 18 khung lỗi vì chúng nằm ngay trong thùng phế phẩm. Còn 45 khung mất do chạy chậm thì không ai nhìn thấy, dù thiệt hại ngang với lần hỏng máy.

## Thời gian kế hoạch tính thế nào?

Giờ ăn trưa và những ca không có đơn hàng thì không tính vào thời gian kế hoạch. Thời gian đổi mã hàng thì phải tính, và nó làm giảm availability. Nếu loại phần này ra, OEE sẽ đẹp hơn nhưng bạn cũng giấu đi một trong những cơ hội cải tiến lớn nhất.

Khi thấy performance vượt 100%, bạn hãy kiểm tra dữ liệu. Thường là thời gian lý tưởng trong hệ thống đang sai, hoặc có sản phẩm bị đếm hai lần.

Cũng nên nhớ rằng OEE không cho biết sản phẩm làm ra có bán được không. Một máy đạt OEE 90% mà sản xuất thứ không ai đặt thì chỉ làm đầy kho.

## Tính OEE cho nhiều ca

Khi các ca dài ngắn khác nhau, bạn không thể lấy trung bình OEE của từng ca. Hãy cộng các thành phần lại rồi mới chia:

```sql
SELECT line,
       SUM(good_units * ideal_cycle_min) * 100.0 / SUM(planned_min) AS oee_pct
FROM shifts
GROUP BY line;
```

Ví dụ với hai ca:

| Ca | Kế hoạch | Sản phẩm đạt (lý tưởng 1 phút) | OEE |
|---|---|---|---|
| Thứ Hai | 450 | 360 | 80% |
| Thứ Bảy | 150 | 60 | 40% |

Trung bình của hai tỷ lệ là 60%. Tính đúng thì OEE bằng (360 + 60) / (450 + 150) = 70%, vì ca thứ Bảy ngắn hơn nhiều nên ảnh hưởng ít hơn.

> [!TRY]
>
> Thời gian kế hoạch 400 phút, máy chạy 380 phút. Mỗi sản phẩm lý tưởng mất 0,5 phút. Ca này làm 570 sản phẩm, đạt 560. Bạn tính ba thành phần và OEE, rồi cho biết nên cải tiến chỗ nào trước.

> [!ANSWER]
>
> Availability = 380 / 400 = 95,0%. Performance = 0,5 × 570 / 380 = 75,0%. Quality = 560 / 570 = 98,2%. OEE = 0,5 × 560 / 400 = 70,0%.
>
> Nên cải tiến tốc độ trước. Trong 380 phút, máy có thể làm 760 sản phẩm nhưng chỉ làm được 570, tức mất 190 sản phẩm ngay cả khi đang chạy. Bạn nên tìm những lần dừng ngắn và những cài đặt quá chậm trước khi nghĩ tới việc mua thêm máy.

## Tóm lại

OEE bằng availability nhân performance nhân quality, và bạn luôn có thể kiểm tra lại bằng cách tính ngắn. Tổn thất do chạy chậm khó nhìn thấy nên phải tính mới biết. Khi gộp nhiều ca, bạn cộng trước rồi chia sau.
