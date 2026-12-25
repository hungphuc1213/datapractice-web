# Chi phí, BOM và yield

Một chiếc xe đạp đáng lẽ tốn 2,7 triệu đồng để sản xuất, nhưng tháng 6 lại tốn 2,95 triệu. Phòng mua hàng nói xưởng lãng phí nguyên liệu. Xưởng nói phòng mua hàng mua quá đắt. Chỉ cần mười phút phân tích là biết ai đúng, và thường thì mỗi bên đều có một phần trách nhiệm.

Trong bài này, bạn học cách tính nguyên liệu cho một đơn hàng, tính thêm phần hao hụt để giao đủ hàng, và tách chênh lệch chi phí thành phần do giá và phần do lượng dùng.

## Tính nguyên liệu từ BOM

**BOM** (bill of materials) là danh sách những thứ cần có để làm ra một sản phẩm. Danh sách này thường có nhiều cấp.

![Bung BOM qua hai cấp](/lessons/mfg-cost-yield/bom.vi.svg)

| Sản phẩm | Linh kiện | Số lượng |
|---|---|---|
| Xe đạp | Khung | 1 |
| Xe đạp | Bánh xe | 2 |
| Bánh xe | Vành | 1 |
| Bánh xe | Nan hoa | 32 |

Muốn biết 500 chiếc xe cần bao nhiêu nan hoa, bạn đi theo từng cấp và nhân lên: 500 xe × 2 bánh × 32 nan = 32.000 nan hoa. Chỉ cần quên hệ số 2 của bánh xe là chuyền sẽ hết nan hoa giữa chừng.

Trong SQL, mỗi cấp tương ứng với một phép join. Nếu không biết trước có bao nhiêu cấp, bạn dùng truy vấn đệ quy.

```sql
SELECT c.component, SUM(o.qty * w.quantity * c.quantity) AS needed
FROM orders o
JOIN bom w ON w.parent = o.product      -- từ xe đạp xuống bánh xe
JOIN bom c ON c.parent = w.component    -- từ bánh xe xuống nan hoa, vành
GROUP BY c.component;
```

## Tính thêm phần hao hụt

**Yield** là tỷ lệ sản phẩm đạt trên số sản phẩm bắt đầu làm.

```formula
Yield = sản phẩm đạt ÷ sản phẩm bắt đầu
Số lượng cần bắt đầu = số lượng cần ÷ yield (làm tròn lên)
```

Giả sử bạn cần 1.000 khung đạt và yield là 92%. Nhiều người cộng thêm 8%, tức làm 1.080 khung, nhưng 1.080 × 0,92 chỉ được 994 khung, vẫn thiếu sáu. Cách đúng là chia: 1.000 / 0,92 = 1.086,96, làm tròn lên 1.087 khung.

Nếu sản phẩm đi qua nhiều công đoạn, bạn nhân các yield lại trước. Với hai công đoạn 95% và 98%, yield chung là 0,931, nên cần bắt đầu 1.075 khung.

## Chênh lệch do giá hay do lượng dùng?

![Price variance và usage variance](/lessons/mfg-cost-yield/variance.vi.svg)

```formula
Price variance = (giá thực tế − giá chuẩn) × lượng thực tế
Usage variance = (lượng thực tế − lượng chuẩn) × giá chuẩn
```

Kết quả dương nghĩa là tốn hơn dự kiến. Lượng chuẩn được tính theo số sản phẩm thực tế đã làm ra, đừng dùng số trong kế hoạch.

Lấy ví dụ nhôm cho 1.000 khung xe. Theo chuẩn, mỗi khung dùng 3,0 kg với giá 90.000 đồng một kg, tổng cộng 270 triệu. Thực tế xưởng dùng 3.200 kg với giá 95.000 đồng, hết 304 triệu, cao hơn 34 triệu.

Phần do giá là (95.000 − 90.000) × 3.200 = 16 triệu, thuộc về phòng mua hàng. Phần do lượng dùng là (3.200 − 3.000) × 90.000 = 18 triệu, thuộc về xưởng. Cộng lại đúng bằng 34 triệu, vậy là cả hai bên đều nói đúng một phần.

Hai phần này đôi khi liên quan với nhau. Phòng mua hàng có thể chọn loại ống rẻ hơn và tiết kiệm được 10 triệu, nhưng ống dễ cong nên xưởng phải bỏ nhiều hơn, tốn thêm 25 triệu. Nếu chỉ nhìn một phía, bạn sẽ khen một quyết định làm công ty mất 15 triệu.

## Phế phẩm tốn bao nhiêu?

Một sản phẩm bị bỏ còn mang theo toàn bộ công sức đã làm trước đó, nên phát hiện lỗi càng muộn thì càng tốn:

| Bị loại sau bước | Nguyên liệu | Công đã làm | Thiệt hại mỗi khung |
|---|---|---|---|
| Cắt | 270.000 | 30.000 | 300.000 |
| Hàn | 270.000 | 130.000 | 400.000 |
| Sơn | 300.000 | 220.000 | 520.000 |

Vì vậy nên kiểm tra ngay trước những công đoạn tốn kém như sơn, thay vì chỉ kiểm tra ở cuối chuyền.

> [!TRY]
>
> Tháng này xưởng làm 800 khung. Theo chuẩn, mỗi khung dùng 0,5 kg sơn với giá 40.000 đồng một kg. Thực tế xưởng dùng 420 kg với giá 38.000 đồng. Bạn tính phần chênh lệch do giá, do lượng dùng và tổng cộng.

> [!ANSWER]
>
> Lượng chuẩn là 800 × 0,5 = 400 kg.
>
> Phần do giá là (38.000 − 40.000) × 420 = −840.000 đồng, tức tiết kiệm được. Phần do lượng dùng là (420 − 400) × 40.000 = 800.000 đồng, tức tốn thêm. Tổng cộng −40.000 đồng.
>
> Tổng gần bằng 0 nên trông như không có chuyện gì, nhưng thật ra có hai thay đổi đang che lấp nhau. Có thể loại sơn rẻ hơn phủ kém hơn nên xưởng phải dùng nhiều hơn.

## Tóm lại

Để tính nguyên liệu, bạn nhân qua từng cấp của BOM. Để đủ hàng giao, bạn chia số cần cho yield rồi làm tròn lên. Khi chi phí lệch so với chuẩn, hãy tách thành phần do giá và phần do lượng dùng, rồi kiểm tra hai phần cộng lại có khớp với tổng không.
