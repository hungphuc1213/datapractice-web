# Chi phí vận chuyển và COD

Trong giao hàng, kilomet cuối cùng là kilomet đắt nhất. Tài xế dành phần lớn thời gian để tìm chỗ đỗ xe, gọi điện và chờ khách. Nếu không ai mở cửa thì toàn bộ chi phí đó coi như mất.

Bài này hướng dẫn bạn tính chi phí thật của một kiện hàng giao thành công, tránh một lỗi join làm chi phí tăng lên hàng chục lần, so sánh các hub cho công bằng, và đối soát tiền thu hộ với đơn vị vận chuyển.

## Chi phí cho mỗi đơn giao thành công

![Chi phí mỗi đơn giao thành công](/lessons/scm-transport-cod/cost-per-delivery.vi.svg)

```formula
Cost per delivery = tổng chi phí tuyến / số kiện thật sự giao được
```

Mẫu số là số kiện giao được. Nếu chia cho mọi điểm dừng, những lần giao thất bại cũng được tính như đã hoàn thành công việc và chi phí trông thấp hơn thực tế.

Giả sử một tuyến tốn 900.000 đồng và có 30 điểm dừng. Nếu 60% giao thành công, tài xế giao được 18 kiện, mỗi kiện tốn 50.000 đồng. Khi công ty gọi điện xác nhận trước, tỷ lệ thành công lên 80%, tức 24 kiện, và chi phí mỗi kiện còn 37.500 đồng. Vẫn chiếc xe, tài xế và lượng xăng ấy mà rẻ hơn 25%.

Vì vậy tỷ lệ giao thành công ngay lần đầu (**first-attempt success rate**) là chỉ số đáng theo dõi nhất. Kiện giao hụt sẽ phải giao lại hai, ba lần, rồi có khi còn phải chở ngược về cho người bán. Những việc nhỏ như xác nhận số điện thoại, hẹn khung giờ hay nhắn tin trước khi đến đều giúp ích.

## Một lỗi join rất tốn kém

Chi phí được ghi theo tuyến, còn kết quả giao hàng ghi theo điểm dừng. Nếu join hai bảng rồi mới cộng, chi phí của một tuyến sẽ lặp lại ở mọi điểm dừng. Tuyến 900.000 đồng với 30 điểm dừng sẽ thành 27 triệu đồng. Lỗi này gọi là **fan-out**.

Cách tránh là tổng hợp mỗi bảng ở đúng cấp của nó trước, sau đó mới join các kết quả:

```sql
SELECT hub, SUM(route_cost) AS cost   -- một dòng mỗi tuyến
FROM routes
GROUP BY hub;
```

Khi thấy chi phí mỗi kiện cao gấp vài chục lần bình thường, bạn nên kiểm tra phép join đầu tiên.

## So sánh các hub

Hai yếu tố ảnh hưởng nhiều đến chi phí là độ đầy của xe và khoảng cách giữa các điểm dừng.

**Load factor** là phần sức chứa được sử dụng. Một xe tốn 1,2 triệu đồng mỗi ngày và chở được 10 m³. Chở đầy thì mỗi m³ tốn 120.000 đồng. Chỉ chở 6 m³ thì mỗi m³ tốn 200.000 đồng, vì xe vẫn chạy từng ấy đường.

Mật độ giao hàng là số điểm dừng trên mỗi kilomet hoặc mỗi giờ. Hub nội thành thường có chi phí thấp hơn hub nông thôn đơn giản vì các điểm dừng gần nhau. Vậy nên hãy so những hub cùng loại với nhau, trước khi kết luận team nào làm tốt hơn.

## Đối soát tiền thu hộ

Với đơn COD, tài xế thu tiền của khách, sau đó đơn vị vận chuyển chuyển lại cho shop. Ba số tiền sau phải khớp nhau:

| Số tiền | Nguồn |
|---|---|
| Phải thu | đơn đã giao, không bị trả lại |
| Đã thu | báo cáo của tài xế |
| Đã chuyển | sao kê ngân hàng |

Khi viết query, có hai chỗ cần cẩn thận. Một kiện có thể được trả bằng nhiều lần chuyển khoản, nên bạn cộng các lần này lại trước khi join. Kiện chưa có lần chuyển nào vẫn phải nằm trong danh sách, nên bạn dùng `LEFT JOIN`.

Bạn cũng cần tách khoản chưa đến hạn khỏi khoản quá hạn. Ví dụ đơn vị vận chuyển được trả tiền sau 7 ngày, số tiền tính bằng nghìn đồng:

| Kiện | Đã thu | Các lần chuyển | Đã giao | Trạng thái |
|---|---|---|---|---|
| A | 500 | 300 + 200 | 9 ngày trước | Đã đủ |
| B | 400 | chưa có | 3 ngày trước | Chưa đến hạn |
| C | 700 | 500 | 12 ngày trước | Quá hạn: 200 |

Nếu báo cáo chỉ ghi "thiếu 600", hai bên sẽ tranh cãi về kiện B dù chưa ai phải trả khoản đó. Khoản thật sự cần đòi là 200 của kiện C. Khi danh sách dài, bạn xử lý những khoản lâu nhất và lớn nhất trước.

> [!TRY]
>
> Hub P tốn 20 triệu, có 800 điểm dừng, giao được 500 kiện. Hub Q tốn 24 triệu, có 800 điểm dừng, giao được 720 kiện. Bạn tính chi phí theo điểm dừng và theo kiện giao được, rồi cho biết hub nào làm tốt hơn.

> [!ANSWER]
>
> Tính theo điểm dừng, P tốn 25.000 đồng và Q tốn 30.000 đồng, nên P trông rẻ hơn. Tính theo kiện giao được, P tốn 40.000 đồng còn Q chỉ 33.333 đồng.
>
> Q làm tốt hơn vì giao thành công 90% số điểm dừng, trong khi P chỉ 62,5%. Trước khi kết luận hẳn, bạn nên kiểm tra hai hub có phục vụ khu vực tương tự nhau không.

## Tóm lại

Chi phí giao hàng nên chia cho số kiện giao thành công. Trước khi join, hãy xem mỗi bảng đang ghi theo tuyến, điểm dừng, kiện hàng hay lần chuyển khoản. Với COD, khoản chênh lệch chỉ đáng lo khi đã quá ngày đến hạn.
