# Chạy backend LYDATA trên AWS EC2 (gói Free)

Giao diện vẫn ở Vercel. Máy EC2 chạy API, worker chấm bài (sandbox Docker), PostgreSQL, Redis, Caddy (HTTPS) và backup, đúng như `docker-compose.prod.yml`. Có máy rồi thì deploy giống hệt `docs/deploy-server.md`; file này chỉ ghi phần riêng của AWS.

## Gói Free của AWS (tài khoản tạo từ 15/07/2025, kiểm tra lại tại aws.amazon.com/free)
- Không còn "12 tháng miễn phí". Tài khoản mới nhận **100 USD credit**, làm thêm vài bài hướng dẫn được thêm tối đa 100 USD (tổng 200 USD).
- **Free plan kết thúc sau 6 tháng hoặc khi hết credit**, tùy cái nào đến trước. Hết hạn mà chưa nâng lên Paid plan thì tài khoản bị đóng, máy và dữ liệu mất. Muốn chạy tiếp phải nâng lên Paid plan (trả tiền theo giờ, credit còn dư vẫn được trừ).
- Máy được phép dùng trong Free plan: t3.micro, t3.small, t4g.micro, t4g.small, c7i-flex.large, m7i-flex.large. **Mọi thứ đều trừ vào credit**, kể cả máy "free tier eligible".

## Chọn máy
| Máy | RAM | Giá Singapore (on-demand, ước tính) | 200 USD đủ |
|---|---|---|---|
| t3.micro | 1 GB | ~0.013 USD/giờ | không đủ RAM cho cả stack |
| **t3.small** | 2 GB | ~0.026 USD/giờ, ~19 USD/tháng | ~6 tháng (cả ổ đĩa + IPv4) |
| t3.medium | 4 GB | ~0.053 USD/giờ, ~39 USD/tháng | không có trong Free plan |
| c7i-flex.large | 4 GB | đắt gấp ~3-4 lần t3.small | 2-3 tháng |

Cộng thêm mỗi tháng: ổ gp3 30 GB (~3 USD) và địa chỉ IPv4 công khai (0.005 USD/giờ, ~3.6 USD). Tổng với t3.small khoảng **25-27 USD/tháng**.

Khuyên dùng: **t3.small + 2 GB swap**, `WORKER_CONCURRENCY=1`, API 1 worker (chỉnh `--workers 1` trong `docker-compose.prod.yml` nếu RAM thiếu). Đủ cho vài chục học viên dùng cùng lúc; lớp đông nộp bài dồn dập thì chấm chậm hơn (xếp hàng), không mất bài.

## 1. Tạo tài khoản và chặn chi phí
1. aws.amazon.com → Create account → chọn **Free plan**. Cần thẻ Visa/Master.
2. Billing → **Budgets** → tạo budget 5 USD/tháng, gửi email cảnh báo khi vượt 80%.
3. Góc phải trên chọn Region **Asia Pacific (Singapore) ap-southeast-1**.

## 2. Tạo máy (EC2 → Launch instance)
- **Name**: `lydata`.
- **AMI**: Ubuntu Server 24.04 LTS (x86_64).
- **Instance type**: `t3.small`.
- **Key pair**: Create new → ED25519 → tải file `.pem` (giữ kỹ, không commit).
- **Network**: tạo Security group mới, cho phép **SSH 22 (chỉ My IP)**, **HTTP 80** và **HTTPS 443** từ Anywhere.
- **Storage**: 30 GB **gp3**.
- **Advanced → Credit specification**: chọn **Standard** (Unlimited tính thêm tiền khi CPU chạy cao lâu).
- Launch. Sau đó EC2 → **Elastic IPs** → Allocate → Associate với máy `lydata`, để IP không đổi khi khởi động lại.

## 3. Swap 2 GB (bắt buộc với t3.small)
```bash
ssh -i lydata.pem ubuntu@<ELASTIC_IP>
sudo fallocate -l 2G /swapfile && sudo chmod 600 /swapfile && sudo mkswap /swapfile && sudo swapon /swapfile
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
```

## 4. Cài đặt và deploy
- Làm `docs/server-setup.md` **mục 0-7**: tạo user `deploy`, đăng nhập bằng key, Docker, ufw mở 22/80/443, thư mục `/opt/lydata`.
- Sau lần deploy đầu, sửa `/opt/lydata/.env.production` trên server: `WORKER_CONCURRENCY=1`, rồi chạy lại `scripts\deploy_server.cmd`.
- Sau đó làm `docs/deploy-server.md` từ **Bước 1**: `scripts\deploy_server.cmd` → điền `API_URL` → `scripts\push_secrets.cmd` → (tuỳ chọn) `scripts\export_db.cmd` → `scripts\deploy_web.cmd`.
- `API_DOMAIN` = `api.<elastic-ip-dùng-gạch-ngang>.sslip.io` cho đến khi mua domain.

## 5. Trước tháng thứ 6
AWS báo trước khi Free plan hết. Chọn một trong hai:
- Nâng lên **Paid plan** và trả ~25-27 USD/tháng cho t3.small.
- Hoặc chuyển sang nơi rẻ hơn / miễn phí lâu dài (Oracle Always Free: `docs/deploy-oracle.md`). Sao lưu trước: `scripts/server/restore_db.sh` dùng được với bản dump của volume `lydata-backups`.
