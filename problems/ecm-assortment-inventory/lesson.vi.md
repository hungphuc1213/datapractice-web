# Danh mục hàng và tồn kho

Cửa hàng thường mất tiền theo hai cách trái ngược nhau. Món khách cần thì hết, còn món không ai mua lại chiếm chỗ trên kệ. Cả hai có thể xảy ra ngay trong cùng một ngày.

Bài này giúp bạn biết nên dành thời gian cho sản phẩm nào, đọc tình trạng tồn kho qua hai chỉ số, nhận ra khi nào doanh số thấp là do hết hàng, và tìm ra những món đang nằm chết trong kho.

## Phân tích ABC

Bạn sắp sản phẩm theo doanh thu từ cao xuống thấp rồi cộng dồn tỷ trọng. Thường chỉ vài sản phẩm đã gánh phần lớn doanh số, và đó là những món cần được theo dõi kỹ nhất.

| Nhóm | Tỷ trọng cộng dồn | Cách quản lý |
|---|---|---|
| A | đến khoảng 80% | Kiểm đếm thường xuyên, không để hết hàng |
| B | 15% tiếp theo | Áp dụng quy tắc chuẩn |
| C | 5% cuối | Đơn giản hóa, nhập ít lần hoặc bỏ |

Ví dụ cửa hàng có năm sản phẩm với tổng doanh thu 1.000:

| Sản phẩm | Doanh thu | Tỷ trọng cộng dồn | Nhóm |
|---|---|---|---|
| Gạo | 500 | 50% | A |
| Dầu ăn | 250 | 75% | A |
| Cà phê | 130 | 88% | B |
| Nến | 70 | 95% | B |
| Dây buộc | 50 | 100% | C |

Cà phê là sản phẩm làm tỷ trọng cộng dồn vượt qua mốc 80%. Theo quy tắc "nhóm A đến 80%", cà phê thuộc nhóm B, nhưng công ty khác có thể xếp vào A. Vì vậy quy tắc chia nhóm cần được ghi rõ ngay từ đầu.

Bạn cũng nên xếp hạng thêm một lần theo lợi nhuận. Có những sản phẩm thuộc nhóm C về doanh thu nhưng lại nằm ở nhóm A về lợi nhuận.

## Đã bán được bao nhiêu, còn bán được bao lâu?

**Sell-through** cho biết phần hàng đã bán được. **Weeks of cover** cho biết phần còn lại đủ bán trong mấy tuần.

![Sell-through và số tuần tồn](/lessons/ecm-assortment-inventory/stock-matrix.vi.svg)

```formula
sell-through   = số bán / (tồn đầu kỳ + nhập)
weeks of cover = tồn cuối kỳ / lượng bán trung bình tuần
```

Hai chỉ số này nên được đọc cùng nhau. Giả sử tồn đầu kỳ là 200, nhập thêm 100, bán được 240 trong bốn tuần, vậy cuối kỳ còn 60. Sell-through bằng 240 / 300 = 80%, trông rất tốt. Nhưng mỗi tuần cửa hàng bán trung bình 60 cái, nên số hàng còn lại chỉ đủ cho đúng một tuần. Nếu nhà cung cấp cần hai tuần để giao, kệ sẽ trống mất một tuần.

Khi tính lượng bán trung bình, bạn nhớ tính cả những tuần có hàng mà không bán được cái nào. Bỏ qua các tuần này, sản phẩm bán chậm sẽ trông tốt hơn thực tế.

## Khi hết hàng, số liệu không còn phản ánh nhu cầu

Kệ trống thì doanh số bằng 0, nhưng khách vẫn muốn mua. Nếu lấy những ngày này để dự báo, bạn sẽ nhập quá ít và lại hết hàng lần nữa. Cách xử lý là đánh dấu những ngày hết hàng và loại chúng khỏi phép tính trung bình.

Ví dụ một sản phẩm bán 200 cái trong tháng 6 và hết hàng 10 trên 30 ngày. Nếu chia cho 30 ngày, nhu cầu trông như 6,7 cái mỗi ngày. Chia cho 20 ngày có hàng, nhu cầu thật là 10 cái mỗi ngày. Vậy 10 ngày trống đã làm mất khoảng 100 cái, và với mức lãi 15.000 đồng mỗi cái thì cửa hàng mất 1,5 triệu đồng. Phần doanh số không bán được này gọi là **lost sales**.

Để theo dõi thường xuyên, nhiều nơi dùng thêm chỉ số **availability**, là số ngày có hàng chia cho tổng số ngày của mọi sản phẩm.

Bạn cần phân biệt hai loại số 0. Tuần còn hàng mà không bán được thì vẫn tính, vì khách không muốn mua. Tuần hết hàng thì không tính, vì khách không có gì để mua.

## Tìm hàng chết

Hàng chết làm vốn bị chôn lại, chiếm chỗ và cũ dần theo thời gian. Điều trớ trêu là chúng không bao giờ xuất hiện trong bảng bán hàng, vì có bán được đâu mà ghi. Vì vậy query phải bắt đầu từ bảng tồn kho:

```sql
SELECT i.sku, COALESCE(SUM(s.units), 0) AS units_sold
FROM inventory i
LEFT JOIN sales s ON s.sku = i.sku
GROUP BY i.sku;
```

Sau khi có danh sách, bạn cùng team chọn hướng xử lý: chuyển sang cửa hàng khác, giảm giá, gộp combo hoặc trả nhà cung cấp.

> [!TRY]
>
> Trong 9 tuần, một mẫu máy xay bán được 90 cái, trong đó có 3 tuần hết hàng. Tồn cuối kỳ là 45 cái. Bạn tính số tuần tồn theo hai cách, tính mọi tuần và chỉ tính tuần có hàng, rồi cho biết nên dùng cách nào.

> [!ANSWER]
>
> Tính mọi tuần: 90 / 9 = 10 cái mỗi tuần, hàng còn đủ 4,5 tuần. Chỉ tính tuần có hàng: 90 / 6 = 15 cái mỗi tuần, hàng còn đủ 3 tuần.
>
> Nên dùng cách thứ hai, vì ba tuần trống là do thiếu hàng chứ không phải do khách không mua. Nếu tin vào con số 4,5 tuần, bạn sẽ đặt hàng trễ.

## Tóm lại

Phân tích ABC cho biết nên nhìn vào sản phẩm nào trước, còn số tuần tồn cho biết phải làm gì với nó. Khi doanh số bằng 0, hãy kiểm tra xem do khách không mua hay do hết hàng. Muốn tìm hàng chết, bạn bắt đầu từ bảng tồn kho.
