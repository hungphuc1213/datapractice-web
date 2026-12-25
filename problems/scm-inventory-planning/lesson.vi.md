# Hoạch định tồn kho

Hàng nằm trên kệ là tiền chưa dùng được vào việc khác. Trữ quá nhiều thì thiếu tiền trả nhà cung cấp, trữ quá ít thì khách sang cửa hàng bên cạnh. Với mỗi sản phẩm, người lập kế hoạch phải trả lời hai câu hỏi: khi nào đặt hàng và đặt bao nhiêu.

Bài này đi lần lượt qua cách đo tốc độ quay vòng của kho, cách tính thời điểm đặt hàng có tính đến rủi ro, và cách chuyển nhu cầu thành một đơn đặt hàng cụ thể.

## Vòng quay và số ngày tồn

```formula
inventory turnover = giá vốn hàng bán / giá trị tồn kho bình quân
days on hand       = số ngày trong kỳ / turnover
```

Giả sử trong một quý, giá vốn hàng bán là 900 triệu, tồn kho đầu kỳ 140 triệu, cuối kỳ 160 triệu, bình quân 150 triệu. Vòng quay bằng 900 / 150 = 6, tức là hàng nằm trong kho trung bình 90 / 6 = 15 ngày.

Có hai chỗ dễ sai trong phép tính này. Thứ nhất, cả tử số và mẫu số đều phải tính theo giá vốn. Nếu bạn lấy doanh thu 1.350 triệu thay cho giá vốn, vòng quay sẽ thành 9 và kho trông nhanh hơn thực tế. Thứ hai, hãy dùng tồn kho bình quân, vì số cuối kỳ phụ thuộc vào việc hôm qua xe hàng có về hay không.

Vòng quay cao cũng chưa chắc là tin vui. Nó có thể đến từ việc kho liên tục hết hàng, nên bạn cần xem cùng tỷ lệ còn hàng.

## Khi nào cần đặt hàng?

Nhà cung cấp cần thời gian để giao, nên bạn phải đặt trước khi kệ trống. Mức tồn kho mà tại đó phải đặt hàng gọi là **reorder point**.

![Reorder point và safety stock](/lessons/scm-inventory-planning/reorder.vi.svg)

```formula
reorder point = nhu cầu trung bình ngày × lead time + safety stock
safety stock  = z × độ lệch chuẩn của nhu cầu ngày × √(lead time)
```

Phần **safety stock** là lượng hàng đệm cho những ngày bán nhiều hơn bình thường. Ví dụ nhu cầu trung bình 40 cái mỗi ngày, độ lệch chuẩn 10, hàng về sau 9 ngày, và z = 1,65. Safety stock bằng 1,65 × 10 × 3 = 49,5, làm tròn thành 50. Reorder point bằng 40 × 9 + 50 = 410.

Con số này được so với **inventory position**, tức hàng trong kho cộng hàng đang về. Giả sử trên kệ còn 300 cái và đã đặt 200 cái, thứ Năm sẽ tới. Nếu chỉ nhìn kệ, bạn thấy 300 thấp hơn 410 và đặt thêm ngay. Tính đủ thì position là 500, vẫn cao hơn 410, nên hôm nay chưa cần đặt. Quên phần hàng đang về là lý do phổ biến khiến một nhu cầu bị đặt hai lần.

## Vì sao công thức có căn bậc hai?

Trong nhiều ngày liên tiếp, ngày bán nhiều và ngày bán ít bù trừ một phần cho nhau. Vì vậy, độ dao động của 9 ngày chỉ gấp 3 lần một ngày. Công thức này giả định nhu cầu các ngày không phụ thuộc nhau và nhà cung cấp luôn đúng hẹn. Nếu thời gian giao hàng cũng dao động, bạn cần nhiều hàng đệm hơn.

Giá trị z phụ thuộc vào mức phục vụ bạn muốn đạt:

| Mức phục vụ theo chu kỳ | z |
|---|---|
| 90% | 1.28 |
| 95% | 1.65 |
| 99% | 2.33 |

Mức phục vụ càng cao thì càng tốn hàng đệm, và những điểm phần trăm cuối cùng là đắt nhất. Với độ lệch chuẩn 10 trong 9 ngày:

| Mức phục vụ | Safety stock | Thêm bao nhiêu |
|---|---|---|
| 90% | 38 | |
| 95% | 50 | +12 |
| 99% | 70 | +20 |

Vì vậy bạn nên dành mức 99% cho những sản phẩm quan trọng, còn nhóm C để 90% là đủ.

## Đặt bao nhiêu?

Số lượng đặt còn phụ thuộc vào ba giới hạn: số lượng tối thiểu của nhà cung cấp, quy cách đóng thùng và hạn sử dụng.

Giả sử mức tồn mục tiêu là 600 và position hiện tại là 380, bạn cần 220 cái. Mỗi thùng có 48 cái, nên phải làm tròn lên 5 thùng, tức 240 cái. Nhà cung cấp yêu cầu tối thiểu 200, vậy là đạt. Với tốc độ bán 40 cái mỗi ngày, số hàng này bán hết trong 6 ngày, còn rất xa hạn sử dụng. Bạn có thể đặt 240 cái.

> [!TRY]
>
> Nhu cầu 20 cái mỗi ngày, độ lệch chuẩn 6, hàng về sau 4 ngày, z = 1,65. Trên kệ còn 70 cái, đang về 40 cái. Bạn tính safety stock, reorder point, rồi quyết định hôm nay có đặt hàng không.

> [!ANSWER]
>
> Safety stock = 1,65 × 6 × √4 = 19,8, làm tròn thành 20. Reorder point = 20 × 4 + 20 = 100.
>
> Position = 70 + 40 = 110, còn cao hơn 100 nên hôm nay chưa đặt. Ngày mai position còn khoảng 90, vì vậy bạn nên chuẩn bị sẵn đơn.

## Tóm lại

Khi tính vòng quay, bạn lấy giá vốn chia cho tồn kho bình quân. Reorder point gồm nhu cầu trong thời gian chờ hàng cộng với phần đệm. Khi quyết định đặt hàng, hãy nhìn inventory position để không quên số hàng đang trên đường về.
