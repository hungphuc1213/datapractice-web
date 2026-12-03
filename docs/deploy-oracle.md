# Chạy backend LYDATA trên Oracle Cloud Free Tier

Giao diện vẫn ở Vercel. Server Oracle (miễn phí) chạy API, worker chấm bài, PostgreSQL, Redis và Caddy (HTTPS). Sau khi có server, các bước deploy giống hệt `docs/deploy-server.md`; file này chỉ ghi phần riêng của Oracle.

## Hạn mức miễn phí (kiểm tra lại tại docs.oracle.com → Always Free Resources)
- Ampere A1 (ARM): tổng **2 OCPU + 12 GB RAM** cho mọi máy A1 (Oracle đã giảm từ 4 OCPU / 24 GB). Máy vượt hạn mức có thể bị tắt.
- Ổ đĩa: tổng 200 GB (ổ khởi động của mỗi máy tính vào đây).
- Máy Always Free phải tạo ở **Home Region**. Home Region chọn lúc đăng ký và không đổi được.
- **Máy bị coi là rảnh có thể bị thu hồi**: trong 7 ngày, nếu CPU (phân vị 95), mạng và RAM (với A1) đều dưới 20%. Muốn tránh hẳn: nâng tài khoản lên Pay As You Go (vẫn miễn phí nếu nằm trong hạn mức, nhưng cần thẻ). Đặt cảnh báo ngân sách (Budget) 1 USD để biết ngay nếu bị tính phí.

## 1. Đăng ký
1. Vào oracle.com/cloud/free → Start for free. Cần thẻ Visa/Master để xác minh (Oracle tạm giữ một khoản nhỏ rồi hoàn lại).
2. **Home Region**: chọn Singapore (gần Việt Nam nhất). Nếu sau này báo hết máy (Out of capacity) thì chỉ còn cách thử lại hoặc nâng lên Pay As You Go, nên cân nhắc trước.

## 2. Tạo máy ảo
Console → Compute → Instances → **Create instance**:
- **Image**: Canonical Ubuntu **24.04** (khi chọn shape Ampere, Oracle tự lấy bản aarch64).
- **Shape**: Ampere → `VM.Standard.A1.Flex`, **2 OCPU, 12 GB**.
- **Networking**: Create new virtual cloud network + public subnet, bật **Assign a public IPv4 address**.
- **SSH keys**: Paste public key → dán nội dung `C:\Users\<bạn>\.ssh\id_ed25519.pub` (chưa có thì chạy `ssh-keygen -t ed25519` trong PowerShell).
- **Boot volume**: 100 GB.
- Báo **Out of capacity**: chọn availability domain khác (nếu region có nhiều AD) hoặc thử lại sau vài giờ.

Ghi lại **Public IP** của máy.

## 3. Mở cổng 80 và 443 (2 lớp)
**a. Security List của Oracle**: Instance → Subnet → Security List mặc định → Add Ingress Rules:
- Source CIDR `0.0.0.0/0`, IP Protocol TCP, Destination Port `80`
- Source CIDR `0.0.0.0/0`, IP Protocol TCP, Destination Port `443`
(cổng 22 đã có sẵn)

**b. Tường lửa trong Ubuntu**: image Ubuntu của Oracle dùng sẵn iptables, **không bật ufw** (bỏ mục 3 của `docs/server-setup.md`). SSH vào rồi chạy:
```bash
ssh ubuntu@IP_SERVER
sudo iptables -I INPUT 6 -m state --state NEW -p tcp --dport 80 -j ACCEPT
sudo iptables -I INPUT 6 -m state --state NEW -p tcp --dport 443 -j ACCEPT
sudo netfilter-persistent save
```

## 4. Cài server
Làm theo `docs/server-setup.md`, với các khác biệt sau:
- Đăng nhập bằng `ubuntu@IP_SERVER` (Oracle không cho đăng nhập root).
- **Mục 2**: tạo user `deploy` rồi chép key của `ubuntu` sang:
  ```bash
  sudo adduser --disabled-password --gecos "" deploy
  sudo usermod -aG sudo deploy
  sudo mkdir -p /home/deploy/.ssh && sudo cp ~/.ssh/authorized_keys /home/deploy/.ssh/
  sudo chown -R deploy:deploy /home/deploy/.ssh && sudo chmod 700 /home/deploy/.ssh && sudo chmod 600 /home/deploy/.ssh/authorized_keys
  echo "deploy ALL=(ALL) NOPASSWD:ALL" | sudo tee /etc/sudoers.d/deploy
  ```
  Thử `ssh deploy@IP_SERVER` từ Windows phải vào được mà không hỏi mật khẩu.
- **Mục 3 (ufw)**: bỏ qua, đã làm ở bước 3b.
- **Mục 5 (swap)**: không bắt buộc với 12 GB RAM.
- Làm đủ mục 1, 4, 6 và 7 (`/opt/lydata` thuộc `deploy`).

## 5. Deploy
Theo `docs/deploy-server.md` từ Bước 1:
1. `scripts\server.cmd`: `set "SERVER=deploy@IP_SERVER"`
2. `scripts\deploy_server.cmd`: lần đầu khoảng 15-30 phút vì phải build image cho ARM. Cuối cùng in ra `API_URL` dạng `https://api.<ip>.sslip.io`.
3. Điền `API_URL` vào `scripts\server.cmd`.
4. `scripts\push_secrets.cmd`: chép Google/GitHub OAuth, SMTP, `GEMINI_API_KEY`, `PAYMENT_BANKS` từ `.env` lên server.
5. `scripts\export_db.cmd`: chuyển tài khoản và tiến độ từ máy local lên (không bắt buộc).
6. `scripts\deploy_web.cmd`: Vercel trỏ `/api` về server. Từ đây không cần chạy `go_public` hay giữ máy bật nữa.

## Kiểm tra / xử lý sự cố
- `curl -I https://api.<ip>.sslip.io/api/health` trả 200 là được.
- Caddy không lấy được chứng chỉ: kiểm tra lại bước 3 (cả Security List lẫn iptables), rồi xem `docker compose -f docker-compose.prod.yml logs caddy`.
- IP công khai chỉ đổi khi xóa (terminate) máy. Nếu IP đổi, chạy lại bước 5.2-5.3 và `deploy_web.cmd`.
- Toàn bộ image dùng (python, node, postgres, redis, caddy, postgres-backup-local) đều có bản ARM64.
