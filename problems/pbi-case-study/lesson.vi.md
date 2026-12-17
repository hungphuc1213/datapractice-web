# Chia sẻ & Case study

Chủ đề cuối gom mọi thứ lại: lưu và chia sẻ report, rồi tự dựng trang **Sales Overview 2025** cho UrbanCart, từ measure tới bố cục, theo yêu cầu của "CEO".

## Bài 23. Lưu và chia sẻ

| Cách | Làm thế nào | Người nhận cần |
|---|---|---|
| **File .pbix** | File → Save | Power BI Desktop để mở |
| **PDF** | File → **Export → Export to PDF** | Trình đọc PDF (không lọc được) |
| **PowerPoint** | Cần Power BI Service (Export → PowerPoint) | Tài khoản Power BI |
| **Publish** | Home → **Publish** lên một workspace của Power BI Service | Tài khoản Power BI trong cùng tổ chức (hoặc link được chia sẻ) |

Một số lưu ý:

- File `.pbix` chứa cả dữ liệu đã nạp: đừng gửi file chứa dữ liệu nhạy cảm cho người không được xem.
- Đường dẫn tới file nguồn (CSV, Excel) được lưu cố định. Khi gửi `.pbix` cho người khác, họ cần sửa lại đường dẫn: **Transform data → Data source settings → Change Source**.
- **Publish là phần tùy chọn trong khóa:** Power BI Service yêu cầu email công ty hoặc trường học, không nhận Gmail / Outlook.com. Nếu công ty bạn có Power BI, hãy thử publish report của case study lên **My workspace** và xem trên điện thoại bằng app Power BI Mobile.

> **[Ảnh cần chụp]** Menu File → Export với Export to PDF.

## Bài 24. Case study: Sales Overview 2025

**Brief từ CEO:** "Tôi cần một trang duy nhất cho buổi họp tổng kết năm: năm 2025 ta bán được bao nhiêu, xu hướng theo tháng so với năm trước, ngành hàng và thành phố nào dẫn đầu, khách mua qua kênh nào. Chỉ tính đơn đã hoàn tất."

### Bước 1. Measure cần có

Tận dụng các measure của chủ đề 4, thêm ba measure cho đơn hoàn tất:

```dax
Completed Orders = CALCULATE ( [Total Orders], fact_orders[status] = "Completed" )
Completed Cost = CALCULATE ( [Total Cost], fact_orders[status] = "Completed" )
AOV (Completed) = DIVIDE ( [Revenue], [Completed Orders] )
Margin % (Completed) = DIVIDE ( [Revenue] - [Completed Cost], [Revenue] )
Channel % = DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_channel ) ) )
```

Nguyên tắc: tử số và mẫu số phải tính trên **cùng một tập đơn**. Lấy doanh thu đơn hoàn tất chia cho mọi đơn sẽ làm AOV thấp hơn thực tế.

### Bước 2. Dựng trang theo bố cục ở chủ đề 5

1. **Page filter:** `dim_date[Year]` = 2025 (Filters on this page).
2. **Hàng KPI:** bốn card `Revenue`, `Completed Orders`, `AOV (Completed)`, `Margin % (Completed)`. → Case study 1.
3. **Xu hướng:** line chart, trục X là `dim_date[Month]`, giá trị là `[Revenue]` và `[Revenue LY]`; thêm `[Revenue YoY %]` vào Tooltips. → Case study 2.
4. **Phân rã:** bar chart `[Revenue]` theo `dim_product[category]` và theo `dim_customer[city]`, sắp giảm dần; donut hoặc bar 100% cho `[Channel %]` theo `dim_channel[channel_name]`. → Case study 3.
5. **Hoàn thiện:** tiêu đề trang, slicer Channel, tiêu đề visual nói được kết luận, căn lưới.

> **[Ảnh cần chụp]** Trang Sales Overview 2025 hoàn chỉnh.

### Bước 3. Tự kiểm tra trước khi nộp

- [ ] Mọi visual đều đang lọc năm 2025 và chỉ tính đơn Completed.
- [ ] Các tháng trên line chart đúng thứ tự 1 → 12.
- [ ] Tỷ trọng các kênh cộng lại bằng 100%.
- [ ] Bar chart sắp giảm dần và đọc giá trị, không đoán bằng mắt khi hai cột gần bằng nhau.
- [ ] Mỗi visual có tiêu đề nói được một kết luận.

### Đọc kết quả như một DA

Trả lời được các con số mới là một nửa. Trước buổi họp, hãy viết ba câu cho CEO: năm 2025 tăng trưởng bao nhiêu và tháng nào đóng góp nhiều nhất; ngành hàng nào chiếm tỷ trọng lớn; kênh nào đang tăng. Đó là bước chuyển từ "làm report" sang "kể câu chuyện bằng dữ liệu", nội dung của khóa Data Storytelling.
