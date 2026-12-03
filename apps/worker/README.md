# apps/worker — chấm bài (giai đoạn 3)

Worker arq lấy job `grade_submission(submission_id)` từ Redis (API đẩy vào khi học viên bấm Run/Submit),
chạy code học viên trong container sandbox **cho từng test**, so sánh output với expected **bên ngoài
sandbox** (`grader.compare`), rồi ghi verdict, kết quả từng test và tiến độ vào PostgreSQL.
Thiết kế: `architecture.md` §4.2–4.3 (luồng), §7 (sandbox), §8 (bảo mật).

```
worker/
├── main.py      # arq WorkerSettings, job grade_submission, khởi động: trả bài "running" bị kẹt về queue
├── config.py    # biến môi trường (.env ở gốc repo)
├── grading.py   # claim → test → sandbox → judge → retry SE 1 lần → aggregate → lưu
├── sandbox.py   # docker run: --network none, read-only, uid 10001, 512MB, 1 CPU, 64 pids, timeout
├── storage.py   # đọc bucket practice-grading (cache theo version) hoặc thư mục local
└── repo.py      # SQL thuần: claim, kết quả, progress
```

Quy tắc giữ nguyên:
- `run` chỉ chấm test visible, không tính vào tiến độ. `submit` chấm tất cả test, cập nhật
  `user_problem_progress` (trừ khi verdict = SE: lỗi hệ thống không tính là một lần làm).
- Test hidden: không lưu output, không lưu error (DB có CHECK constraint chặn).
- Expected không bao giờ được mount vào sandbox.
- Job chạy lại (trùng, worker crash) an toàn: chỉ bài `queued` mới được claim.

## Chạy local (Windows, PowerShell, từ gốc repo)

```powershell
.venv\Scripts\Activate.ps1
pip install -e packages/grader -e "apps/api[dev]" -e "apps/worker[dev]"

# Docker Desktop phải đang chạy
docker compose up -d postgres redis minio minio-init
docker build -f sandboxes/sql/Dockerfile -t practice-sandbox-sql .     # image sandbox (làm lại khi sửa packages/grader)

# Terminal 1: API
cd apps/api; uvicorn app.main:app --reload

# Terminal 2: worker
cd apps/worker; arq worker.main.WorkerSettings
```

Worker đọc dữ liệu chấm từ MinIO (đã upload bằng `sync_problems.py --upload`). Chưa dùng MinIO: đặt
`GRADING_DATA_DIR=<đường dẫn tuyệt đối>/build/practice-grading` trong `.env`.

Thử end-to-end: http://localhost:8000/docs → `POST /api/auth/login` → `POST /api/submissions`
`{"problem_slug": "sql-001-...", "code": "SELECT ...", "mode": "run"}` → lấy `id` →
`GET /api/submissions/{id}` đến khi `status` = `done`.

## Chạy bằng Docker (khi Windows chặn thư viện Python)

Trên máy có Application Control / Smart App Control, Windows có thể chặn DLL của `psycopg_binary`
(lỗi `An Application Control policy has blocked this file`). Khi đó chạy API, worker và các script
Python trong container Linux (cấu hình sẵn trong `docker-compose.yml`):

```powershell
docker compose up -d --build api worker                                   # API :8000 + worker
docker compose run --rm -w /repo/apps/api tools alembic upgrade head      # migrate DB
docker compose run --rm tools python scripts/sync_problems.py problems/ --db
docker compose logs -f api worker                                          # xem log
```

Worker trong container tạo sandbox qua Docker socket. File của job nằm trong volume `practice-jobs`,
mỗi sandbox chỉ mount đúng thư mục con của job đó (`VolumeOptions.Subpath`, cần Docker Engine ≥ 26).
VS Code: **Terminal → Run Task** → `dev: all`, `db: migrate + sync problems`.

## Test

```powershell
python -m pytest apps/worker/tests -q                 # cần postgres; sandbox giả lập, không cần Docker
python -m pytest apps/worker/tests -q -m docker       # chạy container thật (cần image practice-sandbox-sql)
```

Chạy riêng từng thư mục test (`packages/grader/tests`, `apps/api/tests`, `apps/worker/tests` đều là
package `tests`, chạy chung một lệnh sẽ xung đột tên).
