# Release review 2026-12-14

Rà soát lại web trước khi release. Phần lớn lỗi của audit 03/12 đã được sửa và đã có trên production. File này ghi các lỗi còn sót đã sửa trong lần này, các việc cần làm để đưa thay đổi lên web, và những việc còn mở.

## Đã sửa

### Chấm bài
- `packages/grader/grader/io.py` (`write_expected_csv`): file expected bị ghi `101.0` thay cho `101` khi một dòng chỉ có số (cột int đứng cạnh cột float). Học viên thấy "Your output 101" và "Expected 101.0", dễ tưởng mình sai. Đã đổi sang đọc theo từng cột.

### Nội dung đề (Git)
- 71 bài Python (pandas, mỗi bài 2 file EN/VI) có phần Context nhắc tới bảng không được truyền vào hàm (ví dụ `orders` trong pandas-fundamentals, `technicians` trong cleaning). Đã thêm câu "This problem only uses the `x` table." / "Bài này chỉ dùng bảng `x`.".
- 184 đề EN và 182 đề VI có H1 trong statement khác tiêu đề ở `problem.yaml`; 114 / 121 đề có dòng "Topic:" ghi tên topic cũ. Đã đồng bộ theo `problem.yaml` / `topic.yaml`.

### Lý thuyết và quiz (Git → cần đưa lên Sanity)
- 13 lesson EN và 14 lesson VI có H1 khác tên topic. Đã đồng bộ. Web cũng bỏ H1 đầu lesson khi hiển thị, nên trang không còn bị lặp tiêu đề.
- Lesson `intro-to-sql`: ví dụ mục 8 dùng cột `launched_at` mà bảng mẫu không có. Đã thêm cột này vào bảng mẫu.
- 178 câu quiz có đáp án đúng dài gấp ≥1,8 lần các đáp án còn lại (nhìn độ dài là đoán được). Đã viết lại 3 đáp án nhiễu cho mỗi câu, cả EN lẫn VI: độ dài tương đương, mỗi đáp án là một cách hiểu sai thường gặp. Đáp án đúng và giải thích giữ nguyên.

### Web
- Lesson: không lặp tiêu đề (H1 trong nội dung lesson bị bỏ khi render).
- Course card và course hero: user Premium không còn thấy "3/7 topics free" / "Free: topics 1–3".
- Course hub: nút "Start learning" bắt đầu từ topic chưa xong đầu tiên, tính cả topic chỉ có lý thuyết (trước đây KPI Metrics nhảy thẳng tới topic 4). Học xong hết thì nút hiện "Review the course".
- Toast ghi danh: hiện "Bạn đã ghi danh khóa…" thay cho "Learning L. enrolled in…".
- Danh sách bài trên mobile: tên bài hiển thị tối đa 2 dòng thay vì bị cắt ngắn.
- Profile: bỏ dạng "@Learning L." (tên công khai có khoảng trắng nên không phải handle).
- Submissions khi chưa có bài nộp: bỏ câu lặp lại tiêu đề. Rankings: "n/a" → "—".
- `tsc --noEmit`: chạy qua, không lỗi.

## Cần làm để lên web
1. **Web (Vercel):** `scripts\deploy_web.cmd`.
2. **Đề + grader (server):** deploy code grader rồi đồng bộ lại **toàn bộ** đề với `--force`, để mọi file `expected.csv` được ghi lại bằng code mới. Các đề đã đổi statement tự có version mới, nhưng đề không đổi thì vẫn giữ file cũ nếu không có `--force`:
   `docker compose -f docker-compose.prod.yml run --rm tools python scripts/sync_problems.py problems/ --db --upload --force`
   (lệnh `tools` của server có thể khác, xem `scripts/server/deploy.sh`.)
3. **Sanity (lesson, quiz, chữ giao diện):** `CONTENT_SOURCE=sanity`, nên sửa lesson/quiz trong Git chưa hiện lên web. Nội dung trên Sanity hiện trùng Git (chỉ khác dòng trống cuối file). Lần import này sẽ ghi đè nếu có ai đã sửa trên Studio sau ngày 14/12.
   ```bat
   .venv\Scripts\python scripts\sanity\build_import.py --types topicContent,quiz,uiSection --out build\sanity-release.ndjson
   cd apps\studio
   npx sanity dataset import ..\..\build\sanity-release.ndjson production --replace
   ```
4. **Không chạy lại** `scripts/authoring/gen_*_quizzes.py` hay các generator đề Python: chúng sẽ ghi đè các sửa trên. Nếu cần chạy, sửa generator theo file đã sửa trước.

## Còn mở (nên làm trước hoặc ngay sau release)
- **Kiểm tra toàn bộ bộ chấm:** chạy `python scripts/validate_problems.py problems/` trên server (cần Postgres): lời giải mẫu phải Accepted, mọi `wrong_solutions` phải bị bắt. Lần review này không chạy được vì máy review không có Postgres.
- **80 bài Excel chưa có hidden test:** mọi course khác đều có. Nên thêm `hidden_1` với số dòng khác.
- **Data Storytelling (Premium):** lesson ngắn nhất site (~1,9 nghìn ký tự), 7 topic nhưng chỉ có 9 bài.
- **Tài khoản test:** "Liz Learning" (Premium) có trong bảng xếp hạng nếu nộp bài. Nên ẩn khỏi ranking hoặc xóa trước khi release.
