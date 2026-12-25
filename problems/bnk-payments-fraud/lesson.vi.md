# Thanh toán và gian lận

Một ứng dụng thanh toán có 14% giao dịch bị thất bại. Team sản phẩm đổ lỗi cho thiết kế, ngân hàng đổ lỗi cho khách, khách đổ lỗi cho ứng dụng. Cuộc tranh cãi chỉ kết thúc khi có người mở bảng ghi lý do của từng lần thất bại.

Trong bài này, bạn học cách tính tỷ lệ thanh toán thành công, tìm nguyên nhân khi tỷ lệ này giảm, viết quy tắc phát hiện thẻ bị đánh cắp, và chọn ngưỡng cảnh báo dựa trên chi phí.

## Tỷ lệ thành công tính theo gì?

![Phễu thanh toán](/lessons/bnk-payments-fraud/payment-funnel.vi.svg)

```formula
Success rate = giao dịch thành công / số lần thử thanh toán
```

Một khách có thể thử nhiều lần cho cùng một đơn, nên con số thay đổi tùy cách đếm. Ví dụ đơn 88 thất bại hai lần rồi mới thành công, còn đơn 89 thành công ngay. Tính theo lần thử, tỷ lệ là 2 / 4 = 50%. Tính theo đơn hàng, cả hai đơn đều trả được nên tỷ lệ là 100%.

Cả hai cách đều có ích. Cách thứ nhất cho thấy khách phải vất vả thế nào, cách thứ hai cho thấy doanh thu có bị mất không. Chỉ cần nhớ đừng trộn chúng trong cùng một biểu đồ.

## Đọc lý do bị từ chối

| Lý do | Loại | Ai xử lý |
|---|---|---|
| Không đủ số dư | khách hàng | Nhắc khách, gợi ý phương thức khác |
| Sai mã OTP | khách hàng hoặc UX | Team sản phẩm |
| Ngân hàng timeout | kỹ thuật | Engineering, ngân hàng đối tác |
| Bị luật rủi ro chặn | quyết định của ta | Team chống gian lận |

Khi tỷ lệ thành công giảm, bạn tách số liệu theo ngân hàng, phương thức thanh toán, phiên bản ứng dụng và khung giờ. Lỗi kỹ thuật thường dồn vào một chỗ, còn thay đổi từ phía khách hàng thì trải đều.

Giả sử tỷ lệ giảm từ 93% xuống 88%. Tách theo ngân hàng, bạn thấy:

| Ngân hàng | Tỷ trọng lượt thử | Trước | Sau |
|---|---|---|---|
| Bank A | 80% | 93% | 92% |
| Bank B | 20% | 93% | 72% |

Bank B chỉ chiếm 20% số lần thử nhưng giảm tới 21 điểm, tức là kéo tỷ lệ chung xuống 20% × 21 = 4,2 điểm trên tổng số 5 điểm. Vậy nguyên nhân chính là sự cố kỹ thuật với một đối tác, và team chưa cần vội thiết kế lại trang thanh toán.

## Phát hiện thẻ bị đánh cắp

Kẻ gian thường thử thẻ đánh cắp bằng nhiều giao dịch nhỏ trong vài phút. **Luật velocity** đếm số lần thử của mỗi thẻ trong một khoảng thời gian ngắn, tính lùi từ từng giao dịch:

```sql
COUNT(*) OVER (
  PARTITION BY card_id ORDER BY paid_at
  RANGE BETWEEN INTERVAL '10 minutes' PRECEDING AND CURRENT ROW
)
```

Vì sao không đếm theo khung cố định, như từ 10:00 đến 10:10? Giả sử một thẻ bị thử lúc 10:08, 10:09, 10:11, 10:12 và 10:13, và quy tắc là cảnh báo khi có 5 lần trong 10 phút. Khung cố định chia chúng thành 2 lần và 3 lần nên không cảnh báo. Cửa sổ trượt thì khác: tại 10:13, nó nhìn lùi về 10:03 và thấy đủ 5 lần.

Bạn cũng nhớ giữ lại những lần thử bị từ chối, vì chúng là dấu hiệu rõ nhất của việc dò thẻ.

## Chọn ngưỡng cảnh báo

Đặt ngưỡng thấp thì bắt được nhiều gian lận hơn, nhưng cũng chặn nhầm nhiều khách tốt và tốn công kiểm tra. Đặt ngưỡng cao thì ngược lại. Hai chỉ số quen thuộc ở đây là **precision** (trong các cảnh báo, bao nhiêu là gian lận thật) và **recall** (trong mọi vụ gian lận, bắt được bao nhiêu).

Để chọn được ngưỡng, bạn quy cả hai loại sai sót ra tiền. Giả sử mỗi lần kiểm tra thủ công tốn 50.000 đồng:

| Ngưỡng | Số lần kiểm tra | Chi phí kiểm tra | Gian lận bị sót | Tổng |
|---|---|---|---|---|
| 60 | 800 | 40 triệu | 20 triệu | 60 triệu |
| 75 | 300 | 15 triệu | 35 triệu | 50 triệu |
| 90 | 60 | 3 triệu | 80 triệu | 83 triệu |

Ngưỡng 75 có tổng chi phí thấp nhất. Nó không bắt được nhiều gian lận nhất, cũng không giúp team rảnh nhất, nhưng công ty mất ít tiền nhất.

Ngành thanh toán còn đo gian lận bằng **basis point** (bp), trong đó 1 bp bằng 0,01% giá trị giao dịch.

> [!TRY]
>
> Trong một tháng, ứng dụng xử lý 90 tỷ đồng và mất 45 triệu vì gian lận. Bạn đổi mức mất này ra basis point. Biết tháng trước là 3 bp, đây có phải tin vui không?

> [!ANSWER]
>
> 45 triệu / 90.000 triệu = 0,05%, tức 5 bp. Con số này tăng từ 3 bp, nghĩa là gian lận đang tăng nhanh hơn lượng thanh toán.
>
> Bước tiếp theo là tách theo phương thức thanh toán và theo tuổi tài khoản để xem phần tăng nằm ở đâu.

## Tóm lại

Khi báo tỷ lệ thành công, hãy nói rõ bạn tính theo lần thử, theo đơn hay theo khách. Nhóm các lý do thất bại theo người có thể xử lý. Dùng cửa sổ trượt để phát hiện thẻ bị dò, và chọn ngưỡng cảnh báo theo tổng chi phí.
