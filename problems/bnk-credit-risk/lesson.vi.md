# Rủi ro tín dụng và chất lượng khoản vay

Một ngân hàng cho vay ồ ạt vào mùa hè. Đến tháng 9, tỷ lệ nợ xấu giảm và ai cũng hài lòng. Tháng 3 năm sau, nợ xấu bùng lên. Thật ra dấu hiệu đã nằm sẵn trong dữ liệu từ mùa thu, chỉ là chỉ số mà họ theo dõi không cho thấy điều đó.

Bài này giúp bạn phân loại khoản vay theo số ngày quá hạn, hiểu vì sao tỷ lệ nợ xấu có thể đẹp lên trong lúc rủi ro tăng, và dùng hai công cụ cảnh báo sớm là roll rate và vintage.

## Đếm số ngày quá hạn

**DPD** (days past due) là số ngày tính từ kỳ trả nợ lâu nhất chưa thanh toán. Các khoản vay được chia nhóm theo số ngày này, và khoản quá hạn trên 90 ngày thường được gọi là nợ xấu, viết tắt là **NPL**.

![Các nhóm ngày quá hạn](/lessons/bnk-credit-risk/dpd-buckets.vi.svg)

Ngày thứ 90 là trường hợp dễ gây tranh cãi, nên quy tắc cần ghi rõ là lớn hơn 90. Ngoài ra, nhiều ngân hàng phân loại theo khách hàng thay vì theo từng khoản vay.

Ví dụ ông A có một khoản 200 triệu trễ 95 ngày và một khoản 300 triệu vẫn trả đúng hạn. Phân loại theo khoản vay, nợ xấu là 200 triệu. Phân loại theo khách hàng, cả hai khoản đều bị xếp vào nợ xấu, tổng cộng 500 triệu. Cả hai cách đều hợp lệ, nên trước khi làm báo cáo bạn cần hỏi team rủi ro đang theo quy định nào.

## Vì sao tỷ lệ NPL dễ gây hiểu nhầm

```formula
NPL ratio = dư nợ của các khoản xấu / tổng dư nợ
```

Tỷ lệ này tính theo số tiền, không theo số khoản vay. Giả sử nợ xấu là 30 tỷ trên tổng dư nợ 1.000 tỷ, tức 3,0%. Trong quý, ngân hàng cho vay thêm 500 tỷ. Nợ xấu vẫn là 30 tỷ nhưng tổng dư nợ thành 1.500 tỷ, nên tỷ lệ còn 2,0%. Báo cáo trông tốt hơn hẳn, dù chưa có khách nào trả thêm đồng nào.

Cho vay mới chỉ là một lý do. Tỷ lệ cũng giảm khi ngân hàng xóa nợ, vì khoản đã xóa không còn nằm trong tử số. Và những khoản vay mới giải ngân thì chưa đủ thời gian để trở thành nợ xấu.

## Roll rate cho tín hiệu sớm

**Roll rate** là tỷ lệ một nhóm nợ chuyển sang nhóm trễ hơn trong vòng một tháng. Giả sử có 500 tỷ đang trễ từ 1 đến 30 ngày. Trong đó 12% chuyển sang nhóm 31-60 ngày, 40% của phần này sang nhóm 61-90, rồi 60% của phần còn lại vượt quá 90 ngày. Nhân lại, 500 × 12% × 40% × 60% = 14,4 tỷ sẽ thành nợ xấu sau khoảng ba tháng.

Nếu tháng này tỷ lệ đầu tiên tăng từ 12% lên 20%, con số dự kiến sẽ là 24 tỷ. Bạn biết điều này ngay hôm nay, trong khi tỷ lệ NPL phải vài tháng nữa mới thay đổi.

## Phân tích vintage

**Vintage** là nhóm các khoản vay được giải ngân trong cùng một tháng. Tuổi của chúng tính bằng số tháng kể từ khi giải ngân, viết tắt là **MOB** (months on book).

| Vintage | MOB 3 | MOB 6 |
|---|---|---|
| Tháng 1 | 1,2% | 2,4% |
| Tháng 4 | 2,9% | chưa có |

Sau ba tháng, các khoản vay của tháng 4 đã có tỷ lệ trễ 2,9%, trong khi tháng 1 ở cùng độ tuổi chỉ 1,2%. Vậy chất lượng cho vay đang xấu đi, và bạn thấy được từ rất sớm.

Khi đọc bảng, bạn nhìn dọc theo cột để so các tháng ở cùng độ tuổi, và nhìn ngang theo dòng để xem một tháng già đi thế nào. Ô nào chưa đủ thời gian thì để trống. Nếu ghi 0, người đọc sẽ tưởng kết quả rất tốt.

Tỷ lệ trong bảng thường là **ever 30+**, nghĩa là khoản vay từng trễ trên 30 ngày thì vẫn được đếm, kể cả khi sau đó khách đã trả bình thường trở lại.

> [!TRY]
>
> Một vintage có 2.000 khoản vay. Đến tháng thứ ba, 40 khoản từng trễ trên 30 ngày ít nhất một lần, trong đó 10 khoản sau đó đã trả lại bình thường. Bạn tính tỷ lệ ever 30+ và current 30+. Tỷ lệ nào phù hợp hơn để so sánh các vintage?

> [!ANSWER]
>
> Ever 30+ = 40 / 2.000 = 2,0%. Current 30+ = 30 / 2.000 = 1,5%.
>
> Nên dùng ever 30+. Tỷ lệ current còn phụ thuộc vào việc đội thu hồi nợ làm tốt đến đâu, nên nếu dùng nó, bạn sẽ trộn lẫn chất lượng cho vay với chất lượng thu hồi.

## Tóm lại

Tỷ lệ NPL cho biết chuyện đã xảy ra, còn roll rate và vintage giúp bạn thấy trước chuyện sắp xảy ra. Khi ngân hàng tăng trưởng nhanh, nợ xấu dễ bị che khuất. Muốn so chất lượng cho vay giữa các tháng, hãy so ở cùng độ tuổi khoản vay.
