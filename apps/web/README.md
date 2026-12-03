# apps/web — giao diện học viên (giai đoạn 4)

Next.js 14 (App Router, TypeScript strict, Tailwind). Gọi API qua proxy `/api/*` → FastAPI
(`next.config.mjs`), nên cookie đăng nhập là cookie cùng domain, không cần CORS.

| Trang | Nội dung |
|---|---|
| `/login` | Đăng nhập (tài khoản do giảng viên tạo bằng `python -m app.cli create-user`) |
| `/problems` | Danh sách topic + tiến độ x/y |
| `/problems/[topic]` | Đề trong topic, lọc theo độ khó / trạng thái / tag |
| `/problems/[topic]/[slug]` | Màn làm bài: đề + dữ liệu mẫu bên trái, editor + output bên phải, Run / Submit |
| `/submissions`, `/submissions/[id]` | Lịch sử nộp bài, chi tiết từng lần chấm |

```
src/
├── middleware.ts                 # chưa có cookie phiên -> /login
├── app/                          # các trang ở bảng trên
├── components/
│   ├── workspace/                # ProblemWorkspace (2 cột kéo giãn), tab, output, timer, thanh trên
│   ├── editor/CodeEditor.tsx     # Monaco, Ctrl+Enter = Run, Ctrl+Shift+Enter = Submit
│   ├── SubmissionResult.tsx      # verdict, điểm, test visible/hidden, output vs expected
│   └── DataTable.tsx, Badges.tsx, Markdown.tsx, ...
└── lib/
    ├── api/client.ts             # fetch wrapper + poll kết quả chấm
    ├── api/models.ts             # kiểu dữ liệu khớp apps/api/app/schemas (viết tay, sẽ thay bằng types.ts sinh tự động)
    └── storage.ts                # lưu nháp code theo đề trong localStorage
```

Đổi màu thương hiệu: `tailwind.config.ts` → `colors.brand`. Đổi tên: `NEXT_PUBLIC_BRAND_NAME` trong `apps/web/.env.local`.

## Chạy local (Windows, PowerShell)

Cần Node.js 20 LTS trở lên (`node -v`). API và worker chạy như hướng dẫn ở `apps/api/README.md`, `apps/worker/README.md`.

```powershell
cd "D:\Web - Practice SQL\apps\web"
npm install          # lần đầu, tạo package-lock.json (commit file này)
npm run dev          # http://localhost:3100
```

Bị chặn `npm.ps1` / `npm.exe` bởi policy: dùng `npm.cmd install`, `npm.cmd run dev`.

Kiểm tra trước khi push:

```powershell
npm run typecheck
npm run lint
npm run build
```
