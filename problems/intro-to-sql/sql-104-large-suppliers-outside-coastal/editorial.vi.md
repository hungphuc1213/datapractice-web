## Hướng làm

1. Bắt đầu từ `suppliers` và chọn bốn cột được yêu cầu.
2. Lớn nghĩa là hơn hẳn 200 nhân viên: `employees > 200` (nhà cung cấp có đúng 200 bị loại).
3. Ngoài vùng Coastal: `region <> 'Coastal'`.
4. Cả hai điều kiện phải đúng, nên nối bằng `AND`.

## Câu truy vấn mẫu

```sql
SELECT
    supplier_id,
    supplier_name,
    region,
    employees
FROM suppliers
WHERE employees > 200
  AND region <> 'Coastal';
```

## Lỗi thường gặp

- Dùng >= → nhà cung cấp có đúng 200 nhân viên lọt vào
- Quên điều kiện vùng → nhà cung cấp Coastal xuất hiện
- OR thay cho AND → nhà cung cấp nhỏ ngoài Coastal cũng xuất hiện

## Tự làm lại

Đóng tab này, tự viết lại câu truy vấn trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
