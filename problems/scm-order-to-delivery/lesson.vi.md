# Từ đơn hàng đến giao hàng

"Thời gian giao trung bình của chúng tôi là 2,9 ngày." Câu này chẳng an ủi được người khách đã chờ tám ngày. Trong logistics, số trung bình thường nằm trong báo cáo gửi ban giám đốc, còn những đơn chậm nhất thì khách gọi điện tới phàn nàn.

Bài này giúp bạn đo tỷ lệ giao đúng hẹn và đủ hàng, tìm ra chặng làm chậm cả quá trình, và mô tả chất lượng dịch vụ bằng những con số sát với trải nghiệm của khách hơn số trung bình.

## Đúng hẹn và đủ hàng

Chỉ số phổ biến nhất là **OTIF** (on time, in full). Một đơn chỉ đạt khi vừa đúng hẹn vừa đủ hàng.

| Đơn | Đúng hẹn | Đủ hàng | OTIF |
|---|---|---|---|
| 101 | có | có | đạt |
| 102 | có | 9 trên 10 món | không |
| 103 | trễ một ngày | có | không |

OTIF được tính trên cả đơn hàng. Một đơn có bốn món đủ và một món thiếu vẫn là không đạt, vì khách chưa nhận được thứ mình đã đặt.

Bạn không thể suy ra OTIF từ hai tỷ lệ riêng lẻ. Giả sử trong 200 đơn có 184 đơn đúng hẹn (92%) và 190 đơn đủ hàng (95%). Nhân hai tỷ lệ được 87,4%, nhưng khi đếm từng đơn thì có 178 đơn đạt cả hai, tức 89%. Muốn đúng, phải xét hai điều kiện trên từng dòng rồi mới đếm.

Mốc để so sánh là ngày đầu tiên đã hứa với khách. Nếu chấp nhận những ngày hẹn được dời lại, team nào cũng dễ dàng đạt 100%. Và đơn đã quá hẹn mà chưa giao thì tính là không đạt ngay, đừng chờ đến khi có ngày giao.

## Thời gian nằm ở chặng nào?

Tổng thời gian giao hàng, thường gọi là **lead time**, gồm nhiều chặng nối nhau: chờ ở kho, vận chuyển đường dài, rồi giao đến tận cửa.

![Các chặng của lead time](/lessons/scm-order-to-delivery/lead-legs.vi.svg)

Trước khi tìm giải pháp, bạn nên biết số ngày nằm ở đâu. Xe chạy nhanh hơn cũng không giúp được gì nếu kiện hàng đã nằm chờ một ngày trong kho.

```formula
Tỷ trọng kho = tổng số ngày ở kho / tổng số ngày lead time
```

Để ý là công thức lấy tổng chia cho tổng. Thử với hai đơn sau:

| Đơn | Ở kho | Tổng thời gian | Tỷ lệ |
|---|---|---|---|
| A | 1 ngày | 1 ngày | 100% |
| B | 1 ngày | 10 ngày | 10% |

Nếu lấy trung bình hai tỷ lệ, bạn được 55% và nghĩ rằng kho là vấn đề. Lấy tổng chia tổng thì kho chỉ chiếm 2 / 11 = 18%, phần lớn thời gian thật ra nằm trên đường.

## Dùng phân vị thay cho số trung bình

Số trung bình dễ bị một vài đơn rất chậm kéo lệch. Vì vậy logistics hay dùng phân vị: **P50** là thời gian của một đơn điển hình, còn **P90** là mốc mà chín trên mười đơn đến trước đó.

Lấy mười lần giao hàng với số ngày là 1, 2, 2, 2, 2, 3, 3, 3, 4 và 12. Trung bình là 3,4 ngày, nhưng chỉ hai đơn chậm hơn mức này. Đơn điển hình mất 2,5 ngày, và chín trên mười đơn đến trong vòng 4 ngày. Nếu bạn hứa với khách 4 ngày, chín người sẽ hài lòng và bạn chỉ cần gọi điện cho một người.

Khoảng cách giữa P50 và P90 cho biết dịch vụ có ổn định không. Khu vực có P50 là 2 và P90 là 8 phục vụ kém hơn khu vực có P50 là 3 và P90 là 4, dù đơn điển hình đến nhanh hơn một ngày.

```python
shipments.groupby("region")["lead_days"].quantile(0.9)
```

## Vài điều cần kiểm tra trong dữ liệu

- Đơn chưa giao thì chưa có lead time. Bạn loại chúng khỏi phép tính phân vị, nhưng nhớ ghi rõ có bao nhiêu đơn như vậy.
- Thống nhất dùng ngày lịch hay ngày làm việc, rồi ghi vào báo cáo.
- Một kiện có thể được quét mã nhiều lần, hãy giữ lần quét đầu tiên của mỗi trạng thái.
- Đơn có ngày giao trước ngày đặt thường do sai múi giờ hoặc nhập tay nhầm.

> [!TRY]
>
> Một đơn hẹn giao ngày 5/6. Ngày 4/6, team dời hẹn sang 8/6. Hàng đến đủ vào ngày 7/6. Đơn này có đạt OTIF không? Còn một đơn khác hẹn 5/6 mà đến 10/6 vẫn chưa giao thì tính thế nào?

> [!ANSWER]
>
> Đơn đầu tiên không đạt, vì so với ngày hứa ban đầu là 5/6 thì hàng đến trễ hai ngày.
>
> Đơn thứ hai cũng không đạt và phải tính ngay từ bây giờ. Nếu chờ đến khi có ngày giao, báo cáo hôm nay sẽ đẹp hơn thực tế.

## Tóm lại

OTIF đòi hỏi cả hai điều kiện trên trọn đơn hàng, so với lời hứa đầu tiên. Hãy tìm chặng tốn nhiều thời gian nhất trước khi đề xuất giải pháp. Khi báo cáo thời gian giao hàng, bạn nêu cả P50 lẫn P90 để người đọc thấy được trải nghiệm của đa số khách và của nhóm chờ lâu nhất.
