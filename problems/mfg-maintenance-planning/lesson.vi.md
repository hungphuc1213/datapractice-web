# Bảo trì và kế hoạch sản xuất

Khách đặt 300 chiếc xe mỗi ngày, còn nhà máy chưa bao giờ làm quá 245 chiếc. Giám đốc định mua thêm một buồng sơn giá 2 tỷ. Một analyst cầm đồng hồ đi đo thời gian ở bốn trạm và phát hiện chỗ chậm nhất là trạm lắp ráp, khâu sơn không phải nguyên nhân.

Bài này giúp bạn đánh giá độ tin cậy của máy móc, tìm ra trạm đang giới hạn sản lượng của cả chuyền, và kiểm tra xem kế hoạch sản xuất có được thực hiện đúng không.

## Máy hay hỏng hay sửa lâu?

| Chỉ số | Công thức | Câu hỏi |
|---|---|---|
| MTBF | thời gian chạy / số lần hỏng | Chạy được bao lâu thì hỏng? |
| MTTR | thời gian sửa / số lần sửa | Mỗi lần sửa mất bao lâu? |

```formula
Availability kỹ thuật = MTBF ÷ (MTBF + MTTR)
```

Hai máy có thể dừng cùng một khoảng thời gian nhưng cần cách xử lý khác nhau. Trong ví dụ sau, cả hai đều chạy 400 giờ và dừng 20 giờ:

| | Số lần hỏng | MTBF | MTTR | Availability |
|---|---|---|---|---|
| Máy ép | 20 | 20 giờ | 1 giờ | 95,2% |
| Máy hàn | 2 | 200 giờ | 10 giờ | 95,2% |

Máy ép hỏng liên tục nhưng sửa nhanh, nên cần tìm nguyên nhân gốc và bảo trì định kỳ. Máy hàn hiếm khi hỏng nhưng mỗi lần sửa mất 10 giờ, nên cần trữ sẵn phụ tùng và đào tạo người sửa.

Khi đếm số lần hỏng, bạn chỉ tính những lần dừng ngoài kế hoạch. Nếu tính cả lần thay dầu định kỳ, máy được chăm sóc kỹ sẽ trông tệ hơn máy bị bỏ mặc.

## Takt time và cycle time

```formula
Takt time = thời gian làm việc có sẵn ÷ nhu cầu của khách
```

Giả sử mỗi ngày có 450 phút làm việc, tức 27.000 giây, và khách cần 300 chiếc xe. **Takt time** bằng 27.000 / 300 = 90 giây. Để kịp đơn hàng, cứ 90 giây phải có một chiếc xe hoàn chỉnh ra khỏi chuyền.

Takt time do nhu cầu của khách quyết định. Thời gian mà một trạm thật sự cần cho mỗi sản phẩm thì gọi là **cycle time**. Trạm nào có cycle time dài hơn takt time sẽ không theo kịp.

## Tìm điểm nghẽn

| Trạm | Cycle time | So với takt 90 giây |
|---|---|---|
| Hàn | 70 giây | đạt |
| Sơn | 85 giây | đạt, còn ít dư địa |
| Lắp ráp | 110 giây | quá chậm |
| Kiểm tra | 60 giây | đạt |

![Cycle time so với takt time](/lessons/mfg-maintenance-planning/bottleneck.vi.svg)

Trạm chậm nhất quyết định sản lượng của cả chuyền, và được gọi là **bottleneck** hay điểm nghẽn.

```formula
Công suất của chuyền = thời gian có sẵn ÷ cycle time của bottleneck
```

Ở đây lắp ráp mất 110 giây, nên công suất là 27.000 / 110 = 245 chiếc, đúng bằng con số nhà máy đang đạt. Nếu mua buồng sơn giá 2 tỷ, khâu sơn nhanh hơn nhưng cả chuyền vẫn làm 245 chiếc. Trong khi đó, chỉ cần chuyển 20 giây công việc từ lắp ráp sang kiểm tra, lắp ráp còn 90 giây, kiểm tra thành 80 giây, và công suất lên 300 chiếc. Chi phí là một cái bàn và một ngày đào tạo.

Khi đi xem xưởng, bạn có thể nhận ra điểm nghẽn bằng mắt: bán thành phẩm dồn lại ngay trước nó, còn trạm phía sau thì ngồi chờ. Sau mỗi lần cải tiến, bạn nên đo lại, vì điểm nghẽn sẽ chuyển sang trạm khác.

## Kế hoạch có được thực hiện không?

![Schedule attainment theo từng sản phẩm](/lessons/mfg-maintenance-planning/attainment.vi.svg)

```formula
Schedule attainment = Σ min(thực tế, kế hoạch) ÷ Σ kế hoạch
```

**Schedule attainment** so kết quả với kế hoạch theo từng sản phẩm. Làm dư mẫu này không bù được cho mẫu khác bị thiếu, nên phần dư không được tính.

| Dòng xe | Kế hoạch | Thực tế | Được tính |
|---|---|---|---|
| City | 100 | 150 | 100 |
| Mountain | 100 | 50 | 50 |
| Tổng | 200 | 200 | 150 |

Nhìn tổng thì nhà máy làm đủ 200 trên 200 chiếc. Tính theo từng dòng xe thì chỉ đạt 150 / 200 = 75%. Khách vẫn đang chờ 50 chiếc mountain, còn 50 chiếc city không ai đặt thì nằm trong kho.

```sql
SELECT week,
       SUM(LEAST(actual_qty, plan_qty)) * 100.0 / NULLIF(SUM(plan_qty), 0) AS attainment_pct
FROM production_plan
GROUP BY week;
```

> [!TRY]
>
> Mỗi ngày có 400 phút làm việc, khách cần 200 sản phẩm. Trạm A mất 100 giây, B mất 130 giây, C mất 90 giây. Bạn tính takt time và công suất. Nếu làm trạm A nhanh hơn 20% thì có kịp đơn không?

> [!ANSWER]
>
> Takt time = 24.000 / 200 = 120 giây. Trạm B cần 130 giây nên công suất = 24.000 / 130 = 184 sản phẩm, thiếu 16.
>
> Làm trạm A nhanh hơn không giúp được gì, vì B vẫn là điểm nghẽn. Nếu chuyển 15 giây công việc từ B sang C, trạm B còn 115 giây, trạm C thành 105 giây. Công suất lên 208 sản phẩm và kịp đơn hàng.

## Tóm lại

MTBF cho biết bao lâu máy hỏng một lần, MTTR cho biết mỗi lần sửa mất bao lâu, và mỗi con số dẫn tới một cách xử lý riêng. Sản lượng của chuyền do trạm chậm nhất quyết định, nên hãy đầu tư vào đó trước. Khi đánh giá kế hoạch, bạn tính theo từng sản phẩm thay vì chỉ nhìn tổng.
