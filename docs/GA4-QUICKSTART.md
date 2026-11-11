# GA4 Quickstart (dành cho teammate)

> Bản rút gọn. Service account đã được tạo & cấp quyền sẵn — bạn chỉ cần cắm key vào máy.
> Cần troubleshoot hoặc tự dựng từ đầu? Xem [`GA4-SETUP.md`](GA4-SETUP.md).

**Cần trước:** file `ga4-sa.json` (lấy trong vault chung của team) + đã cài `uv`.

### 1. Cài pm-assistant (bỏ qua nếu đã có)
```bash
uv tool install git+ssh://git@gitlab.com/hunghoang/pm-assistant-mcp.git
```

### 2. Cắm key vào chỗ Google ADC đọc
```bash
mkdir -p ~/.config/gcloud
cp ~/Downloads/ga4-sa.json ~/.config/gcloud/application_default_credentials.json
chmod 600 ~/.config/gcloud/application_default_credentials.json
```

### 3. Restart Claude Desktop → chạy `/astra-mobile-weekly-report`. Xong.

---

**Kiểm tra nhanh (không bắt buộc)** — phải in ra `200 → ≥1 account`:
```bash
uv run --with google-auth --with requests python -c "import google.auth,google.auth.transport.requests as t,requests;c,_=google.auth.default(scopes=['https://www.googleapis.com/auth/analytics.readonly']);c.refresh(t.Request());r=requests.get('https://analyticsadmin.googleapis.com/v1beta/accountSummaries',headers={'Authorization':'Bearer '+c.token});print(r.status_code,'→',len(r.json().get('accountSummaries',[])),'account(s)')"
```

- `200 → 0 account(s)` → key OK nhưng app của bạn chưa được cấp quyền → báo admin add service account vào GA4 account đó.
- Lỗi khác → xem bảng troubleshooting trong [`GA4-SETUP.md`](GA4-SETUP.md).

⚠️ **Đừng** commit vào git hay gửi `ga4-sa.json` qua chat/email công khai — đây là secret đọc được toàn bộ GA4.
