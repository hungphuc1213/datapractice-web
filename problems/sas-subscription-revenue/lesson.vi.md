# Doanh thu thuê bao và MRR

Tháng 1, đội sales của Nodara ăn mừng vì thu được 900 triệu đồng. Tháng 2 chỉ thu 320 triệu và không khí trong phòng họp chùng hẳn xuống. Thật ra chẳng có khách nào rời đi. Tháng 1 có vài công ty trả trước cả năm, vậy thôi.

Doanh nghiệp thuê bao thu tiền rất không đều, nên người ta cần một con số cho biết mỗi tháng công ty thật sự có bao nhiêu doanh thu lặp lại. Trong bài này, bạn học cách tính con số đó, giải thích vì sao nó tăng hay giảm, và phân biệt tiền đã thu với doanh thu.

## MRR và ARR

**MRR** (monthly recurring revenue) là doanh thu định kỳ quy về một tháng. Khách trả theo tháng thì lấy đúng số tiền tháng đó, khách trả theo năm thì chia cho 12.

```formula
MRR = tổng doanh thu định kỳ của các thuê bao đang hoạt động, quy về một tháng
ARR = MRR × 12
```

Lấy ba khoản tiền làm ví dụ:

| Khách hàng | Thỏa thuận | Tính vào MRR |
|---|---|---|
| Lumi Studio | 10 seat, 120.000 đồng mỗi seat một tháng | 1.200.000 |
| Vela Bikes | 25 seat, 1.200.000 đồng mỗi seat một năm | 30.000.000 / 12 = 2.500.000 |
| Pixel Forge | Phí cài đặt một lần, 5.000.000 đồng | 0 |

MRR là 3,7 triệu và ARR là 44,4 triệu. Phí cài đặt là tiền thật, nhưng tháng sau nó không quay lại nên không thuộc MRR. Buổi đào tạo bán riêng và người đang dùng thử miễn phí cũng vậy. Nếu khách được giảm giá, bạn tính theo số tiền sau khi giảm.

Câu hỏi khó hơn là khách nào được coi là đang hoạt động. Một khách báo hôm 20/6 rằng sẽ ngừng dùng từ 15/7 vẫn trả tiền vào ngày 30/6, nên vẫn nằm trong MRR của tháng 6. Khi viết query, bạn chọn một ngày rồi kiểm tra hai điều: thuê bao đã bắt đầu và chưa kết thúc.

```sql
SELECT SUM(seats * price_per_seat * 1.0
           / CASE WHEN billing = 'yearly' THEN 12 ELSE 1 END) AS mrr
FROM subscriptions
WHERE start_date <= DATE '2026-06-30'
  AND (end_date IS NULL OR end_date > DATE '2026-06-30');
```

## MRR thay đổi vì điều gì?

Nếu chỉ báo cáo "MRR tăng 50 triệu", bạn mới kể một nửa câu chuyện. Mỗi thay đổi đều thuộc về một trong năm loại sau.

| Loại | Chuyện gì đã xảy ra |
|---|---|
| New | Khách trả tiền lần đầu tiên |
| Reactivation | Khách từng rời đi nay quay lại |
| Expansion | Khách hiện có mua thêm seat hoặc lên gói cao hơn |
| Contraction | Khách hiện có bớt seat hoặc xuống gói thấp hơn |
| Churn | Khách ngừng trả tiền |

![Từ MRR đầu tháng đến MRR cuối tháng](/lessons/sas-subscription-revenue/bridge.vi.svg)

Trong hình, Nodara bắt đầu tháng với 500 triệu, thu thêm 100 triệu từ khách mới, khách quay lại và khách mở rộng, rồi mất 50 triệu. MRR cuối tháng là 550 triệu, tức tăng 10%.

Giờ hãy hình dung một tháng khác cũng kết thúc ở 550 triệu, nhưng thu thêm 220 triệu và mất 170 triệu. Con số ròng giống hệt nhau, còn tình hình thì khác xa: công ty đang đổ nước vào một chiếc xô thủng. **Quick ratio** giúp nhìn ra sự khác biệt này.

```formula
Quick ratio = (new + reactivation + expansion) ÷ (contraction + churn)
```

Tháng đầu có quick ratio 100 / 50 = 2,0. Tháng thứ hai chỉ có 220 / 170 = 1,3. Khi chỉ số tiến gần về 1, gần như toàn bộ công sức bán hàng chỉ đủ bù cho phần mất đi.

> [!WARNING] Luôn kiểm tra tổng
>
> MRR đầu tháng cộng cả năm loại biến động phải ra đúng MRR cuối tháng. Nếu lệch, thường là do khách quay lại bị tính thành khách mới, hoặc khách rời đi không còn dòng dữ liệu nào trong tháng nên query bỏ sót họ.

## Tiền đã thu chưa phải là doanh thu

Vela Bikes trả 12 triệu vào ngày 1/3 cho một năm sử dụng. Tháng 3 công ty nhận 12 triệu, nhưng mới phục vụ được một tháng. Kế toán ghi nhận 1 triệu doanh thu mỗi tháng. Phần còn lại là **doanh thu chưa thực hiện** (deferred revenue), nghĩa là tiền đã nhận nhưng dịch vụ vẫn còn nợ khách.

![Một hóa đơn năm chia đều cho mười hai tháng](/lessons/sas-subscription-revenue/spread.vi.svg)

| Cuối tháng | Đã ghi nhận | Chưa thực hiện |
|---|---|---|
| Tháng 3 | 1 triệu | 11 triệu |
| Tháng 6 | 4 triệu | 8 triệu |
| Tháng 12 | 10 triệu | 2 triệu |

Vì vậy cùng một tháng có thể có ba con số đều đúng. Tiền đã xuất hóa đơn cho biết tháng này có thêm bao nhiêu tiền về. Doanh thu cho biết công ty đã làm được bao nhiêu phần việc. MRR cho biết nhịp doanh thu đang chạy ở mức nào. Khi ai đó hỏi "doanh thu tháng này bao nhiêu", bạn nên hỏi lại họ cần con số nào.

## Doanh thu trung bình mỗi tài khoản

```formula
ARPA = MRR ÷ số tài khoản đang trả tiền
```

Với 550 triệu MRR và 250 tài khoản, ARPA là 2,2 triệu. Nếu MRR tăng mà số khách không đổi, ARPA tăng theo, nghĩa là khách đang mua nhiều hơn hoặc giá đã tăng. Bạn cũng nên xem riêng từng gói. Vài khách lớn đủ sức kéo ARPA lên cao trong khi phần đông khách nhỏ chẳng thay đổi gì.

> [!TRY]
>
> Nodara bắt đầu tháng 7 với MRR 200 triệu. Trong tháng có 8 khách mới, mỗi khách 2,5 triệu. Ba khách rời đi, trước đó trả tổng cộng 9 triệu. Một khách mua thêm seat trị giá 6 triệu, một khách xuống gói và trả ít hơn 2 triệu. Bạn tính MRR cuối tháng, mức tăng trưởng và quick ratio.

> [!ANSWER]
>
> Phần thu thêm là 8 × 2,5 + 6 = 26 triệu. Phần mất đi là 9 + 2 = 11 triệu.
>
> MRR cuối tháng là 200 + 26 − 11 = 215 triệu, tăng 7,5%. Quick ratio bằng 26 / 11 = 2,4.
>
> Trong phần thu thêm có 20 triệu đến từ khách mới và 6 triệu từ khách hiện có. Khi báo cáo, bạn nêu cả hai nguồn, vì chúng do hai đội khác nhau phụ trách.

## Tóm lại

MRR quy mọi thuê bao về một tháng và bỏ qua những khoản chỉ thu một lần. Khi MRR thay đổi, hãy tách nó thành năm loại biến động rồi kiểm tra tổng. Tiền thu trước cho cả năm phải được chia đều cho các tháng, nếu không một tháng bán hàng bình thường sẽ trông như một kỷ lục.
