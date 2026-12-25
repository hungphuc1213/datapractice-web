# Giữ chân khách hàng và CRM

Mira Beauty đón 5.000 khách mới trong tháng 3 và cả team rất tự hào. Sang tháng 4, 4.100 người trong số đó không quay lại. Shop giống như đang đổ nước vào một cái xô thủng, trong khi mỗi khách mới đều tốn tiền quảng cáo.

Bài này giúp bạn chia khách thành những nhóm cần chăm sóc khác nhau, đọc bảng cohort để biết khách có quay lại không, xác định thế nào là một khách đã rời đi, và tính một khách hàng đáng giá bao nhiêu.

## Chia nhóm khách bằng RFM

**RFM** là cách phân nhóm dựa trên ba câu hỏi rất đơn giản về mỗi khách hàng:

| Chữ cái | Câu hỏi | Giá trị tốt |
|---|---|---|
| Recency | Lần mua gần nhất cách đây bao nhiêu ngày? | nhỏ |
| Frequency | Mua bao nhiêu đơn trong kỳ? | lớn |
| Monetary | Chi bao nhiêu tiền trong kỳ? | lớn |

Mỗi giá trị được đổi thành điểm từ 1 đến 5, trong đó 5 là tốt nhất. Riêng recency thì phải đảo ngược, vì khách càng mua gần đây thì điểm càng cao.

Hãy xem ba khách hàng sau:

| Khách | Lần mua cuối | Số đơn | Đã chi | Cách đọc | Hành động |
|---|---|---|---|---|---|
| An | 6 ngày trước | 9 | 4,5 tr | Khách thân thiết nhất | Cho mua sớm, không cần giảm giá |
| Bình | 95 ngày trước | 8 | 4,1 tr | Sắp rời đi | Nhắn riêng ngay |
| Chi | 4 ngày trước | 1 | 0,3 tr | Khách mới | Hỗ trợ để có đơn thứ hai |

An và Bình chi tiền gần như bằng nhau. Nếu chỉ nhìn tổng chi, bạn sẽ đối xử với hai người như nhau và có thể mất Bình, người đã ba tháng chưa quay lại.

Khi tính recency, bạn chọn một ngày tham chiếu cố định, chẳng hạn ngày cuối tháng. Nếu lấy ngày hôm nay, cùng một báo cáo chạy lại vào ngày mai sẽ cho kết quả khác.

## Khách có quay lại không?

**Cohort** là nhóm khách có cùng tháng mua lần đầu. **Retention** ở tháng thứ n là tỷ lệ khách trong nhóm đó có mua hàng trong tháng ấy.

![Đường retention của ba cohort](/lessons/mkt-retention-crm/retention.vi.svg)

| Cohort | Quy mô | M1 | M2 | M3 |
|---|---|---|---|---|
| Tháng 1 | 1.000 | 30% | 22% | 19% |
| Tháng 2 | 1.200 | 31% | 23% | |
| Tháng 3 | 5.000 | 18% | | |

Đọc theo dòng, bạn thấy một nhóm khách thay đổi theo thời gian. Tỷ lệ thường giảm nhanh lúc đầu rồi đi ngang, và phần đi ngang chính là khách trung thành. Đọc theo cột, bạn so được các nhóm ở cùng độ tuổi. Ở cột M1, tháng 3 chỉ đạt 18% trong khi hai tháng trước hơn 30%, nên nhóm khách này có gì đó khác.

Hóa ra tháng 3 là tháng shop phát voucher giảm 70%. Số khách tăng gấp bốn nhưng tỷ lệ ở lại thấp hơn. Dù vậy, 5.000 × 18% = 900 người quay lại, vẫn nhiều hơn 372 người của tháng 2. Muốn biết chương trình có đáng tiền không, bạn cần xem thêm chi phí cho mỗi khách, và 900 người này mua gì khi không còn voucher.

Những ô chưa đủ thời gian thì để trống. Ghi 0% vào đó sẽ kéo tụt số trung bình và khiến người đọc lo lắng vô ích.

## Khi nào thì coi là khách đã rời đi?

Dịch vụ thuê bao biết chính xác ngày khách hủy gói. Shop bán hàng thì không, nên phải tự đặt quy tắc, ví dụ khách không có đơn nào trong 90 ngày gần nhất được coi là đã rời đi (**churn**).

Con số 90 lấy từ đâu? Bạn nhìn vào khoảng cách giữa hai lần mua. Nếu 90% số lần mua lại diễn ra trong vòng 75 ngày, một khách im lặng 90 ngày có lẽ sẽ không quay lại. Với mỹ phẩm, 90 ngày là hợp lý. Với nệm, bạn cần một khoảng dài hơn nhiều.

```sql
SELECT customer_id,
       DATE '2026-06-30' - MAX(order_date) AS recency_days,
       COUNT(*)                            AS frequency,
       SUM(amount)                         AS monetary,
       MAX(order_date) < DATE '2026-06-30' - 90 AS churned
FROM orders
WHERE status = 'completed' AND order_date <= DATE '2026-06-30'
GROUP BY customer_id;
```

## Một khách hàng đáng giá bao nhiêu?

**LTV** (lifetime value) là tổng lãi mà một khách mang lại trong suốt thời gian mua hàng.

```formula
LTV = lãi đóng góp mỗi đơn × số đơn mỗi năm × số năm là khách hàng
Số năm là khách hàng ≈ 1 ÷ tỷ lệ churn mỗi năm
```

Giả sử đơn trung bình 400.000 đồng với biên lãi 30%, tức mỗi đơn lãi 120.000 đồng. Khách mua ba đơn mỗi năm, và mỗi năm có 40% khách rời đi, nên trung bình một khách ở lại 1 / 0,4 = 2,5 năm. LTV bằng 120.000 × 3 × 2,5 = 900.000 đồng.

Nếu shop tốn 250.000 đồng để có một khách mới, tỷ số LTV trên CAC là 3,6. Nhiều công ty đặt mục tiêu từ 3 trở lên, nên con số này khá tốt. Dù vậy, đơn đầu tiên chỉ lãi 120.000 đồng, và phải đến đơn thứ ba, khoảng tám tháng sau, shop mới thu hồi đủ chi phí. Một shop mới mở có thể lãi trên giấy mà vẫn hết tiền mặt.

> [!WARNING] Tính LTV bằng lãi, đừng dùng doanh thu
>
> Nếu dùng doanh thu, LTV trong ví dụ trên sẽ là 3 triệu đồng và chiến dịch nào trông cũng rẻ. Đây là lỗi phổ biến nhất khi tính LTV.

> [!TRY]
>
> Kênh P có CAC 100.000 đồng, lãi mỗi đơn 60.000 đồng, 2 đơn mỗi năm, churn 80% một năm. Kênh Q có CAC 300.000 đồng, lãi mỗi đơn 100.000 đồng, 4 đơn mỗi năm, churn 40% một năm. Bạn sẽ tăng ngân sách cho kênh nào?

> [!ANSWER]
>
> LTV của kênh P là 60.000 × 2 × 1,25 = 150.000 đồng, bằng 1,5 lần CAC. LTV của kênh Q là 100.000 × 4 × 2,5 = 1.000.000 đồng, bằng 3,3 lần CAC.
>
> Kênh Q đáng đầu tư hơn dù mỗi khách đắt gấp ba. Trước khi tăng mạnh ngân sách, bạn nên kiểm tra kênh Q còn mở rộng được không, vì những khách tiếp theo thường đắt hơn.

## Tóm lại

RFM giúp bạn biết nên nói gì với từng nhóm khách, còn bảng cohort cho biết họ có quay lại hay không. Trong bán lẻ, churn là một quy tắc bạn tự đặt và phải giải thích được. Khi tính LTV, hãy dùng lãi, rồi so với CAC và thời gian thu hồi vốn.
