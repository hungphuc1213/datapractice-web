# Chất lượng và SPC

Báo cáo chất lượng của Kova Works liệt kê 38 loại lỗi. Team xử lý tất cả cùng lúc, mỗi tuần một ít, và chẳng có gì khá lên. Rồi có người sắp xếp lại danh sách và nhận ra chỉ ba loại lỗi đã gây ra 83% số vụ.

Bài này hướng dẫn bạn chọn lỗi cần xử lý trước, đo tỷ lệ làm đúng ngay từ đầu, dùng control chart để biết khi nào quy trình thật sự có vấn đề, và kiểm tra xem quy trình có đáp ứng được yêu cầu của khách không.

## Chọn lỗi cần xử lý trước

Phân tích **Pareto** rất đơn giản: sắp các nguyên nhân từ lớn đến nhỏ rồi cộng dồn tỷ trọng.

![Biểu đồ Pareto các loại lỗi](/lessons/mfg-quality-spc/pareto.vi.svg)

| Lỗi | Số lần | Tỷ trọng | Cộng dồn |
|---|---|---|---|
| Trầy sơn | 90 | 45% | 45% |
| Lỏng bu lông | 46 | 23% | 68% |
| Bánh xe lệch | 30 | 15% | 83% |
| Sai nhãn | 20 | 10% | 93% |
| Khác | 14 | 7% | 100% |

Ngoài số lần, bạn nên xếp thêm một lần theo chi phí. Trầy sơn xảy ra 90 lần, mỗi lần đánh bóng lại tốn 20.000 đồng, tổng cộng 1,8 triệu. Nứt khung chỉ xảy ra 6 lần và nằm lẫn trong nhóm "Khác", nhưng mỗi lần tốn 1,5 triệu, tổng cộng 9 triệu. Riêng những lỗi liên quan đến an toàn thì luôn phải xử lý trước, dù số lần nhiều hay ít.

## Bao nhiêu sản phẩm đạt ngay lần đầu?

```formula
First-pass yield (FPY) = sản phẩm đạt không cần sửa ÷ sản phẩm bắt đầu
Rolled throughput yield (RTY) = FPY bước 1 × FPY bước 2 × …
```

Giả sử hàn đạt 95%, sơn đạt 98% và lắp ráp đạt 90%. Từng công đoạn nghe đều ổn, nhưng nhân lại thì chỉ còn 0,95 × 0,98 × 0,90 = 83,8%. Cứ 100 chiếc xe thì 16 chiếc phải sửa ở đâu đó. Báo cáo kiểm tra cuối chuyền vẫn ghi 99%, vì lúc đó xe đã được sửa xong. Công sửa tốn cả thời gian lẫn tiền mà không hiện lên trong báo cáo nào.

Khi cần so những sản phẩm có độ phức tạp khác nhau, người ta dùng **DPMO**, tức số lỗi trên một triệu điểm có thể xảy ra lỗi:

```formula
DPMO = số lỗi ÷ (số sản phẩm × số điểm có thể lỗi mỗi sản phẩm) × 1.000.000
```

Ví dụ 1.200 chiếc xe có 36 lỗi, mỗi xe có 5 điểm kiểm tra. DPMO bằng 36 / 6.000 × 1.000.000 = 6.000.

## Dao động nào là bình thường?

Quy trình nào cũng dao động đôi chút. **Control chart** giúp bạn phân biệt dao động bình thường với dấu hiệu có chuyện xảy ra.

![Control chart với hai loại tín hiệu](/lessons/mfg-quality-spc/control.vi.svg)

```formula
Giới hạn = trung bình ± 3 × độ lệch chuẩn (lấy từ giai đoạn ổn định)
```

Lấy một ống có chiều dài trung bình 50,0 mm và độ lệch chuẩn 0,2 mm, giới hạn kiểm soát là từ 49,4 đến 50,6 mm. Một ống dài 50,3 mm nằm trong giới hạn, bạn cứ để máy chạy tiếp, vì chỉnh máy lúc này chỉ làm dao động tăng thêm. Một ống dài 50,7 mm nằm ngoài giới hạn, bạn cần dừng lại tìm nguyên nhân. Còn nếu tám ống liên tiếp đều dài hơn 50,0 mm, quy trình có lẽ đã lệch đi, dù từng ống vẫn nằm trong giới hạn.

Giới hạn phải được tính từ một giai đoạn đã biết là ổn định. Nếu bạn đưa cả những giá trị bất thường vào, độ lệch chuẩn sẽ tăng, giới hạn giãn rộng ra, và chính những giá trị ấy lại trông như bình thường.

## Ổn định chưa chắc đã đạt yêu cầu

Giới hạn kiểm soát được tính từ quy trình, cho biết quy trình đang làm được gì. Giới hạn kỹ thuật thì do khách hàng đưa ra. Một quy trình có thể rất ổn định mà ngày nào cũng làm ra hàng lỗi. Chỉ số **Cpk** so sánh hai điều này:

```formula
Cpk = số nhỏ hơn giữa (giới hạn trên − trung bình) ÷ 3σ và (trung bình − giới hạn dưới) ÷ 3σ
```

Giả sử khách yêu cầu từ 49,0 đến 51,0 mm, còn quy trình có trung bình 50,4 và độ lệch chuẩn 0,2. Phía trên bằng (51,0 − 50,4) / 0,6 = 1,00, phía dưới bằng (50,4 − 49,0) / 0,6 = 2,33. Cpk lấy số nhỏ hơn là 1,00, thấp hơn mục tiêu thường dùng là 1,33. Mức dao động thật ra không tệ, chỉ là quy trình bị lệch. Chỉnh trung bình về 50,0 thì cả hai phía đều đạt 1,67 mà không cần mua máy mới.

```python
ref = df[df["day"] <= 20]["length_mm"]           # giai đoạn tham chiếu ổn định
mean, sd = ref.mean(), ref.std(ddof=1)
df["signal"] = (df["length_mm"] > mean + 3*sd) | (df["length_mm"] < mean - 3*sd)
cpk = min(51.0 - mean, mean - 49.0) / (3 * sd)
```

> [!TRY]
>
> Một quy trình có trung bình 20,0, độ lệch chuẩn 0,1, khách yêu cầu từ 19,4 đến 20,6. Hôm nay đo được 20,1, 19,8 và 20,35. Bạn tính giới hạn kiểm soát và Cpk. Giá trị nào cần xử lý, và khách hàng có bị ảnh hưởng không?

> [!ANSWER]
>
> Giới hạn kiểm soát là từ 19,7 đến 20,3, nên giá trị 20,35 nằm ngoài và cần tìm nguyên nhân. Cpk = 0,6 / 0,3 = 2,0, rất tốt.
>
> Giá trị 20,35 vẫn nằm trong yêu cầu của khách nên sản phẩm vẫn giao được. Tuy vậy, quy trình đã có gì đó thay đổi, và control chart giúp bạn biết điều này trước khi khách gặp vấn đề.

## Tóm lại

Hãy xếp lỗi theo cả số lần lẫn chi phí, và ưu tiên những lỗi liên quan đến an toàn. Nhân tỷ lệ đạt của các công đoạn để thấy phần sửa hàng mà kiểm tra cuối chuyền bỏ sót. Khi điểm đo nằm trong giới hạn và không có xu hướng lạ, bạn cứ để quy trình chạy. Cuối cùng, dùng Cpk để biết quy trình có đáp ứng được yêu cầu của khách không.
