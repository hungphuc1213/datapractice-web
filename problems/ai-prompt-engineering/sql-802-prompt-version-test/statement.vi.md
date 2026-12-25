# Phiên bản prompt nào tốt nhất?

> Khóa: **AI for Data Analyst** · Chủ đề: **Prompt engineering cho phân tích dữ liệu** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Kite Commerce so sánh ba phiên bản của một prompt text-to-SQL trên cùng bộ câu hỏi nghiệp vụ. Một câu hỏi có thể được chạy nhiều lần với cùng phiên bản. Cả team thống nhất chỉ chấm **lần chạy cuối** của mỗi câu, để không phiên bản nào được lợi nhờ thử nhiều lần.

Vì đang vội, bạn chỉ nhắn cho trợ lý AI một câu:

```prompt-bad
So sánh độ chính xác của ba phiên bản prompt trong bảng prompt_runs.
```

Query nó viết đã nằm sẵn trong khung code. Query chạy không báo lỗi, nhưng **kết quả chưa đúng**. Bạn hãy tìm chỗ sai và sửa lại, không cần viết lại từ đầu.

## Dữ liệu

**`prompt_runs`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `run_id` | INTEGER | một lần chạy |
| `case_id` | INTEGER | câu hỏi nghiệp vụ |
| `prompt_version` | TEXT | phiên bản prompt |
| `run_no` | INTEGER | 1, 2, 3… trong cùng câu hỏi và phiên bản |
| `is_correct` | BOOLEAN | kết quả khớp đáp án đã kiểm chứng |
| `total_tokens` | INTEGER | số token đã dùng |

## Yêu cầu

- Với mỗi câu hỏi và phiên bản, chỉ giữ lần chạy có `run_no` lớn nhất.
- Theo `prompt_version`: `cases`, `correct`, `accuracy` = correct / cases × 100 (2 chữ số).
- `avg_tokens` = số token trung bình của các lần chạy được giữ lại (2 chữ số).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `prompt_version` | phiên bản prompt |
| 2 | `cases` | số câu được chấm |
| 3 | `correct` | số câu đúng |
| 4 | `accuracy` | % đúng |
| 5 | `avg_tokens` | token trung bình |

**Sắp xếp:** Theo `accuracy` giảm dần, rồi `prompt_version` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| prompt_version | cases | correct | accuracy | avg_tokens |
|---|---|---|---|---|
| v3-examples | 9 | 9 | 100 | 1292.67 |
| v2-context | 9 | 5 | 55.56 | 1273.56 |
| v1-basic | 9 | 4 | 44.44 | 1344 |

## Cần gợi ý?

> [!HINT] Gợi ý 1
>
> Cột `cases` đã đúng, các cột số còn lại thì chưa. Nếu một câu hỏi được chạy ba lần, bản nháp tính nó mấy lần trong cột `correct`?

> [!HINT] Gợi ý 2 (gần với đáp án)
>
> Trong một CTE, đánh số các lần chạy bằng `ROW_NUMBER() OVER (PARTITION BY prompt_version, case_id ORDER BY run_no DESC)`. Dòng số 1 chính là lần chạy cuối, bạn chỉ giữ dòng đó rồi mới đếm.

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
