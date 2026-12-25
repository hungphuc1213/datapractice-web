# Hoàn trả và chất lượng seller

Tháng nào dashboard cũng báo cùng một tin vui là tỷ lệ hoàn trả vừa giảm. Và cứ bốn tuần sau, con số ấy lại bị điều chỉnh tăng. Thật ra chẳng có gì tốt lên cả, chỉ là những khách mua gần đây chưa kịp trả hàng.

Trong bài này, bạn học cách chọn đúng những đơn đã đủ thời gian để đánh giá, chia cho đúng mẫu số, tính chi phí của một đơn bị trả, và xây một bảng điểm công bằng cho người bán.

## Chỉ đánh giá đơn đã đủ thời gian

Nếu khách có 30 ngày để trả hàng, một đơn giao hôm qua chưa nói lên điều gì. Đơn chỉ đánh giá được khi trọn thời hạn trả hàng đã trôi qua, lúc đó gọi là **đã chín** (mature).

![Tháng mới nhất chưa chín](/lessons/ecm-returns-sellers/maturity.vi.svg)

Ví dụ báo cáo được lập ngày 30/6:

| Ngày giao | Hết hạn trả | Tại ngày 30/6 |
|---|---|---|
| 28/5 | 27/6 | Đã chín, đưa vào |
| 5/6 | 5/7 | Chưa chín, chờ thêm |

Như vậy, tại ngày 30/6 bạn chỉ đánh giá được những đơn giao đến hết ngày 31/5. Khi vẽ biểu đồ, bạn nhóm theo tháng giao hàng, rồi ẩn các tháng chưa chín hoặc vẽ bằng nét đứt để người đọc không hiểu nhầm. Cách làm này cũng dùng được cho retention, hoàn tiền và nợ xấu.

## Chọn đúng mẫu số

| Câu hỏi | Tử số | Mẫu số |
|---|---|---|
| Bao nhiêu đơn bị trả? | đơn có hoàn trả | đơn đã giao |
| Bao nhiêu sản phẩm bị trả? | số lượng trả | số lượng đã giao |
| Bao nhiêu tiền phải hoàn? | số tiền hoàn | net revenue |

Đơn bị hủy và đơn chưa giao thì không thể bị trả, nên không được nằm trong mẫu số. Giả sử có 1.000 đơn được đặt, 100 đơn hủy, 50 đơn không giao được, và 102 đơn bị trả lại. Nếu chia cho 1.000, tỷ lệ là 10,2%. Chia đúng cho 850 đơn đã giao, tỷ lệ là 12,0%.

## Lý do trả hàng cho biết ai cần xử lý

Mỗi lý do trả hàng thường dẫn tới một team khác nhau. Khách trả vì sai size thì cần xem lại bảng size và trang sản phẩm. Hàng không giống mô tả thì kiểm tra ảnh, nội dung và người bán. Hàng hư hỏng thì hỏi khâu đóng gói và đơn vị vận chuyển. Còn khách đổi ý thì khá bình thường, nhất là sau những đợt khuyến mãi mua theo cảm xúc.

Bạn cũng nên nhìn vào chi phí, vì mỗi đơn trả tốn kém hơn nhiều người nghĩ. Lấy một chiếc váy giá 400.000 đồng. Phí giao đi 30.000, phí gửi về 30.000, kiểm tra và đóng gói lại 10.000. Muốn bán lại phải giảm 25%, tức mất thêm 100.000. Tổng cộng shop tốn 170.000 đồng cho một đơn không mang về đồng nào.

## Bảng điểm cho người bán

Một scorecard tốt có ít tiêu chí và giới hạn rõ ràng. Ba tiêu chí thường dùng là:

1. Tỷ lệ gửi trễ: số đơn gửi trễ chia cho số đơn đã gửi.
2. Tỷ lệ hủy: số đơn do người bán tự hủy chia cho mọi đơn.
3. Điểm đánh giá, kèm số lượt đánh giá tối thiểu.

Để công bằng, bạn cần đặt thêm số đơn tối thiểu. Xem hai người bán sau, với giới hạn gửi trễ là 5% và tối thiểu 50 đơn:

| Người bán | Số đơn | Giao trễ | Tỷ lệ |
|---|---|---|---|
| Tiny Tea | 12 | 1 | 8,3% |
| Big Shoes | 2.000 | 120 | 6,0% |

Nhìn tỷ lệ thì Tiny Tea tệ hơn, nhưng họ mới có 12 đơn và chỉ trễ một lần, có thể do một ngày không may. Big Shoes có 120 khách phải chờ, nên đây mới là người cần nhận cảnh báo. Tiny Tea được theo dõi thêm cho đến khi đủ đơn.

Khi viết quy tắc, bạn nói rõ trường hợp đúng bằng giới hạn. "Trên 5%" và "từ 5% trở lên" sẽ phạt những người bán khác nhau.

> [!TRY]
>
> Báo cáo viết: "Tỷ lệ trả hàng tháng 6 là 4,9%, giảm từ 12,4% của tháng 5. Tính ngày 1/7, bằng số đơn trả trong tháng 6 chia cho số đơn tháng 6." Thời hạn trả hàng là 30 ngày. Cách tính này có hai lỗi, bạn tìm thử nhé.

> [!ANSWER]
>
> Lỗi đầu tiên là dữ liệu chưa chín. Vào ngày 1/7, gần như chưa đơn nào của tháng 6 qua đủ 30 ngày.
>
> Lỗi thứ hai là tử số và mẫu số nói về hai tập đơn khác nhau. Những đơn được trả trong tháng 6 phần lớn là hàng giao từ tháng 5. Bạn cần nhóm theo tháng giao rồi chia cho số đơn đã giao. Con số tháng 6 có thể công bố từ ngày 31/7.

## Tóm lại

Kỳ gần nhất gần như luôn chưa đủ thời gian để đánh giá. Tử số và mẫu số phải cùng nói về một tập đơn hàng. Với những điểm số có thể khiến người bán bị khóa tài khoản, hãy đặt số đơn tối thiểu và viết quy tắc thành văn bản.
