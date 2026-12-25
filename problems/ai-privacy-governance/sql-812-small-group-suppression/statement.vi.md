# Chia sẻ dữ liệu mà không lộ danh tính

> Khóa: **AI for Data Analyst** · Chủ đề: **Bảo mật dữ liệu và governance** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Kite Commerce muốn dán bảng tổng hợp theo thành phố vào một công cụ AI bên ngoài. Bộ phận bảo mật có quy định: nhóm có quá ít khách thì phải ẩn mức chi tiêu, vì người khác có thể đoán ra khách hàng đứng sau con số.

Vì đang vội, bạn chỉ nhắn cho trợ lý AI một câu:

```prompt-bad
Tính chi tiêu trung bình mỗi khách theo thành phố, ẩn các nhóm nhỏ.
```

Query nó viết đã nằm sẵn trong khung code. Query chạy không báo lỗi, nhưng **kết quả chưa đúng**. Bạn hãy tìm chỗ sai và sửa lại, không cần viết lại từ đầu.

## Dữ liệu

**`purchases`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `purchase_id` | INTEGER | lần mua |
| `customer_id` | INTEGER | khách hàng |
| `city` | TEXT | thành phố |
| `amount` | INTEGER | số tiền (VND) |

**`privacy_rules`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `min_customers` | INTEGER | quy mô nhóm nhỏ nhất được hiển thị (bảng một dòng) |

## Yêu cầu

- Theo `city`: `customers` = số khách hàng **khác nhau**.
- `avg_spend` = tổng tiền / số khách (2 chữ số), nhưng là NULL khi `customers` < `min_customers`.
- `is_suppressed` = true khi `avg_spend` bị ẩn theo quy định.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `city` | thành phố |
| 2 | `customers` | số khách khác nhau |
| 3 | `avg_spend` | chi tiêu mỗi khách hoặc NULL |
| 4 | `is_suppressed` | bị ẩn theo quy định |

**Sắp xếp:** Theo `city` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| city | customers | avg_spend | is_suppressed |
|---|---|---|---|
| Can Tho | 5 | 2222000 | false |
| Da Nang | 5 | 3258000 | false |
| Ha Noi | 6 | 1983333.33 | false |
| Hue | 2 | NULL | true |

## Cần gợi ý?

> [!HINT] Gợi ý 1
>
> Tìm thành phố có `is_suppressed` khác với kết quả mẫu. Bản nháp đang đếm cái gì để so với `min_customers`?

> [!HINT] Gợi ý 2 (gần với đáp án)
>
> Quy định tính theo số người, không theo số lần mua. Dùng `COUNT(DISTINCT p.customer_id)` ở cả hai chỗ: `avg_spend` và `is_suppressed`.

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
