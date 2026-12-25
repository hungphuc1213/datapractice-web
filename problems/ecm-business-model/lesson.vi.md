# Bán lẻ online kiếm tiền thế nào

Lumo Mart công bố tháng kỷ lục với GMV 100 tỷ đồng. Cùng tuần đó, Finance phải xin vay tiền để trả nhà cung cấp. Cả hai chuyện đều có thật, chỉ là mỗi bên đang nhìn vào một con số khác nhau.

Bài này đi theo dòng tiền của một shop online, từ lúc khách bấm đặt hàng đến phần lãi cuối cùng còn lại. Hiểu được dòng tiền này, bạn sẽ biết con số nào nên đưa vào báo cáo, và khi nào bán nhiều hơn lại làm công ty lỗ nhiều hơn.

## Từ GMV đến số tiền giữ lại được

**GMV** (gross merchandise value) là giá trị của mọi thứ khách đã đặt. Từ GMV đến lợi nhuận, mỗi bước lại trừ đi một phần.

![Từ GMV đến contribution margin](/lessons/ecm-business-model/waterfall.vi.svg)

| Mức | Đã trừ những gì | Ai theo dõi |
|---|---|---|
| GMV | Chưa trừ gì, tính cả đơn hủy | Marketing, nhà đầu tư |
| Net revenue | Đơn hủy, voucher, hoàn tiền | Finance |
| Gross profit | Giá vốn hàng bán | Category manager |
| Contribution margin | Phí ship, phí thanh toán, marketing | Người quyết định mở rộng |

Vì có nhiều mức như vậy, bạn nên luôn ghi tên mức bên cạnh con số. Nếu chỉ nói "doanh thu 68 tỷ", người nghe không biết đã trừ những gì.

Hãy thử đi theo một đơn hàng 500.000 đồng:

| Bước | Số tiền | Còn lại |
|---|---|---|
| GMV | 500.000 | 500.000 |
| Voucher | −50.000 | 450.000 = net revenue |
| Giá vốn hàng bán | −330.000 | 120.000 = gross profit |
| Giao hàng 35.000, phí thanh toán 10.000, quảng cáo 40.000 | −85.000 | 35.000 = contribution |

Shop chỉ giữ được 35.000 đồng, tức 7% con số khách nhìn thấy trên màn hình. Nếu đơn này bị hoàn tiền, phí giao hàng và tiền quảng cáo cũng mất theo.

## Nhà bán lẻ và marketplace

Có hai mô hình bán hàng phổ biến. Nhà bán lẻ (1P) mua hàng rồi bán lại, nên doanh thu là số tiền khách trả. Marketplace (3P) kết nối người bán với người mua, nên doanh thu chỉ gồm hoa hồng và phí. Tỷ lệ doanh thu trên GMV của sàn gọi là **take rate**, thường nằm trong khoảng 5% đến 20%.

Giả sử shop X bán theo mô hình 1P và sàn Y theo mô hình 3P, cả hai cùng có GMV 100 tỷ. X ghi nhận doanh thu khoảng 100 tỷ, còn Y thu phí 12% nên chỉ ghi nhận 12 tỷ. Nhìn vào doanh thu, bạn dễ tưởng X lớn gấp tám lần. Khi so hai mô hình, hãy so GMV với GMV và margin với margin.

## Mỗi đơn hàng lãi hay lỗ?

```formula
Contribution margin mỗi đơn = (net revenue − chi phí biến đổi) / số đơn
```

Chi phí biến đổi là những khoản chỉ phát sinh khi có đơn, như giá vốn, giao hàng, phí thanh toán và quảng cáo. Tiền thuê văn phòng và lương không tính vào đây.

Lấy một đơn trị giá 180.000 đồng, lãi gộp 25% tức 45.000. Giao hàng tốn 30.000, phí thanh toán 4.000, quảng cáo 20.000. Tổng chi phí là 54.000, vậy mỗi đơn lỗ 9.000 đồng. Bán gấp mười lần thì cũng lỗ gấp mười lần.

Bây giờ shop chỉ miễn phí giao hàng cho đơn từ 240.000 đồng, và khách mua thêm cho đủ mức này. Lãi gộp tăng lên 60.000, phí thanh toán lên 5.000, các khoản khác giữ nguyên, nên mỗi đơn lãi 5.000 đồng. Chỉ đổi một quy tắc giao hàng mà việc tăng trưởng bắt đầu có lợi.

## Hỏi rõ trước khi phân tích

Trước khi viết query đầu tiên, bạn nên thống nhất với các team bốn điều sau, nếu không dashboard sẽ khó mà khớp nhau:

1. Đơn hàng được tính khi đặt, khi thanh toán hay khi giao xong?
2. Ai trả tiền voucher, sàn hay seller?
3. Hoàn tiền ghi vào ngày đặt hàng hay ngày hoàn?
4. Số tiền đã gồm VAT và phí ship chưa?

Khi viết query, cần để ý một đơn có thể được hoàn tiền nhiều lần, nên phải gộp về mỗi đơn một dòng rồi mới join:

```sql
-- Đưa về một dòng mỗi đơn rồi mới join: một đơn có thể có nhiều lần hoàn
SELECT order_id, SUM(amount) AS refunded
FROM refunds
GROUP BY order_id;
```

> [!TRY]
>
> Tháng 6, một shop có GMV 200 tỷ. Đơn hủy chiếm 10% GMV, voucher 8 tỷ, hoàn tiền 12 tỷ, giá vốn 110 tỷ, còn giao hàng, phí và marketing là 45 tỷ. Bạn tính contribution margin của shop.

> [!ANSWER]
>
> Net revenue = 200 − 20 − 8 − 12 = 160 tỷ. Gross profit = 160 − 110 = 50 tỷ. Contribution margin = 50 − 45 = 5 tỷ, bằng 2,5% GMV.
>
> Phần lãi này rất mỏng. Chỉ cần hoàn tiền tăng thêm 5 tỷ là không còn đồng nào.

## Tóm lại

GMV cho biết shop hoạt động nhiều hay ít, còn contribution margin cho biết shop có khỏe hay không. Con số doanh thu nào cũng cần ghi rõ tên và định nghĩa. Nếu từng đơn đang lỗ, bán nhiều hơn sẽ không cứu được.
