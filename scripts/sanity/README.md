# scripts/sanity — đưa nội dung từ Git lên Sanity (architecture.md §12)

| File | Việc |
|---|---|
| `build_import.py` | Đọc `problems/*/topic.yaml`, `lesson*.md`, `quizzes/*.yaml` và chữ giao diện (`apps/web/src/lib/i18n*.ts`) → `build/sanity-import.ndjson` |
| `check_roundtrip.py` | Đổi ngược dữ liệu Sanity về dạng Git và so: phải **khớp 100%** |
| `content_map.py` | Quy tắc đổi Git ⇄ Sanity (dùng chung với API ở bước 4) |
| `dump_i18n.mjs` | Đọc file i18n TypeScript ra JSON |

## Nạp lần đầu (Windows, ở thư mục gốc repo)

```bat
:: 1. Tạo file import và tự kiểm tra
.venv\Scripts\python scripts\sanity\build_import.py
.venv\Scripts\python scripts\sanity\check_roundtrip.py build\sanity-import.ndjson

:: 2. Nạp vào Sanity (dùng phiên đăng nhập Sanity của bạn, không cần token)
cd apps\studio
npx sanity login
npx sanity dataset import ..\..\build\sanity-import.ndjson production --replace

:: 3. Lấy lại từ Sanity và kiểm tra lần nữa
npx sanity dataset export production ..\..\build\sanity-export.tar.gz --no-assets --no-drafts --overwrite
cd ..\..
mkdir build\sanity-export
tar -xzf build\sanity-export.tar.gz -C build\sanity-export --strip-components 1
.venv\Scripts\python scripts\sanity\check_roundtrip.py build\sanity-export\data.ndjson
```

Bước 3 phải in `KHỚP 100% với Git.`

**Cảnh báo:** `--replace` ghi đè document cùng ID. Sau khi đã sửa nội dung trên Studio, **đừng** chạy lại lệnh import này nếu không muốn mất chỉnh sửa (trừ khi chủ động quay về nội dung trong Git).

## Cập nhật 2026-12-08: chữ giao diện chia theo mục

Chữ giao diện chuyển từ 5 document `ui-<trang>` sang 36 document `uiSection` (`ui-<trang>-<mục>`, xem `UI_SECTIONS` trong `content_map.py`). Chỉ cần làm một lần (trong `apps\studio`):

```bat
npx sanity documents delete ui-courses ui-submissions ui-rankings ui-discuss ui-pricing
npx sanity dataset import ..\..\build\sanity-ui.ndjson production --replace
```

`build\sanity-ui.ndjson` tạo bằng: `.venv\Scripts\python scripts\sanity\build_import.py --types uiSection --out build\sanity-ui.ndjson`. Lệnh này không đụng tới chủ đề, quiz, khóa.
