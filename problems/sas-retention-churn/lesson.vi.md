# Retention và churn

"Mỗi tháng chỉ mất 3% khách hàng" nghe có vẻ ổn. Nhưng sau 12 tháng, số khách còn lại là 0,97 nhân với chính nó 12 lần, tức 69%. Gần một phần ba khách hàng đã rời đi, và đội sales phải tìm từng ấy khách mới chỉ để đứng yên một chỗ.

Trong bài này, bạn học cách đo số khách và số tiền giữ được, so sánh các nhóm khách ở cùng độ tuổi, tìm xem khách thường rời đi vào tháng thứ mấy, và nhận ra dấu hiệu trước khi họ hủy.

## Mất khách và mất doanh thu là hai chuyện

**Logo churn** là tỷ lệ khách hàng rời đi. **Revenue churn** là tỷ lệ doanh thu mất đi cùng họ.

Giả sử Nodara có 90 khách nhỏ, mỗi khách trả 1 triệu, và 10 khách lớn, mỗi khách trả 20 triệu. Tổng MRR là 290 triệu.

| Ai rời đi | Logo churn | Revenue churn |
|---|---|---|
| 5 khách nhỏ | 5% | 5 / 290 = 1,7% |
| 1 khách lớn | 1% | 20 / 290 = 6,9% |

Nếu chỉ nhìn số khách, tháng thứ hai có vẻ tốt hơn hẳn. Nhìn vào tiền thì ngược lại. Báo cáo nên có cả hai, vì khách nhỏ rời đi nhiều thường do sản phẩm hoặc giá, còn mất một khách lớn thường có câu chuyện riêng cần gọi điện hỏi.

## NRR và GRR

Nhà đầu tư hay hỏi: nếu hôm nay ngừng bán cho khách mới, doanh thu sẽ tăng hay giảm? Hai chỉ số sau trả lời câu hỏi đó. Bạn lấy nhóm khách của một năm trước và xem hôm nay chính nhóm đó trả bao nhiêu.

```formula
NRR = MRR hôm nay của nhóm khách năm trước ÷ MRR năm trước của nhóm đó
GRR = tính như NRR, nhưng mỗi khách chỉ được tính tối đa bằng mức họ trả năm trước
```

![Từ 100 triệu của năm trước đến NRR và GRR](/lessons/sas-retention-churn/nrr.vi.svg)

Trong hình, nhóm khách tháng 6 năm trước trả 100 triệu. Trong một năm, 12 triệu mất vì khách rời đi, 3 triệu mất vì khách xuống gói, và 22 triệu tăng thêm nhờ khách mở rộng. GRR là 85%, còn NRR là 107%.

NRR trên 100% nghĩa là phần khách mua thêm lớn hơn phần mất đi. Đó là tin vui, nhưng nó có thể che giấu vấn đề. GRR 85% cho thấy cứ 100 đồng thì 15 đồng đã mất, và nếu một năm nào đó khách bớt mở rộng, phần mất này sẽ lộ ra. Vì vậy hai chỉ số nên luôn đi cùng nhau.

Lỗi hay gặp nhất là đưa khách mới vào tử số. Khi đó con số chỉ còn là tăng trưởng doanh thu thông thường, và nhìn vào sẽ tưởng khách rất trung thành.

## So sánh các cohort ở cùng độ tuổi

Một **cohort** là nhóm khách bắt đầu trong cùng một tháng. Bảng dưới đây cho biết bao nhiêu phần trăm mỗi cohort vẫn trả tiền sau từng tháng.

![Bảng retention theo cohort](/lessons/sas-retention-churn/cohort.vi.svg)

Đọc theo hàng ngang, bạn thấy một cohort giảm dần theo thời gian. Phần lớn khách rời đi ngay tháng đầu, sau đó đường giảm thoải hơn. Đọc theo cột dọc, bạn so được các cohort ở cùng độ tuổi. Sau một tháng, cohort tháng 1 và 2 còn 80 đến 82%, còn từ tháng 3 trở đi là 88 đến 90%. Tháng 3 cũng là lúc Nodara làm lại quy trình onboarding, nên đây là dấu hiệu tốt.

Các ô trống ở góc dưới bên phải là những tháng chưa tới. Bạn để trống, đừng ghi 0%. Ghi 0% thì cohort mới nhất sẽ trông như đã mất sạch khách.

## Khách rời đi vào tháng thứ mấy?

Muốn biết điều này, mỗi khách chỉ được tính trong khoảng thời gian bạn đã quan sát được. Khách mới dùng hai tháng chưa cho biết gì về tháng thứ ba.

| Tháng | Số khách quan sát được | Rời đi | Churn của tháng | Còn lại tính từ đầu |
|---|---|---|---|---|
| 1 | 200 | 20 | 10% | 90% |
| 2 | 150 | 15 | 10% | 90% × 90% = 81% |
| 3 | 100 | 25 | 25% | 81% × 75% = 61% |

Từ tháng 1 sang tháng 2, số khách quan sát được giảm từ 200 xuống 150: 20 người đã rời đi, còn 30 người đơn giản là chưa dùng đủ hai tháng. Cách tính này gọi là **survival analysis**. Ở đây nó chỉ ra điều mà churn trung bình che mất: tháng thứ ba có vấn đề. Đó cũng là lúc giá ưu đãi của Nodara kết thúc.

## Nhận ra dấu hiệu sớm

Khách hiếm khi phàn nàn trước khi hủy. Phần lớn chỉ dùng ít dần. Những dấu hiệu sau thường xuất hiện trước vài tuần:

| Dấu hiệu | Cách đo |
|---|---|
| Dùng ít hẳn đi | Số thao tác 4 tuần gần nhất so với 4 tuần trước đó |
| Ít người dùng hơn | Số seat có hoạt động trên số seat trả tiền |
| Người phụ trách nghỉ việc | Tài khoản quản trị không còn đăng nhập |
| Thanh toán bị lỗi | Thẻ hết hạn hoặc bị từ chối |

Dấu hiệu cuối đáng để tách riêng. Nếu trong 40 khách mất đi có 14 khách chỉ vì thẻ hết hạn, đó là **involuntary churn**: họ không hề muốn rời đi. Chỉ cần nhắc cập nhật thẻ và thử thu tiền lại vài ngày sau là giữ được nhiều người trong số này.

Nhiều công ty gộp các dấu hiệu thành một **health score**. Trước khi tin vào điểm số đó, hãy lấy dữ liệu năm ngoái và kiểm tra xem khách điểm thấp có thật sự rời đi nhiều hơn không. Với query tìm khách giảm sử dụng, nhớ xuất phát từ danh sách khách hàng, vì khách im lặng hoàn toàn sẽ không có dòng nào trong bảng sử dụng.

```sql
SELECT a.account,
       COALESCE(SUM(u.actions), 0) AS recent_actions
FROM accounts a
LEFT JOIN weekly_usage u
       ON u.account = a.account
      AND u.week_start >= DATE '2026-06-01'
GROUP BY a.account
ORDER BY recent_actions;
```

> [!TRY]
>
> Một năm trước, Nodara có 80 khách với MRR 160 triệu. Hôm nay 68 khách trong số đó vẫn trả tiền. Những người rời đi trước đây trả 14 triệu, vài khách xuống gói làm giảm 6 triệu, các khách khác mua thêm 28 triệu. Ngoài ra có 25 khách mới mang về 50 triệu. Tính logo retention, GRR và NRR.

> [!ANSWER]
>
> Logo retention là 68 / 80 = 85%.
>
> GRR bằng (160 − 14 − 6) / 160 = 87,5%. NRR bằng (160 − 14 − 6 + 28) / 160 = 105%.
>
> 50 triệu từ khách mới không thuộc về phép tính nào ở trên. Nếu cộng vào, bạn được 218 / 160 = 136%, một con số đẹp nhưng trả lời câu hỏi khác.

## Tóm lại

Hãy đo cả số khách lẫn số tiền mất đi, và để NRR cạnh GRR. So các cohort ở cùng độ tuổi và để trống những tháng chưa tới. Khi tìm thời điểm khách rời đi, chỉ tính những khách bạn đã quan sát đủ lâu. Dấu hiệu sớm nhất thường là khách im lặng, nên đừng để query bỏ sót họ.
