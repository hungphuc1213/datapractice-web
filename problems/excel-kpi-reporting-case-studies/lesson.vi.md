# Báo cáo KPI & tình huống kinh doanh

KPI là con số mà ai đó dùng để ra quyết định. Công thức hiếm khi khó; cái hay sai là **định nghĩa**: sai mẫu số, sai kỳ, lệch ranh giới một đơn vị, lấy trung bình của các tỷ lệ. Chủ đề này giúp bạn định nghĩa đúng.

## 1. Mọi tỷ lệ đều có mẫu số

| KPI | Công thức | Lỗi thường gặp |
|---|---|---|
| Tỷ lệ chuyển đổi | số đơn ÷ lượt truy cập | đảo ngược |
| Giá trị đơn trung bình (AOV) | doanh thu ÷ số đơn | doanh thu ÷ lượt truy cập (= doanh thu trên mỗi lượt truy cập) |
| Tăng trưởng | hiện tại ÷ kỳ trước − 1 | chia cho giá trị hiện tại |
| Mức hoàn thành chỉ tiêu | thực tế ÷ chỉ tiêu | chỉ tiêu ÷ thực tế |
| Biên lợi nhuận | (doanh thu − chi phí) ÷ **doanh thu** | ÷ chi phí (đó là markup) |
| Tỷ lệ rời bỏ | số người rời ÷ số khách **đầu kỳ** | ÷ số khách cuối kỳ |
| CAC | chi phí marketing ÷ số khách **mới** | ÷ số đơn |
| ROAS | doanh thu ÷ chi phí marketing | đảo ngược |

Hãy đọc to lên: "chuyển đổi = số đơn **trên tổng** lượt truy cập". Từ đứng sau "trên tổng" là mẫu số.

## 2. Tính tổng trước, rồi mới tính tỷ lệ

Tỷ lệ cả năm là tỷ số giữa các tổng cả năm, không phải trung bình các tỷ lệ tháng:

![Tỷ lệ của tổng và trung bình các tỷ lệ](/lessons/excel-kpi-reporting-case-studies/ratio-of-totals.svg)

```text
=ROUND(SUM(orders)/SUM(visitors),4)          đúng: có trọng số theo lượng truy cập
=AVERAGE(orders/visitors)                    sai: tháng vắng nặng ký như tháng đông
```

## 3. Kỳ và so sánh

```text
=ROUND(D3/D2-1,4)                     so với tháng trước (tham chiếu tương đối, kéo xuống)
=ROUND(C2/F2-1,4)                     so với năm trước
=IFERROR(ROUND(C2/F2-1,4),"New")      không có gốc -> gắn nhãn, đừng hiện #DIV/0!
```

Thay đổi tuyệt đối (chênh lệch) và thay đổi tương đối (tăng trưởng) trả lời hai câu hỏi khác nhau; hãy báo cáo cả hai.

## 4. Ngưỡng và trạng thái

![Ngưỡng trạng thái KPI](/lessons/excel-kpi-reporting-case-studies/status-thresholds.svg)

```text
=IF(B2>=1,"On target",IF(B2>=0.9,"Close","Behind"))
=IF(AND(cac<=settings!$B$2, roas>=settings!$C$2),"Scale","Fix")
```

Ngưỡng nằm ở ô settings (tham chiếu tuyệt đối), ranh giới được tính vào trừ khi định nghĩa nói khác, và quyết định cần hai điều kiện thì dùng AND.

## 5. Xếp hạng và mức độ tập trung

```text
=RANK.EQ(C2,$C$2:$C$9,0)                                 1 = lớn nhất
=LARGE($C$2:$C$9,1)+LARGE($C$2:$C$9,2)+LARGE($C$2:$C$9,3)  top 3, dù chúng nằm ở đâu
=INDEX(tháng, MATCH(MAX(doanh_thu), doanh_thu, 0))        giá trị lớn nhất xảy ra KHI NÀO
```

Tỷ trọng Pareto (top 3 ÷ tổng) cho thấy doanh nghiệp phụ thuộc tới mức nào vào vài cửa hàng, khách hàng hay sản phẩm.

## 6. Trước khi gửi bộ báo cáo KPI

1. Ghi định nghĩa của từng KPI bên cạnh nó (tử số, mẫu số, kỳ).
2. Tự tính tay một dòng để kiểm tra.
3. Kiểm tra các tổng: tỷ trọng cộng lại 100%, customers_end bằng số đầu kỳ của tháng sau.
4. Chỉ làm tròn ở bước cuối, tới độ chính xác người đọc cần (4 chữ số cho tỷ lệ hiển thị dạng %).
5. Tìm các trường hợp không có gốc (cửa hàng mới, không có đơn) và quyết định cách hiển thị chúng.
