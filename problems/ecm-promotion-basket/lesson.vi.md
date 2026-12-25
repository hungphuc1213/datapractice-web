# Khuyến mãi và giỏ hàng

"Khuyến mãi cuối tuần bán được 900 gói thay vì 500, thành công lớn!" Rồi có người ngồi tính lại lợi nhuận: 16 triệu thay vì 20 triệu như mọi tuần. Cả team vất vả hơn để kiếm được ít tiền hơn.

Bài này hướng dẫn bạn đánh giá một chương trình khuyến mãi cho đúng, tính số lượng phải bán để hòa vốn trước khi chạy, và tìm những sản phẩm hay được mua cùng nhau.

## Nếu không khuyến mãi thì bán được bao nhiêu?

Muốn biết khuyến mãi có tác dụng hay không, bạn cần một mốc để so sánh. Mốc này gọi là **baseline**, tức lượng bán dự kiến nếu không có chương trình. Cách đơn giản là lấy trung bình của cùng thứ trong các tuần trước. Tốt hơn nữa là so với một nhóm khách không nhìn thấy ưu đãi.

![Doanh số so với baseline](/lessons/ecm-promotion-basket/baseline.vi.svg)

Giả sử bốn thứ Bảy gần nhất bán được 480, 510, 520 và 490 gói, vậy baseline là 500. Thứ Bảy có khuyến mãi bán 900 gói, trông như tăng thêm 400. Nhưng thứ Bảy sau đó chỉ bán được 420, hụt 80 gói so với bình thường, vì nhiều khách đã mua sớm để dành. Tác động thật của chương trình là 400 − 80 = 320 gói.

Hiện tượng khách mua sớm này gọi là **pull-forward**, nên khi đánh giá bạn phải nhìn cả những tuần sau khuyến mãi. Một hiện tượng khác cũng hay gặp là **cannibalisation**: sản phẩm giảm giá lấy mất doanh số của sản phẩm bên cạnh.

## Khuyến mãi có lãi không?

```formula
lợi nhuận có khuyến mãi    = số bán khuyến mãi × (giá khuyến mãi − giá vốn) − chi phí cố định
lợi nhuận không khuyến mãi = baseline × (giá thường − giá vốn)
incremental profit         = phần chênh lệch
```

Phần dễ bị quên nhất là những khách đằng nào cũng mua. Họ vốn sẵn sàng trả giá thường, nhưng nhờ chương trình mà cũng được giảm giá.

Lấy một sản phẩm giá 100, giá vốn 60, giảm giá 20%. Lãi mỗi gói từ 40 còn 20, nên bạn phải bán gấp đôi chỉ để giữ nguyên lợi nhuận cũ. Trước mọi chương trình, bạn nên tính sẵn con số hòa vốn này:

```formula
Số lượng cần bán = baseline × lãi mỗi đơn vị bình thường ÷ lãi mỗi đơn vị khi khuyến mãi
```

Biên lãi càng mỏng thì giảm giá càng rủi ro. Với sản phẩm chỉ lãi 20%, giảm giá 10% đã làm phần lãi mất đi một nửa.

## Sản phẩm nào hay được mua cùng nhau?

Phân tích giỏ hàng dùng ba chỉ số:

| Chỉ số | Câu hỏi | Công thức |
|---|---|---|
| Support | Cặp này xuất hiện nhiều không? | đơn có A và B / mọi đơn |
| Confidence | Khi mua A, bao nhiêu phần có mua B? | đơn có A và B / đơn có A |
| Lift | Có nhiều hơn ngẫu nhiên không? | confidence / tỷ trọng đơn có B |

Hãy tính thử với bánh mì và mứt trong 1.000 đơn. Bánh mì có trong 200 đơn, mứt có trong 80 đơn, và 40 đơn có cả hai. Support bằng 40 / 1.000 = 4%. Confidence từ bánh mì sang mứt bằng 40 / 200 = 20%. Bình thường chỉ 8% số đơn có mứt, nên lift bằng 20% / 8% = 2,5. Nghĩa là khách mua bánh mì có khả năng mua mứt cao gấp 2,5 lần khách trung bình, và đặt hai món cạnh nhau là hợp lý.

Vì sao cần lift mà không dừng ở confidence? Thử nhìn sang sữa, món có mặt trong 60% giỏ hàng. Nếu 60% khách mua bánh mì cũng mua sữa thì lift chỉ bằng 1. Họ mua sữa vì ai cũng mua sữa, bánh mì không liên quan gì. Lift trên 1 cho thấy hai sản phẩm hay đi cùng nhau, dưới 1 cho thấy chúng thay thế nhau.

Khi số đơn còn ít, lift dao động rất mạnh. Bạn nên đặt trước số đơn tối thiểu rồi mới đọc kết quả.

## Dùng kết quả như thế nào?

Hai sản phẩm có lift cao và đều lãi tốt thì có thể gộp thành combo. Nếu một trong hai là món ai cũng mua sẵn thì không cần giảm giá món đó. Còn hai sản phẩm có lift dưới 1 thì đừng khuyến mãi trong cùng một tuần, vì chúng sẽ tranh khách của nhau.

Lift chỉ cho biết hai món hay đi cùng nhau, chưa chứng minh món này khiến khách mua món kia. Bạn nên thử combo trên một phần khách trước khi triển khai rộng.

> [!TRY]
>
> Một sản phẩm giá 50, giá vốn 30, được giảm giá 10%. Baseline là 300 sản phẩm, chương trình bán được 380. Bạn so sánh lợi nhuận hai trường hợp, rồi tìm số lượng hòa vốn.

> [!ANSWER]
>
> Không khuyến mãi, shop lãi 300 × 20 = 6.000. Có khuyến mãi, giá bán còn 45 nên shop lãi 380 × 15 = 5.700. Số lượng tăng 27% nhưng lợi nhuận lại giảm 300.
>
> Để hòa vốn, shop phải bán 300 × 20 / 15 = 400 sản phẩm.

## Tóm lại

Muốn đánh giá khuyến mãi, bạn phải có baseline, nhìn cả những tuần sau đó, và tính luôn phần giảm giá cho khách vốn đã định mua. Khi đọc lift, hãy xem kèm số đơn phía sau nó để biết con số có đáng tin không.
