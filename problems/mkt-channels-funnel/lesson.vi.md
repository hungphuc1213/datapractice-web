# Kênh marketing và phễu chuyển đổi

Video quảng cáo mới của Mira Beauty đạt hai triệu lượt xem và cả nhóm marketing ăn mừng. Đến thứ Sáu, shop đếm lại số đơn đến từ video này và chỉ có ba mươi mốt đơn. Từ một lượt xem đến một đơn hàng còn nhiều bước, và bước nào cũng đo được.

Trong bài này, bạn học cách đọc phễu marketing để tìm bước đang có vấn đề, làm quen với sáu chỉ số quảng cáo thường gặp nhất, và kiểm tra xem một chiến dịch có thật sự kiếm được tiền không.

## Phễu marketing

Ở mỗi bước, một phần khách sẽ rời đi. Điều này bình thường. Việc của bạn là tìm ra bước nào mất nhiều khách hơn mọi khi.

![Phễu marketing và bước yếu](/lessons/mkt-channels-funnel/funnel.vi.svg)

| Bước | Số lượng | Tỷ lệ so với bước trước |
|---|---|---|
| Impressions (quảng cáo hiển thị) | 500.000 | |
| Click | 5.000 | 1,0% |
| Xem trang sản phẩm | 4.000 | 80% |
| Thêm vào giỏ | 800 | 20% |
| Đặt hàng | 100 | 12,5% |

Giả sử tháng trước 25% giỏ hàng trở thành đơn, tháng này chỉ còn 12,5%, trong khi quảng cáo và trang sản phẩm không đổi. Vậy vấn đề nằm ở trang thanh toán. Có thể phí giao hàng hiện ra quá muộn, có lỗi khi trả tiền, hoặc khách bị bắt đăng ký tài khoản. Lúc này mua thêm quảng cáo chỉ đưa thêm khách tới đúng chỗ đang hỏng.

Khi dựng phễu, bạn cần đếm cùng một thứ ở mọi bước. Lượt click đếm hành động, còn khách ghé thăm đếm người, và một người có thể click ba lần. Hãy chọn đếm theo người hoặc theo phiên cho toàn bộ phễu, nếu không sẽ có lúc tỷ lệ vượt quá 100%.

## Sáu chỉ số quảng cáo

| Chỉ số | Công thức | Câu hỏi |
|---|---|---|
| CTR | click / impressions | Quảng cáo có hấp dẫn không? |
| CPM | chi phí / impressions × 1.000 | Tệp người xem này có đắt không? |
| CPC | chi phí / click | Một lượt ghé tốn bao nhiêu? |
| CVR | đơn hàng / click | Trang có thuyết phục không? |
| CPA | chi phí / đơn hàng | Một đơn hàng tốn bao nhiêu? |
| ROAS | doanh thu / chi phí | Mỗi đồng chi ra mang về bao nhiêu doanh thu? |

Hãy tính thử với một chiến dịch chi 10 triệu đồng, có 500.000 lượt hiển thị, 5.000 click, 100 đơn và 40 triệu doanh thu. CTR bằng 5.000 / 500.000 = 1%. CPM là 20.000 đồng, tức mỗi nghìn lượt hiển thị tốn chừng đó tiền. CPC bằng 10 triệu / 5.000 = 2.000 đồng. CVR bằng 100 / 5.000 = 2%. CPA bằng 10 triệu / 100 = 100.000 đồng, và ROAS bằng 40 / 10 = 4,0.

Các chỉ số này liên quan với nhau nên bạn có thể tự kiểm tra. CPA luôn bằng CPC chia cho CVR, ở đây là 2.000 / 2% = 100.000 đồng. Nếu không khớp, có con số nào đó đang được lấy từ một phạm vi khác.

## ROAS cao chưa chắc có lãi

ROAS bằng 4 nghĩa là mỗi đồng quảng cáo mang về bốn đồng doanh thu. Muốn biết có lãi hay không, bạn phải biết thêm biên lãi của sản phẩm.

```formula
ROAS hòa vốn = 1 ÷ biên lãi (trước quảng cáo)
Lãi sau quảng cáo = doanh thu × biên lãi − chi phí quảng cáo
```

Lấy hai chiến dịch cùng chi 10 triệu và cùng mang về 40 triệu. Chiến dịch bán serum có biên lãi 30%, nên lãi 40 × 30% − 10 = 2 triệu. Chiến dịch bán máy sấy tóc có biên lãi 20%, nên lỗ 40 × 20% − 10 = −2 triệu. Serum hòa vốn từ ROAS 3,33, còn máy sấy phải đạt 5,0. Nếu cả shop dùng chung một mục tiêu ROAS, những sản phẩm đang lỗ sẽ tiếp tục được chi tiền.

## Tính tỷ lệ cho nhiều chiến dịch

Khi gộp nhiều chiến dịch, bạn cộng từng thành phần trước rồi mới chia. Nếu lấy trung bình của các tỷ lệ, một chiến dịch rất nhỏ sẽ có ảnh hưởng ngang với chiến dịch lớn nhất.

```sql
SELECT channel,
       SUM(clicks) * 100.0 / NULLIF(SUM(impressions), 0) AS ctr_pct,
       SUM(spend) / NULLIF(SUM(orders), 0)              AS cpa,
       SUM(revenue) / NULLIF(SUM(spend), 0)             AS roas
FROM ad_daily
GROUP BY channel;
```

`NULLIF` xử lý những ngày không có click hoặc không có đơn. Chiến dịch chưa có đơn nào thì chưa có CPA, nên để trống sẽ đúng hơn là ghi 0.

Bạn cũng dễ nhầm CPA với **CAC**. CPA tính trên số đơn, còn CAC tính trên số khách mới. Nếu một nửa số đơn đến từ khách cũ thì CAC cao gấp đôi CPA. Ngoài ra, một click hôm nay có thể thành đơn vào tuần sau, nên đừng vội kết luận về chiến dịch vừa chạy hôm qua.

> [!TRY]
>
> Shop đang chạy hai chiến dịch sau. Nếu phải dừng một chiến dịch, bạn chọn chiến dịch nào?
>
> | Chiến dịch | Chi phí | Số đơn | Doanh thu | Biên lãi |
> |---|---|---|---|---|
> | Son | 20 tr | 250 | 50 tr | 50% |
> | Nước hoa | 20 tr | 50 | 60 tr | 30% |

> [!ANSWER]
>
> Son có ROAS 2,5 và lãi 50 × 50% − 20 = 5 triệu. Nước hoa có ROAS 3,0 nhưng lỗ 60 × 30% − 20 = −2 triệu. Chiến dịch có ROAS cao hơn lại là chiến dịch đang lỗ, nên nước hoa là ứng viên để dừng.
>
> Trước khi dừng hẳn, bạn nên xem khách mua nước hoa có quay lại mua thêm không. Nếu có, phần lỗ ban đầu có thể được bù lại.

## Tóm lại

Hãy tìm bước yếu nhất trong phễu trước khi mua thêm quảng cáo. So ROAS với mức hòa vốn của từng sản phẩm thì mới biết chiến dịch có lãi không. Khi gộp số liệu, bạn cộng trước rồi chia sau.
