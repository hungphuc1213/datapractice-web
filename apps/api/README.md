# apps/api — FastAPI backend (giai đoạn 2)

API cho web luyện tập: đăng nhập, danh sách topic/đề, chi tiết đề, dữ liệu mẫu (visible), bookmark,
nộp bài Run/Submit (`/api/submissions`, chấm bởi `apps/worker`).
Thiết kế: `architecture.md` §5 (DB) và §6 (API). Tài liệu API tự sinh: http://localhost:8000/docs

## Cấu trúc

```
apps/api/
├── alembic/versions/0001_initial_schema.py   # 8 bảng (DDL PostgreSQL thuần)
├── app/
│   ├── main.py                 # create_app(): CORS, error handler, router, /api/health
│   ├── core/config.py          # Settings đọc .env ở gốc repo
│   ├── core/security.py        # argon2 + JWT
│   ├── core/errors.py          # lỗi chuẩn {detail, code}
│   ├── db/session.py           # engine async (asyncpg) tạo trong lifespan
│   ├── models.py               # SQLAlchemy models (mirror của migration)
│   ├── schemas/                # Pydantic response — CHỈ field được phép công khai
│   ├── services/catalog.py     # truy vấn topic/đề/bookmark (SQL thuần)
│   ├── services/storage.py     # đọc bucket PUBLIC (S3/MinIO) hoặc thư mục local
│   ├── services/submissions.py # tạo/đọc bài nộp, lịch sử
│   ├── services/queue.py       # arq enqueue + rate limit (Redis)
│   ├── api/v1/                 # auth.py, topics.py, problems.py, submissions.py
│   └── cli.py                  # tạo user / đổi mật khẩu
└── tests/                      # pytest, cần PostgreSQL
```

## Chạy lần đầu (Windows, PowerShell, từ gốc repo)

```powershell
.venv\Scripts\Activate.ps1
pip install -e packages/grader -e "apps/api[dev]"
docker compose up -d postgres minio minio-init

# 1. Tạo bảng
cd apps/api
alembic upgrade head

# 2. Tạo tài khoản admin (hỏi mật khẩu)
python -m app.cli create-user --email you@example.com --name "Your Name" --role admin
cd ../..

# 3. Build đề, upload dữ liệu lên MinIO, đưa đề vào DB
$env:GRADER_PG_DSN = "postgresql://grader:grader@localhost:5433/postgres"   # để chạy lời giải mẫu
python scripts/sync_problems.py problems/ --upload --db

# 4. Chạy API
cd apps/api
uvicorn app.main:app --reload
```

Mở http://localhost:8000/docs → `POST /api/auth/login` (Try it out) → các API khác dùng được ngay vì
cookie đăng nhập đã được trình duyệt lưu.

Chưa muốn dùng MinIO: bỏ `--upload` ở bước 3 và đặt `PUBLIC_DATA_DIR=../../build/practice-public`
trong `.env` → `/visible-data` đọc thẳng từ thư mục build.

## Nộp bài (Run / Submit)

| Endpoint | Ý nghĩa |
|---|---|
| `POST /api/submissions` `{problem_slug, code, mode: run\|submit}` | 202 `{id, status: queued, poll_after_ms}` → đưa job vào Redis |
| `GET /api/submissions/{id}` | poll đến khi `status` = `done`/`failed`. Test hidden chỉ có verdict + runtime |
| `GET /api/submissions?problem_slug=&mode=&before=&limit=` | tab History (mới nhất trước) |

Chống spam: mỗi user 1 bài đang chấm / đề (429 `submission_pending`), `SUBMIT_PER_MIN`/`RUN_PER_MIN`
lượt/phút (429 `rate_limited`). Cần Redis: `docker compose up -d redis` (thiếu Redis → 503 khi nộp,
các API khác vẫn chạy).

## Test

```powershell
python -m pytest apps/api/tests -q
```

Test tự tạo rồi xóa database `practice_test` trên server trong `DATABASE_URL` (đổi bằng
`TEST_DATABASE_URL`). Chạy riêng với test của grader (hai thư mục `tests` trùng tên package).

## Quy tắc

- Response schema là danh sách trắng (`app/schemas`). Không bao giờ trả `problem_tests`, key dữ liệu
  chấm, `checker_config` đầy đủ hay lời giải. `tests/test_hidden_data.py` chặn việc này.
- API chỉ có quyền đọc bucket public. Không cấu hình credential bucket grading cho API.
- Đổi bảng → sửa `app/models.py` + tạo migration mới (`alembic revision --autogenerate -m "..."`),
  đọc lại file sinh ra trước khi commit.
