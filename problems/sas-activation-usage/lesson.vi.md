# Activation và mức độ sử dụng

Tháng 6 có 1.000 người đăng ký Nodara. Bốn tuần sau, chỉ còn khoảng 120 người vẫn dùng. Đội marketing đề nghị tăng ngân sách quảng cáo để kéo thêm người vào. Trước khi đồng ý, bạn nên tìm hiểu 880 người kia đã dừng lại ở đâu.

Bài này nói về những ngày đầu của người dùng và thói quen sử dụng về sau: thế nào là activation, mất bao lâu để người dùng thấy được giá trị, họ quay lại có thường xuyên không, và một tính năng được đón nhận đến mức nào.

## Activation là gì?

**Activation** là lúc người dùng mới lần đầu nhận được giá trị thật từ sản phẩm. Mỗi sản phẩm có một hành động riêng. Với ứng dụng nhắn tin, đó có thể là gửi được vài tin nhắn. Với Nodara, một ứng dụng quản lý dự án, đăng ký xong mà chưa có dự án nào thì chưa có giá trị gì.

Để chọn hành động phù hợp, bạn so sánh những người đã làm và chưa làm nó trong tuần đầu:

| Hành động trong 7 ngày đầu | Tỷ lệ người làm | Còn dùng sau 4 tuần, nếu đã làm | Còn dùng sau 4 tuần, nếu chưa làm |
|---|---|---|---|
| Mở trang cài đặt | 40% | 12% | 12% |
| Tạo dự án | 62% | 17% | 4% |
| Mời đồng đội | 28% | 34% | 3% |

Mở trang cài đặt không nói lên điều gì, hai nhóm giống hệt nhau. Mời đồng đội thì tạo ra khác biệt lớn nhất. Vì vậy Nodara định nghĩa: một người dùng đạt activation khi đã tạo dự án và mời ít nhất một đồng đội trong vòng 7 ngày.

> [!WARNING] Khác biệt này chưa chứng minh nguyên nhân
>
> Có thể người mời đồng đội vốn đã nghiêm túc với sản phẩm từ đầu. Muốn biết lời mời có thật sự giữ chân người dùng hay không, bạn cần một A/B test, ví dụ cho một nửa người mới thấy màn hình mời đồng đội ngay sau khi tạo dự án.

## Tính activation rate cho đúng

```formula
Activation rate = số người đạt activation trong 7 ngày ÷ số người đăng ký đã đủ 7 ngày
```

Chữ "đã đủ 7 ngày" hay bị bỏ quên nhất. Người đăng ký hôm qua còn sáu ngày nữa để hoàn thành. Nếu đưa họ vào mẫu số, tuần mới nhất lúc nào cũng trông như đang sụt giảm, và tuần sau con số lại tự đẹp lên.

Đặt giới hạn 7 ngày cũng quan trọng không kém. Nếu cho phép tính cả hành động sau ba tháng, nhóm đăng ký từ lâu sẽ có nhiều thời gian hơn nhóm mới và luôn thắng.

![Người dùng mới dừng lại ở bước nào](/lessons/sas-activation-usage/onboarding.vi.svg)

Khi xem từng bước, hãy so với bước liền trước. Trong hình, 62% số người đăng ký tạo dự án, nhưng chỉ 45% trong số đó mời đồng đội. Bước mời đồng đội là nơi nên bắt đầu.

Cạnh tỷ lệ, bạn báo cáo thêm **time to value**, tức thời gian từ lúc đăng ký đến lần đầu nhận được giá trị. Hãy dùng trung vị, vì vài người quay lại sau ba tuần sẽ kéo trung bình lên rất cao. Và nhớ ghi kèm tỷ lệ người không bao giờ tới được bước đó. Trung vị 3 giờ nghe rất nhanh, nhưng nếu chỉ một phần tư số người đi tới bước này thì phần quan trọng của câu chuyện nằm ở ba phần tư còn lại.

## DAU, MAU và stickiness

**DAU** và **MAU** là số người dùng khác nhau có hoạt động trong một ngày và trong một tháng.

```formula
Stickiness = DAU trung bình ÷ MAU
```

Trong tháng 6, Nodara có 1.200 MAU và trung bình 300 DAU. Stickiness là 25%. Nói dễ hiểu hơn, một người dùng điển hình mở ứng dụng 0,25 × 30, tức khoảng bảy đến tám ngày trong tháng.

![Stickiness hợp lý tùy theo công việc của người dùng](/lessons/sas-activation-usage/frequency.vi.svg)

Mức nào là tốt còn tùy sản phẩm. Người chỉ dùng ứng dụng trong ngày làm việc đạt tối đa 22 / 30 = 73%. Một phần mềm tính lương mỗi tháng dùng một lần thì 3% đã là bình thường. Bạn nên so sản phẩm với chính nó theo thời gian, hoặc so các nhóm khách với nhau, thay vì so với một con số đọc được trên mạng.

Khi tính, có ba chỗ dễ sai:

| Sai lầm | Hậu quả |
|---|---|
| Đếm dòng thay vì đếm người dùng khác nhau | Một người chăm chỉ trông như mười người |
| Cộng DAU của 30 ngày rồi gọi là MAU | Người dùng hằng ngày bị đếm 30 lần |
| Chỉ lấy trung bình những ngày có dữ liệu | Cuối tuần vắng khách biến mất và DAU trông cao hơn |

Bạn cũng cần định nghĩa thế nào là "hoạt động". Nếu chỉ cần ứng dụng tự mở lại trong trình duyệt là được tính, con số sẽ rất đẹp nhưng vô nghĩa. Với Nodara, một ngày hoạt động là ngày người dùng tạo, sửa hoặc bình luận một công việc.

## Tính năng này có ai dùng không?

```formula
Adoption rate = số tài khoản đã dùng tính năng ÷ số tài khoản được phép dùng
```

Tính năng Automation có 42 tài khoản sử dụng trên tổng số 600, tức 7%, và có người đề nghị bỏ nó. Nhưng Automation chỉ có trong gói Business, mà gói này mới có 60 tài khoản. Tỷ lệ đúng là 42 / 60 = 70%, thuộc hàng cao nhất của sản phẩm.

Dùng thử một lần cũng khác với dùng thường xuyên. Hãy đếm thêm số tài khoản dùng tính năng ít nhất ba ngày trong tháng. Nhiều tính năng mới có tỷ lệ dùng thử cao nhờ thông báo trong ứng dụng, rồi sau đó không ai quay lại.

> [!TRY]
>
> Trong tháng có 500 người đăng ký, 100 người trong số đó đăng ký chưa đủ 7 ngày. Tổng cộng 150 người đã đạt activation, trong đó 10 người thuộc nhóm mới này. Activation rate là bao nhiêu?

> [!ANSWER]
>
> Chỉ xét 400 người đã đủ 7 ngày. Trong đó có 150 − 10 = 140 người đạt activation, vậy tỷ lệ là 140 / 400 = 35%.
>
> Nếu lấy 150 / 500, bạn được 30% và có thể báo động nhầm. Mười người đạt activation sớm sẽ được tính vào tuần sau, cùng với cả nhóm của họ.

## Tóm lại

Activation gắn với một hành động cho thấy người dùng đã nhận được giá trị, trong một khoảng thời gian cố định, và chỉ tính trên những người đã có đủ thời gian. Với DAU và MAU, hãy đếm người dùng khác nhau và chia cho đủ số ngày trong tháng. Với một tính năng, mẫu số là những tài khoản được phép dùng nó.
