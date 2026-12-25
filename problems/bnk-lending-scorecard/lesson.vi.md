# Quyết định cho vay và scorecard

Nếu duyệt tất cả hồ sơ, nợ xấu sẽ nhấn chìm ngân hàng. Nếu từ chối tất cả thì ngân hàng chẳng còn gì để làm. Công việc của người phân tích cho vay là tìm điểm hợp lý ở giữa, và giải thích được vì sao lại chọn điểm đó.

Bạn sẽ học cách đọc phễu hồ sơ vay, kiểm tra xem điểm tín dụng có xếp đúng thứ tự rủi ro không, tính tổn thất dự kiến để đưa vào lãi suất, và kiểm tra quyết định cho vay có công bằng không.

## Phễu hồ sơ vay

Một hồ sơ đi qua các bước: nộp hồ sơ, đủ giấy tờ, được duyệt, ký hợp đồng rồi giải ngân. Hai tỷ lệ được theo dõi nhiều nhất là **approval rate** (số được duyệt trên số đã có quyết định) và **take-up rate** (số giải ngân trên số được duyệt).

Giả sử có 1.000 hồ sơ, 800 đã có quyết định, 480 được duyệt và 360 giải ngân. Approval rate bằng 480 / 800 = 60%. Bạn không chia cho 1.000, vì 200 hồ sơ còn lại đang chờ chứ chưa bị từ chối. Take-up rate bằng 360 / 480 = 75%, nghĩa là cứ bốn khách được duyệt thì có một người đi nơi khác. Khi đó nên xem lại lãi suất và thời gian trả lời.

Khi approval rate tăng, có thể khách tốt lên, cũng có thể ngân hàng vừa nới điều kiện. Muốn biết, bạn tách tỷ lệ này theo nhóm điểm tín dụng.

## Điểm tín dụng có đáng tin không?

Điểm tín dụng xếp khách theo mức độ rủi ro. Cách kiểm tra đầu tiên rất đơn giản: nhóm điểm càng cao thì tỷ lệ nợ xấu (**bad rate**) phải càng thấp.

| Nhóm điểm | Bad rate | |
|---|---|---|
| 700+ | 1,0% | tốt |
| 650-699 | 2,1% | tốt |
| 600-649 | 6,8% | |
| 550-599 | 6,5% | thứ tự bị đảo |

Ở bảng trên, nhóm 550-599 có bad rate thấp hơn nhóm 600-649, tức là thứ tự đang bị đảo và cần tìm hiểu thêm.

Để bad rate phản ánh đúng, bạn định nghĩa "xấu" thật cụ thể, chẳng hạn quá hạn từ 90 ngày trong vòng 12 tháng, và chỉ tính những khoản vay đã đủ 12 tháng. Giả sử một nhóm điểm có 1.000 khoản vay, trong đó 600 khoản đủ 12 tháng và 30 khoản đã thành xấu. 400 khoản còn lại mới giải ngân, có 2 khoản xấu. Tính tất cả thì bad rate là 3,2%, còn tính riêng khoản đủ tuổi là 5,0%. Con số đầu làm nhóm này trông an toàn hơn thực tế khá nhiều.

Có một điều bạn không bao giờ biết chắc, đó là những hồ sơ bị từ chối sẽ trả nợ ra sao nếu được vay. Việc ước lượng phần này gọi là **reject inference**. Vì chỉ là ước lượng, khi muốn hạ điểm tối thiểu, ngân hàng nên thử với một nhóm nhỏ trước.

## Tổn thất dự kiến

![PD × LGD × EAD](/lessons/bnk-lending-scorecard/el-parts.vi.svg)

```formula
EL = PD × LGD × EAD
```

**PD** là xác suất khách ngừng trả nợ. **EAD** là số tiền khách còn nợ vào thời điểm đó, thường cao hơn hiện tại vì người gặp khó hay rút nốt hạn mức. **LGD** là tỷ lệ mất đi sau khi đã bán tài sản bảo đảm.

Khi tính LGD, bạn phải giảm bớt giá trị tài sản vì bán gấp luôn thu về ít hơn. Ví dụ khách còn nợ 200 triệu, thế chấp một chiếc xe trị giá 150 triệu. Bán gấp mất 30% giá trị nên ngân hàng thu về 105 triệu. Tổn thất là 95 triệu, LGD bằng 95 / 200 = 47,5%. Nếu tài sản thế chấp là căn nhà 400 triệu, số thu hồi lớn hơn khoản nợ, khi đó LGD bằng 0 chứ không âm.

Tổn thất dự kiến là chi phí bình thường của việc cho vay, và nó phải nằm sẵn trong lãi suất.

## Kiểm tra tính công bằng

Mô hình cho vay không được dùng những đặc điểm nhạy cảm như giới tính hay tôn giáo. Bạn cũng cần để ý những biến ngầm thay thế cho chúng, ví dụ mã bưu chính có thể đại diện cho cả một nhóm dân cư.

Một phép kiểm tra thường dùng là so approval rate giữa các nhóm. Nếu nhóm X được duyệt 60% và nhóm Y được duyệt 42%, tỷ số là 42 / 60 = 0,70. Nhiều team bắt đầu điều tra khi tỷ số này xuống dưới 0,80. Bước tiếp theo là so hai nhóm trong cùng một khoảng điểm. Nếu khách cùng điểm mà tỷ lệ duyệt vẫn khác nhau, quyết định đang bị ảnh hưởng bởi điều gì đó ngoài rủi ro.

Ngân hàng cũng nên lưu lý do của mọi lần từ chối, và để con người xem lại những trường hợp khách khiếu nại.

> [!TRY]
>
> Một khoản vay có PD 2%, LGD 40%, EAD 50 triệu đồng. Bạn tính tổn thất dự kiến theo số tiền và theo tỷ lệ. Biết chi phí vốn là 4% và chi phí phục vụ là 2,5%, lãi suất thấp nhất để đủ bù là bao nhiêu?

> [!ANSWER]
>
> Tổn thất dự kiến = 2% × 40% × 50.000.000 = 400.000 đồng, bằng 0,8% khoản vay.
>
> Lãi suất thấp nhất = 4 + 2,5 + 0,8 = 7,3%, chưa tính lợi nhuận.

## Tóm lại

Một scorecard tốt phải xếp đúng thứ tự rủi ro. Khi tính bad rate, bạn chỉ dùng những khoản vay đã đủ thời gian và theo một định nghĩa viết sẵn. Tổn thất dự kiến được tính vào lãi suất, còn những tổn thất vượt dự kiến thì cần vốn dự phòng.
