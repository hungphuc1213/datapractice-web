# Thanh toán bảo hiểm và doanh thu

Tháng 6, Bệnh viện Lam Giang cung cấp dịch vụ trị giá 10 tỷ đồng nhưng tài khoản chỉ nhận về 6,4 tỷ. Không ai lấy mất tiền. Phần lớn đang nằm trong những hồ sơ chờ bên bảo hiểm xét duyệt, một phần bị từ chối, và một phần bệnh viện sẽ không bao giờ thu được.

Bài này đi theo một hóa đơn từ lúc điều trị đến lúc tiền về. Bạn sẽ tính tỷ lệ từ chối, đo tốc độ thu tiền, và xem ca phẫu thuật nào thật sự có lãi khi phòng mổ có hạn.

## Hành trình của một hồ sơ

![Từ điều trị đến khi nhận được tiền](/lessons/hlc-claims-revenue/journey.vi.svg)

Sau khi điều trị, bệnh viện ghi mã chẩn đoán và dịch vụ, rồi gửi **hồ sơ thanh toán** (claim) cho bên bảo hiểm. Bên bảo hiểm có thể trả đủ, trả một phần hoặc từ chối. Lỗi ở bước ghi mã chỉ lộ ra vài tuần sau đó, khi hồ sơ bị trả lại.

## Tỷ lệ từ chối

```formula
Tỷ lệ từ chối = số hồ sơ bị từ chối ÷ số hồ sơ đã có kết quả
```

Bệnh viện gửi 500 hồ sơ. Đến nay 400 hồ sơ đã có kết quả, trong đó 40 bị từ chối, và 100 hồ sơ còn chờ. Tỷ lệ từ chối là 40 / 400 = 10%. Nếu chia cho cả 500, bạn được 8%, và con số này sẽ giảm mỗi khi bệnh viện gửi thêm một loạt hồ sơ mới, dù chẳng có gì tốt lên.

Hãy tính thêm theo giá trị. Các hồ sơ đã có kết quả trị giá 2 tỷ, phần bị từ chối là 340 triệu, tức 17%. Tỷ lệ theo giá trị cao hơn hẳn tỷ lệ theo số lượng, nghĩa là những hồ sơ lớn bị từ chối nhiều hơn.

| Lý do từ chối | Số hồ sơ | Có tránh được không? |
|---|---|---|
| Thiếu giấy tờ | 18 | Có, kiểm tra trước khi gửi |
| Sai mã | 11 | Có, đối chiếu tự động |
| Gửi trễ hạn | 7 | Có, cảnh báo trước hạn |
| Dịch vụ không được chi trả | 4 | Không, cần báo trước cho bệnh nhân |

36 trên 40 hồ sơ, tức 90%, bị từ chối vì những lý do mà bệnh viện tự khắc phục được. Bảng này hữu ích hơn nhiều so với một con số tổng.

## Tiền về nhanh hay chậm?

**Khoản phải thu** (accounts receivable, A/R) là số tiền đã xuất hóa đơn nhưng chưa thu được. Muốn biết con số này lớn hay nhỏ, bạn đổi nó thành số ngày doanh thu.

```formula
Days in A/R = khoản phải thu cuối kỳ ÷ doanh thu trung bình mỗi ngày
```

Từ tháng 4 đến tháng 6 có 91 ngày và doanh thu 27,3 tỷ, trung bình 0,3 tỷ một ngày. Khoản phải thu cuối tháng 6 là 13,5 tỷ, tương đương 45 ngày doanh thu. Người ta hay dùng doanh thu của ba tháng để một tháng cao hoặc thấp bất thường không làm lệch kết quả.

![Khoản phải thu theo tuổi nợ](/lessons/hlc-claims-revenue/ageing.vi.svg)

Con số 45 ngày vẫn là trung bình. **Báo cáo tuổi nợ** chia khoản phải thu theo số ngày kể từ khi gửi hóa đơn. Ở đây 2,4 tỷ đã quá 90 ngày, chiếm 18%. Càng để lâu càng khó đòi, nên phần này cần xem trước.

Khi viết query, hãy cẩn thận với những hóa đơn được trả thành nhiều lần. Nếu nối thẳng bảng thanh toán, một hóa đơn trả hai lần sẽ xuất hiện hai lần và số nợ bị tính gấp đôi. Bạn cộng các lần thanh toán theo từng hóa đơn trước.

```sql
WITH paid AS (
    SELECT invoice_id, SUM(amount) AS paid
    FROM payments
    GROUP BY invoice_id
)
SELECT i.invoice_id,
       i.amount - COALESCE(p.paid, 0) AS open_amount,
       DATE '2026-06-30' - i.sent_on AS age_days
FROM invoices i
LEFT JOIN paid p ON p.invoice_id = i.invoice_id
WHERE i.amount > COALESCE(p.paid, 0);
```

## Ai trả bao nhiêu?

Bệnh viện tính 10 triệu cho một dịch vụ. Bên bảo hiểm chỉ chấp nhận tối đa 9 triệu và chi trả 80% của mức đó.

| Phần | Số tiền |
|---|---|
| Bên bảo hiểm trả 80% của 9 triệu | 7,2 triệu |
| Bệnh nhân cùng chi trả 20% | 1,8 triệu |
| Bệnh viện tự chịu | 1,0 triệu |

Nếu chi phí điều trị là 7,5 triệu, lợi nhuận thật là 9 − 7,5 = 1,5 triệu. Lấy 10 triệu trừ 7,5 triệu là đang tính cả phần tiền không bao giờ thu được. Quy định chi trả khác nhau theo từng loại bảo hiểm, nên bạn luôn hỏi phòng tài chính quy tắc đang áp dụng.

## Lợi nhuận trên mỗi giờ phòng mổ

Phòng mổ thường là nguồn lực khan hiếm nhất. Ban quản lý muốn tăng số ca mổ cột sống, vì mỗi ca lãi nhiều nhất.

| Phẫu thuật | Lợi nhuận mỗi ca | Số phút | Lợi nhuận mỗi giờ |
|---|---|---|---|
| Cột sống | 37 triệu | 240 | 9,25 triệu |
| Thay khớp háng | 26 triệu | 150 | 10,4 triệu |
| Đục thủy tinh thể | 6 triệu | 30 | 12,0 triệu |

Mổ đục thủy tinh thể lãi ít nhất mỗi ca nhưng nhiều nhất trên mỗi giờ, vì trong thời gian của một ca cột sống có thể làm tám ca. Khi một nguồn lực bị giới hạn, hãy chia lợi nhuận cho chính nguồn lực đó.

> [!WARNING] Con số này không quyết định ai được mổ trước
>
> Thứ tự điều trị do mức độ cần thiết về y khoa quyết định. Phép tính ở trên chỉ giúp xếp phần thời gian còn lại cho các ca theo kế hoạch, và giúp đàm phán lại mức giá của những dịch vụ đang bị trả quá thấp.

> [!TRY]
>
> Bệnh viện gửi 300 hồ sơ, 240 hồ sơ đã có kết quả và 36 hồ sơ bị từ chối, 30 trong số đó vì thiếu giấy tờ. Ba tháng gần nhất có 90 ngày và doanh thu 14,4 tỷ, khoản phải thu là 8 tỷ. Tính tỷ lệ từ chối, days in A/R, và tỷ lệ từ chối nếu không còn hồ sơ nào thiếu giấy tờ.

> [!ANSWER]
>
> Tỷ lệ từ chối là 36 / 240 = 15%. Doanh thu mỗi ngày là 14,4 / 90 = 0,16 tỷ, vậy days in A/R là 8 / 0,16 = 50 ngày.
>
> Nếu giấy tờ luôn đầy đủ, chỉ còn 6 hồ sơ bị từ chối, tức 2,5%. Một danh sách kiểm tra trước khi gửi có thể đáng giá hơn một cuộc đàm phán dài với bên bảo hiểm.

## Tóm lại

Tỷ lệ từ chối chỉ tính trên hồ sơ đã có kết quả, theo cả số lượng lẫn giá trị. Days in A/R và báo cáo tuổi nợ cho biết tiền về nhanh hay chậm. Lợi nhuận dựa trên số tiền thật sự được trả. Khi phòng mổ có hạn, hãy so lợi nhuận trên mỗi giờ, và để bác sĩ quyết định thứ tự ưu tiên.
